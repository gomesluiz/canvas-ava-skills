"""Funções compartilhadas pelas ferramentas do repositório."""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "skills"

# Arquivo em shared/ -> skills que recebem uma cópia em references/
COMPARTILHADOS = {
    "formato-plano.md": ["canvas-ava-plano-ensino", "canvas-ava-cronograma", "canvas-ava-bibliografia", "canvas-ava-modulos"],
    "formato-modulos.md": ["canvas-ava-modulos"],
}


AVISO_SEM_SCRIPTS = ("Esta versão não executa código. Faça os cálculos e as conferências à mão, passo a "
                     "passo, e mostre os arquivos como blocos de código.\n\n")


def corpo_sem_scripts(corpo):
    """Remove os trechos entre scripts:inicio e scripts:fim e renumera as etapas."""
    corpo = re.sub(r"<!-- scripts:inicio -->\n.*?<!-- scripts:fim -->\n", "", corpo, flags=re.S)
    if re.search(r"scripts|python|\.py\b", corpo, re.I):
        raise ValueError("sobrou menção a scripts na versão sem código")
    etapa = 0

    def renumerar(m):
        nonlocal etapa
        etapa += 1
        return f"### {etapa}. "
    return AVISO_SEM_SCRIPTS + re.sub(r"^### \d+\. ", renumerar, corpo, flags=re.M)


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
