#!/usr/bin/env python3
"""Copia os arquivos de shared/ para cada skill, que assim continua autossuficiente."""
import shutil

from comum import COMPARTILHADOS, RAIZ, SKILLS

for nome, skills in COMPARTILHADOS.items():
    for skill in skills:
        destino = SKILLS / skill / "references" / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(RAIZ / "shared" / nome, destino)
        print(f"{nome} -> {destino.relative_to(RAIZ)}")
