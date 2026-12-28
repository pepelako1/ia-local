# -*- coding: utf-8 -*-
"""test_reponer.py — pruebas unitarias de reponer.py (unittest, stdlib).

Los ficheros temporales se crean dentro del propio directorio del proyecto
(requisito: no escribir fuera del proyecto).
"""

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import reponer

PROYECTO = Path(__file__).resolve().parent


class PruebasReponer(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=str(PROYECTO))
        self.dir = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def _escribir_entrada(self, lineas, nombre="entrada.csv"):
        ruta = self.dir / nombre
        ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        return str(ruta)

    def _leer_salida(self, ruta):
        with open(ruta, "r", encoding="utf-8", newline="") as f:
            return list(csv.reader(f, delimiter=";"))

    def _ejecutar(self, entrada, salida):
        return reponer.main([str(entrada), str(salida)])

    # --- casos correctos -------------------------------------------------

    def test_caso_normal_ordena_y_filtra(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "A;10;15",   # pedir 5
            "B;5;5",     # diferencia 0 -> se omite
            "C;0;3",     # pedir 3
            "D;20;1",    # stock supera minimo -> se omite
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 0)
        self.assertEqual(self._leer_salida(salida), [
            ["referencia", "pedir"],
            ["A", "5"],
            ["C", "3"],
        ])

    def test_conserva_ceros_iniciales(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "00123;007;0010",  # pedir 3, referencia intacta
            "0;9;0",           # se omite
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 0)
        self.assertEqual(self._leer_salida(salida), [
            ["referencia", "pedir"],
            ["00123", "3"],
        ])

    def test_solo_cabecera_genera_salida_con_cabecera(self):
        entrada = self._escribir_entrada(["referencia;stock;minimo"])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 0)
        self.assertEqual(self._leer_salida(salida), [["referencia", "pedir"]])

    # --- validaciones ----------------------------------------------------

    def test_rechaza_enteros_negativos(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "A;-1;5",
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 1)
        self.assertFalse(salida.exists())

    def test_rechaza_valores_no_enteros(self):
        for valor in ["1.5", "abc", "", "  ", "+3", "1e2"]:
            with self.subTest(valor=valor):
                entrada = self._escribir_entrada([
                    "referencia;stock;minimo",
                    "A;%s;5" % valor,
                ])
                salida = self.dir / "salida.csv"
                self.assertEqual(self._ejecutar(entrada, salida), 1)

    def test_rechaza_referencia_vacia(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            ";1;5",
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 1)

    def test_agrupa_referencias_repetidas_sumando_stock(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "0012;1;5",
            "0012;3;5",
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 0)
        self.assertEqual(self._leer_salida(salida), [
            ["referencia", "pedir"],
            ["0012", "1"],
        ])

    def test_conserva_orden_de_primera_aparicion(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "X;1;5",
            "Y;0;2",
            "X;1;5",
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 0)
        self.assertEqual(self._leer_salida(salida), [
            ["referencia", "pedir"],
            ["X", "3"],
            ["Y", "2"],
        ])

    def test_rechaza_minimos_distintos_sin_tocar_salida(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "A;1;5",
            "A;2;6",
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 1)
        self.assertFalse(salida.exists())

    def test_rechaza_entrada_y_salida_identicas(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "A;1;5",
        ])
        contenido_original = Path(entrada).read_bytes()
        self.assertEqual(self._ejecutar(entrada, entrada), 1)
        self.assertEqual(Path(entrada).read_bytes(), contenido_original)

    def test_rechaza_cabecera_invalida(self):
        entrada = self._escribir_entrada(["referencia;stock"])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 1)

    def test_rechaza_fila_con_columnas_de_mas(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "A;1;2;3",
        ])
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 1)

    def test_rechaza_fichero_vacio(self):
        entrada = self.dir / "vacio.csv"
        entrada.write_text("", encoding="utf-8")
        salida = self.dir / "salida.csv"
        self.assertEqual(self._ejecutar(entrada, salida), 1)

    def test_uso_incorrecto_devuelve_codigo_2(self):
        self.assertEqual(reponer.main([]), 2)
        self.assertEqual(reponer.main(["solo_un_arg.csv"]), 2)

    # --- extremo a extremo por CLI --------------------------------------

    def test_cli_ejecutable_como_proceso(self):
        entrada = self._escribir_entrada([
            "referencia;stock;minimo",
            "SKU-1;2;7",
        ])
        salida = self.dir / "salida.csv"
        proc = subprocess.run(
            [sys.executable, str(PROYECTO / "reponer.py"), str(entrada), str(salida)],
            capture_output=True, text=True, cwd=str(PROYECTO),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(self._leer_salida(salida), [
            ["referencia", "pedir"],
            ["SKU-1", "5"],
        ])


if __name__ == "__main__":
    unittest.main()