---
name: canvas-ava-cronograma
description: "Para o AVA Canvas LMS (não é o Canva de apresentações). Distribui as unidades e as avaliações de uma disciplina em um calendário de encontros, pulando feriados e recessos. Use quando o usuário pedir para montar ou refazer o cronograma de aulas e provas, encaixar unidades no semestre ou ajustar datas para um novo período. Exige unidades já definidas. EN: schedules course units and exams across class dates, skipping holidays."
---

# Cronograma de aulas e avaliações

Recebe unidades prontas e devolve um calendário. Não altera objetivos, unidades nem pesos: se algo não couber, informe e deixe o docente decidir.

## Entradas

Obrigatórias:
- `plano.json` (veja `references/formato-plano.md`) ou uma lista de unidades com horas e avaliações;
- data de início e de fim do período;
- dias da semana das aulas;
- duração de cada encontro, **na mesma unidade da carga horária** (horas-aula, no `plano.json`).

Opcionais: data da reavaliação, feriados locais, recessos, datas fixas de prova, encontros de reserva, aulas de revisão.

Peça as obrigatórias que faltarem em uma única mensagem. Pergunte também por feriados municipais, estaduais e recesso acadêmico, pois eles não são calculados. Nunca suponha as datas do período letivo.

Se o usuário não tiver `plano.json`, monte um arquivo mínimo com `disciplina.nome`, `disciplina.carga_horaria`, `unidades` e `avaliacoes`, e confirme os dados com ele.

<!-- scripts:inicio -->
## Procedimento com execução de código

1. Rode, a partir da pasta da skill:

```
python3 scripts/gerar_cronograma.py CAMINHO/plano.json \
  --inicio 2027-02-22 --fim 2027-07-03 --dias seg,qua --horas 2 \
  --saida CAMINHO/saida
```

| Opção | Efeito |
|---|---|
| `--sem-aula 2027-03-19,2027-04-05:2027-04-09` | exclui datas ou intervalos |
| `--fixar A1=2027-04-14` | fixa a data de uma avaliação em aula (repita para outras) |
| `--revisao` | reserva o encontro anterior a cada avaliação em aula |
| `--reserva 1` | encontros livres no final, para reposição ou reavaliação (padrão: 1) |
| `--manter-facultativos` | dá aula no Carnaval, na Quarta de Cinzas e em Corpus Christi |

2. O script pula os feriados nacionais e cria `cronograma.md`, `cronograma.csv` e `cronograma.json`.
3. Se houver `ERRO`, explique a causa e ofereça opções: juntar conteúdo, reduzir reserva, tirar revisão ou ampliar o período. Não escolha sozinho.
4. Mostre todos os `AVISO` ao usuário. Se faltarem tópicos para as aulas de uma unidade, sugira um desdobramento, atualize o `plano.json` após a aprovação e rode de novo.

<!-- scripts:fim -->
## Procedimento sem execução de código

1. Liste, numeradas, todas as datas de aula do período. Confira o dia da semana de cada uma.
2. Remova feriados nacionais, datas informadas e, salvo pedido contrário, Carnaval, Quarta de Cinzas e Corpus Christi.
3. Separe um encontro por avaliação em aula e um de reserva no final.
4. Distribua os demais proporcionalmente às horas das unidades, com no mínimo um por unidade. Confira se a soma fecha.
5. Coloque cada avaliação logo após a última unidade que ela cobre.
6. Avise que as datas foram calculadas sem script e precisam de conferência com o calendário acadêmico.

## Saída

Tabela com encontro, data, dia, tipo, unidade, conteúdo e objetivos. Tipos: Aula, Revisão, Avaliação, Reserva. Entregas fora de aula aparecem em uma tabela de prazos.

<!-- scripts:inicio -->
Não reescreva as datas à mão depois de gerar: mude as opções e rode de novo.
<!-- scripts:fim -->

## Verificação pedagógica

Aponte, sem corrigir por conta própria:
- duas avaliações em encontros seguidos;
- avaliação antes do fim das unidades que ela cobre;
- primeira avaliação somente depois da metade do período;
- diferença entre horas previstas e horas em calendário.

## Encerramento

Termine com:
1. total de encontros e horas, comparado com a carga horária;
2. datas removidas e o motivo;
3. **Pontos para sua revisão**, no máximo cinco;
4. se o `plano.md` tiver uma seção de cronograma, oferta de copiar a tabela para ela. Se não tiver, o cronograma fica como documento separado.

Escreva em português do Brasil, com datas em DD/MM/AAAA. Trate o resultado como rascunho até o docente aprovar.
