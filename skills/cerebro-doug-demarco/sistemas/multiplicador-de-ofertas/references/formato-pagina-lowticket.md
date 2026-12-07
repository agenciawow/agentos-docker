# Formato · a página de venda do produto

A página que vende o produto barato, no molde de página de captura de cinco blocos. Lida em um minuto no celular, com um botão no topo e outro no fim. O checkout acontece fora dela, na plataforma de pagamento dela.

- **O arquivo final:** `entregaveis/multiplicador-de-ofertas/produto-[nome]/pagina-[nome].html`.
- **De onde sai:** o `pagina-tokens.json` da mesma pasta, que guarda o texto, as cores e as fontes. Ele é a memória da página: mudou o preço, chegou o link, troca no JSON e roda de novo.
- **O shell:** `sistemas/multiplicador-de-ofertas/assets/pagina-lowticket-shell.html`. Nunca é editado à mão.
- **O preenchedor:** `sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_lowticket.py`.

O formato é fixo. Os cinco blocos, a ordem e as classes do shell não mudam. Muda a cor, a fonte e o texto, e os três são dela. A página que reordena bloco ou inventa seção falhou.

---

## Os cinco blocos

| Bloco | O que tem | Quando entra |
|---|---|---|
| 1 · Barra de aviso | uma linha com a restrição real, na cor de ação | só com restrição real |
| 2 · Topo | o selo com o nome do produto e o @ dela, a headline com a parte mais concreta em destaque, o subtítulo, o cartão do topo, o botão e a linha de confiança | sempre |
| 3 · Os seis bullets | o título do bloco e seis transformações, cada uma com a frase em negrito e o porquê | sempre |
| 4 · Botão final | o segundo botão, a linha de confiança de novo e a linha de reforço | sempre, a linha de reforço só com restrição real |
| 5 · Rodapé | o nome do produto, o @, os links de termos, privacidade e contato, o aviso da Meta e o aviso de resultado | sempre, o aviso da Meta só se ela roda anúncio |

A página não tem preço riscado, contador, perguntas nem depoimento. O material à vista mora no story com o print de uma página do PDF e no e-mail de venda, e a prova real entra nos stories da divulgação.

---

## A marca é dela

Cor e fonte vêm da marca de quem vende, nunca de um padrão de outra marca. Procure nesta ordem e pare no primeiro que tiver:

1. O `pagina-tokens.json` de um produto anterior, em `entregaveis/multiplicador-de-ofertas/`.
2. A ficha, se ela já disse a cor da marca na conversa.
3. O `entregaveis/magnetizador-de-perfil/universo-visual.md`, no bloco "Visual": a fonte fixa e a cor do preset, quando estiver escrita.
4. Nada disso: uma pergunta só. "Qual é a cor da sua marca? Pode mandar o código ou só o nome da cor."

Com uma cor só, ela vira a cor principal e a de ação ao mesmo tempo. O preenchedor deriva os tons escuros e o fundo claro, e escurece sozinho o tom de texto quando a cor dela é clara demais pra ler. Nome de cor vira código antes de entrar no JSON (verde-escuro vira algo como `#2f5d50`), e a cor escolhida aparece pra ela na resposta.

Sem fonte de marca, ficam Poppins nos títulos e Inter no corpo. Fonte que ela usa e que não existe no Google Fonts troca pela mais parecida de lá, dita em uma linha. Com internet, o preenchedor confere o nome e avisa quando não acha.

---

## De onde vem o texto

| Parte | Sai de |
|---|---|
| Headline e destaque | a frase do teste 1 do blueprint (o que ela sai sabendo), partida em duas. O destaque é a parte mais concreta |
| Subtítulo | o mecanismo numa frase: o formato real e o que a pessoa faz pra chegar lá |
| Cartão do topo | o nome do produto e o formato com a quantidade real ("5 aulas e 1 planilha") |
| Os seis bullets | o `material.md`. Cada bullet aponta pra uma coisa que está lá dentro: uma parte, a ferramenta, a primeira vitória, o modelo pronto |
| Botões | um comando ligado ao resultado, com o preço quando cabe |
| Linha de confiança | o preço que ela cravou, como chega o acesso e a garantia, só se ela confirmou |
| Aviso de resultado | o que o produto entrega e que o resultado depende da execução dela, sem promessa de número |

Bullet que promete o que o material não entrega reprova. O preço é o mesmo do PDF, dos stories e dos e-mails.

---

## Os tokens, na ordem do shell

**Cores e fontes**

| Token | O que é | Se faltar |
|---|---|---|
| `COLOR_PRIMARY` | a cor principal da marca, em `#rrggbb` | o preenchedor reprova. Pergunte |
| `COLOR_PRIMARY_DARK` | o tom escuro da principal, no selo e na linha de reforço | derivado da principal |
| `COLOR_ACTION` | a cor dos botões e da barra de aviso | igual à principal |
| `COLOR_ACTION_DARK` | o tom escuro da ação, no destaque da headline e no subtítulo | derivado da ação |
| `COLOR_INK` | o texto e o fundo do rodapé | `#15161a` |
| `COLOR_GREY` | o texto miúdo | `#5a5e66` |
| `COLOR_SOFT` | o fundo do bloco do botão final | derivado da principal |
| `COLOR_LINE` | as linhas finas | `#e7ebed` |
| `FONT_DISPLAY` | a fonte dos títulos e dos botões, do Google Fonts | Poppins |
| `FONT_BODY` | a fonte do corpo, do Google Fonts | Inter |

**Texto**

| Token | Conteúdo |
|---|---|
| `URGENCY_LINE` | a restrição real, numa linha. Só com `"restricao_real": true` |
| `PAGE_TITLE` | o título da aba. Se faltar, vira o nome do produto e o @ |
| `OFFER_NAME` | o nome que ela travou pro produto |
| `BRAND_NAME` | o @ dela |
| `HEADLINE` | a primeira parte da headline |
| `HEADLINE_HIGHLIGHT` | a segunda parte, em destaque, a mais concreta |
| `SUBHEAD` | o mecanismo numa frase |
| `VIDEOCARD_TITLE` | de 2 a 4 palavras. Aceita `<br>` pra quebrar a linha |
| `VIDEOCARD_TAG` | o formato com a quantidade real |
| `CHECKOUT_URL` | o link de pagamento dela. Sem ele, fica `#LINK_DE_PAGAMENTO` e a página é rascunho |
| `CTA_PRIMARY` | o botão do topo |
| `TRUST_LINE` | preço, acesso e garantia confirmada. Aparece duas vezes |
| `CHECKLIST_HEADLINE` | o título do bloco dos bullets, como "Numa tarde você sai com:" |
| `ITEM_1_LEAD` a `ITEM_6_LEAD` | a transformação, em negrito, que vende sozinha |
| `ITEM_1_REST` a `ITEM_6_REST` | o porquê ou o detalhe que faz o lead doer ou brilhar |
| `CTA_SECONDARY` | o botão final, repetindo ou variando o do topo |
| `SCARCITY_LINE` | a linha de reforço com a restrição real. Só com `"restricao_real": true` |
| `LINK_TERMOS`, `LINK_PRIVACIDADE`, `LINK_CONTATO` | os links do rodapé. Se faltarem, ficam `#` e o preenchedor avisa |
| `RESULTS_DISCLAIMER` | o aviso de resultado, sem número prometido |

---

## O bullet magnético

Cada um dos seis bullets dá vontade de comprar só de ler aquele bullet sozinho. É uma lista de transformações que a pessoa passa a viver. Bullet que caberia na página de outra pessoa do nicho sem mudar nada falhou.

A fórmula: o LEAD é a transformação concreta, em negrito, que a pessoa passa a ter. O REST é o porquê que faz o lead doer ou brilhar, com um detalhe novo. O REST nunca repete o LEAD com outras palavras.

Cada bullet usa pelo menos um destes cinco gatilhos:

- **Resultado específico e visível.** O que a pessoa passa a ter, concreto, que dá pra tirar foto.
- **A dor que ele mata.** O atrito velho que some, nomeado.
- **Velocidade ou facilidade.** Quando o material entrega rápido, o bullet diz quanto: "numa tarde", "em 40 minutos".
- **A curiosidade do mecanismo.** Deixa entrever como, sem entregar tudo.
- **O contraste com o jeito velho.** O caminho caro e lento de antes ao lado do novo, numa frase que soa natural.

Régua de altura, com um caso fictício (a Lúcia, de `sistemas/multiplicador-de-ofertas/references/exemplos-ficticios.md`). Nunca copiar:

- FRACO: **Mais clareza no seu preço.** (substantivo vago, some no meio de mil páginas)
- FORTE: **O primeiro ovo de Páscoa com preço calculado, na segunda aula.** Com a caixa, a fita e a sua hora dentro da conta, ao lado do preço que você cobrava até agora.
- FRACO: **Aprenda a precificar caixas e kits.** (função seca, sem desejo)
- FORTE: **A tabela da temporada pronta pra mandar no WhatsApp.** A cliente pergunta o preço do kit e você responde em um minuto, sem fazer conta com a encomenda esperando.

O desejo vem da concretude. Adjetivo de folheto não entra.

---

## A urgência real

A barra de aviso e a linha de reforço só existem com uma restrição real: data de fechamento confirmada, vaga limitada de verdade ou preço que sobe numa data confirmada. Sem isso, as duas saem inteiras. Elas nunca ficam vazias e nunca são inventadas, mesmo se ela insistir.

No produto sempre aberto, a restrição não existe. Quando ela abre o produto com data e hora pelo Lançador de 48 Horas, a data e a virada do preço daquela abertura são reais e podem entrar.

O preenchedor exige a resposta: `"restricao_real": true` ou `false`. Pergunte antes, nunca suponha.

---

## O aviso da Meta

O parágrafo "Este site não faz parte nem é endossado pelo Facebook/Meta ou pelo Instagram" fica só quando ela roda anúncio no Instagram ou no Facebook. O preenchedor exige a resposta: `"anuncio_meta": true` ou `false`.

---

## O gate anti-IA do texto visível

Roda sobre a headline, o subtítulo, o cartão, os bullets, os botões, a linha de confiança e os avisos. O preenchedor reprova sozinho travessão, ponto e vírgula, emoji, aspas curvas, segunda pessoa que não seja "você" e as palavras comuns sem acento. O resto é leitura:

- Headline abstrata, sem verbo concreto. Corta e mostra o mecanismo real.
- Adjetivo de folheto: revolucionário, incrível, definitivo, transformador.
- Bullet fraco: lead que é substantivo vago ou função seca. REST que só parafraseia o lead.
- Botão genérico: "Saiba mais", "Clique aqui". O botão é um comando ligado ao resultado.
- Linha de confiança com promessa de ganho. Ela leva preço, acesso e garantia confirmada, só.
- Vocabulário proibido de `nucleos/voz-pecas.md`, e o que `sistemas/multiplicador-de-ofertas/references/revisao-antes-de-gravar.md` soma.
- Contraste montado, mesmo um só.

A página passa também pelos três contratos de `nucleos/contratos-da-peca.md`: a voz é dela, a dor é de quem lê e nada é inventado.

---

## Como rodar

1. Grave `pagina-tokens.json` na pasta do produto. Forma, com um produto fictício:

```json
{
  "restricao_real": false,
  "anuncio_meta": true,
  "tokens": {
    "COLOR_PRIMARY": "#7a4b2a",
    "FONT_DISPLAY": "Poppins",
    "FONT_BODY": "Inter",
    "OFFER_NAME": "Preço de Páscoa",
    "BRAND_NAME": "@exemplo.ficticio",
    "HEADLINE": "Feche a Páscoa sabendo",
    "HEADLINE_HIGHLIGHT": "quanto cada ovo te pagou",
    "SUBHEAD": "Cinco aulas e uma planilha pra calcular o preço dos ovos e das caixas com insumo, embalagem e a sua hora dentro.",
    "VIDEOCARD_TITLE": "Preço de<br>Páscoa",
    "VIDEOCARD_TAG": "5 aulas e 1 planilha",
    "CHECKOUT_URL": "#LINK_DE_PAGAMENTO",
    "CTA_PRIMARY": "Quero o preço da minha Páscoa por R$197",
    "TRUST_LINE": "R$197 · acesso imediato",
    "CHECKLIST_HEADLINE": "Numa tarde de domingo você sai com:",
    "ITEM_1_LEAD": "...", "ITEM_1_REST": "...",
    "CTA_SECONDARY": "Sim, quero o Preço de Páscoa por R$197",
    "RESULTS_DISCLAIMER": "O Preço de Páscoa entrega um método e uma planilha. O resultado depende da sua execução."
  }
}
```

2. Rode o preenchedor, com o caminho da pasta da skill na frente:

```
python3 [pasta da skill]/sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_lowticket.py entregaveis/multiplicador-de-ofertas/produto-[nome]/pagina-tokens.json entregaveis/multiplicador-de-ofertas/produto-[nome]/pagina-[nome].html
```

Na conversa do navegador, os dois arquivos ficam na pasta de arquivos da conversa, que costuma ser `/mnt/user-data/outputs/`.

3. Leia a saída. As linhas `ERRO` dizem o que reprovou: corrija o JSON e rode de novo. As linhas `FALTA` são os pontos a confirmar (o link de pagamento, um `[A CONFIRMAR]` no texto): com elas, a página é rascunho. As linhas `AVISO` pedem atenção (contraste fraco, fonte trocada, links do rodapé em `#`). A última linha é um JSON com o arquivo, o que falta e os avisos.

4. Liste a pasta e confira se o HTML existe antes de dizer que ficou pronto.

O preenchedor apaga o comentário de instruções do topo, tira a barra de aviso e a linha de reforço sem restrição real, tira o aviso da Meta de quem não roda anúncio, embute os nomes certos das fontes e falha se sobrar qualquer token. O shell nunca é alterado.

Sem como rodar código: entregue o JSON num bloco e diga em uma linha que a página depende de ligar a execução de código nas configurações.

---

## Checklist antes de entregar

- A cor e a fonte são da marca dela, e a cor apareceu pra ela na resposta.
- A headline sai da frase do teste 1 e tem verbo concreto.
- Os seis bullets vendem sozinhos, cada um com um gatilho, e cada um aponta pra uma coisa que está no `material.md`.
- Nenhum REST repete o LEAD.
- O preço é o que ela cravou, igual no PDF, na página, nos stories e nos e-mails.
- A garantia só aparece se ela confirmou.
- A barra de aviso e a linha de reforço só existem com restrição real.
- O aviso da Meta só existe se ela roda anúncio.
- O preenchedor rodou sem `ERRO`, e o que está em `FALTA` foi dito pra ela.
- Nada cita outra marca, outro método ou nome de sistema.
