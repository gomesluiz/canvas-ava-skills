import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EXEMPLO = RAIZ / "examples" / "seguranca-aplicacoes" / "plano.json"
sys.dont_write_bytecode = True


def carregar(skill, script):
    spec = importlib.util.spec_from_file_location(script, RAIZ / "skills" / skill / "scripts" / f"{script}.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


V = carregar("canvas-ava-plano-ensino", "validar_plano")
C = carregar("canvas-ava-cronograma", "gerar_cronograma")
B = carregar("canvas-ava-bibliografia", "verificar_referencias")


class Base(unittest.TestCase):
    def setUp(self):
        self.plano = json.loads(EXEMPLO.read_text(encoding="utf-8"))


class Plano(Base):
    def test_exemplo_valido(self):
        self.assertEqual(V.validar(self.plano), ([], []))

    def test_detecta_incoerencias(self):
        self.plano["unidades"][0]["carga_horaria"] = 10
        self.plano["avaliacoes"][0]["peso"] = 10
        self.plano["avaliacoes"][2]["objetivos"] = ["OE9"]
        texto = " ".join(V.validar(self.plano)[0])
        for trecho in ("somam 58 h", "somam 90", "'OE9' não existe", "OE5: nenhuma avaliação"):
            self.assertIn(trecho, texto)

    def test_estrutura_quebrada_nao_estoura(self):
        for ruim in ([], {}, {"unidades": [1]}, {"disciplina": "x", "unidades": [{}], "avaliacoes": [{}]}):
            self.assertTrue(V.validar(ruim)[0])


class Cronograma(Base):
    def datas(self, **k):
        return C.datas_de_aula(date(2027, 2, 22), date(2027, 7, 3), {0, 2}, k.get("fora", set()))

    def test_feriados_moveis(self):
        self.assertEqual(C.pascoa(2024), date(2024, 3, 31))
        self.assertEqual(C.pascoa(2025), date(2025, 4, 20))
        self.assertEqual(C.pascoa(2027), date(2027, 3, 28))
        f = C.feriados(2025)
        self.assertIn("Carnaval", f[date(2025, 3, 4)])
        self.assertIn("Corpus", f[date(2025, 6, 19)])

    def test_ordem_e_totais(self):
        datas, removidas = self.datas()
        encontros, prazos, _ = C.gerar(self.plano, datas, 2, revisao=True)
        self.assertEqual([e["data"] for e in encontros], [d.isoformat() for d in datas])
        self.assertIn(date(2027, 4, 21), [d for d, _ in removidas])
        aulas = [e["unidade"] for e in encontros if e["tipo"] == "Aula"]
        self.assertEqual(aulas, sorted(aulas))
        a1 = next(i for i, e in enumerate(encontros) if e["avaliacao"] == "A1" and e["tipo"] == "Avaliação")
        self.assertEqual(encontros[a1 - 1]["tipo"], "Revisão")
        self.assertEqual(encontros[a1 - 2]["unidade"], "U1")
        self.assertEqual(encontros[a1 + 1]["unidade"], "U2")
        self.assertEqual(encontros[-1]["tipo"], "Reserva")
        self.assertEqual([p["avaliacao"] for p in prazos], ["A4", "A5"])

    def test_data_fixa(self):
        datas, _ = self.datas()
        alvo = date(2027, 3, 8)
        encontros, _, avisos = C.gerar(self.plano, datas, 2, {"A1": alvo}, revisao=True)
        e = {x["data"]: x for x in encontros}
        self.assertEqual(e["2027-03-08"]["avaliacao"], "A1")
        self.assertEqual(e["2027-03-03"]["tipo"], "Revisão")
        self.assertTrue(any("antes do fim" in a for a in avisos))
        self.assertEqual(len(encontros), len(datas))

    def test_erros(self):
        datas, _ = self.datas()
        with self.assertRaises(C.ErroCronograma):
            C.gerar(self.plano, datas[:6], 2)
        with self.assertRaises(C.ErroCronograma):
            C.gerar(self.plano, datas, 2, {"A1": date(2027, 3, 9)})
        with self.assertRaises(C.ErroCronograma):
            C.gerar({"disciplina": {}}, datas, 2)

    def test_avisa_topico_amplo(self):
        datas, _ = self.datas()
        self.plano["unidades"][1]["topicos"] = ["Tudo"]
        self.assertTrue(any("Desdobre" in a for a in C.gerar(self.plano, datas, 2)[2]))

    def test_reparticao(self):
        for vagas in range(4, 60):
            for pesos in ([12, 18, 16, 14], [1, 1, 1, 57], [15, 15, 15, 15]):
                r = C.repartir(vagas, pesos)
                self.assertEqual(sum(r), vagas)
                self.assertGreaterEqual(min(r), 1)
        self.assertEqual(C.repartir(30, [12, 18, 16, 14]), [6, 9, 8, 7])

    def test_conteudos_nao_perde_topico(self):
        for t in range(1, 9):
            for n in range(1, 9):
                topicos = [f"T{i}" for i in range(t)]
                saida = C.conteudos(topicos, n)
                self.assertEqual(len(saida), n)
                for x in topicos:
                    self.assertTrue(any(x in s for s in saida))


class Bibliografia(unittest.TestCase):
    livro = {"grupo": "basica", "tipo": "livro", "autores": ["SILVA, Ana"], "titulo": "Obra de Teste",
             "subtitulo": "um guia", "edicao": 2, "local": "Recife", "editora": "Exemplo", "ano": 2024,
             "isbn": "978-0-13-235088-4"}

    def resposta(self, titulo, autores):
        return lambda url: {"title": titulo, "subtitle": None, "authors": autores}

    def test_isbn(self):
        self.assertTrue(B.isbn_valido("978-0-13-235088-4"))
        self.assertTrue(B.isbn_valido("0-13-235088-2"))
        self.assertFalse(B.isbn_valido("978-0-13-235088-5"))
        self.assertEqual(B.isbn13("0-13-235088-2"), "9780132350884")

    def test_situacoes(self):
        self.assertEqual(B.verificar(self.livro, buscar=self.resposta("Obra de teste: um guia", ["Ana Silva"]))[0], "CONFIRMADA")
        self.assertEqual(B.verificar(self.livro, buscar=self.resposta("Culinária regional", ["Ana Silva"]))[0], "DIVERGENTE")
        self.assertEqual(B.verificar(self.livro, buscar=self.resposta("Obra de teste", ["João Souza"]))[0], "DIVERGENTE")
        self.assertEqual(B.verificar(self.livro, buscar=lambda u: None)[0], "VERIFICAR")
        self.assertEqual(B.verificar({**self.livro, "isbn": ""})[0], "VERIFICAR")
        self.assertEqual(B.verificar({**self.livro, "isbn": "9780132350885"})[0], "DIVERGENTE")

        self.assertEqual(B.verificar(self.livro, buscar=self.resposta("Obra de teste", []))[0], "VERIFICAR")

        def uma_base_adulterada(url):
            if "brasilapi" in url:
                return {"title": "Cupom de desconto", "authors": ["Spam"]}
            return {"items": [{"volumeInfo": {"title": "Obra de Teste", "authors": ["Ana Silva"]}}]}
        self.assertEqual(B.verificar(self.livro, buscar=uma_base_adulterada), ("CONFIRMADA", "Google Books"))

        def falha(url):
            raise OSError("fora do ar")
        self.assertIn("Sem resposta", B.verificar(self.livro, buscar=falha)[1])

    def test_abnt(self):
        self.assertEqual(B.abnt(self.livro),
                         "SILVA, Ana. **Obra de Teste**: um guia. 2. ed. Recife: Exemplo, 2024. ISBN 9780132350884.")
        artigo = {"tipo": "artigo", "autores": ["SILVA, A."], "titulo": "Um artigo", "periodico": "Revista X",
                  "volume": "3", "paginas": "1-9", "ano": 2020, "doi": "https://doi.org/10.1/x",
                  "url": "https://exemplo.org", "acesso": "2027-03-05"}
        self.assertEqual(B.abnt(artigo),
                         "SILVA, A. Um artigo. **Revista X**, [S. l.], v. 3, p. 1-9, 2020. DOI: 10.1/x. "
                         "Disponível em: https://exemplo.org. Acesso em: 5 mar. 2027.")

    def test_periodico(self):
        r = {"grupo": "basica", "tipo": "periodico", "titulo": "Revista de Teste", "local": "Recife",
             "editora": "Exemplo", "ano": 1991, "issn": "1793-6403", "url": "https://exemplo.org",
             "acesso": "2027-03-05"}
        self.assertEqual(B.abnt(r), "REVISTA DE TESTE. Recife: Exemplo, 1991-. ISSN 1793-6403. "
                                    "Disponível em: https://exemplo.org. Acesso em: 5 mar. 2027.")
        self.assertEqual(B.verificar(r, buscar=lambda u: {"message": {"title": "Revista de Teste"}})[0], "CONFIRMADA")
        self.assertEqual(B.verificar(r, buscar=lambda u: {"message": {"title": "Outra"}})[0], "DIVERGENTE")
        self.assertEqual(B.verificar({**r, "issn": "1793-6404"})[0], "DIVERGENTE")

    def test_relatorio_segue_o_modelo(self):
        ref = {**self.livro, "suporte": "eletronico", "justificativa": "Cobre a unidade 1."}
        texto = B.relatorio([ref], [("CONFIRMADA", "x", "Não verificado")])
        for trecho in ("## Bibliografia Básica", "E-book. ISBN 9780132350884.", "LIVRO ELETRÔNICO",
                       "**Justificativa da Bibliografia**\n\nCobre a unidade 1."):
            self.assertIn(trecho, texto)
        self.assertEqual(B.rotulo(self.livro, "Sim (ISBN)"), "CONSTA NO ACERVO")

    def test_acervo(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "c.csv"
            f.write_text("Título;ISBN\nObra de teste;0-13-235088-2\nOutra obra;\n", encoding="utf-8-sig")
            c = B.ler_catalogo(f)
        self.assertEqual(B.no_acervo(self.livro, c), "Sim (ISBN)")
        self.assertEqual(B.no_acervo({"titulo": "Outra Obra"}, c), "Provável (título)")
        self.assertEqual(B.no_acervo({"titulo": "Ausente"}, c), "Não encontrado")
        self.assertEqual(B.no_acervo(self.livro, None), "Não verificado")


class Pacotes(unittest.TestCase):
    def test_gemini_sem_codigo(self):
        subprocess.run([sys.executable, RAIZ / "tools" / "build.py"], check=True, capture_output=True)
        zips = sorted((RAIZ / "dist" / "zip").glob("gemini-*.zip"))
        self.assertEqual(len(zips), len(list((RAIZ / "skills").iterdir())))
        for caminho in zips:
            with zipfile.ZipFile(caminho) as z:
                self.assertTrue(all(n.endswith(".md") for n in z.namelist()), z.namelist())
                for nome in z.namelist():
                    self.assertNotRegex(z.read(nome).decode().lower(), r"python|scripts/|\.py\b")


class Instalador(unittest.TestCase):
    def rodar(self, *args):
        return subprocess.run([sys.executable, RAIZ / "install.py", *args], capture_output=True, text=True)

    def test_instala_e_nao_sobrescreve(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(self.rodar("--destino", d).returncode, 0)
            alvo = Path(d) / "canvas-ava-cronograma" / "SKILL.md"
            alvo.write_text("editado")
            self.assertIn("PULADA", self.rodar("--destino", d).stdout)
            self.assertEqual(alvo.read_text(), "editado")
            self.rodar("--destino", d, "--atualizar")
            self.assertNotEqual(alvo.read_text(), "editado")


if __name__ == "__main__":
    unittest.main()
