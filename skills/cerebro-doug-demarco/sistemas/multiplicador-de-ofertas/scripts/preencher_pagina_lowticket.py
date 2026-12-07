#!/usr/bin/env python3
"""Preenche a página de venda do produto no molde de página de captura de cinco blocos.

Uso:
    python3 preencher_pagina_lowticket.py pagina-tokens.json pagina-nome.html

O JSON:
    {
      "restricao_real": false,
      "anuncio_meta": false,
      "tokens": {"COLOR_PRIMARY": "#2f5d50", "OFFER_NAME": "...", "BRAND_NAME": "@...", ...}
    }

    restricao_real  true só com data de fechamento, vaga limitada ou preço que sobe numa data confirmada.
                    false apaga a barra de aviso e a linha de reforço.
    anuncio_meta    true quando a marca roda anúncio no Instagram ou no Facebook. false apaga o aviso da Meta.
    tokens          os textos, as cores e as fontes, na tabela de formato-pagina-lowticket.md.

O shell mora em ../assets/pagina-lowticket-shell.html, a partir deste arquivo, e nunca é alterado.
Cor que faltar é derivada da cor principal. Fonte que faltar vira Poppins e Inter. A cor principal é obrigatória.
Com internet, confere se cada fonte existe no Google Fonts: nome que não existe vira a padrão, com aviso.
Reprova (código 1) se faltar texto obrigatório, se o texto tiver travessão, ponto e vírgula, emoji, aspas curvas,
tu ou palavra comum sem acento, ou se sobrar qualquer token. A última linha da saída é um JSON com o arquivo,
o que falta confirmar e os avisos. Só usa a biblioteca padrão do Python 3.
"""
import html, json, os, re, sys, urllib.error, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
SHELL = os.path.join(AQUI, os.pardir, 'assets', 'pagina-lowticket-shell.html')

TEXTO_OBRIGATORIO = ['OFFER_NAME', 'BRAND_NAME', 'HEADLINE', 'HEADLINE_HIGHLIGHT', 'SUBHEAD',
                     'VIDEOCARD_TITLE', 'VIDEOCARD_TAG', 'CTA_PRIMARY', 'TRUST_LINE', 'CHECKLIST_HEADLINE']
TEXTO_OBRIGATORIO += [f'ITEM_{i}_{p}' for i in range(1, 7) for p in ('LEAD', 'REST')]
TEXTO_OBRIGATORIO += ['CTA_SECONDARY', 'RESULTS_DISCLAIMER']
TEXTO_RESTRICAO = ['URGENCY_LINE', 'SCARCITY_LINE']
LINKS = ['CHECKOUT_URL', 'LINK_TERMOS', 'LINK_PRIVACIDADE', 'LINK_CONTATO']
CORES = ['COLOR_PRIMARY', 'COLOR_PRIMARY_DARK', 'COLOR_ACTION', 'COLOR_ACTION_DARK',
         'COLOR_INK', 'COLOR_GREY', 'COLOR_SOFT', 'COLOR_LINE']
FONTES = ['FONT_DISPLAY', 'FONT_BODY']

TRAVESSAO = re.compile('[—–]')
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿︀-️\U0001F1E6-\U0001F1FF]')
ASPAS_CURVAS = re.compile('[“”‘’]')
TU = re.compile(r'\b(tu|teu|tua|teus|tuas|contigo)\b', re.I)
SEM_ACENTO = re.compile(r'(^|[^-\w])(voce|voces|nao|tambem|porem|entao|\w+coes|\w{3,}cao)([^-\w]|$)', re.I)
A_CONFIRMAR = re.compile(r'\[A CONFIRMAR[^\]]*\]')
TOKEN = re.compile(r'\{\{([A-Z0-9_]+)\}\}')


def hex_ok(v):
    v = (v or '').strip()
    if re.fullmatch(r'#[0-9a-fA-F]{3}', v):
        v = '#' + ''.join(c * 2 for c in v[1:])
    return v.lower() if re.fullmatch(r'#[0-9a-fA-F]{6}', v) else None


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def para_hex(c):
    return '#' + ''.join(f'{max(0, min(255, round(x))):02x}' for x in c)


def escurecer(h, f=0.8):
    return para_hex([x * f for x in rgb(h)])


def clarear(h, parte=0.08):
    return para_hex([x * parte + 255 * (1 - parte) for x in rgb(h)])


def luz(h):
    def canal(x):
        x = x / 255
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = (canal(x) for x in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    la, lb = sorted([luz(a), luz(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def escuro_legivel(h, fundo, alvo=4.5):
    """O tom escuro derivado da cor dela: escurece até o texto ficar legível sobre o fundo."""
    f = 0.8
    while f > 0.15 and contraste(para_hex([x * f for x in rgb(h)]), fundo) < alvo:
        f -= 0.05
    return para_hex([x * f for x in rgb(h)])


def fonte_existe(nome):
    """True se a fonte existe no Google Fonts, False se não existe, None se não deu pra conferir (sem internet)."""
    url = 'https://fonts.googleapis.com/css2?family=' + nome.strip().replace(' ', '+') + '&display=swap'
    try:
        urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=6).read(100)
        return True
    except urllib.error.HTTPError as e:
        return False if e.code == 400 else None
    except Exception:
        return None


def conferir_fontes(fonte, padrao, avisos):
    """Nome que não existe no Google Fonts derruba o CSS das duas fontes. Troca pela padrão e avisa."""
    sem_rede = False
    for k in fonte:
        r = fonte_existe(fonte[k])
        if r is False:
            avisos.append(f'{k}: a fonte "{fonte[k]}" não existe no Google Fonts. Entrou {padrao[k]} no lugar. Peça o nome exato ou a mais parecida do Google e rode de novo.')
            fonte[k] = padrao[k]
        elif r is None:
            sem_rede = True
    if sem_rede:
        avisos.append('não deu pra conferir as fontes no Google Fonts (sem internet). Confira se o nome está igual ao do site, senão a página cai na fonte do sistema.')


def checar_texto(nome, v, erros):
    for rx, motivo in [(TRAVESSAO, 'travessão'), (EMOJI, 'emoji'), (ASPAS_CURVAS, 'aspas curvas'),
                       (TU, 'tu ou teu (sempre você)')]:
        if rx.search(v):
            erros.append(f'{nome}: {motivo}')
    if ';' in v:
        erros.append(f'{nome}: ponto e vírgula')
    m = SEM_ACENTO.search(v)
    if m:
        erros.append(f'{nome}: palavra sem acento: "{m.group(2)}"')
    if '{{' in v or '}}' in v:
        erros.append(f'{nome}: chaves de token dentro do texto')


def texto_html(v):
    v = html.escape(v, quote=False)
    return re.sub(r'&lt;br\s*/?&gt;', '<br>', v)


def sair(erros, avisos=None):
    for e in erros:
        print('ERRO ', e)
    print(json.dumps({'arquivo': None, 'erros': erros, 'avisos': avisos or []}, ensure_ascii=False))
    sys.exit(1)


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    entrada, saida = sys.argv[1], sys.argv[2]
    try:
        dados = json.load(open(entrada, encoding='utf-8'))
    except Exception as e:
        sair([f'não consegui ler o JSON {entrada}: {e}'])
    shell = open(SHELL, encoding='utf-8').read()
    erros, avisos, faltam = [], [], []

    for chave in ('restricao_real', 'anuncio_meta'):
        if not isinstance(dados.get(chave), bool):
            erros.append(f'"{chave}" precisa ser true ou false. Pergunte, nunca suponha.')
    restricao = dados.get('restricao_real') is True
    meta = dados.get('anuncio_meta') is True
    tk = {k: (v.strip() if isinstance(v, str) else v) for k, v in (dados.get('tokens') or {}).items()}

    do_shell = set(TOKEN.findall(shell))
    for k in tk:
        if k not in do_shell:
            avisos.append(f'token que o shell não usa, ignorado: {k}')

    obrigatorios = TEXTO_OBRIGATORIO + (TEXTO_RESTRICAO if restricao else [])
    for k in obrigatorios:
        if not isinstance(tk.get(k), str) or not tk.get(k):
            erros.append(f'falta o texto {k}')
    if not restricao:
        for k in TEXTO_RESTRICAO:
            if tk.get(k):
                avisos.append(f'{k} ignorado: sem restrição real, a barra de aviso e a linha de reforço saem')

    # cores: a principal é dela, o resto deriva
    cor = {}
    principal = hex_ok(tk.get('COLOR_PRIMARY'))
    if not principal:
        erros.append('falta COLOR_PRIMARY em hexadecimal (#rrggbb). A cor é da marca dela: pergunte.')
    else:
        acao = hex_ok(tk.get('COLOR_ACTION')) or principal
        padrao = {'COLOR_PRIMARY': principal, 'COLOR_PRIMARY_DARK': escuro_legivel(principal, clarear(principal, 0.12)),
                  'COLOR_ACTION': acao, 'COLOR_ACTION_DARK': escuro_legivel(acao, '#ffffff'),
                  'COLOR_INK': '#15161a', 'COLOR_GREY': '#5a5e66',
                  'COLOR_SOFT': clarear(principal, 0.07), 'COLOR_LINE': '#e7ebed'}
        for k in CORES:
            if tk.get(k) and not hex_ok(tk[k]):
                erros.append(f'{k} fora do formato #rrggbb: {tk[k]}')
            cor[k] = hex_ok(tk.get(k)) or padrao[k]
        if contraste('#ffffff', cor['COLOR_ACTION']) < 3:
            avisos.append(f'o texto branco do botão fica com contraste {contraste("#ffffff", cor["COLOR_ACTION"]):.1f}:1, abaixo de 3:1. Peça a ela um tom mais escuro pra COLOR_ACTION.')
        if contraste('#ffffff', cor['COLOR_ACTION_DARK']) < 3:
            avisos.append('o destaque da headline (COLOR_ACTION_DARK) fica claro demais no fundo branco.')
        if contraste('#ffffff', cor['COLOR_PRIMARY_DARK']) < 3:
            avisos.append('o texto do selo do topo (COLOR_PRIMARY_DARK) fica claro demais no fundo branco.')

    fonte = {}
    for k, pad in zip(FONTES, ('Poppins', 'Inter')):
        v = tk.get(k) or pad
        if not re.fullmatch(r'[A-Za-z0-9 ]{2,40}', v):
            erros.append(f'{k} precisa ser o nome de uma fonte do Google Fonts, só letras, números e espaço: {v}')
        fonte[k] = v

    for k in obrigatorios + ['PAGE_TITLE']:
        if isinstance(tk.get(k), str) and tk[k]:
            checar_texto(k, tk[k], erros)
            for m in A_CONFIRMAR.findall(tk[k]):
                faltam.append(f'{k}: {m}')

    if erros:
        sair(erros, avisos)
    conferir_fontes(fonte, {'FONT_DISPLAY': 'Poppins', 'FONT_BODY': 'Inter'}, avisos)

    links = {}
    for k in LINKS:
        v = tk.get(k) or ('#LINK_DE_PAGAMENTO' if k == 'CHECKOUT_URL' else '#')
        links[k] = v
    if links['CHECKOUT_URL'].startswith('#'):
        faltam.append(f'CHECKOUT_URL: o link de pagamento (os dois botões apontam pra {links["CHECKOUT_URL"]})')
    rodape_vazio = [k for k in LINKS[1:] if links[k] == '#']
    if rodape_vazio:
        avisos.append('links do rodapé ainda em #: ' + ', '.join(rodape_vazio))

    t = shell
    # 1. apaga o comentário de instruções do topo
    antes, depois = t.split('<head>', 1)
    t = re.sub(r'<!--.*?-->\n?', '', antes, flags=re.S) + '<head>' + depois

    # 2. barra de aviso e linha de reforço: só com restrição real
    if restricao:
        t, n1 = re.subn(r'<!-- 1\. BARRA DE AVISO.*?-->\n', '', t, flags=re.S)
        t, n2 = re.subn(r'  <!-- LINHA DE REFORÇO.*?-->\n', '', t, flags=re.S)
    else:
        t, n1 = re.subn(r'<!-- 1\. BARRA DE AVISO.*?-->\n<div class="urgency">\{\{URGENCY_LINE\}\}</div>\n\n', '', t, flags=re.S)
        t, n2 = re.subn(r'  <!-- LINHA DE REFORÇO.*?-->\n  <p class="reinforce"[^>]*>\{\{SCARCITY_LINE\}\}</p>\n', '', t, flags=re.S)
    if n1 != 1 or n2 != 1:
        sair(['o shell mudou: não achei a barra de aviso ou a linha de reforço'])

    # 3. aviso da Meta: só pra quem roda anúncio
    if meta:
        t, n = re.subn(r'<!-- /?META -->', '', t)
        n = n // 2
    else:
        t, n = re.subn(r'<!-- META -->.*?<!-- /META -->', '', t, flags=re.S)
    if n != 1:
        sair(['o shell mudou: não achei o aviso da Meta'])

    # 4. fontes: o endereço do Google Fonts com os nomes certos
    def familia(f):
        return f.strip().replace(' ', '+')
    if fonte['FONT_DISPLAY'] == fonte['FONT_BODY']:
        href = f'https://fonts.googleapis.com/css2?family={familia(fonte["FONT_DISPLAY"])}:wght@400;500;600;700;800;900&display=swap'
    else:
        href = (f'https://fonts.googleapis.com/css2?family={familia(fonte["FONT_DISPLAY"])}:wght@400;500;600;700;800;900'
                f'&family={familia(fonte["FONT_BODY"])}:wght@400;500;600;700&display=swap')
    t, n = re.subn(r'href="https://fonts\.googleapis\.com/css2\?[^"]*"', 'href="' + html.escape(href) + '"', t)
    if n != 1:
        sair(['o shell mudou: não achei o link das fontes'])

    # 5. os tokens
    valores = {}
    valores.update(cor)
    valores.update(fonte)
    for k in TEXTO_OBRIGATORIO + (TEXTO_RESTRICAO if restricao else []):
        valores[k] = texto_html(tk[k])
    titulo = tk.get('PAGE_TITLE') or f'{tk["OFFER_NAME"]} · {tk["BRAND_NAME"]}'
    valores['PAGE_TITLE'] = html.escape(re.sub(r'<br\s*/?>', ' ', titulo), quote=False)
    for k in LINKS:
        valores[k] = html.escape(links[k], quote=True)
    for k, v in valores.items():
        t = t.replace('{{' + k + '}}', v)

    sobra = sorted(set(TOKEN.findall(t)))
    if sobra:
        sair([f'sobrou token sem valor: {{{{{k}}}}}' for k in sobra], avisos)

    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    open(saida, 'w', encoding='utf-8').write(t)
    for a in avisos:
        print('AVISO', a)
    for f in faltam:
        print('FALTA', f)
    print(f'ok {saida} ({len(t.encode("utf-8")) // 1024} KB)')
    print(json.dumps({'arquivo': os.path.abspath(saida), 'faltam': faltam, 'avisos': avisos}, ensure_ascii=False))


if __name__ == '__main__':
    main()
