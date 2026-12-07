"""Monta a carta convite da pessoa como página HTML, no modelo do Montador de Oferta Óbvia.

Só usa a biblioteca padrão do Python 3. O modelo é lido de
sistemas/montador-de-oferta-obvia/assets/carta-convite-modelo.html, a partir da pasta deste script,
então o comando funciona de qualquer pasta de trabalho.

Uso:
    python3 [pasta da skill]/sistemas/montador-de-oferta-obvia/scripts/montar_carta_convite.py carta.json entregaveis/montador-de-oferta-obvia/carta-convite.html

O visual: fundo branco, corpo em Times New Roman 20px, coluna de 700px, rótulo pequeno, pré-headline
em negrito, headline grande na fonte de título, subheadline em itálico, linha "De:", títulos de seção
em negrito, método numerado com o nome de cada passo na fonte de título, provas com filete e círculo numerado na cor de
destaque e botão de largura cheia. A cor e a fonte são as da marca dela.

Formato do JSON. Todo campo é opcional: o que não vier simplesmente não aparece na página.
{
  "titulo_pagina": "Nome do método · Um convite",
  "rotulo": "carta convite",
  "pre_headline": "Para quem é a carta, em uma linha.",
  "headline": "Eu construí [resultado real dela, com número]...",
  "subheadline": "...e agora [o que ela faz pela pessoa].",
  "de_linha": ["De: Nome Sobrenome", "Cidade, Estado."],
  "abertura": ["Parágrafo de abertura, na voz dela.", "..."],
  "secoes": [
    {"titulo": "Opcional", "paragrafos": ["...", "..."]},
    {"titulo": "Opcional", "lista": ["benefício 1", "benefício 2"]},
    {"titulo": "O método: Nome", "paragrafos": ["..."],
     "passos": [{"passo": "NOME DO PASSO", "explicacao": "O que resolve e o que quebra sem ele."}]}
  ],
  "provas_titulo": "Quem já passou por isso",
  "provas": ["Relato real 1", "Relato real 2"],
  "chamada_paragrafos": ["Se isso faz sentido pra você, me chama no WhatsApp."],
  "chamada_botao": "Me chama no WhatsApp",
  "chamada_link": "https://wa.me/5500000000000?text=Oi%2C%20li%20a%20carta",
  "whatsapp": "use no lugar de chamada_link: código do país, DDD e número",
  "whatsapp_texto": "Oi, li a sua carta.",
  "assinatura": "Nome",
  "cor_destaque": "#020202",
  "fonte_titulo": "Lilita One"
}

Regras:
- Sem "cor_destaque", o botão, o filete e o círculo numerado dos passos saem em #020202. Com ela, os três usam a cor da marca. Sem "fonte_titulo", o título sai em Lilita One.
  A fonte é buscada no Google Fonts. Fonte do sistema (Georgia, Arial) dispensa a busca.
- "de_linha" aceita uma linha só (texto) ou várias (lista).
- Sem "chamada_link", o botão usa "whatsapp" (com o código do país, de qualquer país) e "whatsapp_texto".
- Se "provas" vier vazio ou ausente, a seção de provas não aparece. A carta funciona sem prova,
  e prova inventada nunca entra.
- Todo [A CONFIRMAR: ...] sai em amarelo e entra na lista "faltam" da última linha.
- Os JSONs da versão anterior continuam funcionando: os campos novos ausentes não aparecem.
- Se sobrar algum {{CAMPO}} do modelo, o script para com erro e não grava nada.

A última linha impressa é um JSON com "arquivos", "faltam" e "avisos".
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

MODELO = Path(__file__).resolve().parent.parent / "assets" / "carta-convite-modelo.html"
COR_PADRAO = "#020202"
FONTE_PADRAO = "Lilita One"
FONTES_DO_SISTEMA = {
    "georgia", "times new roman", "times", "arial", "arial black", "helvetica", "verdana",
    "tahoma", "trebuchet ms", "courier new", "impact", "garamond", "palatino",
}
MARCADOR = re.compile(r"\[[^\[\]\n]{2,}\]")
LINHAS_OPCIONAIS = ["ROTULO", "PRE_HEADLINE", "HEADLINE", "SUBHEADLINE", "DE_LINHA", "ASSINATURA"]


def lista_de(valor):
    if valor is None:
        return []
    if isinstance(valor, str):
        return [valor]
    return list(valor)


def esc(texto):
    """Escapa o texto e pinta de amarelo cada marcador entre colchetes."""
    limpo = html.escape(str(texto), quote=False)
    return MARCADOR.sub(lambda m: f'<span class="mk">{m.group(0)}</span>', limpo)


def paragrafos(itens, indent="  "):
    return "\n".join(f"{indent}<p>{esc(p)}</p>" for p in lista_de(itens) if str(p).strip())


def cor_valida(valor, avisos):
    if not valor:
        return COR_PADRAO
    v = str(valor).strip()
    if re.fullmatch(r"#[0-9a-fA-F]{6}", v):
        return v.lower()
    if re.fullmatch(r"#[0-9a-fA-F]{3}", v):
        return "#" + "".join(c * 2 for c in v[1:]).lower()
    avisos.append(f'cor_destaque "{v}" fora do formato #RRGGBB. Usei {COR_PADRAO}.')
    return COR_PADRAO


def luminancia(hexa):
    canais = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lineares = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * lineares[0] + 0.7152 * lineares[1] + 0.0722 * lineares[2]


def texto_do_botao(hexa):
    lum = luminancia(hexa)
    contraste_branco = 1.05 / (lum + 0.05)
    contraste_preto = (lum + 0.05) / 0.05
    return "#ffffff" if contraste_branco >= contraste_preto else "#020202"


def fonte_valida(valor, avisos):
    if not valor:
        return FONTE_PADRAO
    v = " ".join(str(valor).split())
    if re.fullmatch(r"[A-Za-z0-9 ]{2,40}", v):
        return v
    avisos.append(f'fonte_titulo "{v}" com caractere fora do nome de fonte. Usei {FONTE_PADRAO}.')
    return FONTE_PADRAO


def link_da_chamada(dados, avisos, erros):
    if dados.get("chamada_link"):
        link = str(dados["chamada_link"]).strip()
        if not (link.startswith("https://") or link.startswith("http://") or link.startswith("#")):
            erros.append(f"chamada_link precisa começar com https:// ou ser um #LINK pendente: {link}")
            return "#"
        return link
    if dados.get("whatsapp"):
        numero = re.sub(r"\D", "", str(dados["whatsapp"]))
        if numero.startswith("00"):
            numero = numero[2:]
        if not 8 <= len(numero) <= 15 or numero.startswith("0"):
            erros.append(
                "whatsapp precisa ter o código do país, o DDD e o número, de 8 a 15 dígitos, "
                f"sem zero na frente (55 Brasil, 351 Portugal, 1 Estados Unidos): {dados['whatsapp']}"
            )
            return "#"
        link = f"https://wa.me/{numero}"
        if dados.get("whatsapp_texto"):
            link += "?text=" + quote(str(dados["whatsapp_texto"]), safe="")
        avisos.append(f"Botão aponta pra wa.me/{numero}. Confira se o número começa pelo código do país.")
        return link
    avisos.append("Sem chamada_link nem whatsapp: o botão ficou sem destino.")
    return "#"


def montar_corpo(dados):
    partes = []
    if dados.get("abertura"):
        partes.append(paragrafos(dados["abertura"]))
    for secao in dados.get("secoes") or []:
        bloco = []
        if secao.get("titulo"):
            bloco.append(f"  <h3>{esc(secao['titulo'])}</h3>")
        if secao.get("paragrafos"):
            bloco.append(paragrafos(secao["paragrafos"]))
        if secao.get("lista"):
            itens = "\n".join(f"    <li>{esc(i)}</li>" for i in lista_de(secao["lista"]) if str(i).strip())
            bloco.append(f"  <ul>\n{itens}\n  </ul>")
        if secao.get("passos"):
            itens = []
            for p in secao["passos"]:
                if isinstance(p, str):
                    itens.append(f"    <li><b>{esc(p)}</b></li>")
                else:
                    explicacao = esc(p["explicacao"]) if p.get("explicacao") else ""
                    itens.append(f"    <li><b>{esc(p.get('passo', ''))}</b>{explicacao}</li>")
            bloco.append('  <ol class="metodo">\n' + "\n".join(itens) + "\n  </ol>")
        partes.append("\n".join(b for b in bloco if b))
    provas = [p for p in lista_de(dados.get("provas")) if str(p).strip()]
    if provas:
        titulo = dados.get("provas_titulo") or "Quem já passou por isso"
        partes.append(f'  <h3>{esc(titulo)}</h3>\n  <div class="provas">\n{paragrafos(provas, "    ")}\n  </div>')
    if dados.get("chamada_paragrafos"):
        partes.append(paragrafos(dados["chamada_paragrafos"]))
    return "\n\n".join(p for p in partes if p.strip())


def marcadores(valor, achados):
    if isinstance(valor, str):
        for m in MARCADOR.findall(valor):
            if m not in achados:
                achados.append(m)
    elif isinstance(valor, list):
        for item in valor:
            marcadores(item, achados)
    elif isinstance(valor, dict):
        for item in valor.values():
            marcadores(item, achados)
    return achados


def montar(dados):
    avisos, erros = [], []
    cor = cor_valida(dados.get("cor_destaque"), avisos)
    fonte = fonte_valida(dados.get("fonte_titulo"), avisos)
    link = link_da_chamada(dados, avisos, erros)

    pagina = MODELO.read_text(encoding="utf-8")
    pagina = re.sub(r"[ \t]*<!--.*?-->[ \t]*\n?", "", pagina, flags=re.S)
    if fonte.lower() in FONTES_DO_SISTEMA:
        pagina = "\n".join(l for l in pagina.split("\n") if "{{FONTE_TITULO_URL}}" not in l)

    de = "".join(f"<span>{esc(l)}</span>" for l in lista_de(dados.get("de_linha")) if str(l).strip())
    valores = {
        "TITULO_PAGINA": html.escape(str(dados.get("titulo_pagina") or "Um convite"), quote=False),
        "FONTE_TITULO_URL": quote(fonte).replace("%20", "+"),
        "FONTE_TITULO": fonte,
        "COR_DESTAQUE": cor,
        "COR_TEXTO_BOTAO": texto_do_botao(cor),
        "ROTULO": esc(dados.get("rotulo") or ""),
        "PRE_HEADLINE": esc(dados.get("pre_headline") or ""),
        "HEADLINE": esc(dados.get("headline") or ""),
        "SUBHEADLINE": esc(dados.get("subheadline") or ""),
        "DE_LINHA": de,
        "CORPO": montar_corpo(dados),
        "CHAMADA_LINK": html.escape(link, quote=True),
        "CHAMADA_BOTAO": esc(dados.get("chamada_botao") or "Me chama no WhatsApp"),
        "ASSINATURA": esc(dados.get("assinatura") or ""),
    }
    for chave in LINHAS_OPCIONAIS:
        if not valores[chave].strip():
            pagina = "\n".join(l for l in pagina.split("\n") if "{{" + chave + "}}" not in l)
    for chave, valor in valores.items():
        pagina = pagina.replace("{{" + chave + "}}", valor)

    sobras = sorted(set(re.findall(r"\{\{[^{}]*\}\}", pagina)))
    if sobras:
        erros.append("sobrou campo do modelo sem preencher: " + ", ".join(sobras))

    faltam = marcadores(dados, [])
    if link == "#":
        faltam.append("[A CONFIRMAR: o link do botão]")
    return pagina, faltam, avisos, erros


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    dados = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    pagina, faltam, avisos, erros = montar(dados)
    if erros:
        for e in erros:
            print("ERRO: " + e)
        print(json.dumps({"arquivos": [], "faltam": faltam, "erros": erros}, ensure_ascii=False))
        sys.exit(1)
    saida = Path(sys.argv[2])
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(pagina, encoding="utf-8")
    print(f"Página gerada: {saida}")
    for a in avisos:
        print("AVISO: " + a)
    if faltam:
        print(f"{len(faltam)} ponto(s) a confirmar: a carta é rascunho até ela trocar cada um.")
    print(json.dumps({"arquivos": [str(saida)], "faltam": faltam, "avisos": avisos}, ensure_ascii=False))


if __name__ == "__main__":
    main()
