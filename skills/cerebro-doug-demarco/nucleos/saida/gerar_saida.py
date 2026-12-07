#!/usr/bin/env python3
"""Gera a saída de um sistema: o arquivo final que a pessoa abre e usa.

Só usa a biblioteca padrão do Python 3. O PDF e o PNG saem pelo Chrome ou pelo Playwright, o que existir, cada um com
limite de tempo. O PDF ainda tenta o wkhtmltopdf. Sem nenhum, sai só o HTML, e o resultado avisa, pra ninguém prometer
um arquivo que não existe.

Quatro modos:

  documento  junta um ou mais .md num só arquivo, com folha de rosto, pronto pra imprimir. Sai NOME.html e NOME.pdf.
      python3 gerar_saida.py documento --titulo "Doc da oferta" --saida pasta/doc-da-oferta entrada.md [outro.md]
      Opções: --subtitulo, --kicker, --autor, --papel a4|letter, --cor "#141413", --fonte "Space Grotesk",
              --para-cliente, --sem-rosto, --como-usar "passo 1|passo 2"

  pagina     transforma um .md numa página de venda de uma coluna, pronta pra hospedar. Sai NOME.html.
      python3 gerar_saida.py pagina --titulo "Nome do produto" --saida pasta/pagina entrada.md
      Opções: --capa capa.png, --cor "#141413", --fonte "Space Grotesk", --autor
      Um parágrafo que é só um link vira botão: [Quero entrar](#LINK_DE_PAGAMENTO). Link que começa com #LINK fica marcado como pendente.

  capa       a capa quadrada do produto, só com tipografia. Sai NOME.png (1080 x 1080) e NOME.html.
      python3 gerar_saida.py capa --titulo "Nome do produto" --saida pasta/capa
      Opções: --promessa, --kicker, --autor, --selo "Download imediato", --cor "#141413", --fonte "Space Grotesk"

  artes      lâmina ou carrossel de texto: cada bloco separado por uma linha com --- vira um PNG de 1080 x 1350.
      python3 gerar_saida.py artes --saida pasta/arte-dia-1 entrada.md
      Opções: --autor "@perfil", --fundo branco|preto, --fonte "Space Grotesk"

A marca: --cor é a cor de destaque e --fonte é o nome da fonte de título. A fonte entra nos títulos pelo nome, com as
fontes padrão como reserva. O arquivo funciona sem internet: se a fonte não estiver instalada e o Google Fonts não
responder, o título sai na fonte padrão e nada quebra.

O resultado sai em JSON na última linha: os arquivos gerados, se o PDF saiu e os dados que faltam.
Marcador [A CONFIRMAR: ...] sai destacado, e a folha avisa quantos faltam. Arrume no .md e rode de novo.
"""
import argparse, base64, datetime, html, importlib.util, json, os, re, shutil, subprocess, sys, tempfile

MARCA = re.compile(r'\[A CONFIRMAR[^\]]*\]')
LINK_PENDENTE = re.compile(r'\]\((#LINK[A-Z_0-9]*)\)')
FONTES = '"Avenir Next","Helvetica Neue",Helvetica,Arial,"Liberation Sans",sans-serif'
FONTES_DO_SISTEMA = {"georgia", "times new roman", "times", "arial", "arial black", "helvetica", "helvetica neue",
                     "avenir next", "verdana", "tahoma", "trebuchet ms", "courier new", "impact", "garamond", "palatino"}
MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']


def hoje():
    d = datetime.date.today()
    return f'{d.day} de {MESES[d.month - 1]} de {d.year}'


# ---------- marca ----------

def nome_da_fonte(valor):
    """Devolve o nome limpo da fonte de título, ou vazio quando não veio ou não é nome de fonte."""
    v = " ".join(str(valor or "").split())
    return v if re.fullmatch(r"[A-Za-z0-9 ]{2,40}", v) else ""


def familia_titulo(fonte):
    """A font-family dos títulos: a fonte da marca primeiro, as fontes padrão como reserva."""
    return f'"{fonte}",{FONTES}' if fonte else FONTES


def link_da_fonte(fonte):
    """Melhoria opcional: busca a fonte no Google Fonts sem travar a página. Sem internet, vale a reserva."""
    if not fonte or fonte.lower() in FONTES_DO_SISTEMA:
        return ""
    fam = fonte.replace(" ", "+")
    base = "https://fonts.googleapis.com/css2?family="
    solta = ' media="print" onload="this.media=\'all\'">'
    return (f'<link rel="stylesheet" href="{base}{fam}&display=swap"{solta}'
            f'<link rel="stylesheet" href="{base}{fam}:wght@700&display=swap"{solta}')


# ---------- texto ----------

def limpar_md(t, para_cliente=False):
    """Tira o que é só pra IA ler (frontmatter e "Como usar este arquivo") e, pra cliente, os pontos a confirmar."""
    t = t.replace('\r\n', '\n')
    if t.startswith('---\n'):
        fim = t.find('\n---\n', 4)
        if fim != -1:
            t = t[fim + 5:]
    tirar = ['como usar este arquivo']
    if para_cliente:
        tirar += ['pontos a confirmar', 'a confirmar', 'o que falta confirmar']
    saida, pulando, nivel = [], False, 0
    cerca = False
    so_um_paragrafo, viu_texto = False, False
    for l in t.split('\n'):
        if l.lstrip().startswith('```'):
            cerca = not cerca
        m = None if cerca else re.match(r'^(#{1,6})\s+(.*)$', l)
        if m:
            n, nome = len(m.group(1)), m.group(2).strip().lower()
            if pulando and n <= nivel:
                pulando = False
            if nome in tirar:
                pulando, nivel = True, n
                so_um_paragrafo, viu_texto = nome == 'como usar este arquivo', False
                continue
        # "Como usar este arquivo" é um parágrafo só. O texto que vem depois dele é da pessoa e fica.
        if pulando and so_um_paragrafo:
            if l.strip():
                viu_texto = True
            elif viu_texto:
                pulando = False
            continue
        if not pulando:
            saida.append(l)
    return '\n'.join(saida).strip() + '\n'


def inline(s):
    s = html.escape(s, quote=False)
    guarda = []

    def g(x):
        guarda.append(x)
        return f'\x00{len(guarda) - 1}\x00'

    s = re.sub(r'`([^`]+)`', lambda m: g(f'<code>{m.group(1)}</code>'), s)
    s = re.sub(r'\[A CONFIRMAR[^\]]*\]', lambda m: g(f'<mark>{m.group(0)}</mark>'), s)

    def link(m):
        txt, url = m.group(1), m.group(2)
        cl = ' class="pendente"' if url.startswith('#LINK') else ''
        return g(f'<a href="{html.escape(url)}"{cl}>{txt}</a>')

    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?![\w*])', r'<em>\1</em>', s)
    return re.sub(r'\x00(\d+)\x00', lambda m: guarda[int(m.group(1))], s)


def md_para_html(t, botoes=False):
    L, h, i = t.split('\n'), [], 0
    n = len(L)

    def bloco_fim(l):
        return (not l.strip() or re.match(r'^#{1,6}\s', l) or re.match(r'^\s*[-*]\s', l) or re.match(r'^\s*\d+[.)]\s', l)
                or l.startswith('>') or l.startswith('|') or l.lstrip().startswith('```') or re.match(r'^-{3,}\s*$', l))

    while i < n:
        l = L[i]
        if not l.strip():
            i += 1
            continue
        if l.lstrip().startswith('```'):
            i += 1
            buf = []
            while i < n and not L[i].lstrip().startswith('```'):
                buf.append(L[i])
                i += 1
            i += 1
            h.append('<div class="bloco">' + '<br>'.join(inline(x) for x in buf) + '</div>')
            continue
        m = re.match(r'^(#{1,6})\s+(.*)$', l)
        if m:
            k = min(len(m.group(1)) + 1, 4)
            h.append(f'<h{k}>{inline(m.group(2).strip())}</h{k}>')
            i += 1
            continue
        if re.match(r'^-{3,}\s*$', l):
            h.append('<hr>')
            i += 1
            continue
        if l.startswith('|') and i + 1 < n and re.match(r'^\|[\s:|-]+\|?\s*$', L[i + 1]):
            cab = [c.strip() for c in l.strip().strip('|').split('|')]
            i += 2
            lin = []
            while i < n and L[i].startswith('|'):
                lin.append([c.strip() for c in L[i].strip().strip('|').split('|')])
                i += 1
            h.append('<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in cab) + '</tr></thead><tbody>'
                     + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in lin) + '</tbody></table>')
            continue
        if l.startswith('>'):
            buf = []
            while i < n and L[i].startswith('>'):
                buf.append(L[i][1:].lstrip())
                i += 1
            h.append('<blockquote>' + '<br>'.join(inline(x) for x in buf) + '</blockquote>')
            continue
        m = re.match(r'^(\s*)([-*]|\d+[.)])\s+(.*)$', l)
        if m:
            ordenada = m.group(2)[0].isdigit()
            itens = []
            while i < n:
                m2 = re.match(r'^(\s*)([-*]|\d+[.)])\s+(.*)$', L[i])
                if m2:
                    itens.append(m2.group(3))
                    i += 1
                elif L[i].startswith('  ') and L[i].strip() and itens:
                    itens[-1] += '\n' + L[i].strip()
                    i += 1
                else:
                    break
            lis = []
            for x in itens:
                c = re.match(r'^\[( |x|X)\]\s+(.*)$', x, flags=re.S)
                if c:
                    marc = '&#9745;' if c.group(1).lower() == 'x' else '&#9744;'
                    lis.append(f'<li class="check"><span>{marc}</span> ' + inline(c.group(2)).replace('\n', '<br>') + '</li>')
                else:
                    lis.append('<li>' + inline(x).replace('\n', '<br>') + '</li>')
            tag = 'ol' if ordenada else 'ul'
            h.append(f'<{tag}>' + ''.join(lis) + f'</{tag}>')
            continue
        buf = [l]
        i += 1
        while i < n and not bloco_fim(L[i]):
            buf.append(L[i])
            i += 1
        par = '<br>'.join(inline(x) for x in buf)
        so_link = re.fullmatch(r'\[([^\]]+)\]\(([^)\s]+)\)', ' '.join(buf).strip())
        if botoes and so_link:
            url = so_link.group(2)
            cl = 'botao pendente' if url.startswith('#LINK') else 'botao'
            h.append(f'<p class="linha-botao"><a class="{cl}" href="{html.escape(url)}">{inline(so_link.group(1))}</a></p>')
        else:
            h.append(f'<p>{par}</p>')
    return '\n'.join(h)


def texto_falta(n):
    return 'falta 1 dado, marcado em amarelo' if n == 1 else f'faltam {n} dados, marcados em amarelo'


def pendencias(t):
    vistos = []
    for m in MARCA.findall(t) + LINK_PENDENTE.findall(t):
        if m not in vistos:
            vistos.append(m)
    return vistos


# ---------- Chrome ----------

def achar_chrome():
    env = os.environ.get('CHROME')
    if env and os.path.exists(env):
        return env
    for c in ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge']:
        p = shutil.which(c)
        if p:
            return p
    for p in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
              '/Applications/Chromium.app/Contents/MacOS/Chromium',
              '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
              r'C:\Program Files\Google\Chrome\Application\chrome.exe',
              r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe']:
        if os.path.exists(p):
            return p
    return None


def rodar_chrome(args):
    chrome = achar_chrome()
    if not chrome:
        return False
    with tempfile.TemporaryDirectory() as perfil:
        cmd = [chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage', '--no-first-run',
               '--hide-scrollbars', f'--user-data-dir={perfil}'] + args
        try:
            subprocess.run(cmd, capture_output=True, timeout=45)
        except (subprocess.TimeoutExpired, OSError):
            return False
    return True


PW = """
import sys
from playwright.sync_api import sync_playwright
url, destino, tipo, w, h = sys.argv[1:6]
with sync_playwright() as p:
    b = p.chromium.launch()
    g = b.new_page(viewport={'width': int(w), 'height': int(h)})
    g.goto(url)
    if tipo == 'pdf':
        g.pdf(path=destino, print_background=True, prefer_css_page_size=True)
    else:
        g.screenshot(path=destino)
    b.close()
"""


def rodar_playwright(url, destino, tipo, w=1080, h=1350):
    if not importlib.util.find_spec('playwright'):
        return False
    try:
        subprocess.run([sys.executable, '-c', PW, url, destino, tipo, str(w), str(h)], capture_output=True, timeout=60)
    except (subprocess.TimeoutExpired, OSError):
        return False
    return True


def serviu(p):
    return os.path.exists(p) and os.path.getsize(p) > 500


def fazer_pdf(html_path, pdf_path):
    """Cada motor tem limite de tempo. No Linux o Playwright vem primeiro, porque o Chrome pode travar em ambiente fechado."""
    url = 'file://' + os.path.abspath(html_path)
    destino = os.path.abspath(pdf_path)
    if os.path.exists(destino):
        os.remove(destino)

    def por_chrome():
        rodar_chrome(['--no-pdf-header-footer', '--print-to-pdf-no-header', '--virtual-time-budget=2000', f'--print-to-pdf={destino}', url])

    def por_playwright():
        rodar_playwright(url, destino, 'pdf')

    def por_wk():
        w = shutil.which('wkhtmltopdf')
        if w:
            try:
                subprocess.run([w, '--quiet', '--enable-local-file-access', '--encoding', 'utf-8', html_path, destino],
                               capture_output=True, timeout=60)
            except (subprocess.TimeoutExpired, OSError):
                pass

    ordem = [por_playwright, por_chrome, por_wk] if sys.platform.startswith('linux') else [por_chrome, por_playwright, por_wk]
    for motor in ordem:
        motor()
        if serviu(destino):
            return True
    return False


def fazer_png(html_path, png_path, w, h):
    url = 'file://' + os.path.abspath(html_path)
    destino = os.path.abspath(png_path)
    if os.path.exists(destino):
        os.remove(destino)

    def por_chrome():
        rodar_chrome([f'--window-size={w},{h}', '--force-device-scale-factor=1', '--virtual-time-budget=2000', f'--screenshot={destino}', url])

    def por_playwright():
        rodar_playwright(url, destino, 'png', w, h)

    ordem = [por_playwright, por_chrome] if sys.platform.startswith('linux') else [por_chrome, por_playwright]
    for motor in ordem:
        motor()
        if serviu(destino):
            return True
    return False


# ---------- modelos ----------

def css_base(cor, papel='a4', fonte=''):
    tam = 'letter' if papel == 'letter' else 'A4'
    marca = cor.strip().lower() not in ('#141413', '#000', '#000000')
    ck = cor if marca else '#77766f'
    barra = '.parte h2,.parte h3{border-left:5px solid var(--cor);padding-left:12px}' if marca else ''
    return f""":root{{--ink:#141413;--ink2:#46453f;--ink3:#77766f;--line:#dedcd6;--box:#f5f4f1;--cor:{cor};--cork:{ck}}}{barra}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:#fff;color:var(--ink);font:17px/1.62 {FONTES}}}
.folha{{max-width:760px;margin:0 auto;padding:48px 24px 80px}}
h1,h2,h3{{font-family:{familia_titulo(fonte)}}}
h1,h2{{letter-spacing:-.015em;font-weight:800;line-height:1.18}}
h2{{font-size:27px;margin:0 0 14px}}h3{{font-size:20px;line-height:1.28;margin:26px 0 8px;font-weight:750}}h4{{font-size:17px;margin:20px 0 6px;font-weight:700}}
p{{margin:0 0 13px}}ul,ol{{margin:0 0 14px;padding-left:22px}}li{{margin:0 0 7px}}li.check{{list-style:none;margin-left:-22px}}li.check span{{margin-right:4px}}
hr{{border:0;border-top:1px solid var(--line);margin:24px 0}}a{{color:inherit}}
blockquote{{margin:0 0 14px;padding:12px 16px;background:var(--box);border-left:3px solid var(--cor);border-radius:0 8px 8px 0}}
.bloco{{margin:0 0 14px;padding:12px 16px;background:var(--box);border-radius:8px;font-size:.95em}}
code{{font-family:ui-monospace,Menlo,"DejaVu Sans Mono",monospace;font-size:.88em;background:var(--box);padding:1px 5px;border-radius:5px}}
table{{width:100%;border-collapse:collapse;margin:6px 0 16px;font-size:.92em}}th,td{{text-align:left;vertical-align:top;padding:8px;border-bottom:1px solid var(--line)}}th{{font-size:.78em;letter-spacing:.05em;text-transform:uppercase;color:var(--ink3)}}
mark{{background:#ffe99a;color:#141413;padding:0 4px;border-radius:3px}}a.pendente{{background:#ffe99a;color:#141413}}
.aviso{{background:#fff6d6;border:1px solid #e9d27a;color:#141413;border-radius:8px;padding:10px 14px;font-size:15px;margin:0 0 22px}}
.rosto{{padding:9vh 0 7vh;border-bottom:3px solid var(--cor);margin-bottom:34px}}
.kicker{{font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--cork);font-weight:700;margin:0 0 14px}}
.rosto h1{{font-size:44px;margin:0 0 14px}}.rosto .sub{{font-size:20px;color:var(--ink2);margin:0 0 26px;line-height:1.4}}.rosto .quem{{font-size:14px;color:var(--ink3);margin:0}}
.parte{{margin-bottom:34px}}.parte+.parte{{border-top:1px solid var(--line);padding-top:30px}}
.fim{{background:var(--box);border-radius:10px;padding:18px 20px;margin-top:30px}}.fim h2{{font-size:19px;margin:0 0 8px}}.fim ol,.fim ul{{margin-bottom:0}}
@media print{{@page{{size:{tam};margin:17mm 16mm 18mm}}body{{font-size:11.5pt;line-height:1.55;-webkit-print-color-adjust:exact;print-color-adjust:exact}}.folha{{max-width:none;padding:0}}
.rosto{{padding:32mm 0 10mm;border-bottom:3px solid var(--cor);break-after:page;page-break-after:always;margin:0;min-height:230mm}}.rosto h1{{font-size:38pt}}
.parte{{margin:0}}.parte+.parte{{border-top:0;padding-top:0;break-before:page;page-break-before:always}}
h2,h3,h4{{break-after:avoid;page-break-after:avoid}}li,tr,blockquote,.bloco,.fim,.aviso{{break-inside:avoid;page-break-inside:avoid}}.fim{{break-before:page;page-break-before:always}}}}
@media (max-width:640px){{.rosto h1{{font-size:34px}}.folha{{padding:28px 18px 60px}}}}"""


def tem_rosto(a):
    return not a.sem_rosto


def modo_documento(a):
    partes, cru = [], ''
    for k, p in enumerate(a.entradas):
        t = limpar_md(open(p, encoding='utf-8').read(), a.para_cliente)
        cru += t
        if k == 0 and tem_rosto(a):
            prim = t.split('\n', 1)
            if prim[0].lstrip('# ').strip().lower() == a.titulo.strip().lower():
                t = prim[1] if len(prim) > 1 else ''
        partes.append(f'<section class="parte">{md_para_html(t)}</section>')
    falta = pendencias(cru)
    aviso = ''
    if falta:
        txt = 'Rascunho: ' + texto_falta(len(falta)) + '.'
        txt += ' Preencha antes de mandar.' if a.para_cliente else ' Preencha quando puder.'
        aviso = f'<p class="aviso">{txt}</p>'
    rosto = ''
    if tem_rosto(a):
        ki = f'<p class="kicker">{html.escape(a.kicker)}</p>' if a.kicker else ''
        su = f'<p class="sub">{html.escape(a.subtitulo)}</p>' if a.subtitulo else ''
        quem = ' · '.join(x for x in [html.escape(a.autor) if a.autor else '', hoje()] if x)
        rosto = f'<header class="rosto">{ki}<h1>{html.escape(a.titulo)}</h1>{su}{aviso}<p class="quem">{quem}</p></header>'
        aviso = ''
    fim = ''
    if a.como_usar:
        itens = ''.join(f'<li>{inline(x.strip())}</li>' for x in a.como_usar.split('|') if x.strip())
        fim = f'<aside class="fim"><h2>Como usar</h2><ol>{itens}</ol></aside>'
    pag = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{html.escape(a.titulo)}</title>{link_da_fonte(a.fonte)}<style>{css_base(a.cor, a.papel, a.fonte)}</style></head>'
           f'<body><main class="folha">{rosto}{aviso}{"".join(partes)}{fim}</main></body></html>')
    h = a.saida + '.html'
    open(h, 'w', encoding='utf-8').write(pag)
    pdf = a.saida + '.pdf'
    ok = fazer_pdf(h, pdf)
    return {'arquivos': [x for x in [pdf if ok else None, h] if x], 'pdf': ok, 'faltam': falta}


def modo_pagina(a):
    t = limpar_md(open(a.entradas[0], encoding='utf-8').read(), True)
    falta = pendencias(t)
    capa = ''
    if a.capa and os.path.exists(a.capa):
        b = base64.b64encode(open(a.capa, 'rb').read()).decode()
        ext = 'png' if a.capa.lower().endswith('.png') else 'jpeg'
        capa = f'<img class="capa" src="data:image/{ext};base64,{b}" alt="{html.escape(a.titulo)}">'
    aviso = ''
    if falta:
        aviso = f'<p class="aviso">Rascunho: {texto_falta(len(falta))}. Preencha antes de publicar.</p>'
    corpo = md_para_html(t, botoes=True)
    extra = f""".pag{{max-width:660px;margin:0 auto;padding:36px 20px 80px}}
.pag h2:first-of-type{{font-size:clamp(30px,6vw,42px);line-height:1.12;margin:0 0 16px}}.pag h2{{margin-top:36px}}
.capa{{display:block;width:100%;max-width:420px;margin:6px auto 30px;border-radius:6px;box-shadow:0 14px 40px rgba(0,0,0,.18)}}
.linha-botao{{margin:22px 0}}.botao{{display:block;text-align:center;background:var(--cor);color:#fff;text-decoration:none;font-weight:700;font-size:18px;padding:16px 20px;border-radius:10px}}.botao.pendente{{background:#ffe99a;color:#141413}}
.rodape{{margin-top:42px;padding-top:16px;border-top:1px solid var(--line);font-size:14px;color:var(--ink3)}}"""
    rod = f'<p class="rodape">{html.escape(a.autor)}</p>' if a.autor else ''
    pag = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{html.escape(a.titulo)}</title>{link_da_fonte(a.fonte)}<style>{css_base(a.cor, fonte=a.fonte)}{extra}</style></head>'
           f'<body><main class="pag">{aviso}{capa}{corpo}{rod}</main></body></html>')
    h = a.saida + '.html'
    open(h, 'w', encoding='utf-8').write(pag)
    return {'arquivos': [h], 'pdf': False, 'faltam': falta}


def modo_capa(a):
    n = len(a.titulo)
    tam = 118 if n <= 16 else 96 if n <= 28 else 78 if n <= 44 else 62
    ki = f'<p class="k">{html.escape(a.kicker)}</p>' if a.kicker else ''
    pr = f'<p class="p">{html.escape(a.promessa)}</p>' if a.promessa else ''
    au = f'<p class="a">{html.escape(a.autor)}</p>' if a.autor else '<p class="a"></p>'
    se = f'<span class="s">{html.escape(a.selo)}</span>' if a.selo else ''
    pag = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{html.escape(a.titulo)}</title>{link_da_fonte(a.fonte)}<style>
*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1080px;overflow:hidden}}
body{{background:{a.cor};font-family:{FONTES};display:flex;align-items:center;justify-content:center}}
.pilha{{position:relative;width:800px;height:920px}}
.atras{{position:absolute;inset:0;background:#fff;opacity:.28;border-radius:6px;transform:rotate(3deg) translate(18px,6px)}}
.frente{{position:absolute;inset:0;background:#fff;color:#141413;border-radius:6px;padding:68px 62px;display:flex;flex-direction:column;box-shadow:0 26px 70px rgba(0,0,0,.35)}}
.k{{font-size:23px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#77766f;margin:0 0 30px}}
h1{{font-family:{familia_titulo(a.fonte)};font-size:{tam}px;line-height:1.03;letter-spacing:-.025em;font-weight:800;margin:0 0 30px}}
.p{{font-size:33px;line-height:1.3;color:#46453f;margin:0}}
.b{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:20px}}
.a{{font-size:24px;font-weight:700;margin:0}}.s{{font-size:21px;font-weight:700;border:2.5px solid #141413;border-radius:999px;padding:9px 20px;white-space:nowrap}}
</style></head><body><div class="pilha"><div class="atras"></div><div class="frente">{ki}<h1>{html.escape(a.titulo)}</h1>{pr}<div class="b">{au}{se}</div></div></div></body></html>"""
    h = a.saida + '.html'
    open(h, 'w', encoding='utf-8').write(pag)
    png = a.saida + '.png'
    ok = fazer_png(h, png, 1080, 1080)
    return {'arquivos': [x for x in [png if ok else None, h] if x], 'png': ok, 'faltam': []}


def modo_artes(a):
    t = limpar_md(open(a.entradas[0], encoding='utf-8').read())
    blocos = [b.strip() for b in re.split(r'(?m)^-{3,}\s*$', t) if b.strip()]
    claro = a.fundo != 'preto'
    bg, fg, ap = ('#ffffff', '#141413', '#77766f') if claro else ('#0d0d0d', '#f4f3ef', '#9a9890')
    feitos, ok_todos, falta = [], True, pendencias(t)
    total = len(blocos)
    for i, b in enumerate(blocos, 1):
        chars = len(re.sub(r'[#*]', '', b))
        tam = 92 if chars <= 60 else 72 if chars <= 130 else 56 if chars <= 240 else 44 if chars <= 420 else 36
        ind = f'<span>{i}/{total}</span>' if total > 1 else '<span></span>'
        au = f'<span>{html.escape(a.autor)}</span>' if a.autor else '<span></span>'
        corpo = md_para_html(b)
        pag = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{link_da_fonte(a.fonte)}<style>
*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1350px;overflow:hidden}}
body{{background:{bg};color:{fg};font-family:{FONTES};padding:96px 88px 80px;display:flex;flex-direction:column}}
.t{{font-size:{tam}px;line-height:1.2;letter-spacing:-.012em;font-weight:600;margin:auto 0}}.t p{{margin:0 0 .7em}}.t p:last-child{{margin:0}}.t h2,.t h3,.t h4{{font-family:{familia_titulo(a.fonte)};font-size:1.12em;margin:0 0 .6em;font-weight:800;line-height:1.12}}
.t ul,.t ol{{margin:0 0 .7em;padding-left:1.1em}}.t li{{margin:0 0 .35em}}mark{{background:#ffe99a;color:#141413;padding:0 .15em}}
.r{{display:flex;justify-content:space-between;font-size:27px;color:{ap};font-weight:600}}
</style></head><body><div class="t">{corpo}</div><div class="r">{au}{ind}</div></body></html>"""
        base = f'{a.saida}-{i}' if total > 1 else a.saida
        h = base + '.html'
        open(h, 'w', encoding='utf-8').write(pag)
        png = base + '.png'
        ok = fazer_png(h, png, 1080, 1350)
        if ok:
            os.remove(h)
            feitos.append(png)
        else:
            ok_todos = False
            feitos.append(h)
    return {'arquivos': feitos, 'png': ok_todos, 'faltam': falta}


def main():
    ap = argparse.ArgumentParser(description='Gera a saída de um sistema.')
    ap.add_argument('modo', choices=['documento', 'pagina', 'capa', 'artes'])
    ap.add_argument('entradas', nargs='*')
    ap.add_argument('--saida', required=True, help='caminho do arquivo, sem extensão')
    ap.add_argument('--titulo', default='')
    ap.add_argument('--subtitulo', default='')
    ap.add_argument('--kicker', default='')
    ap.add_argument('--autor', default='')
    ap.add_argument('--promessa', default='')
    ap.add_argument('--selo', default='')
    ap.add_argument('--cor', default='#141413')
    ap.add_argument('--fonte', default='', help='nome da fonte de título da marca, ex.: "Space Grotesk"')
    ap.add_argument('--capa', default='')
    ap.add_argument('--papel', choices=['a4', 'letter'], default='a4')
    ap.add_argument('--fundo', choices=['branco', 'preto'], default='branco')
    ap.add_argument('--como-usar', default='')
    ap.add_argument('--para-cliente', action='store_true')
    ap.add_argument('--sem-rosto', action='store_true')
    a = ap.parse_intermixed_args()
    pedida, a.fonte = a.fonte, nome_da_fonte(a.fonte)
    if pedida.strip() and not a.fonte:
        print(f'AVISO: --fonte "{pedida}" não é nome de fonte (só letras, números e espaço). Usei a fonte padrão.')
    if a.modo in ('documento', 'pagina', 'capa') and not a.titulo:
        ap.error(f'o modo {a.modo} pede --titulo')
    if a.modo in ('documento', 'pagina', 'artes') and not a.entradas:
        ap.error(f'o modo {a.modo} pede pelo menos um arquivo .md')
    pasta = os.path.dirname(os.path.abspath(a.saida))
    os.makedirs(pasta, exist_ok=True)
    r = {'documento': modo_documento, 'pagina': modo_pagina, 'capa': modo_capa, 'artes': modo_artes}[a.modo](a)
    r['modo'] = a.modo
    print(json.dumps(r, ensure_ascii=False))


if __name__ == '__main__':
    main()
