"""Funções compartilhadas pelas ferramentas do repositório."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "skills"

# Arquivo em shared/ -> skills que recebem uma cópia em references/
COMPARTILHADOS = {
    "formato-plano.md": ["canvas-ava-plano-ensino", "canvas-ava-cronograma", "canvas-ava-bibliografia"],
}


def listar_skills():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir())


def arquivos(pasta):
    return sorted(p for p in pasta.rglob("*")
                  if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store")


def ler_skill(pasta):
    """Devolve (campos do frontmatter, corpo). Aceita só 'chave: valor' em uma linha."""
    texto = (pasta / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", texto, re.S)
    if not m:
        raise ValueError("frontmatter ausente ou malformado")
    campos = {}
    for linha in m[1].splitlines():
        chave, sep, valor = linha.partition(": ")
        if not sep:
            raise ValueError(f"linha inválida no frontmatter: {linha}")
        campos[chave] = valor.strip().strip('"')
    return campos, m[2].strip()
