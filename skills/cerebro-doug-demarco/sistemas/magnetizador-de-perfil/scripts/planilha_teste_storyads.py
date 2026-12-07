#!/usr/bin/env python3
"""Planilha de teste dos StoryAds e dos posts impulsionados, em CSV.

Só usa a biblioteca padrão do Python 3. Três comandos:

  python3 planilha_teste_storyads.py gerar PLANILHA.csv [STORYADS.md]
      Cria a planilha. Com o storyads.md do lote, já escreve uma linha por
      StoryAd, com a cena, o gancho e a estrutura. Sem ele, cria 10 linhas
      em branco. Nunca sobrescreve uma planilha que já existe.

  python3 planilha_teste_storyads.py acrescentar PLANILHA.csv STORYADS.md
      Acrescenta no fim da planilha as linhas de um lote novo.

  python3 planilha_teste_storyads.py ler PLANILHA.csv
      Lê os números que a pessoa preencheu, calcula custo por visita,
      visita que virou seguidor, custo por seguidor, a decisão e o próximo
      degrau, grava de volta no mesmo arquivo e imprime o resumo.

A pessoa preenche: Início, Dias, Investimento total (R$), Visitas ao perfil
e Novos seguidores. O resto é calculado. Aceita número no jeito brasileiro
(1.500,00) ou com ponto decimal (0.25), com ou sem R$.
"""
import csv
import os
import re
import sys
import tempfile

CORTE_CUSTO = 0.25        # custo por visita acima disso: desliga
CUSTO_MUITO_BAIXO = 0.10  # abaixo disso: peça muito boa ou público amplo demais
MIN_SEGUIDOR = 0.10       # visita que vira seguidor abaixo disso: revisar
DIAS_MINIMOS = 3          # ler os números só com 3 dias (72 horas)
ESCADA = [(10, 3), (30, 3), (50, 5), (70, 7), (100, None)]  # R$ por dia, dias

COLUNAS = [
    "Peça", "Tipo", "Gancho", "Estrutura", "Início", "Dias",
    "Investimento total (R$)", "Visitas ao perfil", "Novos seguidores",
    "Custo por visita (R$)", "Visita que virou seguidor (%)",
    "Custo por seguidor (R$)", "Decisão", "Próximo degrau",
]
CALCULADAS = COLUNAS[9:]

RE_CENA = re.compile(r"^\s*(\d+)\.\s*CENA:\s*(.+?)\s*$")
RE_FICHA = re.compile(r"^\s*Ficha:\s*(.+?)\s*$", re.IGNORECASE)
RE_LOTE = re.compile(r"lote[\s-]*(\d+)", re.IGNORECASE)


def sair(msg):
    print(msg)
    sys.exit(1)


def numero(texto):
    """Converte '1.500,00', 'R$ 60', '0.25' ou '18%' em float. Vazio vira None."""
    if texto is None:
        return None
    t = str(texto).strip().replace("R$", "").replace("%", "").replace(" ", "")
    if not t:
        return None
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        return float(t)
    except ValueError:
        return None


def reais(v):
    return "" if v is None else f"{v:.2f}".replace(".", ",")


def porcento(v):
    return "" if v is None else f"{round(v * 100)}%"


def nome_lote(caminho):
    m = RE_LOTE.search(os.path.basename(caminho))
    return m.group(1) if m else "1"


def pecas_do_lote(caminho):
    """Lê o storyads.md e devolve uma linha por StoryAd, na forma da planilha."""
    if not os.path.exists(caminho):
        sair(f"Não achei o lote: {caminho}")
    lote = nome_lote(caminho)
    pecas, atual = [], None
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            m = RE_CENA.match(linha)
            if m:
                cena = m.group(2)
                if len(cena) > 60:
                    cena = cena[:57].rstrip() + "..."
                atual = {c: "" for c in COLUNAS}
                atual["Peça"] = f"Lote {lote} · StoryAd {m.group(1)}: {cena}"
                atual["Tipo"] = "StoryAd"
                pecas.append(atual)
                continue
            f2 = RE_FICHA.match(linha)
            if f2 and atual is not None:
                for parte in f2.group(1).split("·"):
                    parte = parte.strip()
                    if parte.lower().startswith("gancho "):
                        atual["Gancho"] = parte[7:].strip()
                    elif parte.lower().startswith("estrutura "):
                        atual["Estrutura"] = parte[10:].strip()
    if not pecas:
        sair(f"Nenhuma linha '1. CENA:' encontrada em {caminho}. Confira o formato do lote.")
    return pecas


def detectar_delimitador(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        amostra = f.read(4096)
    try:
        return csv.Sniffer().sniff(amostra, delimiters=",;").delimiter
    except csv.Error:
        return ","


def ler_planilha(caminho):
    if not os.path.exists(caminho):
        sair(f"Não achei a planilha: {caminho}")
    delim = detectar_delimitador(caminho)
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        leitor = csv.DictReader(f, delimiter=delim)
        faltam = [c for c in COLUNAS if c not in (leitor.fieldnames or [])]
        if faltam:
            sair("A planilha não tem estas colunas: " + ", ".join(faltam))
        linhas = [dict(l) for l in leitor]
    return linhas, delim


def gravar(caminho, linhas, delim=","):
    pasta = os.path.dirname(os.path.abspath(caminho))
    os.makedirs(pasta, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=pasta, suffix=".csv")
    with os.fdopen(fd, "w", encoding="utf-8-sig", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=COLUNAS, delimiter=delim, extrasaction="ignore")
        escritor.writeheader()
        for l in linhas:
            escritor.writerow({c: l.get(c, "") or "" for c in COLUNAS})
    os.replace(tmp, caminho)


def proximo_degrau(por_dia):
    for valor, dias in ESCADA:
        if valor > por_dia + 0.01:
            return f"R$ {valor} por dia por {dias} dias" if dias else f"R$ {valor} por dia, enquanto as métricas segurarem"
    return "Manter R$ 100 por dia enquanto as métricas segurarem"


def decidir(l):
    inv = numero(l.get("Investimento total (R$)"))
    vis = numero(l.get("Visitas ao perfil"))
    seg = numero(l.get("Novos seguidores"))
    dias = numero(l.get("Dias"))
    for c in CALCULADAS:
        l[c] = ""
    if not inv or not vis:
        return None
    custo = inv / vis
    taxa = (seg / vis) if seg is not None else None
    l["Custo por visita (R$)"] = reais(custo)
    l["Visita que virou seguidor (%)"] = porcento(taxa)
    l["Custo por seguidor (R$)"] = reais(inv / seg) if seg else ""
    if dias is not None and dias < DIAS_MINIMOS:
        l["Decisão"] = "Esperar: ler com 3 dias"
        return "esperar"
    if custo > CORTE_CUSTO:
        l["Decisão"] = "Desligar"
        l["Próximo degrau"] = "Trocar a frase ou a cena, ou entrar uma peça da reserva"
        return "desligar"
    if taxa is not None and taxa < MIN_SEGUIDOR:
        if custo < CUSTO_MUITO_BAIXO:
            l["Decisão"] = "Muito barata e pouca gente seguindo: apertar os interesses"
        else:
            l["Decisão"] = "Custo bom, pouca gente seguindo: revisar"
        l["Próximo degrau"] = "Não subir antes de revisar"
        return "revisar"
    por_dia = inv / dias if dias else inv
    l["Decisão"] = "Manter e subir um degrau"
    if taxa is None:
        l["Decisão"] = "Custo bom: falta o número de seguidores pra decidir a subida"
        return "incompleta"
    l["Próximo degrau"] = proximo_degrau(por_dia)
    return "subir"


def cmd_gerar(args):
    if not args:
        sair(__doc__)
    saida = args[0]
    if os.path.exists(saida):
        sair(f"A planilha já existe: {saida}. Use 'ler' pra decidir ou 'acrescentar' pra um lote novo.")
    if len(args) > 1:
        linhas = pecas_do_lote(args[1])
    else:
        linhas = []
        for i in range(1, 11):
            l = {c: "" for c in COLUNAS}
            l["Peça"] = f"Lote 1 · StoryAd {i}"
            l["Tipo"] = "StoryAd"
            linhas.append(l)
    gravar(saida, linhas)
    print(f"Planilha criada: {saida} ({len(linhas)} linhas)")


def cmd_acrescentar(args):
    if len(args) < 2:
        sair(__doc__)
    planilha, lote = args[0], args[1]
    linhas, delim = ler_planilha(planilha)
    novas = pecas_do_lote(lote)
    existentes = {l.get("Peça", "") for l in linhas}
    novas = [n for n in novas if n["Peça"] not in existentes]
    gravar(planilha, linhas + novas, delim)
    print(f"{len(novas)} linhas acrescentadas em {planilha}")


def cmd_ler(args):
    if not args:
        sair(__doc__)
    planilha = args[0]
    linhas, delim = ler_planilha(planilha)
    resultado = {}
    for l in linhas:
        d = decidir(l)
        if d:
            resultado.setdefault(d, []).append(l)
    gravar(planilha, linhas, delim)

    lidas = [l for grupo in resultado.values() for l in grupo]
    print(f"Planilha lida: {planilha}")
    print(f"Peças com números: {len(lidas)} de {len(linhas)}\n")
    for l in lidas:
        print(f"- {l['Peça']}: custo por visita R$ {l['Custo por visita (R$)'] or '?'}, "
              f"seguidor {l['Visita que virou seguidor (%)'] or '?'} · {l['Decisão']}"
              + (f" · {l['Próximo degrau']}" if l["Próximo degrau"] else ""))

    com_taxa = [l for l in lidas if l["Visita que virou seguidor (%)"]]
    baixas = [l for l in com_taxa if (numero(l["Visita que virou seguidor (%)"]) or 0) / 100 < MIN_SEGUIDOR]
    if len(com_taxa) >= 3 and len(baixas) == len(com_taxa):
        print("\nTodas abaixo de 10% virando seguidor: o problema está no perfil "
              "(bio, destaques, feed parado ou story parado), não nos StoryAds.")
    caras = [l for l in lidas if (numero(l["Custo por visita (R$)"]) or 0) > CORTE_CUSTO]
    if len(lidas) >= 3 and len(caras) == len(lidas):
        print("\nTodas acima de R$ 0,25 por visita: a cena ou a frase não está parando o polegar. "
              "Reescreva o lote antes de subir orçamento.")
    vencedoras = sorted((l for l in lidas if l["Custo por visita (R$)"]
                         and numero(l["Custo por visita (R$)"]) <= CORTE_CUSTO),
                        key=lambda l: numero(l["Custo por visita (R$)"]))[:3]
    if vencedoras:
        print("\nBase do próximo lote (menor custo por visita):")
        for l in vencedoras:
            extra = " · ".join(x for x in (l.get("Gancho"), l.get("Estrutura")) if x)
            print(f"- {l['Peça']} · R$ {l['Custo por visita (R$)']}" + (f" · {extra}" if extra else ""))


def main():
    if len(sys.argv) < 2:
        sair(__doc__)
    comando, args = sys.argv[1], sys.argv[2:]
    comandos = {"gerar": cmd_gerar, "acrescentar": cmd_acrescentar, "ler": cmd_ler}
    if comando not in comandos:
        sair(__doc__)
    comandos[comando](args)


if __name__ == "__main__":
    main()
