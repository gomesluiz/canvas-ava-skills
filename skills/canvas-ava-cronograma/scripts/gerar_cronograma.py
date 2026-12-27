#!/usr/bin/env python3
"""Distribui unidades e avaliações de um plano.json em datas de aula.

Só biblioteca padrão. Veja as opções com --help.
Saída: 0 = gerado, 1 = não cabe ou dados inválidos.
"""
import argparse
import csv
import json
import os
import sys
from datetime import date, timedelta

DIAS = ["seg", "ter", "qua", "qui", "sex", "sab", "dom"]
FIXOS = {(1, 1): "Confraternização Universal", (4, 21): "Tiradentes",
         (5, 1): "Dia do Trabalho", (9, 7): "Independência",
         (10, 12): "Nossa Senhora Aparecida", (11, 2): "Finados",
         (11, 15): "Proclamação da República", (11, 20): "Consciência Negra",
         (12, 25): "Natal"}


class ErroCronograma(Exception):
    pass


def pascoa(ano):
    a, b, c = ano % 19, ano // 100, ano % 100
    d, e = divmod(b, 4)
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes, dia = divmod(h + l - 7 * m + 114, 31)
    return date(ano, mes, dia + 1)


def feriados(ano, facultativos=True):
    p = pascoa(ano)
    datas = {date(ano, m, d): nome for (m, d), nome in FIXOS.items()}
    datas[p - timedelta(2)] = "Sexta-feira Santa"
    if facultativos:
        datas[p - timedelta(48)] = "Carnaval (facultativo)"
        datas[p - timedelta(47)] = "Carnaval (facultativo)"
        datas[p - timedelta(46)] = "Quarta-feira de Cinzas (facultativo)"
        datas[p + timedelta(60)] = "Corpus Christi (facultativo)"
    return datas


def ler_data(texto):
    try:
        return date.fromisoformat(texto.strip())
    except ValueError:
        raise ErroCronograma(f"Data inválida: '{texto}'. Use AAAA-MM-DD.")


def ler_exclusoes(texto):
    datas = set()
    for parte in filter(None, (p.strip() for p in (texto or "").split(","))):
        pontas = [ler_data(x) for x in parte.split(":")]
        if len(pontas) > 2 or pontas[-1] < pontas[0]:
            raise ErroCronograma(f"Intervalo inválido: '{parte}'.")
        d = pontas[0]
        while d <= pontas[-1]:
            datas.add(d)
            d += timedelta(1)
    return datas


def datas_de_aula(inicio, fim, dias, exclusoes, facultativos=True):
    """Devolve (datas, removidas), em que removidas é [(data, motivo)]."""
    if fim < inicio:
        raise ErroCronograma("A data de fim é anterior à de início.")
    nacionais = {}
    for ano in range(inicio.year, fim.year + 1):
        nacionais.update(feriados(ano, facultativos))
    datas, removidas = [], []
    d = inicio
    while d <= fim:
        if d.weekday() in dias:
            if d in nacionais:
                removidas.append((d, nacionais[d]))
            elif d in exclusoes:
                removidas.append((d, "Sem aula (informado)"))
            else:
                datas.append(d)
        d += timedelta(1)
    return datas, removidas


def repartir(vagas, pesos):
    """Maiores restos, com no mínimo uma vaga por unidade."""
    extras = vagas - len(pesos)
    total = sum(pesos)
    # Desconta a vaga mínima da cota ideal, para que o resultado siga as horas.
    ideais = [max(0, vagas * p / total - 1) for p in pesos]
    soma = sum(ideais)
    cotas = [extras * i / soma if soma else 0 for i in ideais]
    vagas_por = [int(c) for c in cotas]
    ordem = sorted(range(len(pesos)), key=lambda i: (vagas_por[i] - cotas[i], i))
    for i in ordem[:extras - sum(vagas_por)]:
        vagas_por[i] += 1
    return [v + 1 for v in vagas_por]


def conteudos(topicos, n):
    """Divide os tópicos, na ordem, por n encontros."""
    t = len(topicos)
    if t >= n:
        return ["; ".join(topicos[i * t // n:(i + 1) * t // n]) for i in range(n)]
    saida, anterior = [], None
    for i in range(n):
        k = i * t // n
        saida.append(topicos[k] + (" (aprofundamento e prática)" if k == anterior else ""))
        anterior = k
    return saida


def conferir(plano):
    try:
        nome, ch = plano["disciplina"]["nome"], plano["disciplina"]["carga_horaria"]
        unidades, avaliacoes = plano["unidades"], plano.get("avaliacoes", [])
        ids = [u["id"] for u in unidades]
        for u in unidades:
            if not u["titulo"] or not u["topicos"] or not u["carga_horaria"] > 0:
                raise ErroCronograma(f"{u['id']}: precisa de título, tópicos e horas maiores que zero.")
        for a in avaliacoes:
            a["titulo"], a["id"]
            if not isinstance(a["em_aula"], bool):
                raise ErroCronograma(f"{a['id']}: 'em_aula' deve ser true ou false.")
            if not a["unidades"] or any(u not in ids for u in a["unidades"]):
                raise ErroCronograma(f"{a['id']}: 'unidades' vazia ou com ID inexistente.")
        if not unidades or not ch > 0:
            raise ErroCronograma("O plano precisa de unidades e de carga horária maior que zero.")
    except KeyError as e:
        raise ErroCronograma(f"Falta o campo {e} no plano.")
    except TypeError:
        raise ErroCronograma("O plano não segue o formato esperado.")
    return nome, ch, unidades, avaliacoes, ids


def gerar(plano, datas, horas, fixas=None, revisao=False, reserva=1):
    """Devolve (encontros, prazos, avisos)."""
    _, ch, unidades, avaliacoes, ids = conferir(plano)
    fixas = dict(fixas or {})
    avisos = []
    if horas <= 0 or reserva < 0:
        raise ErroCronograma("Horas devem ser maiores que zero e a reserva não pode ser negativa.")
    em_aula = [a for a in avaliacoes if a["em_aula"]]
    for ident, d in fixas.items():
        if ident not in [a["id"] for a in em_aula]:
            raise ErroCronograma(f"--fixar: {ident} não é uma avaliação em aula do plano.")
        if d not in datas:
            raise ErroCronograma(f"--fixar: {d:%d/%m/%Y} não é uma data de aula disponível.")
    if len(set(fixas.values())) < len(fixas):
        raise ErroCronograma("--fixar: duas avaliações na mesma data.")

    especiais = len(em_aula) * (2 if revisao else 1) + reserva
    vagas = len(datas) - especiais
    if vagas < len(unidades):
        raise ErroCronograma(
            f"Não cabe: há {len(datas)} encontros, {especiais} para avaliação, revisão e "
            f"reserva, e restam {max(vagas, 0)} para {len(unidades)} unidades.")
    por_unidade = repartir(vagas, [u["carga_horaria"] for u in unidades])

    def avaliacao(a, tipo="Avaliação"):
        prefixo = "Revisão para " if tipo == "Revisão" else ""
        return {"tipo": tipo, "unidade": ", ".join(a["unidades"]),
                "avaliacao": a["id"], "conteudo": prefixo + a["titulo"],
                "objetivos": a.get("objetivos", [])}

    agenda = {}
    for a in em_aula:
        if a["id"] in fixas:
            agenda[fixas[a["id"]]] = avaliacao(a)
    for a in em_aula:
        if a["id"] in fixas and revisao:
            livres = [d for d in datas if d < fixas[a["id"]] and d not in agenda]
            if not livres:
                raise ErroCronograma(f"Não há encontro livre para a revisão de {a['id']}.")
            agenda[livres[-1]] = avaliacao(a, "Revisão")

    fila = []
    for i, u in enumerate(unidades):
        for texto in conteudos(u["topicos"], por_unidade[i]):
            fila.append({"tipo": "Aula", "unidade": u["id"], "avaliacao": "",
                         "conteudo": texto, "objetivos": u.get("objetivos", [])})
        for a in em_aula:
            if a["id"] not in fixas and max(ids.index(x) for x in a["unidades"]) == i:
                if revisao:
                    fila.append(avaliacao(a, "Revisão"))
                fila.append(avaliacao(a))
    fila += [{"tipo": "Reserva", "unidade": "", "avaliacao": "",
              "conteudo": "Reserva: reposição, segunda chamada ou encerramento",
              "objetivos": []} for _ in range(reserva)]

    proximos = iter(fila)
    encontros = []
    for n, d in enumerate(datas, 1):
        item = agenda.get(d) or next(proximos)
        encontros.append({"encontro": n, "data": d.isoformat(), "dia": DIAS[d.weekday()],
                          "horas": horas, **item})

    ultima = {}
    for e in encontros:
        if e["tipo"] == "Aula":
            ultima[e["unidade"]] = e["data"]
    prazos = []
    for a in avaliacoes:
        fim_conteudo = max(ultima[u] for u in a["unidades"])
        if not a["em_aula"]:
            prazos.append({"avaliacao": a["id"], "titulo": a["titulo"], "prazo": fim_conteudo})
        elif a["id"] in fixas and fixas[a["id"]].isoformat() < fim_conteudo:
            avisos.append(f"{a['id']} ocorre antes do fim das unidades que ela cobre "
                          f"({', '.join(a['unidades'])}).")
    for u, n in zip(unidades, por_unidade):
        if n > 2 * len(u["topicos"]):
            avisos.append(f"{u['id']}: {n} aulas para {len(u['topicos'])} tópico(s). "
                          "Desdobre os tópicos no plano e gere de novo.")
    provas = [e["encontro"] for e in encontros if e["tipo"] == "Avaliação"]
    if any(b - a == 1 for a, b in zip(provas, provas[1:])):
        avisos.append("Há avaliações em encontros seguidos.")
    todas = sorted([e["data"] for e in encontros if e["tipo"] == "Avaliação"]
                   + [p["prazo"] for p in prazos])
    if todas and todas[0] > datas[len(datas) // 2].isoformat():
        avisos.append("A primeira avaliação só ocorre depois da metade do período.")
    total = len(datas) * horas
    if abs(total - ch) > 0.01:
        verbo = "faltam" if total < ch else "sobram"
        avisos.append(f"O calendário tem {total:g} h e a disciplina, {ch:g} h: "
                      f"{verbo} {abs(total - ch):g} h.")
    return encontros, prazos, avisos


def br(iso):
    return date.fromisoformat(iso).strftime("%d/%m/%Y")


def em_markdown(nome, encontros, prazos, removidas, avisos):
    def celula(x):
        return str(x).replace("|", "\\|").replace("\n", " ")
    linhas = [f"# Cronograma: {nome}", "",
              "| Encontro | Data | Dia | Tipo | Unidade | Conteúdo | Objetivos |",
              "|---|---|---|---|---|---|---|"]
    for e in encontros:
        campos = [e["encontro"], br(e["data"]), e["dia"], e["tipo"], e["unidade"] or "-",
                  e["conteudo"], ", ".join(e["objetivos"]) or "-"]
        linhas.append("| " + " | ".join(map(celula, campos)) + " |")
    if prazos:
        linhas += ["", "## Entregas", "", "| Avaliação | Título | Prazo |", "|---|---|---|"]
        linhas += [f"| {p['avaliacao']} | {celula(p['titulo'])} | {br(p['prazo'])} |" for p in prazos]
    if removidas:
        linhas += ["", "## Datas sem aula", "", "| Data | Motivo |", "|---|---|"]
        linhas += [f"| {d:%d/%m/%Y} | {m} |" for d, m in removidas]
    if avisos:
        linhas += ["", "## Avisos para revisão", ""] + [f"- {a}" for a in avisos]
    return "\n".join(linhas) + "\n"


def main():
    p = argparse.ArgumentParser(description="Gera o cronograma de uma disciplina.")
    p.add_argument("plano")
    p.add_argument("--inicio", required=True, help="AAAA-MM-DD")
    p.add_argument("--fim", required=True, help="AAAA-MM-DD")
    p.add_argument("--dias", required=True, help="ex.: seg,qua")
    p.add_argument("--horas", required=True, type=float, help="horas por encontro")
    p.add_argument("--sem-aula", default="", help="datas ou intervalos INICIO:FIM, separados por vírgula")
    p.add_argument("--fixar", action="append", default=[], metavar="ID=DATA")
    p.add_argument("--revisao", action="store_true")
    p.add_argument("--reserva", type=int, default=1)
    p.add_argument("--manter-facultativos", action="store_true")
    p.add_argument("--saida", default=".")
    args = p.parse_args()
    try:
        with open(args.plano, encoding="utf-8-sig") as f:
            plano = json.load(f)
        nome = conferir(plano)[0]
        dias = set()
        for d in args.dias.lower().replace("á", "a").split(","):
            if d.strip() not in DIAS:
                raise ErroCronograma(f"Dia inválido: '{d}'. Use: {', '.join(DIAS)}.")
            dias.add(DIAS.index(d.strip()))
        fixas = {}
        for item in args.fixar:
            ident, _, d = item.partition("=")
            fixas[ident.strip()] = ler_data(d)
        datas, removidas = datas_de_aula(
            ler_data(args.inicio), ler_data(args.fim), dias,
            ler_exclusoes(args.sem_aula), not args.manter_facultativos)
        encontros, prazos, avisos = gerar(plano, datas, args.horas, fixas,
                                          args.revisao, args.reserva)
        os.makedirs(args.saida, exist_ok=True)
        base = os.path.join(args.saida, "cronograma")
        with open(base + ".md", "w", encoding="utf-8") as f:
            f.write(em_markdown(nome, encontros, prazos, removidas, avisos))
        with open(base + ".json", "w", encoding="utf-8") as f:
            json.dump({"versao_formato": "1.0", "disciplina": nome, "encontros": encontros,
                       "prazos": prazos,
                       "sem_aula": [{"data": d.isoformat(), "motivo": m} for d, m in removidas]},
                      f, ensure_ascii=False, indent=2)
            f.write("\n")
        # Ponto e vírgula e BOM: abre corretamente no Excel em português.
        with open(base + ".csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["Encontro", "Data", "Dia", "Horas", "Tipo", "Unidade", "Avaliação",
                        "Conteúdo", "Objetivos"])
            for e in encontros:
                w.writerow([e["encontro"], br(e["data"]), e["dia"], f"{e['horas']:g}", e["tipo"],
                            e["unidade"], e["avaliacao"], e["conteudo"], ", ".join(e["objetivos"])])
    except (ErroCronograma, OSError, ValueError) as e:
        print(f"ERRO: {e}")
        return 1
    for a in avisos:
        print(f"AVISO: {a}")
    print(f"OK: {len(encontros)} encontros, {len(encontros) * args.horas:g} h, "
          f"{len(removidas)} data(s) sem aula. Arquivos em {args.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
