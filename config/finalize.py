"""Normalize PDF destinations and validate pages before publishing the final file."""
from pathlib import Path
from datetime import datetime
import json, sys
import pymupdf as fitz

import utils.transport
import utils.session
source=Path(sys.argv[1])
output=Path(sys.argv[2]) if len(sys.argv)>2 else source
output.parent.mkdir(parents=True,exist_ok=True)
doc=fitz.open(source)
names=doc.resolve_names()
changed=0
for page in doc:
    for link in page.get_links():
        key=link.get('nameddest')
        if not key:
            continue
        if key not in names:
            raise RuntimeError('Destino sin resolver: '+key)
        dest=names[key]
        target=dest.get('page',-1)
        if target<0:
            raise RuntimeError('Destino sin página: '+key)
        x,y=dest['to']
        top=doc[target].rect.height-y
        page.update_link({'xref':link['xref'],'kind':fitz.LINK_GOTO,
                          'from':link['from'],'page':target,
                          'to':fitz.Point(x,top),'zoom':0})
        changed+=1

temporary=output.with_suffix('.navigation.pdf')
doc.save(temporary,garbage=3,deflate=True)
doc.close()
with fitz.open(temporary) as final:
    internal=[]
    blanks=[]
    missing_numbers=[]
    index_start=None
    annexes=[]
    raster_count=0
    for page in final:
        text=page.get_text()
        images=page.get_image_info()
        raster_count+=len(images)
        if len(text.strip())<5 and not images:
            blanks.append(page.number+1)
        if page.number>0:
            footer=page.get_text(clip=fitz.Rect(0,page.rect.height-45,page.rect.width,page.rect.height)).strip()
            if footer!=str(page.number+1):
                missing_numbers.append(page.number+1)
        if text.startswith('Contenido\n'):
            index_start=page.number
        if page.number>len(final)-15:
            for letter in 'ABCDEFG':
                if 'Anexo '+letter+'.' in text[:140]:
                    annexes.append({'anexo':letter,'page':page.number+1})
        for link in page.get_links():
            if link.get('nameddest'):
                raise RuntimeError('Queda un destino con nombre sin convertir.')
            if link.get('kind')==fitz.LINK_GOTO:
                target=link['page']
                if not (0<=target<len(final) and 0<=link['to'].y<final[target].rect.height):
                    raise RuntimeError('Enlace interno fuera de la página.')
                internal.append({'source':page.number+1,'target':target+1})
    if blanks or missing_numbers or index_start is None:
        raise RuntimeError(f'PDF incompleto: páginas vacías={blanks}; numeración={missing_numbers}; índice={index_start}')
    report={'pages':len(final),'converted_links':changed,'direct_internal_links':len(internal),
            'blank_pages':blanks,'missing_page_numbers':missing_numbers,'index_start_page':index_start+1,
            'rendered_raster_image_occurrences':raster_count,'annexes':annexes}
try:
    temporary.replace(output)
except PermissionError:
    output=output.with_name(output.stem+'-'+datetime.now().strftime('%Y%m%d-%H%M%S')+'.pdf')
    temporary.replace(output)
    print('El PDF anterior está abierto; se conservó y se guardó una nueva versión.')
report['output']=str(output)
(output.parent/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=True))
print('PDF generado: '+str(output))
