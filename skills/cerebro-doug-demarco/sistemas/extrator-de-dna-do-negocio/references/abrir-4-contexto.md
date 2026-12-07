# Abrir · parada 4 · o contexto → `contexto.md`

**Objetivo:** abrir o mapa do negócio com o que já se sabe: o que é, por que existe, onde está hoje e pra onde vai nos próximos 12 meses. O `contexto.md` é o arquivo que toda ferramenta lê primeiro. Ele sai desta parada com o mapa rápido pronto, e o modo DOSSIÊ atualiza o mapa quando a pessoa pede, com os canônicos que existirem.

Vem de três lugares: o que a varredura achou, os fatos de contexto capturados no retrato do especialista e as perguntas abaixo, só pro que faltou.

---

## Os campos e como perguntar quando faltam

Uma pergunta por vez, só as lacunas. Cada uma tem o critério de devolver resposta rasa.

### O que é

O negócio em 2 a 3 frases claras: o que a pessoa faz, pra quem, e o que muda pro cliente. "Pra quem" entra como a pessoa descreve hoje. A dissecação de quem paga é do Minerador de Moneyskills.

> Em duas frases: o que você faz, pra quem, e o que muda na vida do cliente quando você resolve?

Rasa: "ajudo pessoas a terem mais sucesso", "empreendedores". Volta: "Concreto. O que muda na vida do cliente, em coisa que dá pra ver ou medir. E pra quem, com nicho e momento: tipo advogado tributarista que fatura 30 mil e quer parar de trocar tempo por dinheiro, não empreendedores."

### Por que existe

A origem, o problema que move a pessoa, o que ela viu que fez esse negócio existir.

> Por que esse negócio existe? O que você viu acontecer que ninguém estava resolvendo direito?

### Estágio atual

Onde está: ideia, primeiras vendas, rodando, escalando. Com os números reais, o que vende hoje e os canais.

**O que vende hoje:**

> O que você vende hoje? Cada oferta com nome, formato e preço. Tipo: consultoria 1:1, 3 meses, R$8.000, e curso gravado, R$497.

Rasa: "vendo meus serviços" sem nome nem preço. Volta: "Preciso de cada oferta com nome, formato e preço. Sem o preço eu não monto o estágio do negócio." Quem ainda não vende registra "ainda não vende", e isso é dado, não falha.

**Os números:**

> Me passa os números que você tiver: faturamento do último mês, quanto disso caiu na conta de fato, quanto sobra de margem, ticket médio, quantos clientes ativos e quantas pessoas trabalham com você, contando você. Só o que você sabe de cabeça ou tem anotado, sem inventar.

Número é o campo de tolerância zero a chute. Faturamento é o que vendeu, coletado é o que caiu na conta, os dois entram separados. O que a pessoa não sabe vira `[A CONFIRMAR]` naquele número específico. Nunca se estima por ela.

**Os canais:**

> Onde você aparece e por onde vende hoje? Instagram, email, grupo, indicação, site, com o tamanho da base em cada um. Qual é o principal?

### Objetivo dos próximos 12 meses

> Onde você quer estar daqui a 12 meses? A meta concreta, com número ou marco.

Rasa: "crescer", "faturar mais". Volta: "Concreto, com número ou marco. Tipo sair de 30 mil pra 80 mil por mês, ou tirar o negócio de cima de mim e cair pra 20 horas por semana."

---

## O mapa rápido na abertura

Na abertura, especialista e voz ficam cheios. Cada canônico que já existe (a pessoa usou outra ferramenta antes) entra com uma linha tirada do próprio arquivo, sem reescrever o sentido. Os que ainda não existem apontam a ferramenta que faz, com o que a varredura achou quando achou alguma coisa:

```
- Especialista: [1 linha] → especialista.md
- Avatar: [A CONFIRMAR · Minerador de Moneyskills] → avatar.md
- Método: [A CONFIRMAR · Eliminador de Comparação] → metodo.md
- Oferta: [A CONFIRMAR · Montador de Oferta Óbvia] → oferta.md
- Posicionamento: [A CONFIRMAR · Eliminador de Comparação] → posicionamento.md
- Voz: [1 linha] → voz.md
```

Se a varredura achou material de outra ferramenta, a linha diz isso: "Avatar: [A CONFIRMAR · Minerador de Moneyskills] material encontrado em proposta.pdf".

---

## O que vai pro `contexto.md` (anatomia)

A anatomia do canônico, com duas seções no fim vindas da varredura: de onde veio cada informação e o que ficou a confirmar.

```
# Contexto · [Nome do projeto / especialista]

## Como usar este arquivo
O mapa. Leia primeiro. Os outros 6 arquivos detalham cada parte. Esta é a fonte única da verdade do projeto: quando algo mudar, muda aqui e no arquivo específico, nunca em dez lugares.

## O que é
[O negócio em 2 a 3 frases claras.]

## Por que existe
[Origem, missão, o problema que move.]

## Estágio atual
[Onde está: ideia / primeiras vendas / rodando / escalando.]
- O que vende hoje: [oferta · formato · preço], ou "ainda não vende"
- Números: faturamento [R$], coletado [R$], margem [%], ticket médio [R$], clientes ativos [N], time [N ou solo]
- Canais: [canal · tamanho da base · principal ou não]

## Objetivo dos próximos 12 meses
[A meta concreta, com número ou marco.]

## Mapa rápido
- Especialista: [1 linha] → especialista.md
- Avatar: [1 linha] → avatar.md
- Método: [1 linha] → metodo.md
- Oferta: [1 linha] → oferta.md
- Posicionamento: [1 linha] → posicionamento.md
- Voz: [1 linha] → voz.md

## De onde veio
- [arquivo lido] → alimentou: [campos]
- [arquivo lido] → material pro [nome da ferramenta]
- Não consegui ler: [lista, ou "nenhum"]
[Ou "nenhum arquivo, montado pela conversa".]

## A confirmar
- [o que falta e como a pessoa confirma]
[Ou "nada, contexto completo".]
```

**Régua de nível:** os três `contexto.md` fictícios de `nucleos/calibragem.md` mostram a altura. "Estágio atual" sempre com número quando existe ("rodando por indicação, 40 clientes atendidos, fila de espera, zero audiência digital"), nunca "indo bem". O exemplo fictício completo de uma abertura a partir da varredura está em `exemplos-ficticios.md`.

## Antes de gravar

1. Passa o que é, por que existe e o objetivo pelo `gate-anti-ia.md`. As partes em prosa saem na língua do negócio da pessoa, não na do Doug nem em neutro corporativo.
2. Mostra o arquivo inteiro e pede o OK.
3. Com pasta: `arquivos-canonicos/contexto.md`. Sem pasta: bloco destacado com o nome do arquivo em cima.

## Checklist interno

- Os quatro campos de cima preenchidos ou marcados `[A CONFIRMAR]`. Nenhum vazio.
- Número só o que veio de arquivo ou da boca da pessoa. Faturamento e coletado separados.
- O mapa rápido tem as 6 linhas: tirada do arquivo quando o canônico existe, com a ferramenta que faz quando ainda não existe.
- "De onde veio" registra cada arquivo lido e o que ele alimentou.
- Nenhuma tese, oferta ou escada de preço do Doug entrou como se fosse da pessoa.

Gravado o contexto com o mapa rápido, a abertura está pronta.
