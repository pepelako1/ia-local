# 02 · Glimmer

El primer intento conserva la cantidad y cambia el orden. La salida correcta es [3, 1, 2]. El reto reproduce el fallo con código fijo. Para consultar a tu modelo sigue [Strata](Strata/README.md). El registro es un extracto anterior.

[Vídeo](https://youtu.be/dt7BVrXU7lE) · [English](README.en.md)

## Revisa el fallo con dos modelos

Ejecuta estos comandos con Python 3.8 o posterior desde la carpeta 02. La prueba funciona sin descargar pesos. Si quieres usar tu IA, sigue estos pasos.

1. Pide a Qwen que elimine duplicados de `[3,1,3,2,1]` respetando el orden de aparición. Si acierta, usa el fallo de ejemplo de `reto.py`.
2. Envía a Glimmer únicamente el objetivo, la entrada y las salidas esperada y obtenida. Pídele una pista breve.
3. Lleva la pista a la misma conversación con Qwen. Comprueba que devuelve `[3,1,2]`. Repite con `[9,4,9,1]` y comprueba que sale `[9,4,1]`.

~~~powershell
python reto.py
python reto.py revisar
python reto.py corregir
~~~

## Fuentes originales

- [Niko1221/Strata](https://github.com/Niko1221/Strata)
