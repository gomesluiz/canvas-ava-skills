#!/usr/bin/env python3
"""Verifica referências (ISBN, ISSN, DOI, acervo) e formata em ABNT.

Só biblioteca padrão. Consulta BrasilAPI, Open Library, Google Books e Crossref,
enviando apenas o ISBN, o ISSN ou o DOI. Saída: 0 = gerado, 1 = entrada inválida.
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from difflib import SequenceMatcher

MESES = ["jan.", "fev.", "mar.", "abr.", "maio", "jun.",
         "jul.", "ago.", "set.", "out.", "nov.", "dez."]
TIPOS = ("livro", "artigo", "periodico")
META = {("basica", "livro"): 3, ("basica", "artigo ou periódico"): 1,
        ("complementar", "livro"): 4, ("complementar", "artigo ou periódico"): 1}


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto or "")).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", texto.lower()))


def isbn_limpo(isbn):
    return re.sub(r"[\s-]", "", str(isbn or "")).upper()


def isbn_valido(isbn):
    s = isbn_limpo(isbn)
    if re.fullmatch(r"\d{9}[\dX]", s):
        return sum((10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(s)) % 11 == 0
    if re.fullmatch(r"97[89]\d{10}", s):
        return sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(s)) % 10 == 0
    return False


def issn_valido(issn):
    s = isbn_limpo(issn)
    return bool(re.fullmatch(r"\d{7}[\dX]", s)) and sum(
        (8 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(s)) % 11 == 0


def isbn13(isbn):
    s = isbn_limpo(isbn)
    if len(s) != 10:
        return s
    s = "978" + s[:9]
    return s + str(-sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(s)) % 10)


def buscar_json(url):
    """Devolve o JSON, ou None se o registro não existe. Outras falhas viram OSError."""
    req = urllib.request.Request(url, headers={"User-Agent": "canvas-ava-skills/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code in (400, 404):  # a BrasilAPI responde 400 a ISBN fora da sua base
            return None
        raise OSError(f"HTTP {e.code}")
    except ValueError:
        raise OSError("resposta inválida")


def consultar_isbn(isbn, buscar=buscar_json):
    """Gera (fonte, registro); o registro é None se não existe e False se a fonte falhou."""

    def brasilapi():
        d = buscar(f"https://brasilapi.com.br/api/isbn/v1/{isbn}")
        return d and (d.get("title"), d.get("subtitle"), d.get("authors"))

    def openlibrary():
        chave = f"ISBN:{isbn}"
        d = (buscar("https://openlibrary.org/api/books?format=json&jscmd=data&bibkeys=" + chave)
             or {}).get(chave)
        return d and (d.get("title"), d.get("subtitle"), [a.get("name") for a in d.get("authors", [])])

    def google():
        d = buscar(f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}") or {}
        if not d.get("items"):
            return None
        v = d["items"][0].get("volumeInfo", {})
        return v.get("title"), v.get("subtitle"), v.get("authors")

    for nome, fonte in (("BrasilAPI", brasilapi), ("Open Library", openlibrary),
                        ("Google Books", google)):
        try:
            r = fonte()
        except OSError:
            yield nome, False
            continue
        yield nome, {"titulo": r[0], "subtitulo": r[1] or "", "autores": r[2] or []} if r and r[0] else None


def consultar_doi(doi, buscar=buscar_json):
    try:
        d = buscar("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/"))
    except OSError:
        yield "Crossref", False
        return
    m = (d or {}).get("message") or {}
    yield "Crossref", {
        "titulo": m["title"][0], "subtitulo": (m.get("subtitle") or [""])[0],
        "autores": [a.get("family") or a.get("name") or "" for a in m.get("author", [])],
    } if m.get("title") else None


def consultar_issn(issn, buscar=buscar_json):
    try:
        d = buscar(f"https://api.crossref.org/journals/{issn[:4]}-{issn[4:]}")
    except OSError:
        yield "Crossref", False
        return
    m = (d or {}).get("message") or {}
    yield "Crossref", {"titulo": m["title"], "subtitulo": "", "autores": []} if m.get("title") else None


def doi_limpo(doi):
    return re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", str(doi or "").strip(), flags=re.I)


def titulos_iguais(a, b):
    """Compara dois pares (título, subtítulo), aceitando subtítulo ausente em um deles."""
    a1, b1 = normalizar(a[0]), normalizar(b[0])
    a2, b2 = normalizar(f"{a[0]} {a[1]}"), normalizar(f"{b[0]} {b[1]}")
    if not a1 or not b1:
        return False
    return any(SequenceMatcher(None, x, y).ratio() >= 0.88
               for x in (a1, a2) for y in (b1, b2))


def titulo_abreviado(a, b):
    """Um título completo começa com o outro. Só vale como prova junto com o autor."""
    x, y = sorted((normalizar(f"{t} {s}").split() for t, s in (a, b)), key=len)
    return len(x) >= 2 and y[:len(x)] == x


def autor_confere(ref, registro):
    encontrados = set(normalizar(" ".join(map(str, registro["autores"]))).split())
    for autor in ref.get("autores", []):
        sobrenome = normalizar(autor.split(",")[0]).split()
        if sobrenome and sobrenome[-1] in encontrados:
            return True
    return False


def verificar(ref, offline=False, buscar=buscar_json):
    """Devolve (situação, detalhe)."""
    if ref["tipo"] == "livro":
        codigo = isbn_limpo(ref.get("isbn"))
        if not codigo:
            return "VERIFICAR", "Sem ISBN"
        if not isbn_valido(codigo):
            return "DIVERGENTE", "ISBN com dígito verificador inválido"
        consulta = consultar_isbn
    elif ref["tipo"] == "periodico":
        codigo = isbn_limpo(ref.get("issn"))
        if not codigo:
            return "VERIFICAR", "Sem ISSN"
        if not issn_valido(codigo):
            return "DIVERGENTE", "ISSN com dígito verificador inválido"
        consulta = consultar_issn
    else:
        codigo = doi_limpo(ref.get("doi"))
        if not codigo:
            return "VERIFICAR", "Sem DOI"
        consulta = consultar_doi
    if offline:
        return "VERIFICAR", "Consulta on-line não realizada"
    # Uma base pode ter registro errado ou adulterado: basta uma que confirme título e autor.
    falhas, divergencias, sem_autor = [], [], []
    for fonte, registro in consulta(codigo, buscar):
        if registro is False:
            falhas.append(fonte)
        if not registro:
            continue
        pares = ((ref["titulo"], ref.get("subtitulo", "")), (registro["titulo"], registro["subtitulo"]))
        iguais = titulos_iguais(*pares)
        if ref["tipo"] == "periodico" and iguais:
            return "CONFIRMADA", fonte
        if (iguais or titulo_abreviado(*pares)) and autor_confere(ref, registro):
            return "CONFIRMADA", fonte
        if iguais and not registro["autores"]:
            sem_autor.append(fonte)
        elif iguais:
            divergencias.append(f"{fonte} indica autoria de: " + ", ".join(map(str, registro["autores"])))
        else:
            divergencias.append(f"{fonte} indica: {registro['titulo']}")
    if sem_autor:
        return "VERIFICAR", f"Título confere em {', '.join(sem_autor)}, mas falta confirmar a autoria"
    if divergencias:
        if falhas:
            divergencias.append("sem resposta de " + ", ".join(falhas))
        return "DIVERGENTE", "; ".join(d[:150] for d in divergencias)
    if falhas:
        return "VERIFICAR", "Sem resposta de: " + ", ".join(falhas)
    return "VERIFICAR", "Código não encontrado nas bases"


def ler_catalogo(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        texto = f.read()
    primeira = texto.split("\n", 1)[0]
    sep = ";" if primeira.count(";") > primeira.count(",") else ","
    linhas = [{normalizar(k): v for k, v in linha.items() if k}
              for linha in csv.DictReader(texto.splitlines(), delimiter=sep)]
    if not linhas or "titulo" not in linhas[0]:
        raise ValueError("o catálogo precisa de uma coluna 'titulo' e de ao menos uma obra")
    return linhas


def no_acervo(ref, catalogo):
    if catalogo is None:
        return "Não verificado"
    alvo = isbn13(ref.get("isbn"))
    if alvo and any(isbn13(l.get("isbn")) == alvo for l in catalogo):
        return "Sim (ISBN)"
    par = (ref["titulo"], ref.get("subtitulo", ""))
    if any(titulos_iguais(par, (l.get("titulo"), "")) for l in catalogo):
        return "Provável (título)"
    return "Não encontrado"


def ponto(texto):
    return texto if texto.endswith((".", "?", "!")) else texto + "."


def rotulo(ref, acervo):
    if ref["tipo"] == "periodico":
        return "PERIÓDICO ON-LINE" if ref.get("url") else "PERIÓDICO"
    if ref["tipo"] == "artigo":
        return "ARTIGO"
    if ref.get("suporte") == "eletronico":
        return "LIVRO ELETRÔNICO"
    return "CONSTA NO ACERVO" if acervo.startswith("Sim") else "LIVRO"


def abnt(ref):
    autores = ref.get("autores") or []
    nomes = "; ".join(autores) if len(autores) <= 3 else f"{autores[0]} *et al.*"
    partes = [ponto(nomes)] if nomes else []
    ano = ref.get("ano") or "[s. d.]"
    titulo, sub = ref["titulo"], ref.get("subtitulo")
    if ref["tipo"] == "livro":
        partes.append(ponto(f"**{titulo}**" + (f": {sub}" if sub else "")))
        if str(ref.get("edicao") or "1") != "1":
            partes.append(f"{ref['edicao']}. ed.")
        partes.append(f"{ref.get('local') or '[S. l.]'}: {ref.get('editora') or '[s. n.]'}, {ano}.")
        if ref.get("suporte") == "eletronico":
            partes.append("E-book.")
        if ref.get("isbn"):
            partes.append(f"ISBN {isbn_limpo(ref['isbn'])}.")
    elif ref["tipo"] == "periodico":
        partes = [ponto(titulo.upper()),
                  f"{ref.get('local') or '[S. l.]'}: {ref.get('editora') or '[s. n.]'}, {ano}-."]
        if ref.get("issn"):
            partes.append(f"ISSN {ref['issn']}.")
    else:
        partes.append(ponto(titulo + (f": {sub}" if sub else "")))
        campos = [f"**{ref.get('periodico') or '[PERIÓDICO]'}**", ref.get("local") or "[S. l.]"]
        campos += [f"{r} {ref[c]}" for c, r in (("volume", "v."), ("numero", "n."), ("paginas", "p."))
                   if ref.get(c)]
        partes.append(", ".join(campos + [str(ano)]) + ".")
        if ref.get("doi"):
            partes.append(f"DOI: {doi_limpo(ref['doi'])}.")
    if ref.get("url"):
        partes.append(f"Disponível em: {ref['url']}.")
        if ref.get("acesso"):
            d = date.fromisoformat(ref["acesso"])
            partes.append(f"Acesso em: {d.day} {MESES[d.month - 1]} {d.year}.")
    return " ".join(partes)


def conferir(refs):
    if not isinstance(refs, list) or not refs:
        raise ValueError("o arquivo deve conter uma lista não vazia de obras")
    for i, r in enumerate(refs, 1):
        if not isinstance(r, dict) or not r.get("titulo"):
            raise ValueError(f"obra {i}: falta 'titulo'")
        if r.get("grupo") not in ("basica", "complementar") or r.get("tipo") not in TIPOS:
            raise ValueError(f"obra {i}: 'grupo' deve ser basica ou complementar, "
                             "e 'tipo', livro, artigo ou periodico")
        if not isinstance(r.get("autores", []), list):
            raise ValueError(f"obra {i}: 'autores' deve ser uma lista")
        if r.get("acesso"):
            date.fromisoformat(r["acesso"])


def relatorio(refs, resultados):
    itens = sorted(zip(refs, resultados),
                   key=lambda x: normalizar((x[0].get("autores") or [x[0]["titulo"]])[0]))
    linhas = ["# Bibliografia"]
    for grupo, titulo in (("basica", "Básica"), ("complementar", "Complementar")):
        linhas += ["", f"## Bibliografia {titulo}"]
        for ref, (situacao, _, acervo) in itens:
            if ref["grupo"] == grupo:
                marca = "" if situacao == "CONFIRMADA" else " `[VERIFICAR]`"
                linhas += ["", "**Descrição da Bibliografia**", "", abnt(ref) + marca, "",
                           rotulo(ref, acervo), "", "**Justificativa da Bibliografia**", "",
                           ref.get("justificativa") or "[PREENCHER]"]
    linhas += ["", "## Conferência (não copiar para o plano)", "",
               "| Obra | Unidades | Situação | Detalhe | Acervo |", "|---|---|---|---|---|"]
    for ref, (situacao, detalhe, acervo) in itens:
        campos = [ref["titulo"], ", ".join(ref.get("unidades", [])) or "-", situacao, detalhe,
                  acervo]
        linhas.append("| " + " | ".join(str(c).replace("|", "\\|") for c in campos) + " |")
    return "\n".join(linhas) + "\n"


def main():
    p = argparse.ArgumentParser(description="Verifica referências e formata em ABNT.")
    p.add_argument("referencias")
    p.add_argument("--catalogo", help="CSV da biblioteca com coluna 'titulo' e, se houver, 'isbn'")
    p.add_argument("--saida", default="bibliografia.md")
    p.add_argument("--offline", action="store_true")
    args = p.parse_args()
    try:
        with open(args.referencias, encoding="utf-8-sig") as f:
            refs = json.load(f)
        conferir(refs)
        catalogo = ler_catalogo(args.catalogo) if args.catalogo else None
        resultados = [(*verificar(r, args.offline), no_acervo(r, catalogo)) for r in refs]
        with open(args.saida, "w", encoding="utf-8") as f:
            f.write(relatorio(refs, resultados))
    except (OSError, ValueError) as e:
        print(f"ERRO: {e}")
        return 1
    for r, (situacao, detalhe, acervo) in zip(refs, resultados):
        print(f"{situacao}: {r['titulo']} ({detalhe}; acervo: {acervo})")
    for (grupo, tipo), meta in META.items():
        n = sum(r["grupo"] == grupo and (r["tipo"] == "livro") == (tipo == "livro") for r in refs)
        if n != meta:
            print(f"AVISO: {grupo}: {n} {tipo}; o padrão é {meta}.")
    print(f"OK: arquivo gerado em {args.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
