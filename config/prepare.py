from pathlib import Path
import re, json, hashlib, io, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import unquote, urlsplit
import requests, yaml
from PIL import Image
from bs4 import BeautifulSoup

root=Path(sys.argv[1]); build=root/'build'; src=build/'sources'; cache=build/'media'
src.mkdir(parents=True,exist_ok=True); cache.mkdir(exist_ok=True)
defaults=yaml.safe_load((root/'master.yaml').read_text(encoding='utf-8'))
files=[root/'docs'/Path(name).name for name in defaults['input-files']]
texts={p.name:p.read_text(encoding='utf-8') for p in files}
snapshots=json.loads((root/'config/external-images.json').read_text(encoding='utf-8'))
pat=re.compile(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']|!\[[^\]]*\]\(([^\n]+?)\)',re.I)
urls=set()
for s in texts.values():
 for m in pat.finditer(s): urls.add((m.group(1) or m.group(2)).strip())
def fetch(u):
 try:
  if u in snapshots:
   saved=root/snapshots[u]['path']
   if hashlib.sha256(saved.read_bytes()).hexdigest()!=snapshots[u]['sha256']:
    raise ValueError('La imagen guardada no coincide con su SHA-256: '+u)
   return u,{'path':saved.resolve().as_posix(),'remote':True,'ok':True}
  if u.startswith(('http://','https://')):
   key=hashlib.sha256(u.encode()).hexdigest()[:20]; dest=cache/(key+'.png')
   if not dest.exists():
    download=u.replace('https://imgur.com/','https://i.imgur.com/')
    r=requests.get(download,timeout=40)
    r.raise_for_status()
    im=Image.open(io.BytesIO(r.content)); im.load(); im.save(dest,format='PNG')
   return u,{'path':dest.resolve().as_posix(),'remote':True,'ok':True}
  p=(root/'docs'/unquote(u.split('#')[0])).resolve()
  if not p.is_file(): raise FileNotFoundError(str(p))
  if p.suffix.lower()=='.svg':
   import xml.etree.ElementTree as ET
   ET.parse(p)
  else:
   with Image.open(p) as im: im.verify()
  return u,{'path':p.as_posix(),'remote':False,'ok':True}
 except Exception as e: return u,{'ok':False,'error':str(e)}
with ThreadPoolExecutor(max_workers=10) as pool: assets=dict(pool.map(fetch,sorted(urls)))
(build/'image-manifest.json').write_text(json.dumps(assets,ensure_ascii=False,indent=2),encoding='utf-8')
failed={u:item for u,item in assets.items() if not item['ok']}
if failed:
 print(json.dumps({'failed_images':failed},ensure_ascii=False))
 raise SystemExit('Se detuvo la compilación: hay imágenes no recuperadas.')
for name,s in texts.items():
 s=re.sub(r'(?m)^\\clearpage\s*$','',s)
 s=re.sub(r'<div\s+style=["\']page-break-after:\s*always;?["\']\s*>\s*</div>','',s)
 if name.startswith('04-'): s='# Contenido\n'
 if name.startswith('05-'):
  # This source table contains multi-page cells. Flow its content as sections so
  # no renderer is forced to keep an entire criterion inside a single table row.
  def flow(m):
   soup=BeautifulSoup(m.group(),'html.parser'); out=[]
   for row in soup.select('tbody > tr'):
    cells=row.find_all('td',recursive=False)
    if len(cells)==3:
     out.extend(['<section class="outcome"><h2>'+cells[0].get_text()+'</h2>',str(cells[1]).replace('<td valign="top">','<div class="actions">').replace('</td>','</div>'),'<h3>Conclusión del criterio</h3><div>'+cells[2].decode_contents()+'</div></section>'])
   return '\n'.join(out)
  s=re.sub(r'<table\b.*?</table>',flow,s,flags=re.S)
 if name.startswith('01-'):
  s='<div class="cover">\n'+s+'\n</div>'
  s=s.replace('<br><br>','<br>')
 if name.startswith('02-'):
  s=s.replace('<table border="1" cellspacing="0" cellpadding="5">','<table class="version-table" border="1" cellspacing="0" cellpadding="5"><colgroup><col style="width:9%"><col style="width:13%"><col style="width:16%"><col style="width:62%"></colgroup>',1)
 for u,item in assets.items():
  if item['ok']: s=s.replace(u,item['path'])
 (src/name).write_text(s,encoding='utf-8')
print(json.dumps({'documents':len(files),'unique_images':len(assets),'remote_images':sum(x.get('remote',False) for x in assets.values()),'failed':{k:v for k,v in assets.items() if not v['ok']}},ensure_ascii=False))
