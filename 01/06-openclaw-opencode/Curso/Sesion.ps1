$ErrorActionPreference='Stop'
$env:OPENCLAW_HOME="$PSScriptRoot\ai-home"
$env:OPENCLAW_STATE_DIR="$PSScriptRoot\ai-home\state"
$env:OPENCLAW_CONFIG_PATH="$PSScriptRoot\ai-home\openclaw.json"
$env:OPENCLAW_WORKSPACE_DIR="$PSScriptRoot\lab"
$env:OPENCLAW_DISABLE_BONJOUR='1'
$env:OPENCLAW_GATEWAY_PORT='19463'
$env:OPENCLAW_NO_RESPAWN='1'
$key=Get-Content -LiteralPath "$env:LOCALAPPDATA\InsidePCLab\Strata01.key" | ConvertTo-SecureString
$env:LAB_KEY=[Net.NetworkCredential]::new('',$key).Password
$claw="$PSScriptRoot\node_modules\.bin\openclaw.cmd"
if(!(Test-Path $claw)){throw 'Falta OpenClaw / Install OpenClaw'}
if(!(Test-Path $env:OPENCLAW_CONFIG_PATH)){
 python "$PSScriptRoot\perfil.py"
 if($LASTEXITCODE){throw 'Comprueba el modelo y el puerto / Check model and port'}
}
Write-Host 'Perfil local listo' -ForegroundColor Green
