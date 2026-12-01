param(
    [string]$PythonExe = '',
    [string]$PandocExe = '',
    [string]$PdfEngine = ''
)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$runtime = @{}
if (Test-Path -LiteralPath 'config/runtime.local.json') {
    $runtime = Get-Content -LiteralPath 'config/runtime.local.json' -Raw | ConvertFrom-Json
}
if (-not $PythonExe) { $PythonExe = if ($runtime.python) { $runtime.python } else { 'python' } }
if (-not $PandocExe) { $PandocExe = if ($runtime.pandoc) { $runtime.pandoc } else { 'pandoc' } }
if (-not $PdfEngine) { $PdfEngine = if ($runtime.engine) { $runtime.engine } else { 'weasyprint' } }
foreach ($command in @($PythonExe, $PandocExe, $PdfEngine)) {
    if (-not (Get-Command $command -ErrorAction SilentlyContinue)) {
        throw "No se encuentra la herramienta: $command. Consulta config/EXPORTACION.md."
    }
}
$previousTemp = $env:TEMP
$previousTmp = $env:TMP
New-Item -ItemType Directory -Force -Path build/temp | Out-Null
$env:TEMP = Join-Path $PSScriptRoot 'build/temp'
$env:TMP = $env:TEMP
try {
    & $PythonExe config/prepare.py $PSScriptRoot
    if ($LASTEXITCODE -ne 0) { throw 'Falló la preparación del informe.' }
    & $PandocExe --defaults=master.yaml "--pdf-engine=$PdfEngine" 2> build/pandoc-build.log
    if ($LASTEXITCODE -ne 0) { Get-Content build/pandoc-build.log; throw 'Falló Pandoc.' }
    & $PythonExe config/finalize.py build/InstAlert-Informe-Trabajo-Final.raw.pdf build/InstAlert-Informe-Trabajo-Final.pdf
    if ($LASTEXITCODE -ne 0) { throw 'Falló la verificación del PDF.' }
} finally {
    $env:TEMP = $previousTemp
    $env:TMP = $previousTmp
}
