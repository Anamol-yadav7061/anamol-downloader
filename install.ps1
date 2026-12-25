# ANAMOL DOWNLOADER — Windows PowerShell Installer
# Chalayein: powershell -ExecutionPolicy Bypass -File install.ps1
param([switch]$InstallPython)

$ErrorActionPreference = 'Continue'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}

Write-Host "============================================================"
Write-Host " ANAMOL DOWNLOADER - Windows PowerShell Installer"
Write-Host "============================================================"

$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command py -ErrorAction SilentlyContinue }

if (-not $py -and ($InstallPython -or (Get-Command winget -ErrorAction SilentlyContinue))) {
    Write-Host "[*] Python install ho raha hai (winget)..."
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'User') + ';' +
                [Environment]::GetEnvironmentVariable('Path', 'Machine')
    $py = Get-Command python -ErrorAction SilentlyContinue
}

if (-not $py) {
    Write-Host "[X] Python 3.9+ nahi mila. winget install -e --id Python.Python.3.12"
    exit 1
}

$root = $PSScriptRoot
if (-not $root -or -not (Test-Path (Join-Path $root 'bootstrap.py'))) {
    # `irm ... | iex` se chalane par files saath nahi hoti — repo se fetch karo
    $base = if ($env:ANAMOL_BASE_URL) { $env:ANAMOL_BASE_URL } else {
        'https://raw.githubusercontent.com/Anamol-yadav7061/anamol-downloader/main'
    }
    $root = Join-Path $env:TEMP ('anamol-downloader-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
    $files = @('bootstrap.py', 'pyproject.toml', 'README.md',
               'anamol_dl/__init__.py', 'anamol_dl/__main__.py', 'anamol_dl/cli.py',
               'anamol_dl/platform_utils.py', 'anamol_dl/theme.py')
    foreach ($f in $files) {
        $dest = Join-Path $root $f
        New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
        Invoke-WebRequest -Uri "$base/$f" -OutFile $dest -UseBasicParsing
    }
}

Write-Host "[*] Python: $($py.Source)"
& $py.Source (Join-Path $root 'bootstrap.py') @args
exit $LASTEXITCODE
