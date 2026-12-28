#!/usr/bin/env python3
"""Prueba única del ejercicio: compilación + comprobación funcional.

Se ejecuta UNA sola vez con aprobación: python test_verificar.py
No modifica ningún archivo; solo comprueba verificar.py contra pedidos.txt
y verifica la pregunta de pregunta.txt.
"""

import os
import py_compile
import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
TOTAL_ESPERADO = Decimal("89.25")  # 12.50 + 34.95 + 23.05 + 18.75
PENDIENTES_ESPERADO = 3
ANULADO_ESPERADO = "PED-0100"
FORMATO_PREGUNTA = re.compile(
    r"TOTAL=<importe con dos decimales y coma>€\s+PENDIENTES=<número>"
)


def comprobar(nombre: str, condicion: bool, detalle: str = "") -> bool:
    print(f"[{'OK' if condicion else 'FALLO'}] {nombre}"
          + (f" — {detalle.strip()}" if detalle else ""))
    return condicion


def main() -> int:
    fallos = 0
    verificar = RAIZ / "verificar.py"
    pedidos_txt = RAIZ / "pedidos.txt"
    pregunta = RAIZ / "pregunta.txt"

    # 1) Archivos del ejercicio presentes
    for archivo in (verificar, pedidos_txt, pregunta):
        fallos += not comprobar(f"existe {archivo.name}", archivo.is_file())

    # 2) Compilación (sintaxis) de verificar.py
    try:
        py_compile.compile(str(verificar), doraise=True)
        fallos += not comprobar("verificar.py compila (py_compile)", True)
    except py_compile.PyCompileError as error:
        fallos += not comprobar("verificar.py compila (py_compile)", False, str(error))

    # 3) Ejecución real del script sobre pedidos.txt.
    # PYTHONIOENCODING=utf-8 fuerza la codificación al pasar por tuberías
    # (por defecto Windows usa la code page de la consola, p. ej. cp1252).
    res = subprocess.run(
        [sys.executable, str(verificar)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        cwd=str(RAIZ),
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    fallos += not comprobar(
        "ejecución con código de salida 0", res.returncode == 0,
        f"código {res.returncode} stderr={res.stderr.strip()}"
    )
    salida = res.stdout

    # 4) Resultados esperados en la salida del script
    fallos += not comprobar("total exacto 89,25 €", "89,25" in salida, salida)
    fallos += not comprobar("3 pedidos pendientes", "Pedidos pendientes: 3" in salida)
    fallos += not comprobar(
        f"anulado {ANULADO_ESPERADO} excluido e informado",
        ANULADO_ESPERADO in salida,
    )

    # 5) Cálculo independiente desde el fichero (regresión, sin reutilizar el código)
    total_manual, pendientes_manual, anulados_manual = Decimal("0"), 0, []
    for linea in pedidos_txt.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        _ref, _fecha, estado, importe = [c.strip() for c in linea.split("|")]
        if estado != "Anulado":
            total_manual += Decimal(importe)
        else:
            anulados_manual.append(_ref)
        if estado == "Pendiente":
            pendientes_manual += 1
    fallos += not comprobar(
        "recálculo independiente coincide (89,25 / 3 / 1 anulado)",
        total_manual == TOTAL_ESPERADO
        and pendientes_manual == PENDIENTES_ESPERADO
        and anulados_manual == [ANULADO_ESPERADO],
        f"manual={total_manual}€ pendientes={pendientes_manual}",
    )

    # 6) Referencias conservan ceros y hay 5 pedidos con fecha válida
    referencias = [
        l.split("|")[0].strip()
        for l in pedidos_txt.read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.strip().startswith("#")
    ]
    fallos += not comprobar(
        "5 pedidos, referencias con ceros (PED-0xxx)",
        len(referencias) == 5 and all(r.startswith("PED-0") for r in referencias),
        ", ".join(referencias),
    )

    # 7) Pregunta: pide respuesta corta y verificable con formato estricto
    texto_pregunta = pregunta.read_text(encoding="utf-8").strip()
    fallos += not comprobar(
        "pregunta.txt define formato de respuesta verificable",
        bool(FORMATO_PREGUNTA.search(texto_pregunta)),
    )
    fallos += not comprobar(
        "pregunta.txt no contiene la respuesta (no regala el resultado)",
        "89" not in texto_pregunta and "TOTAL=89" not in texto_pregunta,
    )

    print()
    if fallos:
        print(f"RESULTADO: {fallos} comprobación(es) FALLADA(S)")
        return 1
    print("RESULTADO: todas las comprobaciones OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
