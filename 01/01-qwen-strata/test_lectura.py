#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de lectura.py con datos ficticios (memoria y directorio temporal).

Ejecutar desde la carpeta de la prueba:

    python -m unittest test_lectura -v

No se usa red, no se instalan dependencias ni se tocan datos reales.
"""

from __future__ import annotations

import contextlib
import io
import os
import tempfile
import unittest

import lectura

CABECERA = lectura.CABECERA_ESPERADA
MODELO_FICTICIO = "MODELO_FICTICIO_NO_IMPRIMIR"
RUTA_FICTICIA = os.path.join(os.sep.join(["carpeta", "ficticia"]), "datos.csv")


def fila(
    primera: str = "1.5",
    total: str = "10.0",
    tokens: str = "120",
    tokens_pors: str = "12.0",
    correcta: str = "si",
    fin: str = "stop",
    modelo: str = MODELO_FICTICIO,
) -> str:
    return f"{modelo};{primera};{total};{tokens};{tokens_pors};{correcta};{fin}"


def construir_texto(filas: list[str], cabecera: str = CABECERA) -> str:
    return "\n".join([cabecera, *filas]) + "\n"


def texto_valido() -> str:
    return construir_texto(
        [
            fila(),
            fila(primera="0.8", total="20.0", tokens="240", tokens_pors="12.0",
                 correcta="no"),
            fila(primera="2.0", total="30.0", tokens="360", tokens_pors="12.0"),
        ]
    )


def archivo_temporal(texto: str, con_bom: bool = False) -> str:
    descriptor, ruta = tempfile.mkstemp(suffix=".csv", prefix="ficticio_")
    os.close(descriptor)
    encoding = "utf-8-sig" if con_bom else "utf-8"
    with open(ruta, "w", encoding=encoding, newline="") as archivo:
        archivo.write(texto)
    return ruta


class TestAnalizarTexto(unittest.TestCase):
    def test_texto_valido_tres_registros(self) -> None:
        registros = lectura.analizar_texto(texto_valido())
        self.assertEqual(len(registros), 3)
        self.assertTrue(all(r.correcta is True for r in registros[:1]))
        self.assertFalse(registros[1].correcta)
        self.assertEqual(registros[0].primera_visible_s, 1.5)
        self.assertEqual(registros[0].total_s, 10.0)

    def test_bom_al_inicio(self) -> None:
        texto = "\ufeff" + texto_valido()
        registros = lectura.analizar_texto(texto)
        self.assertEqual(len(registros), 3)

    def test_cabecera_incorrecta(self) -> None:
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(
                construir_texto([fila()], cabecera="modelo;otro;columna")
            )
        self.assertIn("cabecera incorrecta", str(ctx.exception))
        # Ningún dato sin validar debe aparecer en el mensaje.
        self.assertNotIn(MODELO_FICTICIO, str(ctx.exception))

    def test_archivo_vacio(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto("")

    def test_exige_tres_registros(self) -> None:
        for filas in ([fila()], [fila(), fila()],
                      [fila(), fila(), fila(), fila()]):
            with self.subTest(num_registros=len(filas)):
                with self.assertRaises(lectura.ErrorLectura) as ctx:
                    lectura.analizar_texto(construir_texto(filas))
                self.assertIn("se requieren 3 registros", str(ctx.exception))

    def test_lineas_en_blanco_ignoradas(self) -> None:
        texto = CABECERA + "\n\n" + fila() + "\n\n" + fila() + "\n\n" + fila() + "\n\n"
        self.assertEqual(len(lectura.analizar_texto(texto)), 3)

    def test_numero_de_campos_incorrecto(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(construir_texto([fila() + ";extra"]))
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(
                construir_texto([f"{MODELO_FICTICIO};1.5;10.0;120;12.0;si"])
            )

    def test_primera_visible_mayor_que_total(self) -> None:
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(
                construir_texto([fila(primera="15.0", total="10.0")])
            )
        self.assertIn("no puede superar", str(ctx.exception))

    def test_total_no_positivo(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(construir_texto([fila(total="0")]))
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(construir_texto([fila(total="-3.0")]))

    def test_primera_visible_negativa(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(construir_texto([fila(primera="-0.5")]))

    def test_tokens_por_s_incoherente(self) -> None:
        # 120 / 10 = 12, pero se declara 99.
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(construir_texto([fila(tokens_pors="99.0")]))
        self.assertIn("inconsistente", str(ctx.exception))

    def test_tokens_por_s_dentro_de_tolerancia(self) -> None:
        # 120 / 10 = 12; 12.4 está dentro del 5 %. Se usan tres filas
        # válidas porque el lector exige exactamente tres registros.
        registros = lectura.analizar_texto(
            construir_texto(
                [fila(), fila(tokens_pors="12.4"), fila(total="20.0",
                                                        tokens="240",
                                                        tokens_pors="12.0")]
            )
        )
        self.assertEqual(len(registros), 3)

    def test_sin_tokens_debe_tener_tokens_por_s_cero(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(
                construir_texto([fila(tokens="0", tokens_pors="5.0")])
            )
        registros = lectura.analizar_texto(
            construir_texto(
                [fila(), fila(tokens="0", tokens_pors="0"),
                 fila(total="20.0", tokens="240", tokens_pors="12.0")]
            )
        )
        self.assertEqual(registros[1].salida_tokens, 0)

    def test_tokens_por_s_no_positivo_con_tokens(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(
                construir_texto([fila(tokens_pors="0")])
            )

    def test_falta_de_stop(self) -> None:
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(construir_texto([fila(fin="")]))
        self.assertIn("'fin' vacío", str(ctx.exception))
        self.assertNotIn(MODELO_FICTICIO, str(ctx.exception))

    def test_correcta_invalido(self) -> None:
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(construir_texto([fila(correcta="quizas")]))
        self.assertIn("booleano", str(ctx.exception))

    def test_correcta_variantes_validas(self) -> None:
        for valor in ("sí", "SÍ", "yes", "1", "verdadero"):
            with self.subTest(valor=valor):
                registros = lectura.analizar_texto(
                    construir_texto([fila(correcta=valor)] * 3)
                )
                self.assertTrue(all(r.correcta for r in registros))
        for valor in ("no", "false", "0", "fallida"):
            with self.subTest(valor=valor):
                registros = lectura.analizar_texto(
                    construir_texto([fila(correcta=valor)] * 3)
                )
                self.assertFalse(all(r.correcta for r in registros))

    def test_numero_no_valido(self) -> None:
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(construir_texto([fila(total="abc")]))
        self.assertIn("no es un número válido", str(ctx.exception))

    def test_numero_no_finito(self) -> None:
        for valor in ("nan", "inf", "-inf"):
            with self.subTest(valor=valor):
                with self.assertRaises(lectura.ErrorLectura):
                    lectura.analizar_texto(
                        construir_texto([fila(total=valor)])
                    )

    def test_tokens_no_entero(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(construir_texto([fila(tokens="12.5")]))

    def test_modelo_vacio_rechazado(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(construir_texto([fila(modelo="")]))

    def test_como_decimal_es_aceptado(self) -> None:
        registros = lectura.analizar_texto(
            construir_texto(
                [fila(primera="1,5", total="10,0", tokens_pors="12,0"),
                 fila(), fila()]
            )
        )
        self.assertEqual(registros[0].primera_visible_s, 1.5)

    def test_separador_ambiguo_rechazado(self) -> None:
        with self.assertRaises(lectura.ErrorLectura):
            lectura.analizar_texto(
                construir_texto([fila(primera="1.234,5")])
            )

    def test_mensaje_de_error_no_contiene_datos_crudos(self) -> None:
        texto = construir_texto([fila(primera="15.0", total="10.0")])
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.analizar_texto(texto)
        mensaje = str(ctx.exception)
        self.assertNotIn(MODELO_FICTICIO, mensaje)
        self.assertNotIn("15.0", mensaje)


class TestLeerDatos(unittest.TestCase):
    def test_archivo_valido_con_bom(self) -> None:
        ruta = archivo_temporal(texto_valido(), con_bom=True)
        try:
            registros = lectura.leer_datos(ruta)
            self.assertEqual(len(registros), 3)
        finally:
            os.unlink(ruta)

    def test_archivo_valido_sin_bom(self) -> None:
        ruta = archivo_temporal(texto_valido())
        try:
            self.assertEqual(len(lectura.leer_datos(ruta)), 3)
        finally:
            os.unlink(ruta)

    def test_archivo_inexistente_no_revela_ruta(self) -> None:
        with self.assertRaises(lectura.ErrorLectura) as ctx:
            lectura.leer_datos(RUTA_FICTICIA)
        mensaje = str(ctx.exception)
        self.assertIn("no se puede leer", mensaje)
        self.assertNotIn(RUTA_FICTICIA, mensaje)
        self.assertNotIn("datos.csv", mensaje)

    def test_archivo_no_utf8(self) -> None:
        descriptor, ruta = tempfile.mkstemp(suffix=".csv", prefix="ficticio_")
        try:
            with os.fdopen(descriptor, "wb") as archivo:
                archivo.write(b"\xff\xfe\x00\x00no utf8")
            with self.assertRaises(lectura.ErrorLectura) as ctx:
                lectura.leer_datos(ruta)
            self.assertIn("UTF-8", str(ctx.exception))
        finally:
            os.unlink(ruta)


class TestMedianaYFormateo(unittest.TestCase):
    def test_mediana_de_tiempos_totales(self) -> None:
        registros = lectura.analizar_texto(texto_valido())
        mediana = lectura.mediana_tiempos(registros)
        self.assertEqual(mediana, 20.0)  # 10, 20, 30

    def test_informe_contiene_tabla_y_mediana(self) -> None:
        registros = lectura.analizar_texto(texto_valido())
        informe = lectura.formatear_informe(registros, 20.0)
        self.assertIn("Turno", informe)
        self.assertIn("Primera visible (s)", informe)
        self.assertIn("Total (s)", informe)
        self.assertIn("Acierta", informe)
        self.assertIn("Sí", informe)
        self.assertIn("No", informe)
        self.assertIn("Mediana de tiempos: 20.000 s", informe)

    def test_informe_no_incluye_modelo_ni_ruta(self) -> None:
        registros = lectura.analizar_texto(texto_valido())
        informe = lectura.formatear_informe(registros, 20.0)
        self.assertNotIn(MODELO_FICTICIO, informe)
        self.assertNotIn(RUTA_FICTICIA, informe)


class TestMain(unittest.TestCase):
    def main_ejecutar(self, argv: list[str]) -> tuple[int, str, str]:
        salida, errores = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(errores):
            codigo = lectura.main(argv)
        return codigo, salida.getvalue(), errores.getvalue()

    def test_sin_argumentos(self) -> None:
        codigo, _, errores = self.main_ejecutar([])
        self.assertEqual(codigo, 2)
        self.assertIn("Uso:", errores)

    def test_argumentos_de_mas(self) -> None:
        codigo, _, _ = self.main_ejecutar(["a.csv", "b.csv"])
        self.assertEqual(codigo, 2)

    def test_ejecucion_correcta_imprime_solo_la_tabla(self) -> None:
        ruta = archivo_temporal(texto_valido())
        try:
            codigo, salida, errores = self.main_ejecutar([ruta])
        finally:
            os.unlink(ruta)
        self.assertEqual(codigo, 0)
        self.assertEqual(errores, "")
        for etiqueta in ("Turno", "Primera visible (s)", "Total (s)",
                         "Acierta", "Mediana de tiempos"):
            self.assertIn(etiqueta, salida)
        self.assertNotIn(MODELO_FICTICIO, salida)
        self.assertNotIn(ruta, salida)
        # Cabecera + separador + 3 filas + línea en blanco + mediana = 7.
        self.assertEqual(len(salida.strip().splitlines()), 7)

    def test_datos_invalidos_sale_por_stderr_sin_datos(self) -> None:
        ruta = archivo_temporal(construir_texto([fila(total="-1")]))
        try:
            codigo, salida, errores = self.main_ejecutar([ruta])
        finally:
            os.unlink(ruta)
        self.assertEqual(codigo, 2)
        self.assertEqual(salida, "")
        self.assertIn("Datos no válidos", errores)
        self.assertNotIn(MODELO_FICTICIO, errores)
        self.assertNotIn(ruta, errores)


if __name__ == "__main__":
    unittest.main()
