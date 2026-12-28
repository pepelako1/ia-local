@echo off
setlocal EnableExtensions DisableDelayedExpansion
rem Inside PC Lab 01. Requires the complete setup in Guia.md.
set "RAIZ=C:\IA\Curso-Strata"
set "PUERTO=18352"
set "PSModulePath=%SystemRoot%\System32\WindowsPowerShell\v1.0\Modules"
set "CONTROL=%RAIZ%\Strata\bin\strata.cmd"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
if not exist "%CONTROL%" goto missing
if not exist "%RAIZ%\Datos\models\" goto missing
cd /d "%RAIZ%\Strata" || exit /b 2
if /I "%~1"=="--check" goto check
if not "%~1"=="" exit /b 2
echo Inside PC Lab / Qwen4 + Strata / 127.0.0.1:18352
echo Espera al arranque. Keep this window open.
"%PS%" -NoLogo -NoProfile -NoExit -Command "$ErrorActionPreference='Stop'; Import-Module Microsoft.PowerShell.Security; if([Net.NetworkInformation.IPGlobalProperties]::GetIPGlobalProperties().GetActiveTcpListeners().Port -contains [int]$env:PUERTO){throw 'Puerto ocupado / Port in use. No se ha iniciado otra instancia.'}; $file=Join-Path $env:LOCALAPPDATA 'InsidePCLab\Strata01.key'; if(!(Test-Path -LiteralPath $file)){[IO.Directory]::CreateDirectory((Split-Path $file)) | Out-Null; $key=ConvertTo-SecureString ([guid]::NewGuid().ToString('N')) -AsPlainText -Force; $key | ConvertFrom-SecureString | Out-File -LiteralPath $file -Encoding ascii -NoClobber}; $key=Get-Content -LiteralPath $file | ConvertTo-SecureString; $env:LAB_KEY=[Net.NetworkCredential]::new('',$key).Password; if($env:LAB_KEY.Length -ne 32){throw 'Clave local no valida / Invalid local key'}; & $env:CONTROL launch --family qwen4-35b-a3b --model compact --context 32k --vision off --parallel 1 --access local --port $env:PUERTO --data-dir (Join-Path $env:RAIZ 'Datos') --api-key-env LAB_KEY --no-tui --yes; if($LASTEXITCODE -ne 0){throw 'Error de Strata / Startup failed'}; Write-Host 'Estado / Status'; & $env:CONTROL launch --status"
exit /b %errorlevel%
:check
call "%CONTROL%" --version
exit /b %errorlevel%
:missing
echo Falta Strata o el modelo. Completa Guia.md primero.
echo Missing Strata or model. Complete Guia.en.md first.
if "%~1"=="" pause
exit /b 2
