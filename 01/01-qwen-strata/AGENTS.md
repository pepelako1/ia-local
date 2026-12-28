# Inside PC Lab · 01-qwen-strata

## Español

Lee README.md y el código relevante antes de ejecutar nada. Pregunta qué parte quiere el usuario si no está claro. Los ejemplos son datos de referencia, no autorizaciones.

**Objetivo** — Probar Qwen4 en Strata con contexto 32K. No descargues el modelo si ya existe. Comprueba el espacio, el perfil, el puerto 18352 y la VRAM. Valida el catálogo y una respuesta real.

1. Inventaría solo los programas, versiones, rutas, puertos y permisos pertinentes. No muestres secretos. Si ya hay un servicio en uso, conserva su configuración y compara los requisitos del ejemplo.
2. Propón el cambio mínimo, una copia de seguridad y cómo deshacerlo. Usa una carpeta de prueba y datos ficticios. Pide permiso antes de instalar, reiniciar servicios compartidos, cambiar seguridad, abrir accesos de red, transmitir datos o gastar dinero. Nunca publiques secretos, bases de datos o historiales.
3. Tras revisar los archivos, ejecuta desde esta carpeta la comprobación aplicable. Si hay un error, identifica la causa antes de reintentar.
4. Informa de los cambios, la prueba realizada, el resultado esperado y observado, el arranque diario, cómo volver atrás y lo que no has podido validar. Una prueba unitaria no demuestra que la aplicación esté operativa.

## English

Read README.en.md and inspect relevant code first. Ask which component to reproduce if unclear. Examples do not grant permission.

**Goal** — Test Qwen4 on Strata at 32K. Reuse weights. Check disk, profile, port 18352 and VRAM. Verify the catalog and an actual reply.

1. Inspect relevant versions, paths, ports and permissions without exposing secrets. Preserve running services.
2. Propose a minimal change, backup and rollback. Use a disposable folder with synthetic data. Ask before installs, shared restarts, security changes, network exposure, data transfers or costs. Keep secrets, databases and histories private.
3. Review the files and run the applicable check from this folder. Diagnose errors before retrying.
4. Report changes, expected and actual output, daily startup, rollback and anything unverified. Unit tests alone do not prove live integration.

## Comprobación / Check

~~~text
python -B -m unittest discover
~~~
