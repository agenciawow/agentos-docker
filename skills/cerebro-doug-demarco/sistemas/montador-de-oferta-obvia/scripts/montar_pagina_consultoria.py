"""Monta a página de consultoria da pessoa, no shell do Montador de Oferta Óbvia.

Só usa a biblioteca padrão do Python 3. O shell é lido de
sistemas/montador-de-oferta-obvia/assets/pagina-consultoria-shell.html, a partir da pasta deste
script, então o comando funciona de qualquer pasta de trabalho.

Uso:
    python3 [pasta da skill]/sistemas/montador-de-oferta-obvia/scripts/montar_pagina_consultoria.py pagina.json entregaveis/montador-de-oferta-obvia/pagina-consultoria.html

Formato do JSON:
{
  "nome": "Nome como ela quer aparecer",
  "o_que_faz": "o que ela faz, em até 6 palavras",
  "inscricao": "opcional: a inscrição no conselho, quando a regra exige",
  "servico": "Consultoria",
  "promessa": "Eu te ajudo a [resultado] em [prazo], mesmo [objeção].",
  "linha_de_baixo": "Consultoria individual para [quem]. [encontros, duração, o que entrega e WhatsApp].",
  "aviso": "Isso é pra quem já [situação]. Se você ainda [outra situação], essa página não é pra você.",
  "situacoes": ["Você ...", "Você ...", "Você ...", "Você ...", "Você ..."],
  "titulo_provas": "opcional: Quem já fez (padrão) ou Experiência",
  "provas": ["[quem], [prazo]: [o que mudou, com número]", "Eu mesma: ..."],
  "preco": {"a_vista": "R$0.000", "detalhe": "opcional: parcelado e vagas reais"},
  "whatsapp": "código do país, DDD e número, de qualquer país",
  "mensagem_whatsapp": "Oi, [primeiro nome]. Vi a página da [nome do serviço]. Meu caso é:",
  "botao": "Quero a consultoria",
  "cor_destaque": "opcional: a cor da marca dela, #RRGGBB"
}

Regras:
- Sem "preco" (ou com null), o bloco de preço sai da página. Preço é sempre do pacote.
- Sem "provas", entra um marcador amarelo pedindo a prova. Prova nunca é inventada.
- "situacoes" precisa ter de 5 a 7 itens, cada um começando com "Você".
- Sem "whatsapp", o botão usa o número de exemplo 5500000000000, o marcador amarelo aparece embaixo
  do botão e o ponto entra em "faltam".
  O número aceita qualquer país: só dígitos, com o código do país na frente (55 Brasil,
  351 Portugal, 1 Estados Unidos), sem + e sem zero na frente.
- Sem "mensagem_whatsapp", a mensagem sai "Oi, [primeiro nome]. Vi a página de [serviço]. Meu caso é:".
- Sem "cor_destaque", fica o verde do shell. Com cor clara, o texto do botão e os títulos saem escuros.
- Todo marcador entre colchetes sai em amarelo e entra em "faltam".
- O script para com erro, sem gravar nada, se sobrar {{CAMPO}} do shell, se aparecer palavra proibida,
  travessão, ponto e vírgula ou emoji no texto, se o número tiver menos de 8 ou mais de 15 dígitos,
  ou se faltar campo obrigatório.

A última linha impressa é um JSON com "arquivos", "faltam" e "avisos".
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

SHELL = Path(__file__).resolve().parent.parent / "assets" / "pagina-consultoria-shell.html"
COR_PADRAO_BOTAO = "#1e9e4a"
COR_PADRAO_TITULOS = "#1e7a3c"
FUNDO = "#fafaf7"
NUMERO_DE_EXEMPLO = "5500000000000"
OBRIGATORIOS = ["nome", "o_que_faz", "servico", "promessa", "linha_de_baixo", "situacoes", "botao"]
PROIBIDAS = [
    "transformação", "jornada", "potencial", "mindset", "desbloquear", "exclusivo", "exclusiva",
    "humanizado", "humanizada", "investimento de apenas", "marcar uma call", "saiba mais",
    "entre em contato",
]
MARCADOR = re.compile(r"\[[^\[\]\n]{2,}\]")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿︀-️]")


def esc(texto):
    """Escapa o texto e pinta de amarelo cada marcador entre colchetes."""
    limpo = html.escape(str(texto), quote=False)
    return MARCADOR.sub(lambda m: f'<span class="mk">{m.group(0)}</span>', limpo)


def luminancia(hexa):
    canais = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lineares = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * lineares[0] + 0.7152 * lineares[1] + 0.0722 * lineares[2]


def contraste(a, b):
    la, lb = luminancia(a), luminancia(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def cores(valor, avisos):
    if not valor:
        return COR_PADRAO_BOTAO, "#ffffff", COR_PADRAO_TITULOS
    v = str(valor).strip()
    if re.fullmatch(r"#[0-9a-fA-F]{3}", v):
        v = "#" + "".join(c * 2 for c in v[1:])
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", v):
        avisos.append(f'cor_destaque "{valor}" fora do formato #RRGGBB. Usei o verde do shell.')
        return COR_PADRAO_BOTAO, "#ffffff", COR_PADRAO_TITULOS
    v = v.lower()
    texto = "#ffffff" if contraste(v, "#ffffff") >= contraste(v, "#1f1f1f") else "#1f1f1f"
    titulos = v if contraste(v, FUNDO) >= 3 else "#1f1f1f"
    return v, texto, titulos


def aviso_html(texto):
    t = " ".join(str(texto).split())
    m = re.match(r"(.+?[.!?])\s+(.+)$", t)
    if m:
        return f"<strong>{esc(m.group(1))}</strong> {esc(m.group(2))}"
    return f"<strong>{esc(t)}</strong>"


def numero_whatsapp(dados, erros, faltam):
    bruto = dados.get("whatsapp")
    if not bruto:
        faltam.append("[A CONFIRMAR: o WhatsApp com o código do país, o DDD e o número]")
        return NUMERO_DE_EXEMPLO
    numero = re.sub(r"\D", "", str(bruto))
    if numero.startswith("00"):
        numero = numero[2:]
    if not 8 <= len(numero) <= 15 or numero.startswith("0"):
        erros.append(
            "whatsapp precisa ter o código do país, o DDD e o número, de 8 a 15 dígitos, sem zero "
            f"na frente (55 Brasil, 351 Portugal, 1 Estados Unidos): {bruto}"
        )
    if numero == NUMERO_DE_EXEMPLO:
        faltam.append("[A CONFIRMAR: o WhatsApp com o código do país, o DDD e o número]")
    return numero


def trocar(pagina, campo, valor):
    return re.sub(r"\{\{" + re.escape(campo) + r"(?::[^{}]*)?\}\}", lambda _: valor, pagina)


def lista(itens):
    return "".join(f"<li>{esc(i)}</li>\n" for i in itens)


def texto_visivel(pagina):
    corpo = pagina.split("<body>", 1)[-1]
    corpo = re.sub(r"<[^>]+>", " ", corpo)
    return html.unescape(corpo)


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
    erros, avisos, faltam = [], [], []
    for campo in OBRIGATORIOS:
        if not dados.get(campo):
            erros.append(f"falta o campo {campo}. Dado que ela não deu entra como marcador, nunca vazio.")
    if erros:
        return "", faltam, avisos, erros

    situacoes = [s for s in dados["situacoes"] if str(s).strip()]
    if not 5 <= len(situacoes) <= 7:
        erros.append(f"situacoes precisa ter de 5 a 7 itens, veio com {len(situacoes)}.")
    for s in situacoes:
        if not str(s).strip().startswith(("Você", "[")):
            avisos.append(f'situação que não começa com "Você": {s}')
    provas = [p for p in dados.get("provas") or [] if str(p).strip()]
    if not provas:
        provas = ["[PROVA: resultado de um cliente com número e prazo]"]
    if not dados.get("aviso"):
        avisos.append("Sem o aviso de quem não é, logo depois da promessa.")

    botao, texto_botao, titulos = cores(dados.get("cor_destaque"), avisos)
    numero = numero_whatsapp(dados, erros, faltam)
    primeiro_nome = str(dados.get("primeiro_nome") or str(dados["nome"]).split()[0])
    mensagem = dados.get("mensagem_whatsapp") or f"Oi, {primeiro_nome}. Vi a página de {dados['servico']}. Meu caso é:"

    pagina = SHELL.read_text(encoding="utf-8")
    preco = dados.get("preco")
    if isinstance(preco, str):
        preco = {"a_vista": preco}
    if not preco or not preco.get("a_vista"):
        pagina = re.sub(r"<!-- PREÇO:.*?<!-- FIM DO PREÇO -->\n*", "", pagina, flags=re.S)
    elif not preco.get("detalhe"):
        pagina = "\n".join(l for l in pagina.split("\n") if "{{PARCELADO E VAGAS REAIS}}" not in l)
    pagina = re.sub(r"[ \t]*<!--.*?-->[ \t]*\n?", "", pagina, flags=re.S)

    titulo = html.escape(f"{MARCADOR.sub('', str(dados['nome'])).strip()} · {dados['servico']}", quote=False)
    pagina = pagina.replace("<title>{{NOME}} · {{SERVIÇO}}</title>", f"<title>{titulo}</title>")
    if dados.get("inscricao"):
        pagina = trocar(pagina, "INSCRIÇÃO NO CONSELHO", esc(dados["inscricao"]))
    else:
        pagina = pagina.replace('<span class="registro">{{INSCRIÇÃO NO CONSELHO}}</span>', "")
    if dados.get("aviso"):
        pagina = trocar(pagina, "AVISO DE QUEM NÃO É", aviso_html(dados["aviso"]))
    else:
        pagina = "\n".join(l for l in pagina.split("\n") if "{{AVISO DE QUEM NÃO É}}" not in l)
    pagina = re.sub(r"(?:<li>\{\{SITUAÇÃO \d+\}\}</li>\n)+", lambda _: lista(situacoes), pagina)
    pagina = re.sub(r"(?:<li>\{\{PROVA \d+\}\}</li>\n)+", lambda _: lista(provas), pagina)
    if dados.get("titulo_provas"):
        pagina = pagina.replace("<h2>Quem já fez</h2>", f"<h2>{esc(dados['titulo_provas'])}</h2>")

    trocas = {
        "COR DO BOTÃO": botao,
        "COR DO TEXTO DO BOTÃO": texto_botao,
        "COR DOS TÍTULOS": titulos,
        "NOME": esc(dados["nome"]),
        "O QUE FAZ": esc(dados["o_que_faz"]),
        "PROMESSA": esc(dados["promessa"]),
        "LINHA DE BAIXO": esc(dados["linha_de_baixo"]),
        "PREÇO DO PACOTE": esc((preco or {}).get("a_vista", "")),
        "PARCELADO E VAGAS REAIS": esc((preco or {}).get("detalhe", "")),
        "WHATSAPP SÓ DÍGITOS": numero,
        "MENSAGEM CODIFICADA": html.escape(quote(str(mensagem), safe=""), quote=True),
        "TEXTO DO BOTÃO": esc(dados["botao"]),
    }
    for campo, valor in trocas.items():
        pagina = trocar(pagina, campo, valor)
    if numero == NUMERO_DE_EXEMPLO:
        aviso_numero = (
            '\n<p class="sub" style="margin:16px 0 0"><span class="mk">'
            "[A CONFIRMAR: o WhatsApp com o código do país, o DDD e o número]</span></p>"
        )
        pagina = re.sub(r'(<a class="botao".*?</a>)', lambda m: m.group(1) + aviso_numero, pagina, count=1, flags=re.S)

    sobras = sorted(set(re.findall(r"\{\{[^{}]*\}\}", pagina)))
    if sobras:
        erros.append("sobrou campo do shell sem preencher: " + ", ".join(sobras))
    baixo = pagina.lower()
    for tag in ("<script", "<form", "<img"):
        if tag in baixo:
            erros.append(f"a página não leva {tag}>.")
    externos = [u for u in re.findall(r'(?:src|href)="(https?://[^"]+)"', pagina) if not u.startswith("https://wa.me/")]
    if externos:
        erros.append("link externo além do WhatsApp: " + ", ".join(externos))
    if not re.search(r'href="https://wa\.me/\d{8,15}\?text=[^"\s]+"', pagina):
        erros.append("o botão precisa do link https://wa.me/[número com código do país]?text=[mensagem codificada].")
    visivel = texto_visivel(pagina)
    visivel_baixo = visivel.lower()
    for p in PROIBIDAS:
        if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", visivel_baixo):
            erros.append(f"palavra ou expressão proibida na página: {p}")
    if re.search("[—–]", visivel):
        erros.append("travessão no texto. Troque por ponto ou vírgula.")
    if ";" in visivel:
        erros.append("ponto e vírgula no texto. Troque por ponto ou vírgula.")
    if EMOJI.search(visivel):
        erros.append("emoji no texto.")

    for m in marcadores(dados, []):
        if m not in faltam:
            faltam.append(m)
    if provas[0].startswith("[PROVA") and provas[0] not in faltam:
        faltam.append(provas[0])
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
        print(f"{len(faltam)} ponto(s) em amarelo: a página é rascunho até ela trocar cada um.")
    print(json.dumps({"arquivos": [str(saida)], "faltam": faltam, "avisos": avisos}, ensure_ascii=False))


if __name__ == "__main__":
    main()
