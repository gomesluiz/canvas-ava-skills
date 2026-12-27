# Formato de `modulos.json`

Contrato entre `canvas-ava-modulos` e as skills que criam ou enviam o conteúdo. Codificação UTF-8.

```json
{
  "versao_formato": "1.0",
  "disciplina": "Nome da disciplina",
  "modulos": [
    {
      "id": "M1",
      "titulo": "Unidade 1: Título da unidade",
      "unidade": "U1",
      "objetivos": ["OE1"],
      "liberar_em": "2027-02-22",
      "pre_requisitos": [],
      "itens": [
        {
          "id": "M1-01",
          "tipo": "pagina",
          "titulo": "Comece por aqui: o que você vai aprender",
          "descricao": "Objetivos, percurso e prazos da unidade.",
          "requisito": "ver"
        },
        {
          "id": "M1-02",
          "tipo": "tarefa",
          "titulo": "Parecer técnico",
          "descricao": "Análise de um caso em até uma página.",
          "requisito": "enviar",
          "avaliacao": "A2",
          "pontos": 10,
          "prazo": "2027-03-10"
        }
      ]
    }
  ]
}
```

## Regras
- `tipo`: `cabecalho`, `pagina`, `arquivo`, `link`, `forum`, `tarefa` ou `quiz`.
- `requisito`, conforme o tipo; omita se o item não for obrigatório:

| Valor | Aceito em |
|---|---|
| `ver` | todos, menos `cabecalho` |
| `marcar_feito` | `pagina`, `tarefa` |
| `contribuir` | `pagina`, `forum` |
| `enviar` | `tarefa`, `quiz` |
| `nota_minima` | `tarefa`, `quiz`; exige também `nota_minima` com o valor |

- `pre_requisitos`: só IDs de módulos anteriores.
- `avaliacao`: ID da avaliação no `plano.json`. A soma dos `pontos` dos itens de uma avaliação é igual ao peso dela.
- `liberar_em` e `prazo`: AAAA-MM-DD. Omita quando não houver data confirmada.
- Link só com endereço fornecido ou consultado, no campo `url`.
