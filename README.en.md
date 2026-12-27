# canvas-ava-skills

Agent Skills for planning courses and producing Canvas LMS content. Skill instructions and output are in Brazilian Portuguese. [Versão em português](README.md)

The `canvas-ava` prefix refers to the Canvas LMS (AVA is Portuguese for virtual learning environment), not the Canva design tool.

Each skill does one job, works on its own, and returns a **draft for the instructor to review**.

| Skill | What it does |
|---|---|
| [canvas-ava-plano-ensino](skills/canvas-ava-plano-ensino/SKILL.md) | Course description → objectives, units, methods and assessment |
| [canvas-ava-cronograma](skills/canvas-ava-cronograma/SKILL.md) | Units and exams → class calendar, skipping Brazilian national holidays |
| [canvas-ava-bibliografia](skills/canvas-ava-bibliografia/SKILL.md) | Suggests and verifies readings, formatted in ABNT style |

## Install

**Local agents** (Python 3.10+, no extra packages):

```bash
python3 install.py                     # all skills, into ~/.agents/skills
python3 install.py --destino claude    # Claude Code
python3 install.py --destino gemini    # Gemini CLI
python3 install.py --destino /path     # any other agent
```

Add `--atualizar` to replace installed copies, or `--simular` for a dry run.

**Claude, Gemini and ChatGPT on the web:** download the ZIPs from *Releases*, or run `python3 tools/build.py`, then upload each skill in the product's skills settings. For Gemini, unzip first and upload the folder. Availability depends on your plan.

**Microsoft 365 Copilot:** create one agent per skill from `dist/m365-copilot/`, pasting `descricao.txt` and `instrucoes.txt` and uploading the files in `conhecimento/`. This version runs no scripts, so check sums, dates and references carefully.

## License

[MIT](LICENSE)
