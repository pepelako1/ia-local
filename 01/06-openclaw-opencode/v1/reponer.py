# -*- coding: utf-8 -*-
"""reponer.py — CLI: python reponer.py entrada.csv salida.csv

Lee un CSV UTF-8 (delimitador ';') con cabecera referencia;stock;minimo,
una fila por referencia única (sin agrupar), y escribe un CSV de salida
con cabecera referencia;pedir en el mismo orden de entrada. Solo se
incluye una fila cuando minimo - stock es positivo; pedir es ese valor.
Los ceros iniciales de las referencias se conservan tal cual.

Solo biblioteca estándar; sin red; no escribe fuera de las rutas
entrada/salida indicadas por el usuario.
"""

import csv
import sys

DELIM = ";"
CABECERA = ["referencia", "stock", "minimo"]
CABECERA_SALIDA = ["referencia", "pedir"]


def _validar_referencia(texto, num_fila):
    """Devuelve la referencia tal cual, sin convertir a número (conserva ceros)."""
    if not texto.strip():
        raise ValueError("Fila %d: referencia vacía" % num_fila)
    return texto


def _validar_entero_no_negativo(texto, num_fila, campo):
    t = texto.strip()
    if not t:
        raise ValueError("Fila %d: campo %s vacío" % (num_fila, campo))
    if not all("0" <= c <= "9" for c in t):
        raise ValueError(
            "Fila %d: campo %s debe ser un entero no negativo (valor: %r)"
            % (num_fila, campo, texto))
    return int(t)


def procesar(filas):
    """Devuelve la lista [referencia, pedir] para las filas a pedir.

    filas: lista de listas de cadenas, sin cabecera. Lanza ValueError ante
    filas con número de columnas incorrecto, referencias vacías o duplicadas,
    o campos stock/minimo que no sean enteros no negativos.
    """
    resultado = []
    vistos = set()
    for i, fila in enumerate(filas):
        num_fila = i + 2  # la cabecera ocupa la fila 1 del fichero
        if len(fila) != len(CABECERA):
            raise ValueError(
                "Fila %d: se esperaban %d columnas, se encontraron %d"
                % (num_fila, len(CABECERA), len(fila)))
        ref = _validar_referencia(fila[0], num_fila)
        stock = _validar_entero_no_negativo(fila[1], num_fila, "stock")
        minimo = _validar_entero_no_negativo(fila[2], num_fila, "minimo")
        if ref in vistos:
            raise ValueError(
                "Fila %d: referencia duplicada %r" % (num_fila, ref))
        vistos.add(ref)
        pedir = minimo - stock
        if pedir > 0:
            resultado.append([ref, str(pedir)])
    return resultado


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print("Uso: python reponer.py entrada.csv salida.csv", file=sys.stderr)
        return 2
    entrada, salida = argv
    try:
        with open(entrada, "r", encoding="utf-8-sig", newline="") as f:
            filas = list(csv.reader(f, delimiter=DELIM))
        if not filas:
            raise ValueError("El fichero de entrada está vacío (sin cabecera)")
        cabecera = [c.strip() for c in filas[0]]
        if cabecera != CABECERA:
            raise ValueError(
                "Cabecera incorrecta: se esperaba referencia;stock;minimo, "
                "se encontró %r" % (";".join(filas[0]),))
        datos = procesar(filas[1:])
    except (OSError, ValueError, csv.Error) as exc:
        print("Error: %s" % exc, file=sys.stderr)
        return 1
    try:
        with open(salida, "w", encoding="utf-8", newline="") as f:
            escritor = csv.writer(f, delimiter=DELIM, lineterminator="\n")
            escritor.writerow(CABECERA_SALIDA)
            escritor.writerows(datos)
    except OSError as exc:
        print("Error: %s" % exc, file=sys.stderr)
        return 1
    print("OK: %d referencia(s) a pedir escritas en %s" % (len(datos), salida))
    return 0


if __name__ == "__main__":
    sys.exit(main())