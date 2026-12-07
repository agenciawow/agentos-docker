# Formato · `entregaveis/instalador-de-crencas/mapa-de-crencas.md`

O arquivo que toda peça de feed consulta antes de nascer. A ferramenta nunca escreve do zero: preenche estes campos com o que veio dos canônicos e do passo a passo do modo 1. O que ela não tem vira `[A CONFIRMAR: o que falta]` e vai pra lista do fim.

O arquivo é escrito pra IA que vai ler depois. Ela não tem como perguntar "o que você quis dizer". O que está escrito é tudo que ela tem.

---

## O arquivo

```
# Mapa de crenças · [nome da pessoa]

## Como usar este arquivo
As três crenças que o público de [nome] precisa ter pra comprar, cada uma com a headline que abre o conteúdo. Toda peça de feed trabalha uma linha daqui. Leia antes de escrever qualquer post e diga qual crença a peça trabalha.

## A base
Pessoa e problema: [do avatar.md, em 1 ou 2 linhas]
A solução: [do oferta.md: o nome da oferta e o que ela resolve]
Bandeira: "[do posicionamento.md, idêntica]"
Big idea: [do posicionamento.md, em 1 linha]
Método: [do metodo.md, o nome]

## As falas do público

### Falas recebidas
- "[a fala, com as palavras de quem disse]" · [onde: DM, atendimento, comentário, call] · [quantas vezes, se ela souber]

### Dúvidas e objeções
- "[a dúvida ou objeção]" · [fala recebida ou hipótese]

### Hipóteses a conferir
- [a hipótese] · [de onde veio: a cabeça dela, a ferramenta, outra IA] · [como conferir: com quem conversar, o que perguntar]

## As três crenças

### Crença 1 · [a crença de apoio, idêntica ao posicionamento.md]
O que ele acredita hoje: "[nas palavras do público]"
Sustentado por: [a fala recebida] ou [hipótese, a conferir]
O que eu preciso que ele acredite: [a crença de apoio]
Headline escolhida: [a headline]
Outras headlines: [1 ou 2 que ela não escolheu, guardadas pra produção contínua]
O que o conteúdo precisa entregar: [o raciocínio, a demonstração ou os passos que a headline promete, nas palavras dela]

### Crença 2 · [...]
[mesma forma]

### Crença 3 · [...]
[mesma forma]

## Conferência
- [ ] As três linhas se ligam ao mesmo público e à mesma solução.
- [ ] Cada headline é específica e o conteúdo consegue entregar o que ela promete.
- [ ] Fala recebida e hipótese estão separadas.

## A confirmar
- [cada lacuna, hipótese a conferir ou divergência com o posicionamento, com a ferramenta dona quando for de outra ferramenta]
```

---

## De onde vem cada campo

| Campo | De onde vem | Quem escreve |
|---|---|---|
| A base | `avatar.md`, `oferta.md`, `posicionamento.md`, `metodo.md` | a ferramenta copia, idêntico |
| Falas recebidas | o que ela contou no passo 2, mais as frases-âncora marcadas do `avatar.md` | ela traz, a ferramenta organiza |
| Hipóteses | o que ninguém do público disse | a ferramenta marca |
| O que ele acredita hoje | as falas, passo 3 | a ferramenta propõe, ela confirma |
| O que eu preciso que ele acredite | `posicionamento.md` | a ferramenta copia, idêntico |
| Headlines | passo 4 | a ferramenta escreve, ela escolhe |
| O que o conteúdo precisa entregar | passo 4, com o conteúdo técnico que ela deu | ela dá o conteúdo, a ferramenta escreve |

---

## Checklist antes de gravar

- As três crenças estão idênticas ao `posicionamento.md`. A bandeira e o nome do método, idênticos aos canônicos.
- Nenhuma fala de cliente foi inventada. Toda hipótese está marcada como hipótese.
- Toda headline é a frase que abre o post, não a descrição de um post.
- O "o que o conteúdo precisa entregar" não tem nenhum passo, número ou filtro que ela não deu.
- O arquivo passou pela revisão de `revisao-antes-de-gravar.md`. As headlines passam pelos seis gates. O resto passa pelos gates 0 e 1 e pelas violações formais do gate 3.
