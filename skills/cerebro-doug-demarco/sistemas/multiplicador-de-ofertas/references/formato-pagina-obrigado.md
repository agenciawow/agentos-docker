# Formato · a página de obrigado

A página que abre logo depois do pagamento. Tem uma função só: a pessoa entra no que comprou sem precisar escrever pra ela. Cada e-mail de "paguei e não recebi" que a página evita é uma venda que não vira pedido de reembolso.

- **O arquivo final:** `entregaveis/multiplicador-de-ofertas/produto-[nome]/obrigado-[nome].html`.
- **De onde sai:** o `obrigado-tokens.json` da mesma pasta. Mudou a plataforma ou o texto do e-mail de acesso, troca no JSON e roda de novo.
- **O shell:** `sistemas/multiplicador-de-ofertas/assets/pagina-obrigado-shell.html`. Nunca é editado à mão.
- **O preenchedor:** `sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_obrigado.py`.

Ela cola o endereço desta página no campo de página de obrigado, ou de redirecionamento depois da compra, da plataforma de pagamento dela. A ferramenta não entra na conta dela.

---

## Os blocos

| Bloco | O que tem | Quando entra |
|---|---|---|
| Cabeçalho | o @ dela e "Guia de acesso" | sempre |
| Topo | o selo "Compra confirmada", o título e uma linha dizendo onde o produto está | sempre |
| Aviso pra quem já é cliente | "Atenção:" e o que muda pra quem já comprou dela antes | quando o acesso de quem já é cliente tem um passo a mais |
| Passo 01 | título, uma linha, a lista curta e o print | sempre, a lista e o print são opcionais |
| Passo 02 | título, uma linha, a lista curta e o print | sempre, a lista e o print são opcionais |
| Caminho alternativo | "Não encontrou o e-mail? Faça por aqui:", os passos e o print | quando existe um caminho além do e-mail |
| Nota final | o lembrete pra quem já é cliente, com o começo em negrito | opcional |
| Rodapé | o ano, o @ e o site | sempre, o site é opcional |

Bloco opcional sem dado sai inteiro. A página fica certa com dois passos e nada mais.

---

## As perguntas

Uma por vez, só o que ela ainda não contou:

1. **Onde o produto fica depois da compra?** Na área do aluno da plataforma (qual), numa comunidade (qual), ou o arquivo vai direto por e-mail?
2. **Como o acesso chega?** Pelo e-mail automático da plataforma, por um link na própria tela da compra, ou ela manda à mão? Se é e-mail, quem aparece como remetente e qual é o texto do botão, exatamente como aparece. Um print desse e-mail resolve a pergunta.
3. **Se o e-mail não chegar, qual é o caminho?** Entrar direto pelo site da plataforma com o e-mail da compra, recuperar a senha, ou falar com ela (WhatsApp, e-mail de suporte).
4. **Quem já é cliente dela faz algo diferente?** Às vezes a plataforma não libera o produto novo sozinho pra quem já tem conta.
5. **Tem print das telas?** Opcional. O print real da tela ajuda mais do que qualquer frase.

Nome de remetente, texto de botão e nome de aba saem do print ou da fala dela. A ferramenta nunca chuta. O que ela não confirmou vira `[A CONFIRMAR: o que falta]` e a página é rascunho até ela responder.

---

## Como chega o acesso, e os passos que saem disso

| Como chega | Passo 01 | Passo 02 | Caminho alternativo |
|---|---|---|---|
| Área do aluno da plataforma (Hotmart, Kiwify, HeroSpark e parecidas) | achar o e-mail de acesso da plataforma e entrar pelo botão dele | abrir o produto na área do aluno | entrar pelo site da plataforma com o e-mail da compra e recuperar a senha |
| Comunidade (Skool e parecidas) | achar o e-mail de convite e aceitar | abrir o produto na aba de conteúdos da comunidade | entrar pelo endereço da comunidade e pedir entrada com o e-mail da compra |
| Arquivo por e-mail | achar o e-mail com o arquivo | baixar e salvar onde ela vai usar | o contato dela, com o prazo real de resposta |
| Ela manda à mão | o prazo real em que o acesso chega e por onde | o que fazer quando chegar | o contato dela |

Valem sempre:

- **O mesmo e-mail da compra.** É a dúvida que mais trava o acesso. Aparece no passo 01 e no caminho alternativo.
- **Spam e Promoções.** O passo do e-mail manda olhar as duas pastas.
- **Prazo só real.** "Chega em até 10 minutos" só entra se for verdade na plataforma dela.
- **A página não vende.** Nada de oferta, cupom ou próximo produto aqui. O próximo degrau vem na mensagem de entrega e na escada do cliente.
- **Link de contato** usa o número ou o e-mail que ela der. Na forma de exemplo, o WhatsApp é `https://wa.me/5500000000000`.

---

## Os prints

Opcionais. Entram só prints reais das telas da plataforma dela: o e-mail de acesso com o botão, a área do aluno com o produto, a tela de entrada do caminho alternativo.

- Antes de usar, ela borra o próprio e-mail e qualquer dado de cliente que aparecer na tela.
- Nunca print de outra marca, de outra plataforma ou tela montada.
- O preenchedor embute a imagem dentro do HTML, então a página continua um arquivo só. Imagem acima de 600 KB gera aviso: uma versão menor carrega mais rápido no celular.
- Sem print, o bloco some.

---

## A marca

A página de obrigado usa a mesma marca da página de venda. Com `"marca_de": "pagina-tokens.json"` no JSON, o preenchedor herda o @, o nome do produto, as cores e as fontes de lá. O que vier nos tokens do obrigado vence. Sem página de venda, a cor principal é dela, pela mesma ordem de `sistemas/multiplicador-de-ofertas/references/formato-pagina-lowticket.md`.

---

## Os tokens

| Token | Conteúdo | Se faltar |
|---|---|---|
| `BRAND_NAME` | o @ dela | herdado da página de venda, senão reprova |
| `OFFER_NAME` | o nome do produto, usado no título da aba | herdado da página de venda |
| `COLOR_PRIMARY` | a cor principal, em `#rrggbb` | herdada, senão reprova |
| `COLOR_PRIMARY_DARK`, `COLOR_INK`, `FONT_DISPLAY`, `FONT_BODY` | o tom escuro, o texto e as fontes | herdados ou derivados |
| `PAGE_TITLE` | o título da aba | "Acesso · " e o nome do produto |
| `META_DESCRIPTION` | a descrição da página | uma linha padrão de compra confirmada |
| `STATUS` | o selo do topo | "Compra confirmada" |
| `TITULO` | o título grande | "Instruções de acesso" |
| `LEDE` | onde o produto está e que são dois passos | reprova |
| `AVISO_CLIENTE` | o que muda pra quem já é cliente. Entra depois de "Atenção:" | o bloco sai |
| `PASSO_1_TITULO`, `PASSO_1_TEXTO` | o primeiro passo, com uma linha | reprova |
| `PASSO_1_ITENS` | a lista do passo, como lista de frases | a lista sai |
| `PASSO_1_PRINT`, `PASSO_1_PRINT_ALT` | o caminho do print real e a descrição dele | o print sai |
| `PASSO_2_TITULO`, `PASSO_2_TEXTO`, `PASSO_2_ITENS`, `PASSO_2_PRINT`, `PASSO_2_PRINT_ALT` | o segundo passo, igual ao primeiro | o título e o texto reprovam, o resto sai |
| `ALTERNATIVO_TITULO` | o título do caminho alternativo | "Não encontrou o e-mail? Faça por aqui:" |
| `ALTERNATIVO_ITENS` | os passos do caminho alternativo, como lista | o bloco inteiro sai |
| `ALTERNATIVO_PRINT`, `ALTERNATIVO_PRINT_ALT` | o print do caminho alternativo | o print sai |
| `NOTA_FINAL` | o lembrete final, com o começo em `**negrito**` | o bloco sai |
| `RODAPE_ANO` | o ano do rodapé | o ano atual |
| `RODAPE_SITE` | o site dela | sai do rodapé |

O texto aceita `**negrito**` e `[texto](https://link)`. Nenhuma outra marcação.

---

## Como rodar

1. Grave `obrigado-tokens.json` na pasta do produto, ao lado do `pagina-tokens.json`. Forma, com uma plataforma e uma marca fictícias:

```json
{
  "marca_de": "pagina-tokens.json",
  "tokens": {
    "LEDE": "O Preço de Páscoa já está esperando por você na área do aluno. Siga os dois passos abaixo pra entrar agora.",
    "PASSO_1_TITULO": "Encontre o e-mail de acesso",
    "PASSO_1_TEXTO": "Ele chega no mesmo endereço que você usou na compra.",
    "PASSO_1_ITENS": [
      "Procure pelo remetente **[A CONFIRMAR: nome do remetente]**.",
      "Confira também as pastas Spam e Promoções.",
      "Abra a mensagem e clique no botão de acesso."
    ],
    "PASSO_1_PRINT": "print-email-de-acesso.png",
    "PASSO_2_TITULO": "Abra o produto na área do aluno",
    "PASSO_2_TEXTO": "Depois de entrar, o **Preço de Páscoa** aparece na lista dos seus produtos.",
    "ALTERNATIVO_ITENS": [
      "Entre no site da plataforma com o mesmo e-mail da compra.",
      "Clique em recuperar a senha e siga o e-mail que chegar.",
      "Ainda sem acesso? [Me chama no WhatsApp](https://wa.me/5500000000000)."
    ]
  }
}
```

2. Rode o preenchedor, com o caminho da pasta da skill na frente:

```
python3 [pasta da skill]/sistemas/multiplicador-de-ofertas/scripts/preencher_pagina_obrigado.py entregaveis/multiplicador-de-ofertas/produto-[nome]/obrigado-tokens.json entregaveis/multiplicador-de-ofertas/produto-[nome]/obrigado-[nome].html
```

3. Leia a saída como na página de venda: `ERRO` reprova e pede correção no JSON, `FALTA` deixa a página como rascunho, `AVISO` pede atenção. A última linha é um JSON com o arquivo, o que falta e os avisos.

4. Liste a pasta e confira se o HTML existe antes de dizer que ficou pronto.

O preenchedor apaga o comentário do topo, tira os blocos opcionais vazios, embute os prints, herda a marca da página de venda e falha se sobrar qualquer token ou se um print não existir.

---

## Checklist antes de entregar

- Os passos são os da plataforma dela, com o remetente, o botão e a aba como aparecem lá, ou marcados `[A CONFIRMAR]`.
- O mesmo e-mail da compra aparece no passo 01 e no caminho alternativo.
- Spam e Promoções estão no passo do e-mail.
- Prazo de chegada, só se for real.
- O caminho alternativo leva a um lugar que existe: o site da plataforma ou o contato dela.
- Os prints são reais e sem dado de cliente, ou não existem.
- A cor, a fonte e o @ batem com a página de venda.
- A página não vende nada.
- O preenchedor rodou sem `ERRO`, e o que está em `FALTA` foi dito pra ela.
- Ela sabe onde colar o endereço da página na plataforma de pagamento.
