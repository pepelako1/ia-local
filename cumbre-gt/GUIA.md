# Cumbre GT | Inside PC Lab

Prototipo educativo de una subida de montaña. La misma ruta y el mismo diseño de coche sirven para dos programas distintos. La vegetación, la iluminación, los materiales y los controles difieren. El reto de tres puertas solo se aplica al navegador. No se incluye música ni locución en el juego.

## Probar en Windows con Chrome

1. Extrae el ZIP completo a una ruta corta, por ejemplo C:\CumbreGT. Mantén juntos los archivos de cada carpeta.
2. En WebGL, abre index.html con Chrome. Espera a que aparezca la demo automática. Requiere WebGL 2 y aceleración gráfica. No hace falta instalar Node ni un servidor para jugar.
3. Pulsa Conducir. Acelera con W o flecha arriba, gira con A y D o las flechas, frena con S o espacio. Usa R para reiniciar, Escape para salir de la carrera. También se incluyen botones táctiles. 
4. Cruza las puertas situadas en los metros 135, 298 y 619 en menos de 30 segundos. Dentro del juego, el reloj arranca al acelerar. El coche se orienta hacia el trazado y deriva hacia el exterior en las curvas. Un golpe contra el borde reduce un 52 % la velocidad. El reloj usa tiempo de simulación, con pasos limitados para evitar saltos en equipos lentos.
5. Con el navegador abierto, crea una copia de pista.js y edita el original en un editor de texto. En la primera declaración cambia únicamente #e52906 por #00baff. Guarda como texto UTF-8 sin añadir .txt, actualiza la pestaña y comprueba el capó. Para deshacerlo vuelve al primer color. Esto modifica el material en el navegador, no el de Unreal.
6. Opcional con Node instalado, abre una terminal en WebGL y ejecuta node test.cjs. Simula tres conductores sin dibujar la carretera. El primero solo acelera. El segundo corrige la trayectoria. El tercero choca y frena como la prueba del vídeo.

## Probar en Unreal Engine 5.9 para Windows

1. Requiere el editor de Unreal 5.9, Visual Studio con desarrollo de juegos en C++ y SDK de Windows, además de los módulos del proyecto y Python del editor. No contiene archivos binarios del motor.
2. En Unreal, lee Construir.cmd. Ejecuta el archivo en una ruta corta con permisos de escritura. Busca la ubicación predeterminada de Epic. Si has elegido otra, usa Construir.cmd "D:\Epic Games\UE_5.9" con tu ubicación real. Compila el módulo, abre el editor para generar los materiales y sale. No continúes si hay errores.
3. Abre Cumbre.uproject, espera a que se compilen los sombreadores y pulsa Play. Elige el visor. W para salir de la cámara automática, A y D para girar, S o espacio para frenar, R para reiniciar y C para volver a la cámara de demostración. Es otro prototipo, con sus propias reglas.
4. Si tienes Python, puedes comprobar las mallas con python Scripts/verifica.py antes de abrir el editor. La prueba no compila el motor. La toma del episodio se hizo en el equipo de producción con el proyecto compilado, la opción -game -CumbreCapture y la secuencia de cámara. El ZIP no se ha compilado de nuevo en un PC limpio.

## Reproducir la geometría y comprobar la contribución de la IA

El proyecto viene con las mallas ya calculadas. Para regenerarlas, usa una copia de trabajo vacía con Node y three@0.184.0 y crea ProcesoGT/Front y ProcesoGT/Bosque debajo. Desde ese directorio ejecuta node ruta/a/Geometria/frontal.cjs y node ruta/a/Geometria/finalUE.cjs. Escribirán world.bin y world.json. No apuntes a tus originales. En WebGL se usan los datos ya incrustados en datos.js y el dibujo de arbol.js integrado en pista.js. Unreal usa Content/Ruta. Los generadores deben actualizarse por separado si cambias la geometría.
Qwen generó el pino procedural y la base del bosque de Unreal. La corrección de las copas está en rama.js. La integración, los mandos de la web y la revisión de las pruebas se hicieron con Codex. El fragmento de conducción del vídeo es una captura por pasos con teclas simuladas. El sonido del vídeo es posterior.

## Para pedirle a tu agente
«Trabaja en una copia. Lee LEEME.md. Prueba primero WebGL/index.html. Cambia la pintura a azul, enséñame la misma cámara antes y después y comprueba que la simulación de tres puertas no ha cambiado. No cambies los modelos ni instales nada sin consultarme.»
