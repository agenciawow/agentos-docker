#!/usr/bin/env python3
"""Preenche a página de obrigado: compra confirmada e acesso em dois passos.

Uso:
    python3 preencher_pagina_obrigado.py obrigado-tokens.json obrigado-nome.html

O JSON:
    {
      "marca_de": "pagina-tokens.json",
      "tokens": {
        "LEDE": "...",
        "PASSO_1_TITULO": "...", "PASSO_1_TEXTO": "...", "PASSO_1_ITENS": ["...", "..."], "PASSO_1_PRINT": "print-1.png",
        "PASSO_2_TITULO": "...", "PASSO_2_TEXTO": "...",
        "ALTERNATIVO_ITENS": ["...", "..."],
        "AVISO_CLIENTE": "...", "NOTA_FINAL": "..."
      }
    }

    marca_de   opcional. O JSON da página de venda, relativo a este JSON. Herda dele a marca, o nome do produto,
               as cores e as fontes. O que vier em "tokens" vence.
    tokens     a tabela de formato-pagina-obrigado.md. Os itens de lista são listas. O texto aceita **negrito** e
               [texto](https://link). Print é o caminho de uma imagem real (relativo a este JSON), embutida no HTML.

Bloco opcional sem dado sai inteiro: o aviso pra quem já é cliente, as listas, os prints, o caminho alternativo,
a nota final e o site do rodapé. O shell mora em ../assets/pagina-obrigado-shell.html, a partir deste arquivo.
Com internet, confere se cada fonte existe no Google Fonts: nome que não existe vira a padrão, com aviso.
Reprova (código 1) se faltar texto obrigatório, se o texto tiver travessão, ponto e vírgula, emoji, aspas curvas,
tu ou palavra comum sem acento, se um print não existir, ou se sobrar qualquer token. A última linha da saída é
um JSON com o arquivo, o que falta confirmar e os avisos. Só usa a biblioteca padrão do Python 3.
"""
import base64, datetime, html, json, os, re, sys, urllib.error, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
SHELL = os.path.join(AQUI, os.pardir, 'assets', 'pagina-obrigado-shell.html')

OBRIGATORIO = ['BRAND_NAME', 'LEDE', 'PASSO_1_TITULO', 'PASSO_1_TEXTO', 'PASSO_2_TITULO', 'PASSO_2_TEXTO']
COM_MARCACAO = ['LEDE', 'AVISO_CLIENTE', 'PASSO_1_TEXTO', 'PASSO_2_TEXTO', 'NOTA_FINAL']
SIMPLES = ['BRAND_NAME', 'OFFER_NAME', 'STATUS', 'TITULO', 'PASSO_1_TITULO', 'PASSO_2_TITULO',
           'ALTERNATIVO_TITULO', 'PAGE_TITLE', 'META_DESCRIPTION', 'RODAPE_ANO', 'RODAPE_SITE',
           'PASSO_1_PRINT_ALT', 'PASSO_2_PRINT_ALT', 'ALTERNATIVO_PRINT_ALT']
LISTAS = ['PASSO_1_ITENS', 'PASSO_2_ITENS', 'ALTERNATIVO_ITENS']
PRINTS = ['PASSO_1_PRINT', 'PASSO_2_PRINT', 'ALTERNATIVO_PRINT']
DA_MARCA = ['BRAND_NAME', 'OFFER_NAME', 'COLOR_PRIMARY', 'COLOR_PRIMARY_DARK', 'COLOR_INK', 'FONT_DISPLAY', 'FONT_BODY']
MIME = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.gif': 'image/gif'}

TRAVESSAO = re.compile('[—–]')
EMOJI = re.compile('[\U0001F000-\U0001FAFF☀-➿︀-️\U0001F1E6-\U0001F1FF]')
ASPAS_CURVAS = re.compile('[“”‘’]')
TU = re.compile(r'\b(tu|teu|tua|teus|tuas|contigo)\b', re.I)
SEM_ACENTO = re.compile(r'(^|[^-\w])(voce|voces|nao|tambem|porem|entao|\w+coes|\w{3,}cao)([^-\w]|$)', re.I)
A_CONFIRMAR = re.compile(r'\[A CONFIRMAR[^\]]*\]')
TOKEN = re.compile(r'\{\{([A-Z0-9_]+)\}\}')


def hex_ok(v):
    v = (v or '').strip() if isinstance(v, str) else ''
    if re.fullmatch(r'#[0-9a-fA-F]{3}', v):
        v = '#' + ''.join(c * 2 for c in v[1:])
    return v.lower() if re.fullmatch(r'#[0-9a-fA-F]{6}', v) else None


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def para_hex(c):
    return '#' + ''.join(f'{max(0, min(255, round(x))):02x}' for x in c)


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


def checar_texto(nome, v, erros, faltam):
    for rx, motivo in [(TRAVESSAO, 'travessão'), (EMOJI, 'emoji'), (ASPAS_CURVAS, 'aspas curvas'),
                       (TU, 'tu ou teu (sempre você)')]:
        if rx.search(v):
            erros.append(f'{nome}: {motivo}')
    if ';' in v:
        erros.append(f'{nome}: ponto e vírgula')
    m = SEM_ACENTO.search(re.sub(r'\]\([^)]*\)', ']', v))
    if m:
        erros.append(f'{nome}: palavra sem acento: "{m.group(2)}"')
    if '{{' in v or '}}' in v:
        erros.append(f'{nome}: chaves de token dentro do texto')
    for x in A_CONFIRMAR.findall(v):
        faltam.append(f'{nome}: {x}')


def marcacao(v):
    """Texto com **negrito** e [texto](link), o resto escapado."""
    v = html.escape(v, quote=True)
    v = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', v)
    return re.sub(r'\[([^\]]+)\]\(((?:https?://|mailto:|#)[^)\s]*)\)', r'<a href="\2">\1</a>', v)


def sair(erros, avisos=None):
    for e in erros:
        print('ERRO ', e)
    print(json.dumps({'arquivo': None, 'erros': erros, 'avisos': avisos or []}, ensure_ascii=False))
    sys.exit(1)


def bloco(t, nome, manter):
    abre, fecha = f'<!-- SE:{nome} -->', f'<!-- /SE:{nome} -->'
    if t.count(abre) != 1 or t.count(fecha) != 1:
        sair([f'o shell mudou: não achei o bloco {nome}'])
    if manter:
        return t.replace(abre, '').replace(fecha, '')
    return re.sub(re.escape(abre) + '.*?' + re.escape(fecha), '', t, flags=re.S)


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    entrada, saida = sys.argv[1], sys.argv[2]
    base = os.path.dirname(os.path.abspath(entrada))
    try:
        dados = json.load(open(entrada, encoding='utf-8'))
    except Exception as e:
        sair([f'não consegui ler o JSON {entrada}: {e}'])
    shell = open(SHELL, encoding='utf-8').read()
    erros, avisos, faltam = [], [], []

    tk = {}
    if dados.get('marca_de'):
        p = os.path.join(base, dados['marca_de'])
        try:
            marca = (json.load(open(p, encoding='utf-8')).get('tokens') or {})
            tk.update({k: marca[k] for k in DA_MARCA if marca.get(k)})
        except Exception as e:
            sair([f'não consegui ler a marca em {p}: {e}'])
    for k, v in (dados.get('tokens') or {}).items():
        tk[k] = v.strip() if isinstance(v, str) else v

    conhecidos = set(TOKEN.findall(shell)) | {'OFFER_NAME'}
    for k in tk:
        if k not in conhecidos:
            avisos.append(f'token que o shell não usa, ignorado: {k}')

    for k in OBRIGATORIO:
        if not isinstance(tk.get(k), str) or not tk.get(k):
            erros.append(f'falta o texto {k}')

    principal = hex_ok(tk.get('COLOR_PRIMARY'))
    if not principal:
        erros.append('falta COLOR_PRIMARY em hexadecimal (#rrggbb). Use "marca_de" com o JSON da página de venda, ou a cor que ela deu.')
    for k in ('COLOR_PRIMARY_DARK', 'COLOR_INK'):
        if tk.get(k) and not hex_ok(tk[k]):
            erros.append(f'{k} fora do formato #rrggbb: {tk[k]}')
    fonte = {}
    for k, pad in (('FONT_DISPLAY', 'Poppins'), ('FONT_BODY', 'Inter')):
        v = tk.get(k) or pad
        if not re.fullmatch(r'[A-Za-z0-9 ]{2,40}', v):
            erros.append(f'{k} precisa ser o nome de uma fonte do Google Fonts: {v}')
        fonte[k] = v

    for k in COM_MARCACAO + SIMPLES:
        if isinstance(tk.get(k), str) and tk[k]:
            checar_texto(k, tk[k], erros, faltam)
    for k in LISTAS:
        v = tk.get(k) or []
        if not isinstance(v, list) or not all(isinstance(x, str) and x.strip() for x in v):
            erros.append(f'{k} precisa ser uma lista de frases')
            continue
        for i, x in enumerate(v, 1):
            checar_texto(f'{k} item {i}', x, erros, faltam)
    if tk.get('ALTERNATIVO_TITULO') and not tk.get('ALTERNATIVO_ITENS'):
        erros.append('ALTERNATIVO_TITULO sem ALTERNATIVO_ITENS: o caminho alternativo precisa dos passos')

    imagens = {}
    for k in PRINTS:
        v = tk.get(k)
        if not v:
            continue
        if re.match(r'https?://', v):
            imagens[k] = v
            avisos.append(f'{k} aponta pra um endereço externo. Se ele sair do ar, a imagem some.')
            continue
        p = v if os.path.isabs(v) else os.path.join(base, v)
        ext = os.path.splitext(p)[1].lower()
        if not os.path.isfile(p):
            erros.append(f'{k}: o print não existe em {p}')
        elif ext not in MIME:
            erros.append(f'{k}: formato de imagem não aceito ({ext}). Use png, jpg, webp ou gif.')
        else:
            dado = open(p, 'rb').read()
            if len(dado) > 600 * 1024:
                avisos.append(f'{k} tem {len(dado) // 1024} KB. Uma versão menor deixa a página mais leve no celular.')
            imagens[k] = f'data:{MIME[ext]};base64,' + base64.b64encode(dado).decode()

    if tk.get('ALTERNATIVO_PRINT') and not tk.get('ALTERNATIVO_ITENS'):
        avisos.append('ALTERNATIVO_PRINT ignorado: sem ALTERNATIVO_ITENS, o caminho alternativo sai inteiro')
    if erros:
        sair(erros, avisos)
    conferir_fontes(fonte, {'FONT_DISPLAY': 'Poppins', 'FONT_BODY': 'Inter'}, avisos)

    suave = para_hex([x * 0.14 + 255 * 0.86 for x in rgb(principal)])
    escuro = hex_ok(tk.get('COLOR_PRIMARY_DARK')) or escuro_legivel(principal, suave)
    tinta = hex_ok(tk.get('COLOR_INK')) or '#171717'
    if contraste(escuro, suave) < 3:
        avisos.append('o texto do selo e dos números dos passos (COLOR_PRIMARY_DARK) fica fraco. Peça um tom mais escuro.')

    t = shell
    antes, depois = t.split('<head>', 1)
    t = re.sub(r'<!--.*?-->\n?', '', antes, flags=re.S) + '<head>' + depois

    t = bloco(t, 'AVISO', bool(tk.get('AVISO_CLIENTE')))
    for n in ('PASSO_1', 'PASSO_2', 'ALTERNATIVO'):
        t = bloco(t, f'{n}_PRINT', f'{n}_PRINT' in imagens)
    for n in ('PASSO_1_ITENS', 'PASSO_2_ITENS'):
        t = bloco(t, n, bool(tk.get(n)))
    t = bloco(t, 'ALTERNATIVO', bool(tk.get('ALTERNATIVO_ITENS')))
    t = bloco(t, 'NOTA_FINAL', bool(tk.get('NOTA_FINAL')))
    t = bloco(t, 'SITE', bool(tk.get('RODAPE_SITE')))
    t = re.sub(r'\n[ \t]*(?=\n)', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t)

    def familia(f):
        return f.strip().replace(' ', '+')
    if fonte['FONT_DISPLAY'] == fonte['FONT_BODY']:
        href = f'https://fonts.googleapis.com/css2?family={familia(fonte["FONT_DISPLAY"])}:wght@400;500;600;700;800&display=swap'
    else:
        href = (f'https://fonts.googleapis.com/css2?family={familia(fonte["FONT_DISPLAY"])}:wght@400;600;700;800'
                f'&family={familia(fonte["FONT_BODY"])}:wght@400;500;600;700;800&display=swap')
    t, n = re.subn(r'href="https://fonts\.googleapis\.com/css2\?[^"]*"', 'href="' + html.escape(href) + '"', t)
    if n != 1:
        sair(['o shell mudou: não achei o link das fontes'])

    produto = tk.get('OFFER_NAME') or 'seu produto'
    v = {
        'COLOR_PRIMARY': principal, 'COLOR_PRIMARY_DARK': escuro, 'COLOR_SOFT': suave, 'COLOR_INK': tinta,
        'FONT_DISPLAY': fonte['FONT_DISPLAY'], 'FONT_BODY': fonte['FONT_BODY'],
        'PAGE_TITLE': html.escape(tk.get('PAGE_TITLE') or f'Acesso · {produto}', quote=False),
        'META_DESCRIPTION': html.escape(tk.get('META_DESCRIPTION') or 'Compra confirmada. Veja como acessar o que você comprou.'),
        'STATUS': html.escape(tk.get('STATUS') or 'Compra confirmada', quote=False),
        'TITULO': html.escape(tk.get('TITULO') or 'Instruções de acesso', quote=False),
        'ALTERNATIVO_TITULO': html.escape(tk.get('ALTERNATIVO_TITULO') or 'Não encontrou o e-mail? Faça por aqui:', quote=False),
        'RODAPE_ANO': html.escape(str(tk.get('RODAPE_ANO') or datetime.date.today().year), quote=False),
    }
    for k in ('BRAND_NAME', 'PASSO_1_TITULO', 'PASSO_2_TITULO', 'RODAPE_SITE'):
        v[k] = html.escape(tk.get(k) or '', quote=False)
    for k in COM_MARCACAO:
        v[k] = marcacao(tk.get(k) or '')
    for k in LISTAS:
        recuo = '\n        ' if k == 'ALTERNATIVO_ITENS' else '\n          '
        v[k] = ''.join(f'{recuo}<li>{marcacao(x.strip())}</li>' for x in (tk.get(k) or []))
    for i, k in enumerate(PRINTS, 1):
        v[k] = imagens.get(k, '')
        nome = 'do caminho alternativo' if k.startswith('ALTERNATIVO') else f'do passo {i}'
        v[k + '_ALT'] = html.escape(tk.get(k + '_ALT') or f'Print da tela {nome}')
    for k, x in v.items():
        t = t.replace('{{' + k + '}}', x)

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
