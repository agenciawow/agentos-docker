# Formato · `entregaveis/multiplicador-de-ofertas/teia.md`

O documento de trabalho da teia inteira: o inventário, as três camadas, os buracos, a subida e o preço de cada degrau, com o caminho que levou até cada decisão. Quando o `oferta.md` existe, a seção "A teia" no fim dele é a versão curta que as outras ferramentas leem. Este arquivo é o mapa completo e, sem o `oferta.md`, é a única fonte da teia.

Nasce no fim da etapa 1. Volta a ser atualizado quando a etapa 2 batiza a fatia ou a etapa 3 devolve um produto parado pra escada, sempre mostrando o que muda antes de gravar.

---

## A anatomia

```
# A teia · [nome do negócio ou da oferta óbvia]

## Como usar este arquivo
O sistema de ofertas que sai da oferta óbvia, com a função e o preço de cada degrau e a próxima compra depois de cada um. A IA usa este mapa pra saber o que construir, o que oferecer depois de cada compra e o que nunca empilhar. Quando o oferta.md existe, a versão curta está na seção "A teia" no fim dele.

## O caminho e a âncora
- Do A ao B: [onde o cliente está] · [onde chega com a oferta óbvia]
- A âncora: não resolver por 12 meses custa ao cliente R$[X]. [A conta em uma linha e de onde ela veio: cliente real, relato dela, estimativa.]

## 1. O que você vende hoje
| Oferta | O que resolve | Formato | Preço | Situação |
|---|---|---|---|---|
| [oferta] | [a dor] | [formato] | R$[preço real] | [no ar · parado] |

O centro da teia: [a oferta óbvia, com nome e preço do oferta.md, ou do que ela contou no contexto mínimo quando ele não existe].

## 2. As três camadas

### Entrada · de R$97 a R$997
Função: a primeira compra. Prova o método no bolso do cliente e resolve UM obstáculo.
- [degrau ou VAZIO]: resolve [o obstáculo]. [Formato]. R$[preço]. [Leitura em uma linha: forte, fraco, fora da faixa, e por quê.]

### Principal · a oferta óbvia
Função: instala o caminho inteiro do A ao B e captura o valor.
- [a oferta óbvia]: [o que instala]. R$[preço do oferta.md].

### Avançado · acima do principal, com vagas raras
Função: mais de você dentro da entrega, pra quem já rodou o principal, e a âncora que faz o principal parecer barato.
- [degrau ou VAZIO]: [o que entrega]. [Vagas]. R$[preço].

### Continuidade
- [degrau ou VAZIO]: [o que mantém]. R$[preço] por [período].

### Fora da escada
- [hora avulsa, serviço paralelo, produto de outro assunto]: [por que não é degrau e o que ela decidiu fazer com ele]

## 3. Os buracos
- Camadas vazias ou fracas: [qual, e por que quebra a subida]
- Erro 01 · só ticket alto, sem porta de entrada: [comete ou não · o ajuste]
- Erro 02 · entrada sem principal que capture o valor: [comete ou não · o ajuste]
- Erro 03 · produto novo a cada queda de venda: [comete ou não · consertar ou criar]
- O principal diante da âncora: [o preço aguenta a conta de 12 meses? Se parecer baixo, a linha que aponta o Montador de Oferta Óbvia]
- O degrau prioritário: [qual, por que antes dos outros, e onde se constrói]

## 4. A subida e o preço de cada degrau
A escada: [entrada] → [principal] → [avançado] · continuidade depois de [degrau]

- Depois de [degrau], a próxima compra óbvia é [degrau], porque [o que o cliente sente que ainda falta].
- [uma linha por salto]

| Degrau | Camada | Preço | De onde vem o preço |
|---|---|---|---|
| [nome] | entrada | R$[cravado por ela] | [o custo do obstáculo pro cliente] |
| [oferta óbvia] | principal | R$[do oferta.md] | [a âncora de 12 meses] |
| [nome] | avançado | R$[cravado por ela] | [a âncora e o quanto dela entra na entrega] |
| [nome] | continuidade | R$[cravado] por [período] | [o que mantém] |

- A ancoragem: [como o avançado faz o principal parecer barato e a entrada faz o principal parecer completo, com os números dela]
- O upgrade: [quem sobe em até N dias paga só a diferença, ou A CONFIRMAR]
- O próximo degrau na entrega: [como cada degrau mostra o seguinte, uma linha por degrau]

## Pontos a confirmar
- [cada A CONFIRMAR, com o que falta pra resolver e quem resolve]
```

---

## De onde vem cada seção

| Seção | Passo da etapa 1 |
|---|---|
| O caminho e a âncora | passo 2 |
| O que você vende hoje | passo 1 |
| As três camadas, fora da escada | passo 3 |
| Os buracos | passo 4, confirmado no gate |
| A subida e o preço | passo 5 |

Quando a etapa 2 batiza a fatia, o degrau de entrada troca o nome provisório pelo nome dela e ganha o caminho do arquivo da fatia. Quando a etapa 3 relança um produto, ele sai de "O que você vende hoje · parado" e entra na camada que o vetor definiu.

---

## Checklist antes de gravar

- A escada inteira está no mapa: as três camadas, as vazias marcadas VAZIO e nomeadas como buraco.
- Todo item do inventário tem preço real.
- A âncora é um número em R$, ou `[A CONFIRMAR: âncora]` com o plano de levantar a conta.
- Cada salto responde "depois disto, a próxima compra óbvia é".
- Cada degrau tem preço cravado por ela. O que não cravou está em "Pontos a confirmar", e a ferramenta fica em andamento.
- Toda fatia sai do mesmo caminho do A ao B da oferta óbvia.
- Nenhum número ou preço de outro negócio, nem dos exemplos.
- O preço da oferta óbvia é o do `oferta.md` (ou o que ela contou, quando ele não existe), sem alteração.
- A prosa passou pela revisão de `revisao-antes-de-gravar.md`.
