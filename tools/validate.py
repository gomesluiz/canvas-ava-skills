#!/usr/bin/env python3
"""Confere o formato das skills, os arquivos citados e as cópias de shared/."""
import re
import sys

from comum import COMPARTILHADOS, RAIZ, SKILLS, corpo_sem_scripts, ler_skill, listar_skills

erros = []
for pasta in listar_skills():
    try:
        campos, corpo = ler_skill(pasta)
    except (OSError, ValueError) as e:
        erros.append(f"{pasta.name}: {e}")
        continue
    nome, descricao = campos.get("name", ""), campos.get("description", "")
    if set(campos) != {"name", "description"}:
        erros.append(f"{pasta.name}: o frontmatter deve ter só 'name' e 'description'")
    if nome != pasta.name:
        erros.append(f"{pasta.name}: 'name' difere do nome da pasta")
    # 30 caracteres é o limite de nome de agente no Microsoft 365 Copilot.
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome) or len(nome) > 30:
        erros.append(f"{pasta.name}: nome fora do padrão ou com mais de 30 caracteres")
    if not nome.startswith("canvas-ava-"):
        erros.append(f"{pasta.name}: o nome deve começar com 'canvas-ava-'")
    if not 1 <= len(descricao) <= 1000:
        erros.append(f"{pasta.name}: a descrição deve ter de 1 a 1000 caracteres")
    try:
        corpo_sem_scripts(corpo)
    except ValueError as e:
        erros.append(f"{pasta.name}: {e}")
    for citado in sorted(set(re.findall(r"(?:references|assets|scripts)/[\w.-]+\w", corpo))):
        if not (pasta / citado).is_file():
            erros.append(f"{pasta.name}: cita {citado}, que não existe")

guia = (RAIZ / "INSTALAR.md").read_text(encoding="utf-8")
for pasta in listar_skills():
    if f"/gemini-{pasta.name}.zip" not in guia:
        erros.append(f"INSTALAR.md: falta o link de download de {pasta.name}")

for nome, skills in COMPARTILHADOS.items():
    original = (RAIZ / "shared" / nome).read_bytes()
    for skill in skills:
        copia = SKILLS / skill / "references" / nome
        if not copia.is_file() or copia.read_bytes() != original:
            erros.append(f"{skill}: {nome} desatualizado; rode tools/sync_shared.py")

for e in erros:
    print(f"ERRO: {e}")
print(f"{len(listar_skills())} skill(s) conferida(s), {len(erros)} erro(s).")
sys.exit(1 if erros else 0)
