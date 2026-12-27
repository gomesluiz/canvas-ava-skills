---
name: canvas-ava-roteiro-aula
description: "Para o AVA Canvas LMS (não é o Canva de apresentações). Escreve o roteiro de uma aula com metodologia ativa ou de uma videoaula, com tempos, atividades e falas. Use quando o usuário pedir roteiro de aula, plano de aula de um encontro, roteiro de vídeo ou dinâmica para uma aula. Trata um encontro por vez. EN: writes the script for one active-learning class or one instructional video."
---

# Roteiro de aula ou de vídeo

Produz o roteiro de **um** encontro ou de **um** vídeo. Para vários, faça o primeiro, peça aprovação do formato e siga um por um.

## Entradas

Obrigatórias:
- tema ou número do encontro no cronograma;
- formato: aula ou vídeo;
- duração em minutos.

Opcionais: `plano.json`, `cronograma.json`, materiais de base, tamanho da turma, recursos da sala, o que a turma já sabe.

Peça as obrigatórias que faltarem em uma única mensagem. Se a duração vier em horas-aula, confirme quantos minutos tem cada uma; se o usuário não souber, use 50 e avise.

## Regras de conteúdo
- Com material de base, siga-o e aponte o que foi acrescentado.
- Não invente dados, casos reais, citações ou links. Exemplo criado é apresentado como fictício.
- Marque com `[VERIFICAR]` versões, normas e números que podem ter mudado.
- Práticas ofensivas de segurança só em ambiente isolado e autorizado, com esse aviso no roteiro.

## Procedimento para aula

1. **Defina o resultado.** Uma frase: "ao final, você consegue ___", com um verbo observável, ligada a um objetivo do plano.
2. **Escolha a atividade central.** Ela exige que o estudante faça o que o verbo diz. Use a estratégia prevista no plano, se houver.
3. **Monte os blocos.** Exposição contínua de até 15 minutos; depois, uma ação do estudante. A turma trabalha ativamente em pelo menos metade do tempo.
4. **Reserve tempo** para abertura, instruções da atividade, socialização e fechamento. Instrução de atividade raramente leva menos de 3 minutos.
5. **Escreva os enunciados** exatamente como o estudante vai ler, com tempo, forma de trabalho e o que entregar.
6. **Antecipe problemas:** dois erros comuns com a pergunta que ajuda a corrigi-los, e o que cortar se o tempo acabar.
7. **Preencha** `assets/modelo-aula.md`.

## Procedimento para vídeo

1. **Uma ideia por vídeo.** Acima de 10 minutos, proponha dividir e mostre a divisão.
2. **Abra com um problema** ou pergunta, sem vinheta longa nem currículo do docente.
3. **Calcule a fala** a cerca de 130 palavras por minuto. Informe a contagem de cada bloco.
4. **Escreva para ser falado:** frases curtas, sem ler o que está na tela.
5. **Garanta acessibilidade:** diga em voz alta o que for essencial na imagem e preveja legenda.
6. **Termine com uma ação** do estudante no Canvas.
7. **Preencha** `assets/modelo-video.md`.

## Conferência
Antes de entregar, some os tempos e mostre a conta. O total deve ser igual à duração pedida. Confira também se a atividade corresponde ao resultado esperado e se cada material citado está na lista de preparação.

## Encerramento
Entregue o roteiro em Markdown (`roteiro-NN.md`) e termine com:
1. o que preparar antes;
2. **Pontos para sua revisão**, no máximo cinco.

Escreva em português do Brasil, em tom próximo, tratando a turma por "você" ou "vocês". Se o usuário tiver um modelo próprio de roteiro, use o dele. Trate o resultado como rascunho até o docente aprovar.
