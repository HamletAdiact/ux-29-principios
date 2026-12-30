"""Pruebas del comparador, sin dependencias externas ni acceso a red."""

import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
SKILL = RAIZ / "skills" / "ux-29-principios"
SCRIPT = SKILL / "scripts" / "comparar.py"
EJEMPLO = SKILL / "assets" / "ejemplo.json"
CONTRAEJEMPLO = SKILL / "assets" / "contraejemplo.json"


def ejecutar(ruta):
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPT), str(ruta)],
        capture_output=True, encoding="utf-8", timeout=10, check=False,
    )


class CompararTest(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "medidas de prueba.json"
        self.par = json.loads(EJEMPLO.read_text(encoding="utf-8"))[0]

    def probar(self, datos, codigo=0):
        contenido = datos if isinstance(datos, str) else json.dumps(datos, ensure_ascii=False)
        self.ruta.write_text(contenido, encoding="utf-8-sig")
        salida = ejecutar(self.ruta)
        self.assertEqual(salida.returncode, codigo, salida.stderr)
        if codigo == 2:
            self.assertTrue(salida.stderr)
            self.assertNotIn("Traceback", salida.stderr)
            self.assertEqual(salida.stdout, "")
        else:
            self.assertEqual(salida.stderr, "")
        return salida.stdout

    def test_ejemplo_instalable(self):
        salida = ejecutar(EJEMPLO)
        self.assertEqual(salida.returncode, 0)
        self.assertIn("| Acciones | 8 | 5 | -3 | -37,5 % |", salida.stdout)
        self.assertIn("| Errores | 0 | 0 | 0 | Sin base |", salida.stdout)

    def test_falta_una_confirmacion(self):
        salida = ejecutar(CONTRAEJEMPLO)
        self.assertEqual(salida.returncode, 1)
        self.assertIn("falló un control", salida.stdout)
        self.assertIn("pendientes", salida.stdout)
        self.assertIn("| Acciones | 6 | 3 | — | — |", salida.stdout)
        self.assertNotIn("-50 %", salida.stdout)

    def test_error_nuevo_sin_promediar(self):
        self.par["despues"]["errores"] = 1
        salida = self.probar([self.par])
        self.assertIn("| Errores | 0 | 1 | +1 | Sin base |", salida)

    def test_segundos_y_porcentajes_pequenos(self):
        self.par["antes"].update(segundos=42.125, entradas=2000)
        self.par["despues"].update(segundos=21.062, entradas=2001)
        salida = self.probar([self.par])
        self.assertIn("| Segundos | 42,125 | 21,062 | -21,063 | -50 % |", salida)
        self.assertIn("| Entradas manuales | 2000 | 2001 | +1 | Sube menos de 0,1 % |", salida)

    def test_distingue_cero_de_ausencia(self):
        del self.par["despues"]["retrocesos"]
        salida = self.probar([self.par])
        self.assertIn("| Retrocesos | 2 | Sin medir | — | — |", salida)

    def test_no_contrapone_distintas_unidades(self):
        self.par["despues"] = {"completada": True, "segundos": 6}
        salida = self.probar([self.par], 1)
        self.assertIn("faltan métricas comunes", salida)
        self.assertNotIn(" %", salida)

    def test_no_premia_una_tarea_incompleta(self):
        for version in ("antes", "despues"):
            with self.subTest(version=version):
                par = deepcopy(self.par)
                par[version]["completada"] = False
                salida = self.probar([par], 1)
                self.assertIn("incompleta", salida)
                self.assertNotIn(" %", salida)

    def test_no_mezcla_perfiles_ni_oculta_pendientes(self):
        segundo = deepcopy(self.par)
        segundo["contexto"] = "Atención al público"
        segundo["controles"] = {"Puede volver al registro": "pendiente"}
        salida = self.probar([self.par, segundo], 1)
        self.assertEqual(salida.count("| Acciones | 8 | 5 | -3 | -37,5 % |"), 1)
        self.assertEqual(salida.count("| Acciones | 8 | 5 | — | — |"), 1)

    def test_etiqueta_es_texto(self):
        self.par["tarea"] = "Encabezado | [ir](ejemplo) <b>"
        salida = self.probar([self.par])
        self.assertNotIn("[ir](ejemplo)", salida)
        self.assertNotIn("<b>", salida)
        self.assertIn(r"\|", salida)

    def test_validacion_de_conteos(self):
        for valor in (-1, 0.1, "2", True, None, float("inf"), float("nan"), 10**13):
            with self.subTest(valor=valor):
                self.par["antes"]["acciones"] = valor
                self.probar([self.par], 2)

    def test_decimales_invalidos_y_metrica_desconocida(self):
        for campo, valor in (("segundos", 0.0007), ("segs", 5), ("segundos", False)):
            with self.subTest(campo=campo, valor=valor):
                par = deepcopy(self.par)
                par["antes"][campo] = valor
                self.probar([par], 2)

    def test_exponente_desmesurado_y_precision_de_segundos(self):
        for valor in ("1e1000000000000000000000", "0.0010000000000000000000000001"):
            with self.subTest(valor=valor):
                archivo = json.dumps([self.par]).replace('"acciones": 8', '"segundos": ' + valor)
                self.probar(archivo, 2)

    def test_archivo_y_datos_invalidos(self):
        self.assertEqual(ejecutar(self.ruta).returncode, 2)
        for datos in ([], {}, "[{", '[{"x":1,"x":2}]', [None], [self.par, self.par]):
            with self.subTest(tipo=type(datos)):
                self.probar(datos, 2)

    def test_rechaza_controles_ambiguos(self):
        for controles in ({}, {"a": True}, {"a": "ok"}, {"a": "falla", "A ": "cumple"}):
            with self.subTest(controles=controles):
                self.par["controles"] = controles
                self.probar([self.par], 2)

    def test_sin_informe_parcial_si_hay_un_par_invalido(self):
        self.probar([self.par, {"tarea": "Turno"}], 2)


if __name__ == "__main__":
    unittest.main()
