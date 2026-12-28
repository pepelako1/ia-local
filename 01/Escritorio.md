# La instalación que ves en pantalla
La grabación usa Windows, un escritorio de prueba y carpetas independientes. En tu equipo sigue las rutas del curso de las guías 01 y 02 para que funcionen los BAT. El puerto del modelo del curso es 18352. El navegador abre http://127.0.0.1:18082. No mezcles el perfil de 128K del taller con el de 32K del curso.
## La ruta del modelo
El parámetro --data-dir requiere una ruta absoluta. En lugar de ..\Datos pon la ruta completa de la carpeta de datos. En el curso se calcula con $raiz. Copia el bloque completo de 01-qwen-strata/Guia.md. Un plan correcto no descarga el modelo.
## Los agentes
Usa las guías actuales de [Node](https://nodejs.org/en/download), [OpenClaw](https://docs.openclaw.ai/start/getting-started) y [OpenCode](https://opencode.ai/docs/). Revisa las versiones antes de instalar. Para reproducir la prueba aislada de la grabación, en una carpeta nueva y después de revisar los paquetes, estos son los pasos. El primer comando de instalación desactiva los scripts y la reconstrucción posterior permite completar el de OpenCode. Si tu política de npm bloquea un instalador, revisa su procedencia y sus permisos. No autorices dependencias en bloque.

~~~powershell
node --version
npm.cmd --version
npm.cmd install --no-audit --no-fund --ignore-scripts openclaw@2026.12.11 opencode-ai@1.18.34
npm.cmd rebuild opencode-ai
.\node_modules\.bin\opencode.cmd --version
.\node_modules\.bin\openclaw.cmd --version
~~~
Se comprobaron las versiones y la lista del proveedor. Algunas dependencias pueden requerir su propio instalador. Si la instalación es local, emplea la ruta de cada .cmd en los comandos de la guía 06. Ejecuta el asistente solo en un perfil de prueba. En el taller se abrió el asistente, sin modificar la configuración de producción. La lista de modelos no demuestra una inferencia. Pide una respuesta y comprueba el identificador real. La guía 06 distingue nuestro puente de la alternativa ACP.
## Móvil
El formato móvil mostrado con la página de prueba corresponde al navegador del PC. Hubo una comprobación independiente por HTTPS desde la SHIELD de casa. Falta validar en un teléfono por datos móviles. No expongas la API del modelo ni el chat sin autenticación. La guía 07 usa una ruta privada y explica cómo retirarla.
