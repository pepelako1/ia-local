$ErrorActionPreference = 'Stop'
$root='C:\IA\Curso-WebUI'
$exe=Join-Path $root '.venv\Scripts\open-webui.exe'
if(!(Test-Path -LiteralPath $exe)){throw 'Instala Open WebUI primero / Complete setup first.'}
Set-Location -LiteralPath $root
$url='http://127.0.0.1:18082'
$env:DATA_DIR=Join-Path $root 'datos'
if($env:LAB_PRUEBA_AISLADA -eq '1'){$env:DATA_DIR=Join-Path $PSScriptRoot 'datos-prueba'}
$file=Join-Path $env:LOCALAPPDATA 'InsidePCLab\Strata01.key'
$env:OPENAI_API_BASE_URLS='http://127.0.0.1:18352/v1'
if(Test-Path -LiteralPath $file){
 $key=Get-Content -LiteralPath $file | ConvertTo-SecureString
 $env:OPENAI_API_KEYS=[Net.NetworkCredential]::new('',$key).Password
}elseif($env:LAB_KEY){$env:OPENAI_API_KEYS=$env:LAB_KEY}
else{throw 'Ejecuta Arrancar-IA.bat primero / Start the model first.'}
$env:ENABLE_PERSISTENT_CONFIG='False'
$env:ENABLE_DIRECT_CONNECTIONS='False'
Write-Host 'Esperando a Qwen4 / Waiting for Qwen4...'
$limit=(Get-Date).AddMinutes(5)
do{
 try{
  $list=Invoke-RestMethod "$env:OPENAI_API_BASE_URLS/models" -Headers @{Authorization="Bearer $env:OPENAI_API_KEYS"} -TimeoutSec 5
  $model=$list.data | Where-Object {$_.id -match 'qwen4' -and (!$_.status.value -or $_.status.value -eq 'loaded')} | Select-Object -First 1
  if($model){break}
 }catch{if($_.Exception.Response -and [int]$_.Exception.Response.StatusCode -eq 401){throw 'Clave distinta. Usa Arrancar-IA.bat / Key mismatch.'}}
 Start-Sleep 2
}while((Get-Date) -lt $limit)
if(!$model){throw 'Qwen4 no responde / Qwen4 not ready on 18352.'}
$env:DEFAULT_MODELS=$model.id
Write-Host "Modelo local / Local model: $($model.id)"
if([Net.NetworkInformation.IPGlobalProperties]::GetIPGlobalProperties().GetActiveTcpListeners().Port -contains 18082){
 throw 'Puerto 18082 ocupado. Revisa la ventana abierta / Check the running server.'
}
$env:ENABLE_OLLAMA_API = 'False'
$env:ENABLE_OPENAI_API = 'True'
$env:WEBUI_AUTH = 'True'
$env:ENABLE_SIGNUP = 'False'
$env:ENABLE_INITIAL_ADMIN_SIGNUP = 'True'
$env:OFFLINE_MODE = 'True'
$env:HF_HUB_OFFLINE = '1'
$env:ANONYMIZED_TELEMETRY = 'False'
$env:DO_NOT_TRACK = 'True'
$env:ENABLE_VERSION_UPDATE_CHECK = 'False'
$env:BYPASS_EMBEDDING_AND_RETRIEVAL = 'True'
$env:ENABLE_TAGS_GENERATION = 'False'
$env:ENABLE_FOLLOW_UP_GENERATION = 'False'
$env:ENABLE_TITLE_GENERATION = 'False'
$env:CORS_ALLOW_ORIGIN = 'http://127.0.0.1:18082'

Write-Host "Open WebUI - $url"
$job=Start-Job -ArgumentList $url -ScriptBlock {
 param($url)
 for($i=0;$i -lt 100;$i++){
  try{if((Invoke-RestMethod "$url/health" -TimeoutSec 2).status){if($env:LAB_PRUEBA_AISLADA -ne '1'){Start-Process $url};return}}catch{}
  Start-Sleep 2
 }
}
try{& $exe serve --host 127.0.0.1 --port 18082}finally{Remove-Job $job -Force}
