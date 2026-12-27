# Como mudar o modelo do plano de ensino

O modelo padrão tem: identificação, carga horária, ementa, objetivos, métodos didáticos, unidades, processo de avaliação, observações e bibliografias com justificativa. **Você pode mudar tudo, quando quiser, conversando.**

> Nota mínima, frequência e reavaliação vêm em branco, porque mudam de uma instituição para outra. Informe as suas na conversa ou grave-as no seu modelo, para não repetir a cada plano. A distribuição dos 100 pontos é um exemplo que você pode mudar.

## Jeito mais fácil: peça

| Você quer | Escreva |
|---|---|
| Ver o modelo atual | "Mostre o modelo de plano de ensino" |
| Tirar uma parte | "Tire a seção Observações do modelo" |
| Criar uma parte | "Inclua no modelo uma seção sobre uso de inteligência artificial" |
| Gravar suas regras | "No modelo, a nota mínima é 70 e a frequência mínima é 75%" |
| Usar o da sua instituição | Anexe o Word ou PDF e escreva "Use este arquivo como modelo" |

A IA mostra o que mudou e entrega um arquivo chamado `modelo-plano.md`. Guarde esse arquivo.

## Para valer sempre

- **Claude:** crie um Projeto, adicione o `modelo-plano.md` aos arquivos dele e converse dentro desse Projeto.
- **Gemini e ChatGPT:** anexe o `modelo-plano.md` quando pedir um plano.
- **Microsoft 365 Copilot:** quem criou o agente troca o arquivo `modelo-plano.txt` na área de conhecimento.
- **Linha de comando:** salve em `~/.canvas-ava/modelo-plano.md`, ou na pasta de trabalho para valer só ali.

Atualizar as skills não apaga o seu modelo, porque ele fica fora delas. Para voltar ao padrão, retire o seu arquivo ou peça "Use o modelo padrão".

## Se preferir editar o arquivo

Abra o `modelo-plano.md` no Bloco de Notas:

- `{{campo}}`: a IA preenche em cada disciplina;
- texto comum: sai igual em todos os planos;
- `<!-- texto -->`: orientação para a IA, que não aparece no plano.
