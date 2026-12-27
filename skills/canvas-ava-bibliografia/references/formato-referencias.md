# Formato de `referencias.json`

Lista de obras em UTF-8. Deixe vazio (`""`) o que não foi confirmado.

```json
[
  {
    "grupo": "basica",
    "tipo": "livro",
    "autores": ["SOBRENOME, Nome"],
    "titulo": "Título",
    "subtitulo": "",
    "edicao": 2,
    "local": "Cidade",
    "editora": "Editora",
    "ano": 2024,
    "isbn": "",
    "suporte": "eletronico",
    "unidades": ["U1", "U2"],
    "justificativa": "Por que esta obra atende às unidades."
  },
  {
    "grupo": "complementar",
    "tipo": "artigo",
    "autores": ["SOBRENOME, Nome"],
    "titulo": "Título do artigo",
    "periodico": "Nome do Periódico",
    "local": "",
    "volume": "10",
    "numero": "2",
    "paginas": "15-30",
    "ano": 2024,
    "doi": "",
    "url": "",
    "acesso": "",
    "unidades": ["U3"],
    "justificativa": "Por que este artigo atende à unidade."
  }
]
```

- `grupo`: `basica` ou `complementar`.
- `tipo`: `livro`, `artigo` ou `periodico` (a revista inteira). Em `periodico`, use `titulo`, `local`, `editora`, `ano` (de início), `issn`, `url` e `acesso`, sem `autores`.
- `suporte`: em livros, `eletronico` ou `impresso`.
- `justificativa`: parágrafo de 3 a 5 frases.
- `acesso`: data da consulta em AAAA-MM-DD; use junto com `url`.

## Catálogo da biblioteca (CSV)
Precisa de uma coluna `titulo`. A coluna `isbn` é opcional e melhora a precisão. O separador pode ser vírgula ou ponto e vírgula.
