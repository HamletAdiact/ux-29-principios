"""Integridad de las fuentes públicas, sin acceder a la red."""

from pathlib import Path
import re
import unittest

RAIZ = Path(__file__).resolve().parents[1]
SKILL = RAIZ / "skills" / "ux-29-principios"
GUIA = (SKILL / "SKILL.md").read_text(encoding="utf-8")
FICHAS = (SKILL / "references/evidencia.md").read_text(encoding="utf-8")
BIB = (SKILL / "references/fuentes.bib").read_text(encoding="utf-8")


def enlaces(texto):
    return set(re.findall(r"\]\((https://[^\s]+)\)", texto))


class FuentesTest(unittest.TestCase):
    def test_identificador_coherente_para_instalar_e_invocar(self):
        portada = (RAIZ / "README.md").read_text(encoding="utf-8")
        agente = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertEqual(list((RAIZ / "skills").rglob("SKILL.md")), [SKILL / "SKILL.md"])
        self.assertIn(f"name: {SKILL.name}", GUIA.split("---", 2)[1].splitlines())
        self.assertIn(f"${SKILL.name} ", agente)
        self.assertIn(f"${SKILL.name} ", portada)
        self.assertIn(f"npx skills add HamletAdiact/{SKILL.name} --skill {SKILL.name}", portada)
        self.assertEqual((SKILL / "LICENSE").read_bytes(), (RAIZ / "LICENSE").read_bytes())

    def test_cada_principio_conduce_a_su_ficha_y_sus_obras(self):
        filas = [f for f in GUIA.splitlines() if re.match(r"\| \d+\. ", f)]
        bloques = re.split(r'<a id="(p\d+)"></a>', FICHAS)[1:]
        secciones = dict(zip(bloques[::2], bloques[1::2]))
        self.assertEqual(len(filas), 29)
        self.assertEqual(len(bloques), len(filas) * 2)
        self.assertEqual(len(secciones), len(filas))
        for n, fila in enumerate(filas, 1):
            with self.subTest(numero=n):
                etiqueta, decision, prueba, fuentes = [v.strip() for v in fila.split("|")[1:-1]]
                clave = f"p{n:02}"
                titulo, ruta = etiqueta.split("](")
                self.assertEqual(ruta, f"references/evidencia.md#{clave})")
                self.assertTrue(titulo.startswith(f"{n}. ["))
                self.assertIn("## " + titulo.replace("[", "") + "\n", secciones[clave])
                self.assertTrue(decision and prueba)
                self.assertTrue(enlaces(fuentes))
                self.assertEqual(enlaces(fuentes), enlaces(secciones[clave]))

    def test_las_obras_del_bibtex_coinciden_con_las_fuentes(self):
        entradas = re.findall(r"^@\w+\{(\w+),\n(.*?)^\}", BIB, re.M | re.S)
        self.assertEqual(len(entradas), len(set(k for k, _ in entradas)))
        urls = set()
        for clave, contenido in entradas:
            with self.subTest(clave=clave):
                campos = dict(re.findall(r"^  (\w+) = \{(.+)\},?$", contenido, re.M))
                self.assertTrue({"author", "title", "year", "url"} <= campos.keys())
                self.assertRegex(campos["year"], r"^\d{4}$")
                self.assertEqual(contenido.count("{"), contenido.count("}"))
                self.assertNotIn(campos["url"], urls)
                urls.add(campos["url"])
                if "doi" in campos:
                    self.assertEqual(campos["url"], "https://doi.org/" + campos["doi"])
        self.assertEqual(urls, enlaces(FICHAS))
        self.assertEqual(urls, enlaces(GUIA))
        self.assertEqual(len(urls), 37)
        self.assertEqual(sum(u.startswith("https://doi.org/") for u in urls), 30)

    def test_enlaces_locales_del_paquete(self):
        for doc in [RAIZ / "README.md", *SKILL.rglob("*.md")]:
            for enlace in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if enlace.startswith(("https://", "#")):
                    continue
                destino = (doc.parent / enlace.split("#")[0]).resolve()
                self.assertIn(RAIZ if doc.parent == RAIZ else SKILL, destino.parents)
                self.assertTrue(destino.is_file() or destino == SKILL, f"{doc.name}: {enlace}")


if __name__ == "__main__":
    unittest.main()
