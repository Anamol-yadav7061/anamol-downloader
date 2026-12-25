@echo off
setlocal EnableExtensions
chcp 65001 >nul 2>&1
echo ============================================================
echo  ANAMOL DOWNLOADER - Windows Installer
echo ============================================================

set "PY="
where python >nul 2>&1
if not errorlevel 1 set "PY=python"
if not defined PY (
    where py >nul 2>&1
    if not errorlevel 1 set "PY=py -3"
)
if not defined PY (
    echo [X] Python 3.9+ nahi mila.
    echo     Install karein: winget install -e --id Python.Python.3.12
    echo     Ya download karein: https://www.python.org/downloads/
    echo     "Add Python to PATH" checkbox zaroor tick karein.
    exit /b 1
)

echo [*] Python: %PY%
%PY% "%~dp0bootstrap.py" %*
exit /b %ERRORLEVEL%
