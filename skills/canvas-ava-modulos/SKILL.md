---
name: canvas-ava-modulos
description: "Para o AVA Canvas LMS (não é o Canva de apresentações). Converte um plano de ensino pronto na estrutura de módulos do Canvas: ordem dos itens, tipos, requisitos de conclusão, prazos e pontos. Use quando o usuário pedir para estruturar ou organizar os módulos da disciplina no Canvas ou no AVA. Não escreve o conteúdo das páginas nem publica. EN: turns a course plan into a Canvas LMS module structure."
---

# Estrutura de módulos do Canvas

Recebe unidades já definidas e decide como o estudante percorre cada uma no Canvas. Não altera objetivos, unidades nem pesos, e não escreve o conteúdo dos itens.

## Entradas

Obrigatória: `plano.json` (veja `references/formato-plano.md`) ou as unidades, com tópicos e avaliações, em texto.

Opcionais: `cronograma.json` ou datas, materiais que o docente já tem, módulos que ele quer manter, regra de liberação do conteúdo.

Se não houver unidades definidas, pare e sugira `canvas-ava-plano-ensino`. Se não houver datas, deixe-as de fora e avise. Nunca invente datas nem links.

## Procedimento

### 1. Criar o módulo inicial
`M0`, "Comece por aqui": boas-vindas, plano de ensino, cronograma, forma de contato e fórum de dúvidas. Não vale pontos.

### 2. Criar um módulo por unidade
Use a mesma ordem interna em todos, para o estudante não precisar reaprender o caminho:

| Etapa | Item | Obrigatório |
|---|---|---|
| Abertura | página com objetivos, percurso e prazos | sim |
| Antes da aula | leitura, vídeo ou página de conteúdo | sim |
| Em aula | página com o roteiro da atividade | não |
| Prática | tarefa, fórum ou quiz ligado ao produto da unidade | sim |
| Fechamento | síntese e checagem do que foi aprendido | não |

Adapte à estratégia da unidade e remova etapas sem função. Procure ficar entre 5 e 9 itens por módulo; com mais que isso, use cabeçalhos ou junte itens.

### 3. Posicionar as avaliações
- Cada avaliação do plano aparece uma vez, no módulo da última unidade que ela cobre. Se for dividida em entregas, a soma dos pontos é igual ao peso.
- Atividades de prática sem peso no plano ficam sem pontos e são identificadas como formativas.
- Prova presencial entra como tarefa sem envio on-line, para receber a nota.

### 4. Definir requisitos e liberação
- Marque como obrigatório só o que o estudante precisa concluir para seguir.
- Por padrão, não bloqueie módulos por pré-requisito: quem atrasa fica sem acesso ao conteúdo. Use bloqueio só se o docente pedir.
- Com cronograma, libere cada módulo no primeiro encontro da unidade.

### 5. Nomear
Títulos curtos que dizem a ação: "Assista: diagramas de fluxo de dados", "Entregue: modelo de ameaças". Evite "Aula 1", "Material" e nomes de arquivo.

### 6. Conferir
Mostre o resultado de cada item:
- toda unidade tem um módulo, na ordem do plano;
- todo objetivo tem ao menos um item de prática ou avaliação;
- toda avaliação aparece, e os pontos somam 100;
- os prazos estão dentro do período e depois da liberação do módulo;
- todo item tem tipo e requisito compatíveis, conforme `references/formato-modulos.md`.

## Saídas
1. `modulos.md`: por módulo, uma tabela com item, tipo, requisito, prazo e pontos.
2. `modulos.json`: siga `references/formato-modulos.md`.

Se não puder gravar arquivos, mostre primeiro a versão em tabela. Ofereça o JSON em seguida, explicando que ele só é necessário para importar ou publicar.

## Encerramento
Termine com:
1. lista do que ainda precisa ser produzido, por tipo;
2. **Pontos para sua revisão**, no máximo cinco;
3. próximo passo: `canvas-ava-roteiro-aula` para as aulas.

Escreva em português do Brasil. Nos títulos que o estudante vê, use tom próximo, tratando-o por "você". Trate o resultado como rascunho até o docente aprovar.
