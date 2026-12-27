# Como usar e alterar o modelo do plano

## Qual modelo vale
Use o primeiro que existir e diga ao usuário qual foi:
1. o que ele enviou ou alterou nesta conversa;
2. `modelo-plano.md` nos arquivos do projeto ou na pasta de trabalho;
3. `~/.canvas-ava/modelo-plano.md`, em agentes locais;
4. o padrão, `assets/modelo-plano.md`.

## Regras de preenchimento
- `{{campo}}`: substitua. Se o dado não existir, escreva `[PREENCHER]`.
- Texto comum: copie sem reescrever.
- `<!-- comentário -->`: siga a orientação e não a inclua no plano.
- Linha de lista com campo: repita quantas vezes for preciso.
- Seção desconhecida: preencha se o conteúdo sair da ementa ou dos dados do usuário. Caso contrário, `[PREENCHER]`.
- Não acrescente seções que o modelo não tem.

## Quando o usuário envia um arquivo próprio
Aceite Word, PDF, texto ou um plano antigo já preenchido.
1. Extraia títulos, ordem, tabelas e textos institucionais.
2. Troque os dados da disciplina antiga por `{{campo}}`. Não leve conteúdo dela para a nova.
3. Mostre a lista de seções, separando **texto fixo** e **campos preenchidos**, e peça confirmação.
4. Aponte erros do original em vez de copiá-los: pontos que não somam, rótulos repetidos, trechos de outra disciplina.
5. Remova nomes de pessoas do modelo.

## Quando o usuário pede uma mudança
Exemplos: "tire a seção Observações", "a nota mínima é 70", "inclua uma seção sobre uso de IA".
1. Altere só o que foi pedido.
2. Mostre o que mudou.
3. Se mudarem pontos, nota mínima ou reavaliação, confira se as regras continuam coerentes entre si.
4. Entregue o arquivo completo `modelo-plano.md` e explique como guardá-lo.

## Como guardar
Nunca edite o arquivo dentro da skill: a próxima atualização o apagaria.

| Onde | Como tornar permanente |
|---|---|
| Claude | adicionar `modelo-plano.md` aos arquivos de um Projeto e conversar dentro dele |
| Gemini e ChatGPT | guardar o arquivo e anexá-lo ao pedir um plano |
| Microsoft 365 Copilot | quem criou o agente troca `modelo-plano.txt` no conhecimento dele |
| Agente local | salvar na pasta de trabalho ou em `~/.canvas-ava/modelo-plano.md` |

Só diga que o modelo foi salvo se você gravou o arquivo de fato.
