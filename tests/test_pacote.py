import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = sorted((RAIZ / "skills").iterdir())
try:
    import PIL  # noqa: F401
    PILLOW = True
except ImportError:
    PILLOW = False
FFMPEG = shutil.which("ffmpeg") and shutil.which("ffprobe")


def rodar(skill, programa, *argumentos, pasta=None):
    return subprocess.run([sys.executable, RAIZ / "skills" / skill / "scripts" / programa, *map(str, argumentos)], cwd=pasta, capture_output=True, text=True)


class Estrutura(unittest.TestCase):
    def test_cabecalho(self):
        for pasta in SKILLS:
            achado = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", (pasta / "SKILL.md").read_text(encoding="utf-8"))
            self.assertTrue(achado, pasta.name)
            self.assertEqual(achado[1], pasta.name)
            self.assertNotIn(": ", achado[2])
            self.assertLess(len(achado[2]), 1024)

    def test_citacoes_existem(self):
        nomes = {p.name for p in SKILLS}
        for pasta in SKILLS:
            texto = (pasta / "SKILL.md").read_text(encoding="utf-8")
            for nome in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", texto):
                self.assertIn(nome, nomes, pasta.name)
            for arquivo in re.findall(r"(?:scripts|references|assets)/[\w.-]+", texto):
                self.assertTrue((pasta / arquivo).is_file(), f"{pasta.name}: {arquivo}")

    def test_configuracoes(self):
        versoes = set()
        for arquivo in RAIZ.glob(".*/**/*.json"):
            if ".git/" not in arquivo.as_posix():
                versoes.add(json.loads(arquivo.read_text(encoding="utf-8")).get("version"))
        self.assertEqual(len(versoes - {None}), 1)
        leia = (RAIZ / "README.md").read_text(encoding="utf-8")
        for pasta in SKILLS:
            self.assertIn(f"skills/{pasta.name}/SKILL.md", leia)

    def test_formatos(self):
        texto = (RAIZ / "skills/menu-de-formatos/references/formatos.md").read_text(encoding="utf-8")
        self.assertEqual([int(n) for n in re.findall(r"^\| (\d+) \|", texto, re.M)], list(range(1, 51)))

    def test_copias_iguais(self):
        a, b = (RAIZ / "skills" / s / "scripts/fazer_arte.py" for s in ("carrossel", "imagem-de-anuncio"))
        self.assertEqual(a.read_bytes(), b.read_bytes())


@unittest.skipUnless(PILLOW, "sem Pillow")
class Artes(unittest.TestCase):
    def test_exemplo(self):
        with tempfile.TemporaryDirectory() as t:
            r = rodar("carrossel", "fazer_arte.py", RAIZ / "skills/carrossel/assets/exemplo.json", "--pasta", t)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(len(list(Path(t).glob("*.png"))), 3)

    def test_texto_longo_nao_salva(self):
        with tempfile.TemporaryDirectory() as t:
            j = Path(t, "a.json")
            j.write_text(json.dumps({"artes": [{"titulo": "Certo"}, {"titulo": "palavra comprida " * 30}]}), encoding="utf-8")
            r = rodar("carrossel", "fazer_arte.py", j, "--pasta", Path(t, "s"))
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("arte 2", r.stderr)
            self.assertFalse(Path(t, "s").exists())


@unittest.skipUnless(FFMPEG, "sem ffmpeg")
class Videos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = tempfile.TemporaryDirectory()
        cls.p = Path(cls.t.name)
        ff = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], cwd=cls.p, check=True)
        ff("-f", "lavfi", "-i", "testsrc2=s=720x1280:d=2:r=30", "-f", "lavfi", "-i", "sine=440:d=2", "-shortest", "a.mp4")
        ff("-f", "lavfi", "-i", "color=black:s=720x1280:d=1:r=30", "-f", "lavfi", "-i", "anullsrc=d=1", "-shortest", "preto.mp4")
        ff("-f", "lavfi", "-i", "mandelbrot=s=720x1280:r=30", "-t", "2", "c.mp4")

    @classmethod
    def tearDownClass(cls):
        cls.t.cleanup()

    def test_montar_conferir_e_estudar(self):
        r = rodar("editor-de-video", "montar.py", "a.mp4", "preto.mp4", "c.mp4", "--saida", "f.mp4", pasta=self.p)
        self.assertEqual(r.returncode, 0, r.stderr)
        r = rodar("revisor", "conferir.py", "f.mp4", "--json", "--folha", "f.jpg", pasta=self.p)
        dados = json.loads(r.stdout)
        self.assertAlmostEqual(dados["duracao"], 5, delta=0.2)
        self.assertTrue(any("tela preta" in x["problema"] and 1.8 <= x["segundo"] <= 2.2 for x in dados["avisos"]))
        self.assertTrue(any("silêncio" in x["problema"] for x in dados["avisos"]))
        self.assertTrue(Path(self.p, "f.jpg").is_file())
        r = rodar("espiao-de-anuncios", "estudar.py", "f.mp4", "--pasta", "q", "--comparar", "a.mp4", pasta=self.p)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertGreaterEqual(len(list(Path(self.p, "q").glob("*.jpg"))), 2)

    def test_iguala_o_volume(self):
        for nome, volume in (("baixo", 0.1), ("alto", 0.9)):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=360x640:d=3:r=30", "-f", "lavfi", "-i", f"sine=440:d=3,volume={volume * 8}", "-shortest", nome + ".mp4"], cwd=self.p, check=True)
        Path(self.p, "l.srt").write_text("1\n00:00:00,500 --> 00:00:02,500\nÉ pro senhor.\n", encoding="utf-8")
        r = rodar("editor-de-video", "montar.py", "baixo.mp4", "alto.mp4", "--saida", "n.mp4", "--legenda", "l.srt", "--cor-legenda", "amarela", pasta=self.p)
        self.assertEqual(r.returncode, 0, r.stderr)
        niveis = []
        for inicio in (0.5, 3.5):
            lido = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(inicio), "-t", "2", "-i", "n.mp4", "-af", "volumedetect", "-f", "null", "-"], cwd=self.p, capture_output=True, text=True).stderr
            niveis.append(float(re.search(r"mean_volume: (-?[\d.]+)", lido)[1]))
        self.assertLess(abs(niveis[0] - niveis[1]), 3)

    def test_nao_apaga_a_entrada(self):
        antes = Path(self.p, "a.mp4").read_bytes()
        self.assertNotEqual(rodar("editor-de-video", "montar.py", "a.mp4", "--saida", "a.mp4", pasta=self.p).returncode, 0)
        self.assertEqual(antes, Path(self.p, "a.mp4").read_bytes())


if __name__ == "__main__":
    unittest.main()
