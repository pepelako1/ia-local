function Invoke-RestMethod {param($Uri,$MaximumRedirection,$TimeoutSec,$Body,$Method,$ContentType)
if($Uri -match '/models$'){return @{data=@(@{id=$fakeid})}}
if($Uri -notmatch '^http://127.0.0.1:8081/v1/chat/completions$' -or ([Text.Encoding]::UTF8.GetString($body)|ConvertFrom-Json).model -ne $fakeid){throw 'bad post'}
return @{choices=@(@{message=@{content=$fakeanswer}})}}
$fakeid='glimmer-test'
$fakeanswer='[3,1,2]'
./Probar-Glimmer.ps1 -Puerto 8081
$fakeanswer='[1,2,3]'
try{./Probar-Glimmer.ps1 -Puerto 8081;throw 'unexpected'}catch{if($_ -notmatch 'Revisa el resultado'){throw};'Orden incorrecto detectado'}
$fakeid='otro'
try{./Probar-Glimmer.ps1;throw 'unexpected'}catch{if($_ -notmatch 'Se esperaba un modelo'){throw};'Modelo incorrecto detectado'}
