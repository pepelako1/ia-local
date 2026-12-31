# Cumbre GT · Un juego de carreras con IA local

[Ver el tutorial completo en YouTube](https://youtu.be/3FwtnIog8AU) · [Short](https://youtube.com/shorts/DKUNstI_6d0)

[**Descarga el juego y todo el código (ZIP, 22 MB)**](https://raw.githubusercontent.com/pepelako1/ia-local/main/cumbre-gt/Cumbre-GT.zip) · [Guía técnica](GUIA.md) · [English](README.en.md)

**¿Puedes cruzar las tres puertas en menos de 30 segundos?**

1. Extrae el ZIP completo en tu PC. Abre la carpeta CumbreGT → WebGL.
2. Abre **index.html** con Chrome y pulsa **Conducir**. Necesitas WebGL 2 y aceleración gráfica. Para jugar no hace falta instalar Unreal ni programar.
3. Acelera con W, gira con A y D y frena con S o espacio. R reinicia y Escape vuelve a la cámara automática.

## Tu primer cambio
Haz una copia de pista.js, abre el original con un editor de texto y sustituye el valor de PINTURA de #e52906 por #00baff. Guarda, recarga la pestaña y compara el capó con la misma cámara.

## Cómo lo construimos
El ZIP incluye el juego web, el proyecto de Unreal 5.9 para Windows y los generadores de geometría. La guía explica las herramientas de compilación. El proyecto de Unreal se grabó en el equipo de desarrollo. Falta validar la compilación del ZIP en una instalación limpia.

Qwen local ayudó a crear la vegetación. Codex integró código y controles y comprobó las pruebas. Las cámaras y la iluminación varían. La vuelta de demostración utiliza teclas simuladas. El cronómetro indica tiempo del juego.

### Pruebas reproducibles
Desde WebGL ejecuta `node test.cjs`. La tercera simulación cruza tres puertas en 20,702 s con dos impactos. Desde Unreal ejecuta `python Scripts/verifica.py` para comprobar 1.070.788 triángulos, 47 secciones y 23 acabados.

Incluye [Three.js](https://github.com/mrdoob/three.js) con su licencia en WebGL/LICENSE.three. [Unreal Engine](https://www.unrealengine.com/) se instala por separado.

SHA-256 del ZIP · `b48e8c82da3214246837bf1d1acd7f43c370746b9d0ff44c470ad79f68cf3036`
