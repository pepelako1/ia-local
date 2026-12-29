# Glimmer en tu PC · Inside PC Lab

¿Puedes quitar los repetidos de [3, 1, 3, 2, 1] sin alterar el orden? Comprueba si tu modelo conserva la primera aparición de cada número.

## Si ya usas Glimmer en Strata

Descarga [Probar-Glimmer.ps1](Probar-Glimmer.ps1), revisa su contenido y abre PowerShell en la carpeta donde lo guardaste. Con el servidor de Strata en marcha, ejecuta la siguiente línea. Sustituye 8080 por tu puerto local.

~~~powershell
.\Probar-Glimmer.ps1 -Puerto 8080
~~~

El script solo consulta el servidor del propio PC. Debe encontrar un único identificador de Glimmer. La respuesta correcta es '[3,1,2]'. Si recibes texto adicional, se marcará como un problema de formato aunque los números estén bien.

## Si prefieres que te ayude tu IA local

Pega el enlace de esta carpeta junto a este mensaje. Si tu asistente no abre enlaces, adjunta el README y el archivo PS1.

> Lee la guía y revisa el script antes de ejecutarlo. Comprueba qué tengo instalado y qué puerto usa Strata. Si Glimmer ya está disponible, repite el reto sin cambiar la configuración. Enséñame la respuesta real, el modelo y si ha conservado el orden. Si falta algo, explícame el siguiente paso y pregúntame antes de instalar o modificar nada.

## Antes de empezar
Windows x64, controlador compatible y espacio para el motor, los pesos y la caché. En Administrador de tareas (Ctrl + Mayús + Esc) → Rendimiento comprueba RAM disponible y memoria dedicada de GPU. Los 11,76 GiB del GGUF son tamaño de archivo, no un requisito total de VRAM.

1. Abre [Releases de Strata](https://github.com/Niko1221/Strata/releases). Descarga la terminal de Windows x86_64, no el ZIP del código fuente. Extrae todo en una carpeta nueva. Si PowerShell da un error de ExtractToDirectory al mezclar versiones, usa «Extraer todo» del Explorador o estas líneas desde la carpeta del ZIP. Sustituye el nombre por el de tu descarga y utiliza un destino vacío.

~~~powershell
New-Item -ItemType Directory -Path .\Strata
tar -xf .\strata-control-0.1.93-windows-x86_64.zip -C .\Strata
cd Strata
~~~

 Este ejemplo se basa en Strata 0.2.41, build 0.1.93. Consulta el [proyecto original](https://github.com/Niko1221/Strata) para ver cambios.
2. En la carpeta que contiene bin escribe powershell en la barra de dirección del Explorador y pulsa Entrar. Ejecuta las líneas de una en una.

~~~powershell
Test-Path .\bin\strata.cmd
.\bin\strata.cmd --version
.\bin\strata.cmd --help
.\bin\strata.cmd launch
~~~

3. Comprueba que la primera orden devuelve True. En el selector elige Muse Glimmer 1.5 30B, GSQ-RCO-IQ3_XXS. Comprueba el tamaño y el nombre del archivo Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf. Si el catálogo no ofrece la variante, revisa versión, compatibilidad y descargas antes de continuar. No aceptes un modelo distinto solo porque tenga el mismo número de parámetros.
4. En Set up from the beginning elige el modelo y una carpeta con espacio. En el equipo de la grabación indica unos 16 GB de descarga. Context → 8K, Pictures → No pictures, Parallel → 1 request, Tuning → Skip. En Advanced deja los valores predeterminados. En Access elige This computer only y un puerto libre. En Save revisa y pulsa Save as a preset and launch. Deja abierta esa ventana. Si 8080 está ocupado, elige otro puerto disponible, por ejemplo 8081, y sustitúyelo también en la prueba.
5. Extrae esta guía y abre otra ventana de PowerShell en su carpeta. Comprueba el modelo y ejecuta el reto.

~~~powershell
(Invoke-RestMethod http://127.0.0.1:8080/v1/models).data.id
.\Probar-Glimmer.ps1 -Puerto 8080
~~~

Si Windows restringe scripts, revisa el contenido en un editor y usa los comandos interactivos permitidos por tu entorno. No desactives la política. Si necesitas más contexto, detén solo tu instancia de prueba antes de cambiar el ajuste. Prueba 32768, 65536 y finalmente 131072 si queda margen de memoria. Comprueba el tiempo hasta la primera respuesta y vigila la paginación.

## Qué se grabó realmente
Extracción del ZIP en Windows, validación de la terminal y recorrido del asistente hasta la pantalla de confirmación. Se recortaron esperas y se reencuadró la salida de consola. Para la ejecución se reutilizaron el motor y los pesos existentes en el taller con la terminal recién extraída, en modo local y sin descarga adicional. No se grabó una descarga desde Internet.

El asistente de ejemplo muestra 8080. En la prueba local utilizamos 8081, 8192 tokens, una petición a la vez y solo texto. La segunda ventana mostró el ID glimmer-gsq-rco-iq3_xxs y se obtuvo [3, 1, 2] con el script incluido.

~~~powershell
(Invoke-RestMethod http://127.0.0.1:8081/v1/models).data.id
.\Probar-Glimmer.ps1 -Puerto 8081
~~~

## Qué se mide
La respuesta esperada es [3,1,2]. [1,2,3] altera el orden. Es una comprobación de formato y seguimiento de instrucciones, insuficiente para decidir cuál es el mejor modelo.

La gráfica procede de una prueba anterior de 512 tokens, solo texto, en la RTX 2080 Ti de 22 GiB del taller. El 24 de diciembre de 2026 Qwen4 35B A3B UD-IQ3_XXS con Strata 0.2.29 alcanzó 103,50 tok/s y Muse Glimmer 1.5 30B GSQ-RCO-IQ3_XXS con DFlash-2 y Strata 0.2.41 alcanzó 17,99 tok/s. Cambian motor y modelo. El reto y la planificación de encargos se evalúan aparte.



## Comprobar el validador sin descargar el modelo

Abre una sesión nueva de PowerShell en la carpeta de la guía y ejecuta [Prueba-Aislada.ps1](Prueba-Aislada.ps1) con .\Prueba-Aislada.ps1. Usa respuestas simuladas para probar tres casos. Acepta el orden correcto, detecta el orden incorrecto y rechaza otro modelo. Para medir el comportamiento real utiliza Probar-Glimmer.ps1 con el servidor activo.

[English guide](README.en.md)
