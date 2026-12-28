# OpenClaw desde cero en Windows

[English](README.en.md) · [Volver](../README.md)

El objetivo es comprobar que el agente lee un CSV de ejemplo con Qwen en Strata. Trabaja en una carpeta nueva, como usuario normal. No instales un servicio ni cambies tu perfil de uso diario. Solo utiliza datos ficticios. La prueba limita las herramientas de OpenClaw a lectura en el espacio de trabajo. Esto no sustituye al aislamiento del sistema operativo.

## 1. Arranca Qwen

Sigue la [guía del modelo](../../01-qwen-strata/Guia.md) y ejecuta Arrancar-IA.bat. Deja esa ventana abierta. En otra PowerShell de la misma cuenta abre esta carpeta Curso. Revisa los scripts antes de ejecutarlos. Se requieren Python 3 y Node 24 con npm. [Node para Windows](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/windows/) · [OpenClaw](https://github.com/openclaw/openclaw).

## 2. Instala y comprueba

La versión fijada reproduce la prueba de laboratorio. No se recomienda como versión para un servicio expuesto. En este Windows la 2026.12.11 validó la configuración pero falló al adquirir el bloqueo del perfil con error 4395. No borres bloqueos ni detengas un servicio compartido. Si ya tienes una instalación, conserva su carpeta aparte.

~~~powershell
node --version
npm.cmd --version
python --version
npm.cmd install --prefix . --save-exact --prefer-offline --ignore-scripts --no-audit --no-fund openclaw@2026.9.6
.\node_modules\.bin\openclaw.cmd --version
~~~

El paquete queda dentro de Curso. No necesitas instalar OpenCode para esta prueba.

## 3. Conecta el perfil

~~~powershell
. .\Sesion.ps1
& $claw config validate
Get-Content .\lab\stock.csv
Get-Content .\reto.txt
python prueba.py
~~~

El primer punto, el espacio y el segundo punto importan. Si tu política impide ejecutar scripts, consulta al administrador. No desactives la política. Sesion.ps1 abre la clave local del BAT en la sesión de Windows. La primera vez, perfil.py consulta /models y genera ai-home/openclaw.json. El JSON referencia la variable LAB_KEY, sin copiar el valor. No compartas tu carpeta de trabajo, claves ni registros.

El BAT usa http://127.0.0.1:18352/v1 y 32K. La demostración del agente usa el coordinador del taller sobre 18087/qwen/v1 y 128K. Conserva el valor del BAT. Si usas otro servidor, revisa el puerto, la autenticación y el contexto antes de crear tu perfil. Si cambia el ID, revisa primero tus ajustes. Ejecutar python perfil.py reemplaza el JSON de esta práctica.

## 4. Comprueba el resultado

La referencia 0012 tiene una unidad en tienda y tres en almacén. Para llegar a cinco falta una. Espera LAB-0012-1, el ID de tu Qwen y PRUEBA SUPERADA. La pregunta de reto.txt no incluye la solución. El verificador compara el texto y el modelo. Si falla, revisa la respuesta, el CSV, el servicio y el ID antes de repetir. La primera carga puede tardar.

Para hacer otra pregunta en esta misma consola usa el agente en local.

~~~powershell
& $claw agent --local --agent main --message "Lee stock.csv y explica el calculo"
~~~

Al volver otro día, arranca el BAT, abre PowerShell aquí y repite el paso 3. No hace falta reinstalar. La cuenta de Open WebUI es independiente. Esta demo no habilita el gateway, ni acceso remoto ni la delegación a OpenCode.
