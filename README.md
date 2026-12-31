# Inside PC Lab · IA local

[YouTube · @InsidePCLabES](https://www.youtube.com/@InsidePCLabES) · [English](README.en.md) · [Descargar las prácticas](https://github.com/pepelako1/ia-local/archive/refs/heads/main.zip)

## 01 · Crea tu IA local desde cero en Windows

[Ver el vídeo](https://youtu.be/N0AZFrS6WtQ) · [Abrir la práctica](01/README.md) · [Seguir el escritorio](01/Escritorio.md)

¿Qué pasa si tu IA escribe un programa que parece funcionar hasta que cambias una fila? En este capítulo instalamos el modelo y comprobamos el resultado con una prueba independiente.

| Paso | Guía y archivos | Qué comprobar |
|---|---|---|
| 1 | [Qwen y Strata](01/01-qwen-strata/Guia.md) | Arranque en Windows y primera respuesta |
| 2 | [Open WebUI](01/02-open-webui/README.md) | Primer acceso, cuenta local y modelo seleccionado |
| 3 | [OpenClaw](01/06-openclaw-opencode/Curso/README.md) y [OpenCode](01/06-openclaw-opencode/README.md) | Resolver el reto del inventario y repetir las pruebas |
| 4 | [Tailscale](01/07-tailscale/README.md) | Acceso privado desde otro dispositivo |

### Empieza por una prueba de un minuto

Descarga y extrae el ZIP. Desde la raíz del proyecto, con Python 3 instalado, ejecuta en PowerShell

```powershell
python .\01\06-openclaw-opencode\test_examen.py
```

Deben pasar seis pruebas con datos ficticios. El ejercicio compara dos versiones de un programa. Se ejecuta sin modelo, sin descargar pesos y sin conectar con tu inventario. Si tienes la IA instalada, puedes pedirle que reproduzca la solución en otra carpeta.

### Para tu asistente

> Lee la práctica 01 de este repositorio. Revisa antes el equipo, los puertos y las versiones. Explícame qué tengo instalado y qué falta. Trabaja en una carpeta nueva con los datos de ejemplo. Pídeme permiso antes de instalar, descargar modelos o abrir acceso de red. Ejecuta las pruebas e indica qué has podido verificar.

Los archivos BAT son lanzadores para después de la instalación. Revisa las rutas antes de ejecutarlos. Las guías incluyen las fuentes originales. Los tiempos dependen del equipo y de la carga del modelo. No compartas claves ni capturas con datos personales.

## 02 · ¿Cuándo compensa llamar a Glimmer?

[Ver el vídeo](https://youtu.be/dt7BVrXU7lE) · [Abrir la práctica](02/README.md)

Comprueba por qué contar los elementos no basta para validar una respuesta y cómo pedir una segunda opinión sin compartir todo el historial.

## [Cumbre GT · Un juego de carreras con IA local](cumbre-gt/README.md)
