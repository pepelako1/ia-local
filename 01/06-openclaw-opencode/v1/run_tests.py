# -*- coding: utf-8 -*-
"""Script corto verificable: ejecuta la batería de pruebas de reponer.py."""

import sys
import unittest


def main():
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromName("test_reponer")
    resultado = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if resultado.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())