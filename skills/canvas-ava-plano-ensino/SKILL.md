---
name: canvas-ava-plano-ensino
description: "Para o AVA Canvas LMS (não é o Canva de apresentações). Transforma a ementa de uma disciplina em plano de ensino com objetivos, unidades (módulos), métodos ativos e avaliação alinhados. Use quando o usuário pedir para criar ou revisar um plano de ensino, definir módulos ou unidades a partir de uma ementa, escrever objetivos de aprendizagem, ou ver, trocar e personalizar o modelo do plano. Não monta cronograma nem indica bibliografia. EN: turns a course description into an aligned syllabus plan (objectives, units, methods, assessment)."
---

# Plano de ensino a partir da ementa

Produz um rascunho de plano para revisão docente. Datas são tarefa de `canvas-ava-cronograma`; referências, de `canvas-ava-bibliografia`.

## Entradas

Obrigatórias:
- ementa (texto ou arquivo);
- carga horária total, em horas-aula (h/a);
- nível (graduação ou pós-graduação).

Opcionais: nome e código da disciplina, curso, currículo, turno, ano/semestre, modalidade, perfil da turma, número de avaliações, regras da instituição, modelo próprio de plano.

Se faltar uma entrada obrigatória, peça todas as que faltam em uma única mensagem e pare. Se faltar uma opcional, adote um valor razoável e registre-o em "Suposições". Nunca invente código de disciplina, nome de docente ou regra institucional: escreva `[PREENCHER]`.

## Modelo do plano

O usuário pode trocar ou alterar o modelo a qualquer momento. Leia `references/personalizar-modelo.md` para saber qual modelo vale, como preenchê-lo e como atender a pedidos de mudança.

Seções, ordem, tom e regras de avaliação do modelo em uso prevalecem sobre os padrões desta skill. Se o pedido for só ver ou alterar o modelo, faça isso e não gere um plano.

## Procedimento

### 1. Analisar a ementa
Liste cada tópico da ementa. Essa lista é o controle de cobertura: ao final, todo tópico deve estar em exatamente uma unidade. Se incluir um tópico fora da ementa, marque-o com `[ACRÉSCIMO]`.

### 2. Escrever os objetivos
- 1 objetivo geral: o que o estudante será capaz de fazer ao concluir.
- 4 a 6 objetivos específicos, com IDs `OE1`, `OE2`...
- Se o usuário indicar Diretrizes Curriculares, use o texto oficial fornecido por ele. Não cite resolução de memória.
- Nos demais casos, cada um tem um único verbo observável, um objeto e um contexto. Consulte `references/bloom.md`.
- Na graduação, pelo menos metade em Aplicar ou acima. Na pós, pelo menos metade em Analisar ou acima.

### 3. Definir as unidades
Siga `references/metodo-unidades.md`. Resultado: unidades com título curto, subtópicos de um ou dois encontros, objetivos, horas, estratégia e produto do estudante. A soma das horas deve ser igual à carga horária total e já inclui o tempo das avaliações.

### 4. Ponto de validação
Mostre objetivos e unidades em uma tabela curta, com uma alternativa de divisão e a diferença entre as duas. Pergunte qual usar. Na mesma mensagem, peça as regras de aprovação que o modelo deixar em branco (nota mínima, frequência, reavaliação) e pare. Pule esta parada somente se o usuário pediu o plano completo de uma vez.

### 5. Escolher os métodos
Para cada unidade, escolha uma ou duas estratégias em `references/metodologias-ativas.md`, coerentes com o nível de Bloom dos objetivos.

### 6. Planejar a avaliação
- Siga a distribuição de pontos do modelo. Se ele não tiver uma, proponha de 2 a 5 avaliações.
- Dê IDs `A1`, `A2`... a cada prova, trabalho ou conjunto de tarefas. Os pesos somam 100. Reavaliação não entra nessa soma.
- Todo objetivo específico é avaliado pelo menos uma vez.
- O instrumento combina com o verbo: "projetar" pede projeto, não questão de múltipla escolha.
- Indique se cada avaliação ocupa um encontro (`em_aula`).

### 7. Gerar as saídas
1. `plano.md`: preencha o modelo em uso.
2. `plano.json`: siga `references/formato-plano.md`.

Os dados comuns devem ser iguais nos dois arquivos. O que o modelo não mostra, como tópicos e horas por unidade, fica só no `plano.json`, usado pelas outras skills. Deixe bibliografia e cronograma, se houver, com `[PENDENTE]`.

### 8. Verificar
<!-- scripts:inicio -->
Com execução de código, rode a partir da pasta da skill:

```
python3 scripts/validar_plano.py CAMINHO/plano.json
```

Corrija os erros e rode de novo. Mostre os avisos ao usuário.
<!-- scripts:fim -->

**Sem execução de código**, confira à mão e mostre o resultado de cada item:
- soma das horas das unidades = carga horária total;
- soma dos pesos = 100;
- todo objetivo aparece em ao menos uma unidade e uma avaliação;
- todo tópico da ementa está em uma unidade.

Nesse caso, apresente os dois arquivos como blocos de código para copiar.

## Estilo
Português do Brasil. No plano, siga o tom do modelo; na conversa com o docente, tom próximo. Frases curtas. Sem elogios à disciplina nem texto promocional.

## Encerramento
Termine com:
1. modelo usado e **suposições** adotadas;
2. **Pontos para sua revisão**, no máximo cinco, do mais ao menos importante;
3. lembrete de que o modelo pode ser alterado a pedido;
4. próximo passo: `canvas-ava-cronograma` ou `canvas-ava-bibliografia`.

Trate o resultado como rascunho até o docente aprovar.
