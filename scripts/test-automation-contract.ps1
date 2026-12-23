param()
$ErrorActionPreference = 'Stop'
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { throw 'Python 3 is required; run scripts/test_automation_contract.py with a supported Python interpreter.' }
& $python.Source (Join-Path $PSScriptRoot 'test_automation_contract.py')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
