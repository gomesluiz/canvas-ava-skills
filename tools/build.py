#!/usr/bin/env python3
"""Gera dist/: um ZIP por skill, o plugin do Claude a versão sem scripts para o Gemini
e a versão só com instruções para o Microsoft 365 Copilot."""
import re
import shutil
import sys
import zipfile

from comum import RAIZ, arquivos, corpo_sem_scripts, ler_skill, listar_skills

LIMITE_COPILOT = 8000

dist = RAIZ / "dist"
shutil.rmtree(dist, ignore_errors=True)
(dist / "zip").mkdir(parents=True)
for pasta in listar_skills():
    with zipfile.ZipFile(dist / "zip" / f"{pasta.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for arquivo in arquivos(pasta):
            z.write(arquivo, arquivo.relative_to(pasta.parent))

    campos, corpo = ler_skill(pasta)
    corpo = corpo_sem_scripts(corpo)
    # O Gemini Chat recusa skills que contêm scripts.
    with zipfile.ZipFile(dist / "zip" / f"gemini-{pasta.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{pasta.name}/SKILL.md",
                   f'---\nname: {campos["name"]}\ndescription: "{campos["description"]}"\n---\n\n{corpo}\n')
        for sub in ("references", "assets"):
            for arquivo in arquivos(pasta / sub):
                z.write(arquivo, arquivo.relative_to(pasta.parent))
    destino = dist / "m365-copilot" / pasta.name
    (destino / "conhecimento").mkdir(parents=True)
    for sub in ("references", "assets"):
        for arquivo in arquivos(pasta / sub):
            shutil.copyfile(arquivo, destino / "conhecimento" / f"{arquivo.stem}.txt")
    corpo = re.sub(r"(?:references|assets)/([\w-]+)\.md", r"\1.txt", corpo)
    instrucoes = corpo + "\nOs arquivos citados estão na sua base de conhecimento.\n"
    if len(instrucoes) > LIMITE_COPILOT:
        sys.exit(f"ERRO: {pasta.name}: {len(instrucoes)} caracteres; o limite é {LIMITE_COPILOT}.")
    (destino / "instrucoes.txt").write_text(instrucoes, encoding="utf-8")
    (destino / "descricao.txt").write_text(campos["description"] + "\n", encoding="utf-8")
# Plugin do Claude: todas as skills em um único arquivo.
with zipfile.ZipFile(dist / "zip" / "canvas-ava-claude.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for arquivo in [RAIZ / ".claude-plugin" / "plugin.json", RAIZ / "LICENSE", *arquivos(RAIZ / "skills")]:
        z.write(arquivo, arquivo.relative_to(RAIZ))
shutil.make_archive(str(dist / "m365-copilot"), "zip", dist, "m365-copilot")
print(f"Pacotes gerados em {dist}")
