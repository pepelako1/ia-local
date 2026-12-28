#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de CSV de medidas de un benchmark de modelos (solo estándar, Python 3.12).

Uso:
    python lectura.py ruta/al/datos.csv

Formato esperado (UTF-8, con o sin BOM, separador ";"):

    modelo;primera_visible_s;total_s;salida_tokens;tokens_por_s_total;correcta;fin

Reglas de validación aplicadas:

- Cabecera exacta (nombre de columnas en el orden indicado).
- Exactamente tres registros de datos; cualquier otro número se rechaza.
- Siete campos por registro; campos vacíos o con formato incorrecto se rechazan.
- Números finitos; ``total_s`` positivo; ``primera_visible_s`` <= ``total_s``.
- ``tokens_por_s_total`` coherente con ``salida_tokens / total_s``
  (tolerancia relativa ``TOLERANCIA_TOKENS_PORS``); si ``salida_tokens`` es 0,
  ``tokens_por_s_total`` debe ser 0.
- ``correcta`` admite valores booleanos habituales (sí/no, true/false, 1/0).
- ``fin`` (marca de stop) no puede estar vacío: "falta de stop".

La salida es una tabla en español (turno, primera visible, total, acierta)
más la mediana de los tiempos totales. Nunca se imprimen el nombre del
modelo, la ruta del archivo ni los datos sin validar: los mensajes de error
solo citan el número de línea, el nombre de columna y el tipo de problema.
"""

from __future__ import annotations

import math
import statistics
import sys
from typing import NamedTuple, Sequence

CABECERA_ESPERADA = (
    "modelo;primera_visible_s;total_s;salida_tokens;"
    "tokens_por_s_total;correcta;fin"
)
CAMPOS: tuple[str, ...] = tuple(CABECERA_ESPERADA.split(";"))
NUM_REGISTROS = 3
TOLERANCIA_TOKENS_PORS = 0.05  # tolerancia relativa para tokens/s

VALORES_VERDADERO = frozenset(
    {"si", "sí", "yes", "y", "true", "verdadero", "1", "acierta", "correcta"}
)
VALORES_FALSO = frozenset(
    {"no", "false", "falso", "0", "fallida", "incorrecta", "equivocada"}
)


class ErrorLectura(ValueError):
    """Error de validación. Su mensaje nunca incluye datos sin validar."""


class Registro(NamedTuple):
    """Registro ya validado; el campo ``modelo`` se descarta a propósito."""

    primera_visible_s: float
    total_s: float
    salida_tokens: int
    tokens_por_s_total: float
    correcta: bool
    fin: str


def _campo_no_vacio(valor: str, campo: str, numero_linea: int) -> str:
    texto = valor.strip()
    if not texto:
        raise ErrorLectura(f"línea {numero_linea}: campo '{campo}' vacío")
    return texto


def _flotante(valor: str, campo: str, numero_linea: int) -> float:
    texto = _campo_no_vacio(valor, campo, numero_linea)
    if "," in texto and "." in texto:
        raise ErrorLectura(
            f"línea {numero_linea}: campo '{campo}' con separador decimal ambiguo"
        )
    if "," in texto:
        texto = texto.replace(",", ".")
    try:
        numero = float(texto)
    except ValueError:
        raise ErrorLectura(
            f"línea {numero_linea}: campo '{campo}' no es un número válido"
        ) from None
    if not math.isfinite(numero):
        raise ErrorLectura(
            f"línea {numero_linea}: campo '{campo}' no es un número finito"
        )
    return numero


def _entero(valor: str, campo: str, numero_linea: int) -> int:
    numero = _flotante(valor, campo, numero_linea)
    if not numero.is_integer():
        raise ErrorLectura(
            f"línea {numero_linea}: campo '{campo}' debe ser un entero"
        )
    entero = int(numero)
    if entero < 0:
        raise ErrorLectura(
            f"línea {numero_linea}: campo '{campo}' no puede ser negativo"
        )
    return entero


def _booleano(valor: str, campo: str, numero_linea: int) -> bool:
    texto = _campo_no_vacio(valor, campo, numero_linea).casefold()
    if texto in VALORES_VERDADERO:
        return True
    if texto in VALORES_FALSO:
        return False
    raise ErrorLectura(
        f"línea {numero_linea}: campo '{campo}' no es un valor booleano válido"
    )


def analizar_texto(texto: str) -> list[Registro]:
    """Valida el contenido completo del CSV y devuelve los registros."""
    lineas = texto.splitlines()
    if not lineas or not lineas[0].strip():
        raise ErrorLectura("el archivo está vacío")
    cabecera = lineas[0].strip().lstrip("\ufeff")
    if cabecera != CABECERA_ESPERADA:
        raise ErrorLectura(
            "cabecera incorrecta; se esperaba: " + CABECERA_ESPERADA
        )

    registros: list[Registro] = []
    for numero_linea, linea in enumerate(lineas[1:], start=2):
        if not linea.strip():
            continue  # líneas en blanco ignoradas
        campos = linea.split(";")
        if len(campos) != len(CAMPOS):
            raise ErrorLectura(
                f"línea {numero_linea}: se esperan {len(CAMPOS)} campos, "
                f"hay {len(campos)}"
            )
        # El modelo se valida que exista pero nunca se conserva ni se imprime.
        _campo_no_vacio(campos[0], CAMPOS[0], numero_linea)
        primera = _flotante(campos[1], CAMPOS[1], numero_linea)
        total = _flotante(campos[2], CAMPOS[2], numero_linea)
        tokens = _entero(campos[3], CAMPOS[3], numero_linea)
        tokens_pors = _flotante(campos[4], CAMPOS[4], numero_linea)
        correcta = _booleano(campos[5], CAMPOS[5], numero_linea)
        fin = _campo_no_vacio(campos[6], CAMPOS[6], numero_linea)

        if primera < 0:
            raise ErrorLectura(
                f"línea {numero_linea}: '{CAMPOS[1]}' no puede ser negativo"
            )
        if total <= 0:
            raise ErrorLectura(
                f"línea {numero_linea}: '{CAMPOS[2]}' debe ser positivo"
            )
        if primera > total:
            raise ErrorLectura(
                f"línea {numero_linea}: '{CAMPOS[1]}' no puede superar a "
                f"'{CAMPOS[2]}'"
            )
        if tokens == 0:
            if tokens_pors != 0:
                raise ErrorLectura(
                    f"línea {numero_linea}: '{CAMPOS[4]}' inconsistente con "
                    f"'{CAMPOS[3]}' = 0"
                )
        else:
            if tokens_pors <= 0:
                raise ErrorLectura(
                    f"línea {numero_linea}: '{CAMPOS[4]}' debe ser positivo"
                )
            esperado = tokens / total
            if abs(tokens_pors - esperado) > TOLERANCIA_TOKENS_PORS * esperado:
                raise ErrorLectura(
                    f"línea {numero_linea}: '{CAMPOS[4]}' inconsistente con "
                    f"'{CAMPOS[3]}' / '{CAMPOS[2]}'"
                )
        registros.append(
            Registro(primera, total, tokens, tokens_pors, correcta, fin)
        )

    if len(registros) != NUM_REGISTROS:
        raise ErrorLectura(
            f"se requieren {NUM_REGISTROS} registros; hay {len(registros)}"
        )
    return registros


def leer_datos(ruta: str) -> list[Registro]:
    """Lee el archivo UTF-8 (posible BOM) y devuelve los registros validados."""
    try:
        with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
            texto = archivo.read()
    except UnicodeDecodeError:
        raise ErrorLectura("el archivo no está en UTF-8 válido") from None
    except OSError:
        # El mensaje no incluye la ruta por política del encargo.
        raise ErrorLectura("no se puede leer el archivo indicado") from None
    return analizar_texto(texto)


def mediana_tiempos(registros: Sequence[Registro]) -> float:
    """Mediana de los tiempos totales (``total_s``) de los registros."""
    return statistics.median(registro.total_s for registro in registros)


def formatear_informe(registros: Sequence[Registro], mediana: float) -> str:
    """Tabla en español; no incluye modelo, ruta ni datos sin validar."""
    encabezado = (
        f"{'Turno':<6}{'Primera visible (s)':>22}{'Total (s)':>12}"
        f"{'Acierta':>10}"
    )
    lineas = [encabezado, "-" * len(encabezado)]
    for turno, registro in enumerate(registros, start=1):
        acierta = "Sí" if registro.correcta else "No"
        lineas.append(
            f"{turno:<6}{registro.primera_visible_s:>22.3f}"
            f"{registro.total_s:>12.3f}{acierta:>10}"
        )
    lineas.append("")
    lineas.append(f"Mediana de tiempos: {mediana:.3f} s")
    return "\n".join(lineas)


def main(argv: Sequence[str] | None = None) -> int:
    argumentos = list(sys.argv[1:] if argv is None else argv)
    if len(argumentos) != 1:
        print("Uso: python lectura.py ruta/al/datos.csv", file=sys.stderr)
        return 2
    try:
        registros = leer_datos(argumentos[0])
    except ErrorLectura as error:
        # Solo se informa del problema; ni ruta, ni modelo, ni datos crudos.
        print(f"Datos no válidos: {error}", file=sys.stderr)
        return 2
    mediana = mediana_tiempos(registros)
    print(formatear_informe(registros, mediana))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())