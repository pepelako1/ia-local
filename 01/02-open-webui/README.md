**Español** · [English](README.en.md)

# 02 · Open WebUI sin Docker

Abre el chat y comprueba qué modelo local responde.

Una interfaz en el navegador de Windows, con historial y archivos, sin Docker. Instalamos Open WebUI desde cero en una carpeta nueva. Partimos de [Qwen4 funcionando en Strata](../01-qwen-strata/Guia.md), Python 3.12 y uv. El ejemplo utiliza datos ficticios.

## 1. Solo la primera vez

Necesitas el episodio 01 terminado, Windows x64, Python 3.12 y uv. Descarga el ZIP de este episodio y **extrae todos los archivos**. Si ya existe C:\IA\Curso-WebUI con la instalación del vídeo, pasa al punto 2. Para una instalación nueva abre PowerShell y comprueba primero las versiones con py -3.12 --version y uv --version. Las descargas iniciales requieren Internet. Si falta alguna herramienta consulta [Python](https://www.python.org/downloads/windows/) y [uv](https://docs.astral.sh/uv/getting-started/installation/).

~~~powershell
$dir = 'C:\IA\Curso-WebUI'
if (Test-Path -LiteralPath $dir) { throw 'Elige una carpeta nueva' }
New-Item -ItemType Directory -Path $dir
Set-Location -LiteralPath $dir
uv venv --python 3.12 .venv
.\.venv\Scripts\python.exe --version
uv pip install --python .venv\Scripts\python.exe open-webui==0.14.3
.\.venv\Scripts\python.exe -c "from importlib.metadata import version;print(version('open-webui'))"
~~~

## 2. Cómo abrir el chat cada día

1. Haz doble clic en Arrancar-IA.bat del episodio 01. Deja su ventana abierta.
2. En la carpeta extraída del bloque de Open WebUI, mantén [Abrir-WebUI.bat](Abrir-WebUI.bat) junto a [Abrir-WebUI.ps1](Abrir-WebUI.ps1). Abre el BAT con doble clic. Puedes crear un acceso directo. Espera sin volver a abrirlo. Si Windows bloquea el script, revisa su procedencia y la política del equipo. No desactives la protección.
3. En ese mismo PC abre [http://127.0.0.1:18082](http://127.0.0.1:18082) si no se abre automáticamente. Si ya está abierto solo necesitas la dirección. El puerto 18352 es la API de Strata. El 18342 aparece en la demostración manual del taller y no se usa en los BAT.
4. La primera persona que pulsa **Empezar** crea la cuenta administradora local. Usa correo y contraseña propios. En las siguientes visitas inicia sesión con esa cuenta. La clave de Strata es diferente. Windows la protege y el lanzador la lee en tu mismo perfil. No tienes que copiarla.
5. Comprueba el selector de Qwen4. Pregunta cuántos cables comprar para llegar a ocho teniendo tres en tienda y dos en almacén. En el ensayo la respuesta fue tres. Esta prueba exige una respuesta del modelo, no basta con que abra una página.

## 3. Si no responde

- Puerto ocupado. Abre el favorito y revisa qué programa está escuchando antes de arrancar otra copia. No detengas otros procesos.
- 401 o lista vacía. Usa ambos BAT con la misma cuenta Windows y espera al arranque. Comprueba el perfil y el puerto. No borres la base de datos ni la clave.
- La primera carga puede durar más de un minuto. El BAT espera hasta cinco minutos al modelo. Si falla revisa el mensaje en ambas ventanas.
- Usa el entorno dedicado del curso. Con ENABLE_PERSISTENT_CONFIG=False prevalece la configuración de los lanzadores de esta sesión. El chat requiere autenticación y solo escucha en este ordenador. Para cerrar detén la interfaz con Ctrl+C y consulta la parada del episodio 01.

## 4. Prueba el historial y un adjunto

- Envía «Para este chat, mi proyecto se llama FARO. Responde solo con el nombre del proyecto». Recarga el navegador y pregunta «¿Cómo se llama el proyecto? Responde con una palabra». En el taller se obtuvo FARO en ambos turnos.
- Abre un chat nuevo. Pulsa + y Subir Archivos. Selecciona [pedidos.txt](pedidos.txt). Espera a ver el adjunto. Usa esta pregunta de la grabación o la [variante preparada por Qwen](pregunta.txt).

> Sin contar anulados, calcula el importe total exacto y los pedidos pendientes. Una sola línea con el formato TOTAL=0,00€ PENDIENTES=0

Para comprobarlo, vuelve a la carpeta 02-webui en otra terminal y ejecuta el verificador sin conexión.

~~~powershell
py -3.12 verificar.py
py -3.12 test_verificar.py
~~~

| Resultado observado | Valor |
|---|---|
| Modelo | qwen4-35b-a3b-ud-iq3_xxs |
| Contexto configurado | 131.072 tokens |
| Anulado | PED-0100, excluido del total |
| Cálculo | 12,50 + 34,95 + 23,05 + 18,75 = 89,25 € |
| Pendientes | PED-0007, PED-0042 y PED-0250 |
| Formato de una sola línea | Qwen añadió un desglose a continuación |

No se envió ninguna operación comercial. El total incluye el pedido enviado y los tres pendientes. Las comprobaciones del programa validan la tabla de ejemplo y el resultado de Python. La respuesta del chat se contrastó en pantalla por separado.

## Fuentes originales

- [Open WebUI · instalación oficial](https://docs.openwebui.com/getting-started/quick-start/) y [repositorio](https://github.com/open-webui/open-webui)
- [Open WebUI en PyPI](https://pypi.org/project/open-webui/) y [variables de entorno del proyecto](https://github.com/open-webui/open-webui/blob/main/backend/open_webui/env.py)
- [uv · entornos de Python](https://docs.astral.sh/uv/pip/environments/)
- [Strata](https://github.com/Niko1221/Strata) y [Qwen](https://github.com/QwenLM)
- [Python · decimal](https://docs.python.org/es/3/library/decimal.html)

[Volver al índice](../README.md)

[Instrucciones para tu IA](AGENTS.md) · [Petición para copiar](PEDIR-A-TU-IA.txt)
