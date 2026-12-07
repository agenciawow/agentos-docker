# Formato · a seção "A teia" no fim de `arquivos-canonicos/oferta.md`

O `oferta.md` é do Montador de Oferta Óbvia. Esta ferramenta só acrescenta uma seção, no fim, e nunca mexe no resto do arquivo. A seção é a versão curta da teia: é ela que as ferramentas da ZONA DE LUCRO leem pra saber qual degrau oferecer, pra quem, por quanto e o que vem depois.

---

## Como gravar

A seção só nasce quando o `oferta.md` existe. Sem ele, a ferramenta não cria o `oferta.md`: a teia inteira fica no `teia.md`, e a seção entra quando a pessoa tiver o `oferta.md` e chamar o Multiplicador de Ofertas de novo.

1. Monte a seção no formato abaixo, só com o que a etapa 1 travou.
2. Mostre o texto inteiro pra pessoa e peça o OK. Sem OK, não grava.
3. Com o OK, acrescente no fim do `oferta.md`. Não reescreve, não reordena, não corrige nada acima dela. Viu algo errado na oferta óbvia, diz em uma linha e aponta o Montador de Oferta Óbvia.
4. A seção já existe, de uma rodada anterior: mostre o antes e o depois só do que muda, e peça o OK.
5. A etapa 2 batizou a fatia ou a etapa 3 devolveu um produto pra escada: atualize a linha do degrau do mesmo jeito, mostrando o que muda.
6. Sem pasta: entregue a seção num bloco destacado, com "Acrescentar no fim do oferta.md" em cima, e peça pra pessoa colar.

---

## A anatomia

```
## A teia

### Como usar esta seção
Os degraus que saem da oferta óbvia, com o preço de cada um e a próxima compra depois de cada um. A IA usa esta seção pra saber o que oferecer depois de cada compra e pra nunca oferecer um degrau fora da ordem. O mapa completo está em entregaveis/multiplicador-de-ofertas/teia.md.

### A âncora
Não resolver isso por 12 meses custa ao cliente R$[X]. [A conta em uma linha.]

### Os degraus
| Camada | Degrau | Resolve | Formato | Preço | Depois dele |
|---|---|---|---|---|---|
| Entrada | [nome] | [UM obstáculo] | [formato] | R$[preço] | [próximo degrau] |
| Principal | [oferta óbvia] | [o caminho do A ao B] | [formato] | R$[preço] | [próximo degrau] |
| Avançado | [nome] | [o que entrega a mais] | [formato · vagas] | R$[preço] | [continuidade ou fim] |
| Continuidade | [nome, se houver] | [o que mantém] | [formato] | R$[preço] por [período] | |

### A subida
- [degrau] → [degrau]: [o que o cliente sente que falta, em uma linha]
- Upgrade: [quem sobe em até N dias paga só a diferença]
- Ainda a construir: [degrau · onde se constrói]
```

---

## Regras

- Só entra o que está travado. Degrau VAZIO não entra na tabela, entra em "Ainda a construir", com a etapa ou a ferramenta que constrói.
- Preço que ela ainda não cravou aparece como `[A CONFIRMAR]`, visível, e a ferramenta fica em andamento até ele virar número.
- O preço do principal é o mesmo que já está na seção de preço do Montador de Oferta Óbvia, sem arredondar e sem mudar.
- Os nomes dos degraus seguem a grafia que ela travou.
- Zero travessão, emoji, hashtag e ponto e vírgula. Português acentuado. Valor sempre em R$.
- Cabe numa tela. Se passou de 30 linhas, o detalhe volta pro `teia.md`.
