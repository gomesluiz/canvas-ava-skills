#!/usr/bin/env python3
"""Instala as skills nas pastas lidas pelos agentes locais.

Exemplos:
  python3 install.py --listar
  python3 install.py                              # todas, em ~/.agents/skills
  python3 install.py --destino claude gemini
  python3 install.py --destino /outra/pasta --skills canvas-ava-cronograma
"""
import argparse
import shutil
import sys
from pathlib import Path

ORIGEM = Path(__file__).resolve().parent / "skills"
ATALHOS = {"agents": "~/.agents/skills", "claude": "~/.claude/skills", "gemini": "~/.gemini/skills"}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--destino", nargs="+", default=["agents"],
                   help="agents, claude, gemini ou o caminho de uma pasta (padrão: agents)")
    p.add_argument("--skills", nargs="+", help="nomes das skills (padrão: todas)")
    p.add_argument("--atualizar", action="store_true", help="substitui skills já instaladas")
    p.add_argument("--simular", action="store_true", help="mostra o que seria feito")
    p.add_argument("--listar", action="store_true", help="lista as skills disponíveis")
    args = p.parse_args()

    disponiveis = sorted(d.name for d in ORIGEM.iterdir() if (d / "SKILL.md").is_file())
    if args.listar:
        print("\n".join(disponiveis))
        return 0
    escolhidas = args.skills or disponiveis
    desconhecidas = [s for s in escolhidas if s not in disponiveis]
    if desconhecidas:
        print(f"ERRO: skill desconhecida: {', '.join(desconhecidas)}")
        return 1

    puladas = 0
    for destino in args.destino:
        base = Path(ATALHOS.get(destino, destino)).expanduser()
        for nome in escolhidas:
            alvo = base / nome
            existe = alvo.exists() or alvo.is_symlink()
            if existe and not args.atualizar:
                print(f"PULADA: {alvo} já existe (use --atualizar para substituir)")
                puladas += 1
                continue
            acao = "Atualizar" if existe else "Instalar"
            if args.simular:
                print(f"{acao}: {alvo}")
                continue
            if alvo.is_symlink() or alvo.is_file():
                alvo.unlink()
            elif existe:
                shutil.rmtree(alvo)
            shutil.copytree(ORIGEM / nome, alvo, ignore=shutil.ignore_patterns("__pycache__"))
            print(f"OK: {alvo}")
    if puladas:
        print(f"{puladas} skill(s) mantida(s) como estavam.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
