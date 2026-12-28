"""Examen del capítulo 01. Lanza el programa en carpetas temporales."""
import csv, subprocess,sys,tempfile,unittest
from pathlib import Path
BASE=Path(__file__).resolve().parent
class Examen(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.src=self.root/'datos.csv'
        self.dst=self.root/'lista.csv'
    def ejecutar(self,datos='dos.csv',version='v2',misma=False):
        self.src.write_bytes((BASE/datos).read_bytes())
        antes=self.src.read_bytes()
        p=subprocess.run([sys.executable,str(BASE/version/'reponer.py'),str(self.src),str(self.src if misma else self.dst)],cwd=self.root,capture_output=True,timeout=10)
        self.assertEqual(self.src.read_bytes(),antes)
        return p.returncode
    def pedido(self):
        with self.dst.open(encoding='utf-8-sig',newline='') as f:
            return list(csv.reader(f,delimiter=';'))
    def test_01_tienda(self):
        for v in ['v1','v2']:
            self.assertEqual(self.ejecutar('tienda.csv',v),0)
            self.assertEqual(self.pedido(),[['referencia','pedir'],['0012','4'],['0050','2']])
    def test_02_primera_version_rechaza_repetidas(self):
        self.assertEqual(self.ejecutar(version='v1'),1)
        self.assertFalse(self.dst.exists())
    def test_03_suma_y_conserva_ceros(self):
        self.assertEqual(self.ejecutar(),0)
        self.assertEqual(self.pedido(),[['referencia','pedir'],['0012','1'],['0050','2']])
    def test_04_minimos_distintos(self):
        self.assertEqual(self.ejecutar('conflicto.csv'),1)
        self.assertFalse(self.dst.exists())
    def test_05_conserva_lista_anterior(self):
        self.dst.write_bytes(b'ANTERIOR')
        self.assertEqual(self.ejecutar('conflicto.csv'),1)
        self.assertEqual(self.dst.read_bytes(),b'ANTERIOR')
    def test_06_protege_original(self):
        self.assertEqual(self.ejecutar('tienda.csv',misma=True),1)
if __name__=='__main__':unittest.main(verbosity=2)
