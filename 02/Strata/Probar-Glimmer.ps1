param([ValidateRange(1,65535)][int]$Puerto=8080)
$ErrorActionPreference='Stop'
$base="http://127.0.0.1:$Puerto/v1"
$models=Invoke-RestMethod "$base/models" -MaximumRedirection 0 -TimeoutSec 10
$ids=@($models.data | Where-Object { $_.id -match 'glimmer' } | ForEach-Object {$_.id})
if ($ids.Count -ne 1){throw 'Se esperaba un modelo Glimmer. Comprueba el puerto y el perfil activo.'}
Write-Output "Modelo $($ids[0])"
$peticion=@{
 model=$ids[0]
 messages=@(@{role='user';content='Elimina duplicados de [3,1,3,2,1] conservando la primera aparicion de cada valor. Devuelve solo la lista JSON.'})
 max_tokens=512
 temperature=0
 stream=$false
}
$body=[Text.Encoding]::UTF8.GetBytes(($peticion | ConvertTo-Json -Depth 6))
$resp=Invoke-RestMethod "$base/chat/completions" -MaximumRedirection 0 -Method Post -ContentType 'application/json' -Body $body -TimeoutSec 180
$texto=[string]$resp.choices[0].message.content
Write-Output $texto
if($texto -notmatch '^\s*\[\s*3\s*,\s*1\s*,\s*2\s*\]\s*$'){throw 'Revisa el resultado y el formato. Se esperaba [3,1,2].'}
Write-Output 'Correcto. Se ha conservado el orden.'
