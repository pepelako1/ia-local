**Español** · [English](Guia.en.md)

# Inside PC Lab · 01 — Qwen4 desde una carpeta vacía

En Windows x64, abre PowerShell con tu usuario habitual. El laboratorio usa una RTX 2080 Ti ampliada a 22 GiB y 24 GiB de RAM. Strata avisa de que la RAM es inferior a los 32 GB recomendados en este equipo. Si el plan no cabe, detente y cambia de perfil. El plan estima unos 27,2 GB. La preparación aislada descargó también 0,89 GB de visión aunque la prueba sea de texto. Cuenta además con el motor, la extracción y la conversión a GGUF. Aquí empezamos con 77 GB libres.

## 1. Descarga y comprueba el paquete

[Versión de referencia en GitHub](https://github.com/Niko1221/Strata/releases/tag/v0.2.41). El paquete de control lleva otro número. Usa una carpeta nueva. Si ya existe, el ejemplo se detiene para evitar sobrescribirla.

~~~powershell
$raiz = 'C:\IA\Curso-Strata'
if (Test-Path $raiz) { throw 'Elige una carpeta vacía nueva' }
New-Item -ItemType Directory -Path $raiz -ErrorAction Stop
Set-Location $raiz
$url = 'https://github.com/Niko1221/Strata/releases/download/v0.2.41/strata-control-0.1.93-windows-x86_64.zip'
curl.exe -fL -o control.zip $url
if ($LASTEXITCODE -ne 0) { throw 'Descarga incompleta' }
if ((Get-FileHash .\control.zip -Algorithm SHA256).Hash -ne '837af644822d3b7ce0fd92d50ce27867bf37b4dcb275dc14329c38dbe2f618e2') { throw 'Revisa la versión y el SHA-256' }
Expand-Archive .\control.zip -DestinationPath .\Strata
Set-Location .\Strata
.\bin\strata.cmd --version
~~~

## 2. Simula primero

Mantén la misma ventana abierta. Cada argumento del plan se reutiliza al lanzar el modelo. Si ya usas Strata en ese perfil de Windows, haz esta práctica en otro perfil limpio para separar el estado del lanzador. No detengas un servicio compartido.

~~~powershell
$opciones = @('--family','qwen4-35b-a3b','--model','compact','--context','32k','--vision','off','--parallel','1','--access','local','--port','18352','--data-dir',"$raiz\Datos")
.\bin\strata.cmd launch --plan @opciones
~~~

Comprueba la unidad, el espacio y el puerto. Usa Ctrl + Mayús + Esc → Rendimiento para mirar la memoria libre. En NVIDIA puedes consultar también lo siguiente.

~~~powershell
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv
Get-NetTCPConnection -LocalPort 18352 -State Listen -ErrorAction SilentlyContinue
~~~

Si la última orden encuentra un servicio, no continúes con ese puerto.

## 3. Arranca y comprueba el modelo

~~~powershell
$env:LAB_KEY = [guid]::NewGuid().ToString("N")
.\bin\strata.cmd launch @opciones --api-key-env LAB_KEY --no-tui --yes
~~~

En una segunda terminal las variables de la primera no se heredan. Para usar dos ventanas, completa antes la instalación, detén solo tu prueba manual con el paso de cierre de esta guía y usa Arrancar-IA.bat bajo el mismo usuario de Windows. Espera al modelo. En la otra ventana carga la clave del lanzador así, sin mostrarla. Si sigues con la clave temporal en la misma terminal, omite este bloque y pasa directamente a la consulta.

~~~powershell
$file=Join-Path $env:LOCALAPPDATA 'InsidePCLab\Strata01.key'
$secure=Get-Content -LiteralPath $file | ConvertTo-SecureString
$env:LAB_KEY=[Net.NetworkCredential]::new('',$secure).Password
~~~

Consulta del catálogo

~~~powershell
$cabecera = @{Authorization="Bearer $env:LAB_KEY"}
(Invoke-RestMethod http://127.0.0.1:18352/v1/models -Headers $cabecera).data
~~~

El instalador necesita Internet para bajar los archivos. La consulta del medidor va a la dirección local. No compartas la clave ni la salida completa del lanzador. En la grabación se filtra la salida y se separa la preparación de los pesos del uso de la GPU para mantener disponible el servicio del taller. Usa el lanzador normal del ejemplo. Invocar setup.py a mano con el Python incluido sin el entorno del lanzador provocó un error de pip en el laboratorio.

## 4. Cronometra

Instala [Python 3.12 para Windows](https://www.python.org/downloads/windows/) con el lanzador py. Entra en la carpeta 01 del repositorio y abre PowerShell en la carpeta donde veas medir.py. Usa la clave del paso anterior en la entrada oculta. Si prefieres evitar copiarla, en la misma ventana del arranque entra en esa carpeta y ejecuta la variante con --clave-entorno.

~~~powershell
py -3.12 --version
py -3.12 medir.py
~~~

Alternativa sin portapapeles, una sola de las dos variantes basta.

~~~powershell
py -3.12 medir.py --clave-entorno
~~~

Para leer el último CSV entra en la carpeta de la prueba.

~~~powershell
$f = Get-ChildItem medicion-*.csv | Sort-Object LastWriteTime -Descending | Select-Object -First 1
py -3.12 lectura.py $f.Name
~~~

La primera medida cuenta hasta el primer contenido visible. El total incluye el cierre del flujo. La tasa divide los tokens de salida declarados por el tiempo total, incluida la espera. Si el motor no informa del recuento se deja en blanco. La comprobación exige la secuencia completa del 1 al 30 separada por espacios. Comprueba también que fin sea stop. La mediana incluye las tres vueltas, incluso si hay errores de exactitud. Repetir el mismo texto puede favorecer la caché. Esta prueba corta no mide el rendimiento con 32K llenos. La referencia de 128K pertenece a otra prueba del taller, con 128.071 tokens de entrada, tres claves recuperadas y 79,36 s hasta la primera respuesta visible.

## 5. Al acabar

Vuelve a la ventana inicial y confirma antes de detener que el estado corresponde a tu práctica. El comando de parada actúa sobre la instancia gestionada por ese lanzador.

~~~powershell
Set-Location "$raiz\Strata"
.\bin\strata.cmd launch --status
~~~

Solo si coincide con la prueba, ejecuta lo siguiente.

~~~powershell
.\bin\strata.cmd launch --stop
Remove-Item Env:LAB_KEY
Remove-Variable cabecera
~~~

Cerrar el motor libera recursos. Los pesos siguen en disco para el siguiente arranque.


### Al preparar el modelo por primera vez

La previsión de conversión de 30 segundos se quedó corta en el taller. La última capa llegó a los 78 s, la tabla de entrada a los 107 s y el archivo GGUF de 1.021 tensores se cerró a los 164 s. Después se preparó el paquete de expertos. Estas cifras miden la preparación inicial en este PC. El CSV empieza a medir cuando el servidor ya está disponible.


### Si el plan funciona pero el arranque rechaza la dirección local

En la versión grabada, --listen 127.0.0.1 pasó el plan pero falló en el arranque porque el lanzador buscó esa dirección entre los adaptadores de red. Usa --access local, como en la guía. No selecciones LAN para resolver este error. El plan puede indicar una descarga menor si los pesos ya están en el disco. En el arranque se añadió también la capa de predicción MTP de unos 380 MB.

## Resultados de la grabación

| Vuelta | Primera salida visible | Tiempo total | Tokens de salida / tiempo total | Secuencia exacta |
|---|---:|---:|---:|---|
| 1 | 0,4362 s | 0,9639 s | 84,03 | Sí |
| 2 | 0,0449 s | 0,5819 s | 139,21 | Sí |
| 3 | 0,0414 s | 0,5438 s | 148,95 | Sí |

Las tres finalizaron con stop. El modelo ya estaba cargado y había respondido a la comprobación de Strata. El medidor pidió temperatura cero, sin razonamiento extendido y con un límite de 256 tokens de salida. El servidor informó de 81 tokens por respuesta. El valor de 139,21 es la mediana de la tasa global en este ejemplo corto. No permite predecir la velocidad de una sesión larga de programación. El directorio de instalación y la práctica ocuparon en conjunto unos 34,7 GB decimales.

La grabación de la terminal está dirigida con scripts que ejecutan los comandos, muestran el progreso y filtran la salida. Los argumentos se dividen en líneas para facilitar la lectura. Copia los bloques completos de esta guía. La toma del plan inicial ilustra la descarga antes de tener los archivos y la del comando corregido muestra el acceso local utilizado al medir.
