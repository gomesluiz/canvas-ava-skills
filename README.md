# canvas-ava-skills

Agent Skills em português para planejar disciplinas e produzir conteúdo para o Canvas LMS. [English version](README.en.md)

O prefixo `canvas-ava` indica o ambiente virtual de aprendizagem Canvas LMS, e não o Canva, de apresentações.

Cada skill resolve uma tarefa, funciona sozinha e entrega um **rascunho para revisão docente**.

## Skills disponíveis

| Skill | O que faz | Peça assim |
|---|---|---|
| [canvas-ava-plano-ensino](skills/canvas-ava-plano-ensino/SKILL.md) | Ementa → objetivos, unidades, métodos e avaliação | "Crie o plano de ensino desta ementa" |
| [canvas-ava-cronograma](skills/canvas-ava-cronograma/SKILL.md) | Unidades e provas → calendário sem feriados | "Monte o cronograma, segundas e quartas" |
| [canvas-ava-bibliografia](skills/canvas-ava-bibliografia/SKILL.md) | Indica e verifica obras, em ABNT | "Indique a bibliografia do plano" |

Fluxo sugerido: plano → cronograma → bibliografia. Veja um [exemplo de plano](examples/seguranca-aplicacoes/plano.md) com o [cronograma gerado](examples/seguranca-aplicacoes/cronograma.md).

**Próximas:** módulos, página HTML, roteiro de aula, página inicial, empacotamento (QTI e IMSCC), publicação via API, questões ENADE, rubrica e feedback.

## Instalação

### Agentes locais (Claude Code, Gemini CLI, Codex e outros)

Requer Python 3.10 ou superior, sem pacotes adicionais. Dentro da pasta do repositório:

```bash
python3 install.py                     # todas, em ~/.agents/skills
python3 install.py --destino claude    # Claude Code, em ~/.claude/skills
python3 install.py --destino gemini    # Gemini CLI, em ~/.gemini/skills
python3 install.py --destino /caminho  # outro agente
```

Para atualizar, rode `git pull` e repita o comando com `--atualizar`. Isso substitui a pasta de cada skill, inclusive suas edições. Use `--simular` para ver antes o que será feito.

### Claude, Gemini e ChatGPT na web

Baixe os ZIPs da página de *Releases* ou gere-os com `python3 tools/build.py` (pasta `dist/zip`). Os menus mudam com frequência; estes eram os caminhos em dezembro de 2026:

- **Claude** (inclui o plano gratuito): ative a execução de código em *Settings > Capabilities* e envie cada ZIP em *Customize > Skills > + > Create skill > Upload a skill*.
- **Gemini:** no app web, crie uma skill por envio de arquivos e escolha a pasta da skill, já descompactada.
- **ChatGPT** (planos Business, Enterprise, Healthcare e Edu, conforme o administrador): *Skills > Add > Upload from your computer*.

### Microsoft 365 Copilot

Usa uma versão só com instruções, sem scripts. Crie **um agente por skill** no Agent Builder, com os arquivos de `dist/m365-copilot/NOME-DA-SKILL`:

1. nome: o nome da skill;
2. descrição: conteúdo de `descricao.txt`;
3. instruções: conteúdo de `instrucoes.txt`;
4. conhecimento: arquivos da pasta `conhecimento/`.

Sem scripts, somas, datas e referências são conferidas pelo modelo. Revise-as com mais cuidado.

## Adaptar o modelo de plano

Edite `skills/canvas-ava-plano-ensino/assets/modelo-plano.md` e reinstale com `--atualizar`. Seções marcadas como OPCIONAL podem ser removidas.

## Limites

- Só feriados nacionais são calculados. Informe feriados locais e recessos.
- A verificação de obras usa BrasilAPI, Open Library, Google Books e Crossref, e envia apenas o ISBN ou o DOI. Em ambientes sem internet, use `--offline`: tudo ficará como `[VERIFICAR]`.
- Não coloque dados pessoais de estudantes nos planos ou nas conversas.

## Desenvolvimento

```bash
python3 tools/sync_shared.py           # após editar shared/
python3 tools/validate.py
python3 -m unittest discover tests
python3 tools/build.py
```

Para publicar uma versão, envie uma tag `v*`: o GitHub Actions testa, gera os pacotes e cria a release.

## Licença

[MIT](LICENSE)
