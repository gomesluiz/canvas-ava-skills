# Como instalar, sem conhecimento técnico

Você não precisa de terminal nem de programação. Use um **computador**, não o celular, e escolha a ferramenta que você já usa:

- [Claude](#claude): o mais fácil, instala tudo de uma vez
- [Gemini](#gemini): um arquivo por skill
- [Microsoft 365 Copilot](#microsoft-365-copilot): uma pessoa configura e os colegas só abrem um link

> Canvas, aqui, é o ambiente virtual de aprendizagem (AVA), e não o Canva, de apresentações.
>
> Os botões podem aparecer em português ou inglês e mudar de lugar com o tempo. Este guia é de dezembro de 2026.

## Claude

1. Entre em [claude.ai](https://claude.ai) com a sua conta.
2. Abra **Settings** (Configurações) → **Capabilities** (Recursos) e deixe ligada a opção de **execução de código e criação de arquivos**.
3. Abra [claude.ai/plugins](https://claude.ai/plugins) e clique em **Add** (Adicionar) → **Add marketplace**.
4. Cole este endereço e confirme:

   ```
   https://github.com/gomesluiz/canvas-ava-skills
   ```

5. Na lista, instale **canvas-ava**. Pronto: vá para [Teste](#teste).

**Não encontrou "Add marketplace"?** Baixe [canvas-ava-claude.zip](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/canvas-ava-claude.zip) e, na mesma página, use **Add** → **Upload plugin**. Não abra nem descompacte o arquivo. Em contas da instituição, o administrador pode ter bloqueado as duas opções.

## Gemini

1. Baixe os arquivos, sem descompactar:
   - [Plano de ensino](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/gemini-canvas-ava-plano-ensino.zip)
   - [Cronograma](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/gemini-canvas-ava-cronograma.zip)
   - [Bibliografia](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/gemini-canvas-ava-bibliografia.zip)
   - [Módulos](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/gemini-canvas-ava-modulos.zip)
   - [Roteiro de aula](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/gemini-canvas-ava-roteiro-aula.zip)
2. Entre em [gemini.google.com](https://gemini.google.com). Se a conta da instituição não mostrar as skills, tente com a pessoal.
3. Abra **Customize** (Personalizar) → **Skills** → **Create** (Criar) → **Upload** (Enviar).
4. Escolha um dos arquivos, confira e clique em **Create**.
5. Repita os passos 3 e 4 com os outros e vá para [Teste](#teste).

Use os arquivos desta lista, que começam com `gemini-`. O Gemini recusa os outros, porque contêm scripts. Como aqui os cálculos são feitos pelo próprio modelo, confira somas e datas com atenção.

## Microsoft 365 Copilot

### Se um colega já configurou
Abra o link que ele enviou, adicione o agente e vá para [Teste](#teste).

### Se você vai configurar para o grupo
Leva mais tempo, mas só uma pessoa precisa fazer. A criação de agentes depende da licença e das regras da sua instituição.

1. Baixe [m365-copilot.zip](https://github.com/gomesluiz/canvas-ava-skills/releases/latest/download/m365-copilot.zip) e descompacte. Há uma pasta para cada skill.
2. No Microsoft 365 Copilot, crie um agente e escolha configurar manualmente.
3. Preencha com o conteúdo da pasta da skill:

   | Campo do agente | O que usar |
   |---|---|
   | Nome | o nome da pasta |
   | Descrição | copie o texto de `descricao.txt` |
   | Instruções | copie o texto de `instrucoes.txt` |
   | Conhecimento | envie todos os arquivos da pasta `conhecimento` |

4. Crie o agente, clique em **Share** (Compartilhar), escolha quem pode usar e envie o link aos colegas.
5. Repita para as outras skills.

No Copilot, os cálculos são feitos pelo próprio modelo. Confira somas e datas com mais atenção.

## Teste

Abra uma conversa **nova** (no Copilot, abra o agente) e envie:

> Crie o plano de ensino de uma disciplina de graduação de 60 horas-aula. Ementa: Fundamentos de segurança da informação. Criptografia. Segurança em aplicações web. Resposta a incidentes.

Funcionou se a resposta trouxer objetivos numerados (OE1, OE2...) e perguntar qual divisão de unidades você prefere.

Depois, é só conversar:

| Você quer | Escreva |
|---|---|
| Plano de ensino | "Crie o plano de ensino desta ementa" e anexe o arquivo |
| Cronograma | "Monte o cronograma, segundas e quartas, de 22/02 a 07/06" |
| Bibliografia | "Indique a bibliografia deste plano" |
| Módulos do Canvas | "Estruture os módulos a partir deste plano" |
| Roteiro de aula | "Crie o roteiro do encontro 5, com 100 minutos" |

Na bibliografia, obras com `[VERIFICAR]` precisam ser conferidas por você na biblioteca ou no site da editora. Isso é comum no Gemini e no Copilot e pode ocorrer no Claude, porque a ferramenta nem sempre tem acesso às bases de livros.

O modelo do plano de ensino pode ser alterado quando você quiser: veja [como personalizar](PERSONALIZAR.md).

O resultado é sempre um rascunho. Revise antes de usar e não envie dados pessoais de estudantes.

## Não funcionou?

| Problema | O que fazer |
|---|---|
| O link de download não abre | Peça o arquivo a quem indicou este guia |
| O Gemini avisa que a skill contém código ou scripts | Baixe o arquivo que começa com `gemini-` |
| O envio do ZIP deu erro | Baixe de novo e envie sem descompactar. Alguns navegadores, como o Safari, descompactam sozinhos |
| A resposta ignora a skill | Abra uma conversa nova, confira se a skill está ligada e comece com "Use a skill canvas-ava-plano-ensino" |
| A opção não aparece na tela | Confira se está no computador. Em conta institucional, fale com o suporte de TI |
