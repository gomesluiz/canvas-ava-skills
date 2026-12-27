# canvas-ava-skills

Agent Skills for planning courses and producing Canvas LMS content. Skill instructions and output are in Brazilian Portuguese. [Versão em português](README.md)

The `canvas-ava` prefix refers to the Canvas LMS (AVA is Portuguese for virtual learning environment), not the Canva design tool.

Each skill does one job, works on its own, and returns a **draft for the instructor to review**.

| Skill | What it does |
|---|---|
| [canvas-ava-plano-ensino](skills/canvas-ava-plano-ensino/SKILL.md) | Course description → objectives, units, methods and assessment |
| [canvas-ava-cronograma](skills/canvas-ava-cronograma/SKILL.md) | Units and exams → class calendar, skipping Brazilian national holidays |
| [canvas-ava-bibliografia](skills/canvas-ava-bibliografia/SKILL.md) | Suggests and verifies readings, formatted in ABNT style |
| [canvas-ava-modulos](skills/canvas-ava-modulos/SKILL.md) | Course plan → Canvas module structure |
| [canvas-ava-roteiro-aula](skills/canvas-ava-roteiro-aula/SKILL.md) | Script for one class or one video |

The course plan template is fully customizable: see [PERSONALIZAR.md](PERSONALIZAR.md) (in Portuguese).

## Install

**No terminal needed:** in Claude, open *Plugins > Add > Add marketplace* and paste `https://github.com/gomesluiz/canvas-ava-skills`. For Gemini and Microsoft 365 Copilot, follow the [step-by-step guide](INSTALAR.md) (in Portuguese). For ChatGPT (eligible plans), upload the ZIPs from [Releases](https://github.com/gomesluiz/canvas-ava-skills/releases/latest) under *Skills > Add*.

**Command line** (Python 3.10+, no extra packages):

```bash
python3 install.py                     # all skills, into ~/.agents/skills
python3 install.py --destino claude    # Claude Code
python3 install.py --destino gemini    # Gemini CLI
python3 install.py --destino /path     # any other agent
```

Add `--atualizar` to replace installed copies, or `--simular` for a dry run.

## License

[MIT](LICENSE)
