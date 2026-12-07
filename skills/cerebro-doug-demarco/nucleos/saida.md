# A saída · todo sistema termina num arquivo pronto

Nenhum sistema termina em conversa nem em texto solto. Termina numa saída: o arquivo final que a pessoa abre e usa sem transformar nada. Os `.md` continuam sendo a memória de trabalho, que os outros sistemas leem. A saída é o que ela usa.

Não pergunte se ela quer a saída nem qual formato. Gere e entregue.

## Como gerar

1. **Monte o texto.** Se o `.md` do sistema já é o texto final, use ele direto. Se não, junte num `.md` só o que ela vai usar. Nome de arquivo, regra interna, nota de método e checklist não entram. O bloco "Como usar este arquivo" e o frontmatter o gerador tira sozinho.
2. **Rode o gerador.** Ele mora em `nucleos/saida/gerar_saida.py`, dentro da pasta da skill.

```
python3 [pasta da skill]/nucleos/saida/gerar_saida.py documento --titulo "Doc da oferta" --autor "@ela" --para-cliente --saida entregaveis/montador-de-oferta-obvia/saida/doc-da-oferta entregaveis/montador-de-oferta-obvia/doc-da-oferta.md
```

Na conversa do navegador, escreva os `.md` e a saída na pasta de arquivos da conversa, que costuma ser `/mnt/user-data/outputs/`. Nesse caso, troque o começo de `--saida` por ela.

3. **Leia o resultado.** A última linha é um JSON com `arquivos`, `pdf` ou `png` e `faltam`.
4. **Confira.** Liste a pasta e veja se o arquivo existe. Só depois diga que ficou pronto.
5. **Entregue.** Na conversa do navegador, o arquivo pra baixar, e as várias artes de uma semana num `.zip` só. No Claude Code, o caminho. Em uma linha, o que é e o que fazer com ele. Lista o que está em `faltam`, se houver.

## Os quatro modos

| Modo | Pra quê | Sai |
|---|---|---|
| `documento` | qualquer documento, de um ou vários `.md`, com folha de rosto | `.pdf` e `.html` |
| `pagina` | a página da abertura do Lançador, em uma coluna, com botão. A página low ticket, a de obrigado, a carta convite e a de consultoria têm moldes e preenchedores próprios, nos sistemas | `.html` |
| `capa` | a capa quadrada do produto, só com tipografia | `.png` de 1080 x 1080 e `.html` |
| `artes` | lâmina ou carrossel de texto, um PNG por bloco separado por `---` | `.png` de 1080 x 1350 |

Opções de `documento`: `--subtitulo`, `--kicker`, `--autor`, `--papel letter`, `--cor`, `--fonte`, `--para-cliente`, `--sem-rosto`, `--como-usar "passo 1|passo 2"`. De `pagina`: `--capa`, `--cor`, `--fonte`, `--autor`. De `capa`: `--promessa`, `--kicker`, `--autor`, `--selo`, `--cor`, `--fonte`. De `artes`: `--autor`, `--fundo preto`, `--fonte`.

Na página, um parágrafo que é só um link vira botão: `[Quero entrar](#LINK_DE_PAGAMENTO)`. Link que começa com `#LINK` sai marcado como pendente, até ela trocar pelo link real.

## As regras

- **A saída é dela.** Leva o nome e a voz dela, em `--autor`. Nunca cita Doug Demarco nem Cérebro Doug Demarco. O que vai pro cliente dela também nunca cita nome de sistema nem método que não seja o dela. O documento que é só pra ela pode apontar, num [A CONFIRMAR], o sistema que resolve o que falta.
- **Nada inventado.** O que faltou segue como [A CONFIRMAR: o que falta]. Sai em amarelo, e a folha avisa quantos faltam. Documento pra cliente com amarelo é rascunho: nunca diga que está pronto pra mandar. Quando ela der o dado, troque no `.md` e rode de novo.
- **Pra quem vai ler.** O que vai pro cliente dela usa `--para-cliente`, que tira os pontos a confirmar da folha. O que é só pra ela não usa.
- **A cor.** Se existe universo visual com cor definida, cor no campo Marca da ficha, ou cor que ela disse nesta conversa, use em `--cor`, mesmo antes de existir ficha. O mesmo vale pra fonte que ela disse. Se não, fica o preto. A cor pinta o filete da folha de rosto, a linha de cima do título e a barra dos títulos de seção. Sem Marca na ficha, não pergunte antes da peça: depois da primeira saída visual, uma linha oferece gerar de novo com a cor e a fonte da marca dela ("me passa a cor em hex e o nome da fonte"). O que ela passar vai pra ficha em Marca e vale pras próximas saídas. A oferta é feita uma vez só.
- **A fonte.** Se a marca dela tem fonte de título, passe o nome em `--fonte "Space Grotesk"`. Só os títulos mudam. O nome é o do Google Fonts, e também vale fonte do sistema, como Georgia. O arquivo funciona sem internet: se a fonte não carregar, os títulos saem na fonte padrão e nada quebra. Sem fonte de marca, não use a opção.
- **A carta convite e a página de consultoria** recebem a marca pelo próprio script do sistema. A carta leva a cor e a fonte de título. A página de consultoria leva só a cor: ela não carrega fonte externa, por desenho, e sai na fonte do sistema. Na carta convite, o botão, o filete das provas e o círculo numerado dos passos saem na cor da marca.
- **Rodou de novo.** Só preencheu o que faltava: mesmo nome. Versão nova: `-2`, `-3`.
- **Foto e vídeo.** Capa e arte são tipografia. O sistema não gera foto nem vídeo com IA. StoryAd é foto real dela, como manda `sistemas/magnetizador-de-perfil/references/parada-3-storyads.md`.
- **Não publica e não acessa conta.** A página sai pronta pra hospedar, e o link de pagamento é ela quem cola. Se ela não tem onde hospedar, o texto da página vai num documento aberto pra quem tiver o link, igual ao doc da oferta.

## Quando não dá pra gerar

- `pdf` veio `false`: entregue o HTML e diga em uma linha: "Abre no navegador, manda imprimir e salva como PDF."
- `png` veio `false`: entregue o HTML da arte e diga em uma linha: "Abre no navegador e tira um print."
- Sem como rodar código: entregue os `.md` em blocos, como manda o sistema, e diga em uma linha que o arquivo final depende de ligar a execução de código nas configurações.

Nunca diga que gerou um arquivo que não existe.

## A saída de cada sistema

| Sistema | A saída, em `entregaveis/<sistema>/saida/` | Modo | Feita de |
|---|---|---|---|
| Minerador de Moneyskills | `o-que-vender.pdf` | `documento` | `mapa-de-dinheiro.md` e `dossie-do-comprador.md` |
| Eliminador de Comparação | `posicionamento.pdf` | `documento` | `posicionamento.md`, `metodo.md` e `frase-da-bio.md`, num documento só |
| Montador de Oferta Óbvia | `doc-da-oferta.pdf` e `.html` | `documento --para-cliente` | `doc-da-oferta.md` |
| Montador de Oferta Óbvia, o doc como hipótese (primeira sessão) | `doc-da-oferta-hipotese.pdf` e `.html` | `documento`, sem `--para-cliente`, com `--kicker "Hipótese a validar"` | `doc-da-oferta.md` com a faixa de hipótese, de `sistemas/montador-de-oferta-obvia/references/primeira-entrega.md` |
| Montador de Oferta Óbvia, a carta convite (mentoria e programa) | `carta-convite.html`, em `entregaveis/montador-de-oferta-obvia/` | o script `sistemas/montador-de-oferta-obvia/scripts/montar_carta_convite.py` | o `carta.json` dos 7 blocos, de `sistemas/montador-de-oferta-obvia/references/etapa-2-teste-com-5-pessoas.md` |
| Montador de Oferta Óbvia, a página de consultoria (consultoria individual de prazo curto) | `pagina-consultoria.html`, em `entregaveis/montador-de-oferta-obvia/` | o script `sistemas/montador-de-oferta-obvia/scripts/montar_pagina_consultoria.py` | o `pagina.json` de `sistemas/montador-de-oferta-obvia/references/formato-pagina-consultoria.md` |
| Multiplicador de Ofertas, a teia | `mapa-das-ofertas.pdf` | `documento` | `teia.md` e, se existir, `escada-do-cliente.md` |
| Multiplicador de Ofertas, o produto | a pasta `produto-[nome]/`, com `capa.png`, `[nome].pdf`, `pagina-[nome].html`, `obrigado-[nome].html` e `divulgacao-[nome].pdf` | `capa` e `documento`, e as duas páginas pelos preenchedores `sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_lowticket.py` e `sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_obrigado.py` | `sistemas/multiplicador-de-ofertas/references/etapa-5-o-produto-pronto.md` |
| Produtizador de Serviços | `produto-[nome].pdf` e `oferta-[nome].pdf` | `documento`, e a oferta com `--para-cliente` | os 6 arquivos do pacote, e `5-oferta.md` |
| Magnetizador de Perfil | `kit-do-perfil.pdf` | `documento` | `bio.md`, `perfil.md`, `storyads.md` e `impulsionamento.md` |
| Instalador de Crenças | `semana-de-posts.pdf` e `artes/` | `documento` e `artes` | `semana-de-conteudo.md`, e cada lâmina e carrossel de texto |
| Instalador de Crenças, modo 5 | `headlines-[oferta].html` | o HTML fixo de `sistemas/instalador-de-crencas/references/modo-5-headlines-de-conteudo.md` | `headlines-[oferta].md` e a página de vendas dela |
| Conversor de Stories em Venda | `kit-de-venda.pdf` | `documento` | `funil-minimo.md`, `stories-da-semana.md` e `roteiro-da-dm.md` |
| Lançador de 48 Horas | `plano-da-abertura.pdf` e, no formato A, `pagina-da-abertura.html` | `documento` e `pagina` | o plano e as peças do formato, e o texto da página |
| Clareza Brutal | `texto-reescrito.pdf` | `documento --sem-rosto` | a peça reescrita e o que mudou. O texto também aparece na conversa, pra copiar |
| Extrator de DNA do Negócio | `base-do-negocio.pdf` | `documento` | `especialista.md`, `voz.md` e `contexto.md` |
| O diagnóstico, o plano e o placar, recursos do agente | `diagnostico.pdf`, `plano-de-30-dias.pdf` e `placar-da-semana.pdf`, em `entregaveis/diagnostico/saida/` | `documento` | o arquivo do recurso |

Rodou só parte de um sistema, a saída sai com o que ficou pronto, e o fechamento diz o que ainda não entrou.
