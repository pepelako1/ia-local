# -*- coding: utf-8 -*-
"""reponer.py — CLI: python reponer.py entrada.csv salida.csv

Lee un CSV UTF-8 (delimitador ';') con cabecera referencia;stock;minimo.
Las referencias pueden repetirse por ubicaciones: se agrupa por referencia
exacta sumando stock, conservando el orden de primera aparición y los ceros
iniciales. El mínimo es global por referencia y debe coincidir entre sus
filas (se rechazan mínimos distintos sin crear ni modificar la salida).
Escribe un CSV de salida con cabecera referencia;pedir en el mismo orden;
solo se incluye una fila cuando minimo - stock_total es positivo; pedir es
ese valor. La entrada y la salida no pueden ser el mismo fichero.

Solo biblioteca estándar; sin red; no escribe fuera de las rutas
entrada/salida indicadas por el usuario.
"""

import csv
import os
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
    """Agrupa por referencia exacta sumando stock y devuelve [referencia, pedir].

    filas: lista de listas de cadenas, sin cabecera. Se conserva el orden de
    primera aparición de cada referencia y la referencia se emite tal cual
    (conserva ceros iniciales). El mínimo es global por referencia: si dos
    filas de la misma referencia traen mínimos distintos se lanza ValueError
    (antes de escribir cualquier salida). También se lanza ante filas con
    columnas incorrectas, referencias vacías o stock/minimo que no sean
    enteros no negativos.
    """
    grupos = {}  # referencia -> (stock_acumulado, minimo)
    orden = []
    for i, fila in enumerate(filas):
        num_fila = i + 2  # la cabecera ocupa la fila 1 del fichero
        if len(fila) != len(CABECERA):
            raise ValueError(
                "Fila %d: se esperaban %d columnas, se encontraron %d"
                % (num_fila, len(CABECERA), len(fila)))
        ref = _validar_referencia(fila[0], num_fila)
        stock = _validar_entero_no_negativo(fila[1], num_fila, "stock")
        minimo = _validar_entero_no_negativo(fila[2], num_fila, "minimo")
        if ref in grupos:
            stock_total, minimo_anterior = grupos[ref]
            if minimo_anterior != minimo:
                raise ValueError(
                    "Fila %d: el mínimo de la referencia %r debe coincidir "
                    "entre filas (esperado %d, encontrado %d)"
                    % (num_fila, ref, minimo_anterior, minimo))
            grupos[ref] = (stock_total + stock, minimo)
        else:
            grupos[ref] = (stock, minimo)
            orden.append(ref)
    resultado = []
    for ref in orden:
        stock_total, minimo = grupos[ref]
        pedir = minimo - stock_total
        if pedir > 0:
            resultado.append([ref, str(pedir)])
    return resultado


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print("Uso: python reponer.py entrada.csv salida.csv", file=sys.stderr)
        return 2
    entrada, salida = argv
    if (os.path.normcase(os.path.abspath(entrada))
            == os.path.normcase(os.path.abspath(salida))):
        print("Error: la entrada y la salida deben ser ficheros distintos",
              file=sys.stderr)
        return 1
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