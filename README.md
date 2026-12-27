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
| [canvas-ava-modulos](skills/canvas-ava-modulos/SKILL.md) | Plano → estrutura de módulos do Canvas | "Estruture os módulos deste plano" |
| [canvas-ava-roteiro-aula](skills/canvas-ava-roteiro-aula/SKILL.md) | Roteiro de um encontro ou vídeo | "Crie o roteiro do encontro 5, 100 minutos" |

Fluxo sugerido: plano → cronograma → bibliografia → módulos → roteiros. Veja um [exemplo de plano](examples/seguranca-aplicacoes/plano.md) com o [cronograma gerado](examples/seguranca-aplicacoes/cronograma.md).

**Próximas:** página HTML, página inicial, empacotamento (QTI e IMSCC), publicação via API, questões ENADE, rubrica e feedback.

## Instalação

### Sem conhecimento técnico

**Siga o [guia passo a passo](INSTALAR.md)** para Claude, Gemini e Microsoft 365 Copilot. Não usa terminal.

No Claude, basta adicionar `https://github.com/gomesluiz/canvas-ava-skills` em *Plugins > Add > Add marketplace*.

### ChatGPT

Nos planos Business, Enterprise, Healthcare e Edu, conforme o administrador: *Skills > Add > Upload from your computer*, com os ZIPs da página de [Releases](https://github.com/gomesluiz/canvas-ava-skills/releases/latest).

### Linha de comando (Claude Code, Gemini CLI, Codex e outros)

Requer Python 3.10 ou superior, sem pacotes adicionais:

```bash
git clone https://github.com/gomesluiz/canvas-ava-skills.git
cd canvas-ava-skills
python3 install.py                     # todas, em ~/.agents/skills
python3 install.py --destino claude    # Claude Code, em ~/.claude/skills
python3 install.py --destino gemini    # Gemini CLI, em ~/.gemini/skills
python3 install.py --destino /caminho  # outro agente
```

Para atualizar, rode `git pull` e repita o comando com `--atualizar`. Isso substitui a pasta de cada skill, inclusive suas edições. Use `--simular` para ver antes o que será feito.

## Personalizar o modelo de plano

O modelo é seu: peça mudanças na conversa, anexe o da sua instituição ou edite o arquivo. O [guia de personalização](PERSONALIZAR.md) mostra como e como tornar a mudança permanente. O padrão está em [modelo-plano.md](skills/canvas-ava-plano-ensino/assets/modelo-plano.md).

Não edite o arquivo dentro da skill instalada, pois a atualização o substitui. Salve o seu em `~/.canvas-ava/modelo-plano.md`.

## Limites

- Só feriados nacionais são calculados. Informe feriados locais e recessos.
- A verificação de obras usa BrasilAPI, Open Library, Google Books e Crossref, e envia apenas o ISBN, o ISSN ou o DOI. Em ambientes sem internet, use `--offline`: tudo ficará como `[VERIFICAR]`.
- Não coloque dados pessoais de estudantes nos planos ou nas conversas.

## Desenvolvimento

```bash
python3 tools/sync_shared.py           # após editar shared/
python3 tools/validate.py
python3 -m unittest discover tests
python3 tools/build.py
```

Para publicar uma versão, crie uma release no GitHub com uma tag nova `v*` (ou envie a tag): o GitHub Actions testa, gera os pacotes e os anexa à release.

## Licença

[MIT](LICENSE)
