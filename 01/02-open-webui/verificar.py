#!/usr/bin/env python3
"""Ejercicio educativo: total exacto y pedidos pendientes a partir de pedidos.txt.

Lee el fichero de texto pedidos.txt (o la ruta pasada como argumento), ignora
los comentarios (#) y calcula SOLO con la biblioteca estándar:

  * el importe total EXACTO de los pedidos que NO están anulados;
  * el número de pedidos en estado "Pendiente".

Usa decimal.Decimal en vez de float para que el total sea exacto (sin errores
de coma flotante), que es una de las ideas didácticas del ejercicio.

Uso:
    python verificar.py [ruta/a/pedidos.txt]

Si no se indica ruta, usa pedidos.txt situado en la misma carpeta que este
script. Los datos del fichero son ficticios.
"""

from __future__ import annotations

import sys
from datetime import datetime
from decimal import Decimal
from pathlib import Path

NOMBRE_POR_DEFECTO = "pedidos.txt"
CAMPOS = 4
ESTADOS_VALIDOS = ("Pendiente", "Enviado", "Entregado", "Anulado")


def leer_pedidos(ruta: Path) -> list[dict]:
    """Devuelve una lista de dicts con los pedidos del fichero de texto."""
    pedidos: list[dict] = []
    with ruta.open(encoding="utf-8") as archivo:
        for num, linea in enumerate(archivo, start=1):
            linea = linea.strip()
            if not linea or linea.startswith("#"):
                continue
            partes = [campo.strip() for campo in linea.split("|")]
            if len(partes) != CAMPOS:
                raise ValueError(
                    f"Línea {num}: se esperaban {CAMPOS} campos separados por '|'"
                )
            referencia, fecha, estado, importe_txt = partes
            try:
                datetime.strptime(fecha, "%Y-%m-%d")
            except ValueError:
                raise ValueError(f"Línea {num}: fecha no válida '{fecha}'") from None
            if estado not in ESTADOS_VALIDOS:
                raise ValueError(f"Línea {num}: estado desconocido '{estado}'")
            importe = Decimal(importe_txt)
            pedidos.append(
                {
                    "referencia": referencia,
                    "fecha": fecha,
                    "estado": estado,
                    "importe": importe,
                }
            )
    return pedidos


def calcular(pedidos: list[dict]) -> tuple[Decimal, int]:
    """Total exacto sin pedidos anulados y número de pedidos pendientes."""
    total = sum(
        (p["importe"] for p in pedidos if p["estado"] != "Anulado"),
        Decimal("0"),
    )
    pendientes = sum(1 for p in pedidos if p["estado"] == "Pendiente")
    return total.quantize(Decimal("0.01")), pendientes


def main() -> int:
    if len(sys.argv) > 2:
        print("Uso: python verificar.py [ruta/a/pedidos.txt]", file=sys.stderr)
        return 2

    if len(sys.argv) == 2:
        ruta = Path(sys.argv[1])
    else:
        ruta = Path(__file__).resolve().parent / NOMBRE_POR_DEFECTO

    try:
        pedidos = leer_pedidos(ruta)
    except FileNotFoundError:
        print(f"Error: no existe el fichero '{ruta}'.", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"Error de formato: {error}", file=sys.stderr)
        return 1

    if not pedidos:
        print("Error: el fichero no contiene ningún pedido.", file=sys.stderr)
        return 1

    total, pendientes = calcular(pedidos)
    anulados = [p["referencia"] for p in pedidos if p["estado"] == "Anulado"]
    total_txt = f"{total:.2f}".replace(".", ",")  # formato español: coma decimal

    print(f"Pedidos leídos: {len(pedidos)}")
    print(f"Total exacto (sin anulados): {total_txt} €")
    print(f"Pedidos pendientes: {pendientes}")
    if anulados:
        print("Anulados (excluidos del total): " + ", ".join(anulados))
    return 0


if __name__ == "__main__":
    sys.exit(main())
