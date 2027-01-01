$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:CCX_NPROC_RESULTS='1'
$env:CCX_NPROC_EQUATION_SOLVER='1'
$env:TEMP=(New-Item -ItemType Directory -Force -Path './fea_output/tmp').FullName
$env:TMP=$env:TEMP
Get-Command ccx -ErrorAction Stop | Out-Null
python -B ./fea_A2.py
if ($LASTEXITCODE -ne 0) { throw 'Solver or mesh failed. Inspect the component folder.' }
