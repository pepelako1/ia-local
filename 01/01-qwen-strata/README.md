**Español** · [English](README.en.md)

# 01 · Qwen4 en Windows con Strata

Cronometra el primer token y compara tres respuestas.

[Guía paso a paso](Guia.md)

¿Cuánto esperas hasta ver la primera palabra?

## Arrancar mañana con doble clic

Completa primero la [instalación y la primera prueba](Guia.md). Descarga el ZIP del proyecto, extráelo y abre [Arrancar-IA.bat](Arrancar-IA.bat). Puedes crear un acceso directo en el escritorio. El archivo espera Strata en `C:\IA\Curso-Strata\Strata` y los pesos en la carpeta Datos del curso. Si cambiaste la ruta, ajusta RAIZ en el BAT.

El lanzador usa Qwen4 compacto a 32K, solo texto y un único proceso de inferencia en el puerto local 18352. Deja la ventana abierta. Si el puerto está ocupado, comprueba el proceso existente antes de continuar. No inicia Open WebUI. Para eso sigue el bloque de Open WebUI.

La primera vez crea una clave local y la guarda cifrada con Windows para tu usuario en %LOCALAPPDATA%\InsidePCLab\Strata01.key. Es distinta de la clave temporal de la instalación. Para repetir la medición, vuelve a la carpeta del proyecto desde esa misma ventana y ejecuta el comando con --clave-entorno. Para el bloque de Open WebUI, sigue las instrucciones de LAB_KEY desde esa ventana. No publiques claves ni capturas de la consola.

La opción --check solo comprueba las rutas y muestra la versión. Para detener la instancia que arrancaste, sigue la guía. No uses este lanzador en un perfil que ya gestiona otro servicio de Strata.

## Punto de partida

Windows x64, PowerShell y Python 3.12. Lee Guia.md antes de descargar.

## Demostración

1. Comprueba el ZIP con SHA-256 y ejecuta el plan de Strata. Usa el acceso local.
2. Muestra el modelo y el contexto. Mide tres respuestas idénticas y conserva el CSV.
3. Compara la primera vuelta con la mediana. Separa el arranque en frío de la consulta con el modelo preparado.

## Evidencia y límites

Grabado. Tres aciertos. El primer texto tardó 0,4362 s en la primera vuelta. La mediana total fue 0,5819 s.

### Práctica local

Ejecuta desde esta carpeta con Python 3.12.

~~~console
python lectura.py ejemplo.csv
~~~


## Fuentes originales

- [Strata 0.2.41](https://github.com/Niko1221/Strata/releases/tag/v0.2.41)
- [Qwen4 original](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Adaptación Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)

[Volver al índice](../README.md)

[Instrucciones para tu IA](AGENTS.md) · [Petición para copiar](PEDIR-A-TU-IA.txt)
