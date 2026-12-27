# Formato de `plano.json`

Contrato de dados entre as skills da suíte. Codificação UTF-8.

```json
{
  "versao_formato": "1.0",
  "disciplina": {
    "nome": "Nome da disciplina",
    "codigo": "[PREENCHER]",
    "curso": "Nome do curso",
    "nivel": "graduacao",
    "modalidade": "presencial",
    "carga_horaria": 60,
    "periodo": "2027/1"
  },
  "ementa": "Texto original da ementa.",
  "objetivo_geral": "Projetar...",
  "objetivos_especificos": [
    {"id": "OE1", "texto": "Explicar...", "bloom": "entender"}
  ],
  "unidades": [
    {
      "id": "U1",
      "titulo": "Título da unidade",
      "topicos": ["Tópico 1", "Tópico 2"],
      "objetivos": ["OE1"],
      "carga_horaria": 12,
      "estrategias": ["Estudo de caso"],
      "produto": "Parecer de uma página"
    }
  ],
  "avaliacoes": [
    {
      "id": "A1",
      "titulo": "Prova 1",
      "instrumento": "Prova escrita",
      "peso": 40,
      "em_aula": true,
      "objetivos": ["OE1"],
      "unidades": ["U1"]
    }
  ]
}
```

## Regras
- `nivel`: `graduacao` ou `pos-graduacao`.
- `bloom`: `lembrar`, `entender`, `aplicar`, `analisar`, `avaliar` ou `criar`.
- `topicos`: subtópicos de um ou dois encontros cada, na ordem de ensino.
- As unidades ficam na ordem em que serão ensinadas.
- A soma de `unidades[].carga_horaria` é igual a `disciplina.carga_horaria`.
- A soma de `avaliacoes[].peso` é 100.
- `em_aula: true` significa que a avaliação ocupa um encontro inteiro. Com `false`, ela é entrega com prazo.
- Todo ID citado em `objetivos` ou `unidades` precisa existir.
