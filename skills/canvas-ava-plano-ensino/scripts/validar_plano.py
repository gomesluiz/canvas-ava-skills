#!/usr/bin/env python3
"""Valida a estrutura e a coerência de um plano.json. Só biblioteca padrão.

Uso: python3 validar_plano.py plano.json
Saída: 0 = válido (pode haver avisos), 1 = há erros, 2 = arquivo ilegível.
"""
import argparse
import json
import sys

BLOOM = ["lembrar", "entender", "aplicar", "analisar", "avaliar", "criar"]
NAO_OBSERVAVEIS = {"conhecer", "compreender", "aprender", "saber", "conscientizar"}


def numero(valor):
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def validar(plano):
    """Devolve (erros, avisos)."""
    erros, avisos = [], []
    if not isinstance(plano, dict):
        return ["O arquivo deve conter um objeto JSON."], avisos

    disciplina = plano.get("disciplina")
    if not isinstance(disciplina, dict):
        disciplina = {}
        erros.append("Falta o objeto 'disciplina'.")
    if not disciplina.get("nome"):
        erros.append("Falta disciplina.nome.")
    total = disciplina.get("carga_horaria")
    if not numero(total) or total <= 0:
        erros.append("disciplina.carga_horaria deve ser um número maior que zero.")
        total = None
    nivel = disciplina.get("nivel")
    if nivel not in ("graduacao", "pos-graduacao"):
        erros.append("disciplina.nivel deve ser 'graduacao' ou 'pos-graduacao'.")
    for campo in ("ementa", "objetivo_geral"):
        if not plano.get(campo):
            erros.append(f"Falta '{campo}'.")

    listas = {}
    for campo in ("objetivos_especificos", "unidades", "avaliacoes"):
        itens = plano.get(campo)
        if not isinstance(itens, list) or not itens or not all(isinstance(i, dict) for i in itens):
            erros.append(f"'{campo}' deve ser uma lista não vazia de objetos.")
            itens = []
        ids = [i.get("id") for i in itens]
        if any(not isinstance(i, str) or not i for i in ids):
            erros.append(f"Há item sem 'id' em '{campo}'.")
        for repetido in sorted({str(i) for i in ids if i and ids.count(i) > 1}):
            erros.append(f"ID repetido em '{campo}': {repetido}.")
        listas[campo] = itens

    objetivos, unidades, avaliacoes = (
        listas["objetivos_especificos"], listas["unidades"], listas["avaliacoes"])
    ids_obj = [o.get("id") for o in objetivos]
    ids_uni = [u.get("id") for u in unidades]

    niveis = []
    for o in objetivos:
        rotulo = o.get("id")
        if o.get("bloom") not in BLOOM:
            erros.append(f"{rotulo}: 'bloom' deve ser um destes: {', '.join(BLOOM)}.")
        else:
            niveis.append(BLOOM.index(o["bloom"]))
        texto = str(o.get("texto") or "").strip()
        if not texto:
            erros.append(f"{rotulo}: falta 'texto'.")
        elif texto.split()[0].lower() in NAO_OBSERVAVEIS:
            avisos.append(f"{rotulo}: '{texto.split()[0]}' não é um verbo observável.")
    minimo = BLOOM.index("analisar" if nivel == "pos-graduacao" else "aplicar")
    if niveis and sum(n >= minimo for n in niveis) * 2 < len(niveis):
        avisos.append(f"Menos da metade dos objetivos está em '{BLOOM[minimo]}' ou acima.")

    def referencias(item, campo, validos):
        refs = item.get(campo)
        if not isinstance(refs, list) or not refs:
            erros.append(f"{item.get('id')}: '{campo}' deve ser uma lista não vazia.")
            return []
        for r in refs:
            if r not in validos:
                erros.append(f"{item.get('id')}: '{r}' não existe em {campo}.")
        return refs

    ensinados, avaliados, unidades_avaliadas = [], [], []
    horas = 0
    for u in unidades:
        ensinados += referencias(u, "objetivos", ids_obj)
        if not u.get("titulo"):
            erros.append(f"{u.get('id')}: falta 'titulo'.")
        if not isinstance(u.get("topicos"), list) or not u.get("topicos"):
            erros.append(f"{u.get('id')}: 'topicos' deve ser uma lista não vazia.")
        ch = u.get("carga_horaria")
        if not numero(ch) or ch <= 0:
            erros.append(f"{u.get('id')}: carga_horaria deve ser maior que zero.")
        else:
            horas += ch
            if total and ch > 0.4 * total:
                avisos.append(f"{u.get('id')}: ocupa mais de 40% da carga horária.")
        if not u.get("produto"):
            avisos.append(f"{u.get('id')}: sem produto do estudante.")
    if total and unidades and abs(horas - total) > 0.01:
        erros.append(f"As unidades somam {horas:g} h, mas a disciplina tem {total:g} h.")

    pesos = 0
    for a in avaliacoes:
        avaliados += referencias(a, "objetivos", ids_obj)
        unidades_avaliadas += referencias(a, "unidades", ids_uni)
        if not a.get("titulo"):
            erros.append(f"{a.get('id')}: falta 'titulo'.")
        if not isinstance(a.get("em_aula"), bool):
            erros.append(f"{a.get('id')}: 'em_aula' deve ser true ou false.")
        if not numero(a.get("peso")) or a["peso"] < 0:
            erros.append(f"{a.get('id')}: 'peso' deve ser um número.")
        else:
            pesos += a["peso"]
    if avaliacoes and abs(pesos - 100) > 0.01:
        erros.append(f"Os pesos das avaliações somam {pesos:g}, não 100.")

    for i in ids_obj:
        if unidades and i not in ensinados:
            erros.append(f"{i}: nenhuma unidade trabalha este objetivo.")
        if avaliacoes and i not in avaliados:
            erros.append(f"{i}: nenhuma avaliação cobre este objetivo.")
    for i in ids_uni:
        if avaliacoes and i not in unidades_avaliadas:
            avisos.append(f"{i}: nenhuma avaliação cobre esta unidade.")
    return erros, avisos


def main():
    p = argparse.ArgumentParser(description="Valida um plano.json.")
    p.add_argument("plano")
    args = p.parse_args()
    try:
        with open(args.plano, encoding="utf-8-sig") as f:
            plano = json.load(f)
    except (OSError, ValueError) as e:
        print(f"ERRO: não foi possível ler {args.plano}: {e}")
        return 2
    erros, avisos = validar(plano)
    for e in erros:
        print(f"ERRO: {e}")
    for a in avisos:
        print(f"AVISO: {a}")
    print(f"{'INVÁLIDO' if erros else 'VÁLIDO'}: {len(erros)} erro(s), {len(avisos)} aviso(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
