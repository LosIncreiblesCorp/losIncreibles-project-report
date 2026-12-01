# Exportación reproducible del informe

## Resultado

El PDF final se guarda en `build/InstAlert-Informe-Trabajo-Final.pdf`.
Su estilo conserva títulos y texto negros, tablas blancas con bordes sobrios,
columnas ajustadas, índice negro con páginas y enlaces funcionales, y enlaces
azules en el contenido. Cada anexo comienza en una página nueva. Las imágenes
mantienen sus colores originales.

## Requisitos

- Pandoc 3.14: https://pandoc.org/installing.html
- Python 3.12 y las dependencias de `config/requirements.txt`.
- WeasyPrint 70.0. Para Windows se recomienda el ejecutable oficial:
  https://github.com/Kozea/WeasyPrint/releases/download/v70.0/weasyprint-windows-onedir.zip

Extraer el directorio completo del motor (incluidas sus DLL) en una unidad donde
Windows permita ejecutar programas. No basta copiar únicamente `weasyprint.exe`.
También se puede usar una instalación de WeasyPrint disponible en PATH.

## Primera ejecución en Windows

En PowerShell, desde la raíz del repositorio:

```powershell
python -m venv "$env:LOCALAPPDATA\InstAlert-PDF\venv"
& "$env:LOCALAPPDATA\InstAlert-PDF\venv\Scripts\python.exe" -m pip install -r config/requirements.txt
```

Copiar `config/runtime.example.json` a `config/runtime.local.json`. Configurar allí
las rutas a Python (el del entorno anterior), Pandoc y el ejecutable WeasyPrint.
Este archivo local no se sube a GitHub. Si las tres herramientas están en PATH,
no hace falta crearlo. También se pueden pasar rutas mediante parámetros:

```powershell
.\build.ps1 -PythonExe "RUTA\python.exe" -PandocExe "RUTA\pandoc.exe" -PdfEngine "RUTA\weasyprint.exe"
```

## Compilar

```powershell
powershell -ExecutionPolicy Bypass -File .\build.ps1
```

El parámetro ExecutionPolicy se aplica únicamente a este proceso de PowerShell.
El script:

1. Lee el orden de documentos de `master.yaml`.
2. Comprueba las imágenes y prepara copias en `build/sources/`.
3. Ejecuta Pandoc con el archivo de configuración y el motor seleccionado.
4. Convierte los destinos del índice en enlaces directos de página y posición.
5. Verifica numeración, destinos internos y ausencia de páginas vacías.

Con fuentes ya preparadas y el motor en PATH, las etapas individuales son:

```powershell
python config/prepare.py .
pandoc --defaults=master.yaml
python config/finalize.py build/InstAlert-Informe-Trabajo-Final.raw.pdf build/InstAlert-Informe-Trabajo-Final.pdf
```

Si el PDF final está abierto y Windows impide reemplazarlo, se conserva y se genera
una nueva versión con fecha y hora en el nombre; el script muestra su ruta.

## Configuración y recursos

- `master.yaml`: entradas, file-scope, recursos, filtros, resaltado y salida.
- `config/print.css`: estilo de impresión y números de página.
- `config/report.lua`: índice calculado, saltos de página, anchos de tablas e
  identificadores compatibles sin cambiar los títulos visibles.
- `config/prepare.py`: normaliza las fuentes sin modificar `docs/`. La tabla de
  Student Outcome se presenta como secciones continuas para evitar celdas que
  exceden una página. El índice se genera a partir de los títulos reales.
- `assets/export-media/` y `config/external-images.json`: copias de las 48 imágenes
  externas de esta versión, con URL original y SHA-256. La compilación no necesita
  contactar Imgur para estas imágenes. Se detiene si falta un recurso o no coincide
  su hash. Las imágenes nuevas que se agreguen deben volver a verificarse.
- `build/image-manifest.json`: registro de disponibilidad y procedencia.
- `build/verification.json`: resultado de la comprobación del PDF.

Los archivos generados, entornos y rutas locales se excluyen mediante `.gitignore`.
El índice es negro y conserva sus enlaces; las URL del contenido son azules. El
anexo D presenta su URL completa en bruto. Los títulos ya numerados no reciben una
segunda numeración. La portada no muestra número; las demás páginas muestran el
número físico del PDF. No se afirma conformidad PDF/A o PDF/UA.

El filtro anterior `docs/pandoc-annexes.lua` se conserva por compatibilidad con
exportaciones antiguas; el pipeline final utiliza únicamente `config/report.lua`.
