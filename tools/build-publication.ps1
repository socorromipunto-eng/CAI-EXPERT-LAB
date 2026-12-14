# Review compilation only; never remove or overwrite a previous edition.
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$builder = Join-Path $PSScriptRoot "build_publication.py"
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { $python = Get-Command python3 -ErrorAction Stop }
& $python.Source $builder --root $root
if ($LASTEXITCODE -ne 0) {
    throw "Review compilation failed; no successful receipt was issued."
}
