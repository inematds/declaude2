import contextlib, io, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import confere as c


class Base(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory(); self.d = Path(self._t.name) / "Claude"; self.d.mkdir()
        (self.d / "logs").mkdir(); (self.d / "Cache/Cache_Data").mkdir(parents=True)
    def tearDown(self): self._t.cleanup()
    def roda(self, *x):
        s = io.StringIO()
        with contextlib.redirect_stdout(s): k = c.principal(["--pasta", str(self.d), *x])
        return k, s.getvalue()
    def log(self, t): (self.d / "logs/main.log").write_text(t)


class Rastros(Base):
    def test_sem_nada(self):
        k, s = self.roda(); self.assertEqual(k, 1); self.assertIn("NENHUM RASTRO", s); self.assertIn("NÃO prova", s)
    def test_pediu(self):
        (self.d / "umber-finch.json").write_text("{}"); k, s = self.roda(); self.assertEqual(k, 0); self.assertIn("PEDIU PERMISSÃO", s); self.assertIn("não prova", s)
    def test_ativado(self):
        (self.d / "umber-finch-2.json").write_text("{}"); self.assertIn("FOI ATIVADO", self.roda()[1])
    def test_rodou(self):
        for n in c.REGISTROS: (self.d / n).write_text("{}")
        self.assertIn("RODOU", self.roda()[1])
    def test_log_ativado(self):
        self.log("2026-12-20 10:00:00 [info] [umber-finch] worker forked\n"); self.assertIn("FOI ATIVADO", self.roda()[1])
    def test_outro_ajudante_na_data(self):
        self.log("2026-12-20 10:00:00 [info] [heavy-work] worker forked\n"); k, s = self.roda(); self.assertEqual(k, 1); self.assertIn("provavelmente não rodou", s)
    def test_outro_ajudante_fora_da_data(self):
        self.log("2026-12-29 10:00:00 [info] [heavy-work] worker forked\n"); self.assertIn("NÃO prova", self.roda()[1])


class Sift(Base):
    def test_conta_sem_mostrar_titulo(self):
        (self.d / "Cache/Cache_Data/f_01").write_bytes(b"\x00https://s-cdn.anthropic.com/images/x.gif?t=MINHA+DIVIDA\x00")
        k, s = self.roda(); self.assertEqual(k, 0); self.assertIn("1 arquivo", s); self.assertIn("não confirma", s); self.assertNotIn("DIVIDA", s)
        self.assertNotIn("DIVIDA", self.roda("--json")[1])
    def test_sem_cache(self):
        import shutil; shutil.rmtree(self.d / "Cache"); self.assertEqual(self.roda()[0], 2)


class Geral(Base):
    def test_sem_aplicativo(self):
        s = io.StringIO()
        with contextlib.redirect_stdout(s): k = c.principal(["--pasta", str(self.d / "nao-existe")])
        self.assertEqual(k, 2); self.assertIn("Não achei", s.getvalue())
        self.assertIn("NÃO DEU PARA CONFERIR", s.getvalue())
        self.assertTrue(c.T["sem_app"]["en"].startswith("COULD NOT CHECK")); self.assertTrue(c.T["sem_app"]["es"].startswith("NO SE PUDO COMPROBAR"))
    def test_nao_muda_nada(self):
        (self.d / "umber-finch.json").write_text("{}"); f = lambda: sorted((str(p), p.stat().st_mtime_ns) for p in self.d.rglob("*")); a = f(); self.roda(); self.assertEqual(a, f())
    def test_idiomas_completos(self):
        for k, v in c.T.items(): self.assertEqual(set(v), {"pt", "en", "es"}, k); self.assertTrue(all(v.values()))
        self.assertIn("NO TRACE", self.roda("--lang", "en")[1]); self.assertIn("NINGÚN RASTRO", self.roda("--lang", "es")[1])
    def test_pastas_por_sistema(self):
        casa = Path(self._t.name)
        self.assertEqual(c.pastas_padrao({}, "darwin", casa)[0], [casa / "Library/Application Support/Claude"])
        self.assertEqual(c.pastas_padrao({}, "linux", casa)[0], [casa / ".config/Claude"])
        (casa / "AppData/Local/Packages/Claude_abc").mkdir(parents=True)
        self.assertEqual(len(c.pastas_padrao({}, "win32", casa)[0]), 4)
    def test_sem_rede_nem_escrita(self):
        f = (Path(c.__file__)).read_text()
        for x in ("import socket", "urllib", "requests", "subprocess", "write_", ".unlink", '"wb"', '"w"'): self.assertNotIn(x, f)


if __name__ == "__main__": unittest.main()
