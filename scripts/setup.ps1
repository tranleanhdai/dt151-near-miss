$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
if (-not (Test-Path '.venv/Scripts/python.exe')) {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'venv failed' }
}
& .venv/Scripts/python.exe -m pip install -r requirements-lock.txt --index-url https://pypi.org/simple
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
& .venv/Scripts/python.exe scripts/init_local.py
if ($LASTEXITCODE -ne 0) { throw 'Local configuration failed' }
& .venv/Scripts/python.exe manage.py migrate --noinput
if ($LASTEXITCODE -ne 0) { throw 'Migration failed' }
& .venv/Scripts/python.exe manage.py check
if ($LASTEXITCODE -ne 0) { throw 'Django check failed' }
Write-Output 'Ready. Create your own admin with: .venv/Scripts/python.exe manage.py createsuperuser'
