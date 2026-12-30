import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import confere  # noqa: E402


def r(formato="imagem", ia="tudo", real="sim", rotulo="não"):
    return confere.avalia(dict(formato=formato, ia_fez=ia, parece_real=real, rotulo=rotulo))[0]


def roda(conteudo, cod="utf-8"):
    with tempfile.TemporaryDirectory() as d:
        a = Path(d) / "p.csv"
        a.write_bytes(conteudo.encode(cod))
        return subprocess.run([sys.executable, RAIZ / "kit/confere.py", a], capture_output=True, text=True)


CAB = "post;formato;ia_fez;parece_real;rotulo\n"


class Regra(unittest.TestCase):
    def test_parece_real_sem_rotulo(self):
        for f in ("imagem", "vídeo", "voz"):
            self.assertEqual(r(f), "PONHA O RÓTULO")

    def test_mudanca_importante_conta(self):
        self.assertEqual(r(ia="muito"), "PONHA O RÓTULO")

    def test_com_rotulo(self):
        self.assertEqual(r(rotulo="sim"), "TUDO CERTO")

    def test_desenho_nao_precisa(self):
        self.assertEqual(r(real="não"), "NÃO PRECISA")

    def test_ajuste_pequeno_nao_precisa(self):
        self.assertEqual(r(ia="pouco"), "NÃO PRECISA")

    def test_sem_ia_nao_precisa(self):
        self.assertEqual(r(ia="nada"), "NÃO PRECISA")

    def test_texto_fica_de_fora(self):
        self.assertEqual(r("texto", real="", rotulo=""), "NÃO PRECISA")

    def test_duvida_pede_opiniao(self):
        self.assertEqual(r(real="não sei"), "PEÇA OUTRA OPINIÃO")

    def test_duvida_com_rotulo_passa(self):
        self.assertEqual(r(real="não sei", rotulo="sim"), "TUDO CERTO")

    def test_valor_estranho_nunca_passa(self):
        self.assertEqual(r(real="talvez"), "FALTA PREENCHER")
        self.assertEqual(r(rotulo=""), "FALTA PREENCHER")
        self.assertEqual(r(ia=""), "FALTA PREENCHER")

    def test_escrita_de_outro_jeito(self):
        self.assertEqual(r("VIDEO ", " Tudo", "Sim", "NAO"), "PONHA O RÓTULO")


class Arquivo(unittest.TestCase):
    def test_exemplos(self):
        for nome, codigo, frase in [(n + l, c, f"6 post(s), {k} a resolver") for l in ("", ".en", ".es") for n, c, k in (("antes", 1, 2), ("depois", 0, 0))]:
            p = subprocess.run([sys.executable, RAIZ / "kit/confere.py", RAIZ / f"exemplos/posts-{nome}.csv"], capture_output=True, text=True)
            self.assertEqual(p.returncode, codigo)
            self.assertIn(frase, p.stdout)

    def test_virgula_e_excel_antigo(self):
        self.assertEqual(roda(CAB.replace(";", ",") + "a,imagem,tudo,sim,sim\n").returncode, 0)
        self.assertEqual(roda(CAB + "Promoção;imagem;tudo;não;não\n", "cp1252").returncode, 0)

    def test_lista_vazia_ou_sem_coluna(self):
        self.assertEqual(roda(CAB).returncode, 2)
        self.assertEqual(roda("").returncode, 2)
        self.assertEqual(roda("post;formato\na;imagem\n").returncode, 2)


if __name__ == "__main__":
    unittest.main()
