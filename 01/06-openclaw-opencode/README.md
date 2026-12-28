[OpenClaw desde cero · empieza aquí para reproducir la prueba grabada](Curso/README.md)

**Español** · [English](README.en.md)

# 06 · OpenClaw y OpenCode

Cambia los requisitos de un pedido y ejecuta las pruebas de las dos versiones.

En tienda queda un cable. Hay otros tres en el almacén. Para llegar a cinco hay que pedir **uno**. Vamos a pedirle a un agente que escriba el programa, darle el segundo requisito en la misma sesión y examinar su trabajo desde fuera.


## Cómo abrir cada herramienta

1. Instala [OpenCode](https://opencode.ai/docs/) y [OpenClaw](https://docs.openclaw.ai/start/getting-started) según sus guías para Windows. Comprueba las dos versiones. Si una orden no existe, vuelve a abrir la terminal y revisa la instalación. Una instalación en WSL tiene su propio entorno y su propio localhost.
2. Arranca Qwen con el BAT del capítulo 01. En esa misma consola PowerShell entra en la carpeta de práctica y escribe $env:STRATA_API_KEY=$env:LAB_KEY. No imprimas el valor. Sigue el apartado de configuración del proveedor más abajo. El ejemplo usa el perfil compacto. Haz coincidir el nombre con el que devuelva tu servidor.
3. En esa carpeta ejecuta **opencode** para la terminal o **opencode web --hostname 127.0.0.1** para el navegador. Sigue la URL que aparece, el puerto puede cambiar. Si te pide vincular, usa el enlace de esa sesión en privado. Comprueba el modelo antes de aceptar cambios.
4. En otra terminal ejecuta **openclaw onboard** la primera vez. Configura el proveedor local compatible con OpenAI para http://127.0.0.1:18352/v1, el ID de tu modelo y tu clave local mediante el mecanismo de secretos de tu instalación. No la guardes en el repositorio. La cuenta de Open WebUI no configura OpenClaw.
5. Comprueba **openclaw gateway status**. Si no hay pasarela, ejecuta **openclaw gateway** en una terminal dedicada. En otra, **openclaw dashboard** abre el panel con la vinculación necesaria. El puerto habitual es 18789. Repite dashboard si el enlace caduca. No compartas esa URL.
6. Abre un chat de prueba y pide únicamente que lea el ejemplo. Antes de delegar revisa el apartado de ACP. Abrir las dos ventanas por sí solo no conecta las aplicaciones. El taller usa un puente propio y no se ha validado aquí una instalación limpia de ACP.

[OpenClaw Dashboard](https://docs.openclaw.ai/cli/dashboard) · [OpenCode Web](https://opencode.ai/docs/cli/web/)

## Reproduce el resultado en dos minutos

Desde esta carpeta ejecuta los comandos siguientes con Python 3.12. En otros sistemas sustituye py -3.12 por el intérprete local. Usa solo las tablas ficticias de este ejercicio y nombres de salida nuevos. Estos programas escriben CSV y nunca contactan con una tienda.

~~~powershell
py -3.12 v1/reponer.py tienda.csv resultado-tienda.csv
Get-Content resultado-tienda.csv
py -3.12 v1/reponer.py dos.csv resultado-invalido.csv
py -3.12 v2/reponer.py dos.csv resultado-global.csv
Get-Content resultado-global.csv
py -3.12 test_examen.py
~~~

El segundo comando que ejecuta la versión 1 **debe fallar** con referencia duplicada en la fila 6. La versión 1 supone un código por fila y solo admite una ubicación. No le pases el mismo archivo de entrada y salida. La versión 2 agrupa las existencias antes de calcular lo que falta y rechaza la misma ruta como entrada y salida. No uses alias ni enlaces al mismo fichero. Trata la salida como datos de texto, especialmente si una hoja de cálculo puede retirar los ceros de los códigos.

| Referencia | Tienda | Almacén | Mínimo global | Pedido inicial | Pedido final |
|---|---:|---:|---:|---:|---:|
| 0012 | 1 | 3 | 5 | 4 | 1 |
| 0031 | 3 | 0 | 3 | 0 | 0 |
| 0042 | 8 | 0 | 2 | 0 | 0 |
| 0050 | 0 | 0 | 2 | 2 | 2 |

Los artículos con pedido cero se omiten. La salida para dos.csv queda así.

~~~text
referencia;pedir
0012;1
0050;2
~~~

Para revisar las pruebas creadas por el agente se ejecutan por separado, porque ambos directorios contienen módulos con el mismo nombre.

~~~powershell
py -3.12 v1/run_tests.py
py -3.12 v2/run_tests.py
~~~

Se comprobaron 12 pruebas de la primera versión, 15 de la segunda y seis casos independientes en [test_examen.py](test_examen.py). El examen utiliza directorios temporales. También verifica que una discrepancia entre los mínimos no cree ni altere la salida y que la versión 2 no sobrescriba su propia entrada.

## Cómo se grabó el encargo

Usamos la herramienta del taller desde una terminal. Llama al puente privado de OpenClaw que delega en OpenCode V2. La grabación muestra resúmenes de estado y comandos sobre archivos reales. No se grabó una conversación en la interfaz web. Se utilizó Qwen4 servido por Strata con contexto configurado de 131.072 tokens. Esa capacidad no indica cuántos tokens consumió la tarea.

1. Abrimos una carpeta nueva con un perfil de programación y el contenido de [pide.txt](pide.txt). Autorizamos la ejecución puntual del script de pruebas tras comprobarlo.
2. Conservamos la versión inicial en v1. El primer rechazo del segundo almacén respeta el contrato original.
3. Enviamos [cambio.txt](cambio.txt) al mismo encargo. Qwen probó los nuevos requisitos antes de completar la corrección. Revisamos los permisos de ejecución de los tests y comprobamos el cierre del segundo turno.
4. Comparamos los identificadores completos de ambas sesiones de OpenCode y coincidieron. En pantalla solo se muestra un fragmento. Los archivos de v2 coinciden con la entrega del agente. El examen independiente se escribió fuera de su carpeta.

El puente del taller es privado. Los archivos descargables permiten repetir el examen por separado. Las secciones siguientes describen otra forma de conectar las herramientas a partir de sus proyectos originales. No se activó ACP en nuestro taller para esta grabación.

## Prepara tu propio entorno

### 1. Comprueba Strata

Sigue la [instalación del capítulo 01](../01-qwen-strata/Guia.md) y comprueba el identificador real. El ejemplo usa 18352. El servidor de la grabación usaba 18342 para consultar el modelo y un coordinador local para inferencia. Adapta el puerto a tu instancia.

~~~powershell
$base = 'http://127.0.0.1:18352/v1'
if ($env:LAB_KEY) { $env:STRATA_API_KEY = $env:LAB_KEY }
$headers = @{}
if ($env:STRATA_API_KEY) { $headers.Authorization = "Bearer $env:STRATA_API_KEY" }
(Invoke-RestMethod "$base/models" -Headers $headers).data | Select-Object id,context_length
~~~

Si necesitas una clave, indícala en el entorno del proceso que ejecutará OpenCode, nunca en el repositorio. Un servicio ya iniciado no hereda variables de una terminal nueva. Si recibes un 401, verifica el entorno antes de repetir. Revisa también que ambos agentes usan proveedores locales. La configuración de OpenCode no cambia el modelo principal de OpenClaw.

### 2. Prueba OpenCode primero

Instala [OpenCode](https://opencode.ai/docs/) según las instrucciones de tu sistema. Abre otra carpeta vacía para no modificar estos ejemplos. Revisa [opencode.ejemplo.json](opencode.ejemplo.json) y copia el archivo allí como opencode.json. Si ya hay configuración, conserva la original. Adapta baseURL, la clave de models y el campo model al identificador de tu servidor. La plantilla usa un proveedor compatible con OpenAI y pide permiso para las herramientas. No constituye por sí misma un aislamiento del sistema.

~~~powershell
opencode --version
opencode models taller
opencode
~~~

Comprueba el modelo seleccionado. Para probar únicamente OpenCode, pega el primer encargo, revisa los archivos e introduce el cambio en la misma conversación. Para probar la delegación, utiliza una carpeta nueva con el mismo proveedor y sigue el apartado siguiente. La instalación de herramientas y dependencias puede requerir Internet.

### 3. Alternativa documentada con OpenClaw y ACP

Instala [OpenClaw](https://docs.openclaw.ai/start/getting-started), configura tu proveedor local y verifica el agente en un chat privado. Comprueba primero si ya tienes el conector. Solo si te falta y eres responsable de esa instalación, sigue la [guía de acpx](https://docs.openclaw.ai/tools/acp-agents/quickstart).

~~~powershell
openclaw --version
openclaw plugins list
openclaw plugins install @openclaw/acpx
openclaw config set plugins.entries.acpx.enabled true
~~~

Aplica los pasos de recarga indicados para tu versión. Si hay una lista de complementos permitidos, debe admitir acpx. Mantén las restricciones de acceso. El proceso de OpenClaw ha de poder encontrar OpenCode, su configuración de proyecto y su clave local. Utiliza un entorno de laboratorio con permisos limitados. Si el canal no permite aprobar una acción, vuelve a la terminal interactiva y revísala allí.

En el chat privado comprueba el conector, abre la sesión y consulta el estado. Ejecuta las órdenes de una en una. Detente si falla el diagnóstico o no coincide el directorio, el modelo o la cuenta.

~~~text
/acp doctor
/acp spawn opencode
/acp status
~~~

Cuando la sesión esté vinculada a la conversación, pega el contenido de pide.txt. Espera al resultado y conserva una copia de los archivos. Envía cambio.txt en esa misma sesión, sin otro spawn. Si no está vinculada, revisa el soporte de tu canal en la guía de ACP antes de enviar el encargo. Compara los ID del mismo sistema, no el identificador de chat con el identificador interno de OpenCode.

## Reto

El proveedor solo vende cajas de cinco. Si falta una unidad, compra una caja y sobran cuatro. Si faltan seis, compra dos y sobran cuatro. Si no falta ninguna, no se compra. Escribe esos casos antes de pedir la tercera versión.

## Fuentes originales

- [OpenClaw](https://github.com/openclaw/openclaw) y [sesiones ACP](https://docs.openclaw.ai/tools/acp-agents)
- [OpenCode](https://github.com/anomalyco/opencode), [proveedores](https://opencode.ai/docs/providers/), [permisos](https://opencode.ai/docs/permissions/) y [protocolo ACP](https://opencode.ai/docs/acp/)
- [Strata](https://github.com/Niko1221/Strata) y [Qwen4](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Módulo CSV de Python](https://docs.python.org/es/3/library/csv.html)

[Índice](../README.md)

[Instrucciones para tu IA](AGENTS.md) · [Petición para copiar](PEDIR-A-TU-IA.txt)

