# Formato · `entregaveis/multiplicador-de-ofertas/escada-do-cliente.md`

O caminho de subida, degrau por degrau, com as mensagens prontas e a fila de quem está na janela agora. A teia do Multiplicador de Ofertas diz quais são os degraus e o preço. Sem teia, os degraus são o que ela vende hoje, em ordem de preço. Este arquivo diz como o cliente passa de um pro outro na prática.

Nasce no fim da etapa 4. A fila é atualizada toda segunda, na cadência.

---

## A anatomia

```
# A escada do cliente · [nome do negócio ou da oferta óbvia]

## Como usar este arquivo
Como o cliente de [nome] sobe de degrau: a vitória de cada degrau, o gatilho que mostra que ele está pronto, o que oferecer, quando e a mensagem de cada momento. A IA usa este arquivo pra saber o que mandar pra cada cliente e quando, e pra nunca oferecer um degrau fora da ordem da teia. Os degraus e os preços são os da seção "A teia" do oferta.md [ou: os produtos que ela vende hoje, sem teia ainda].

## A escada
[entrada] → [principal] → [avançado] · continuidade depois de [degrau]

| Degrau | Camada | Preço | Depois dele | Upgrade |
|---|---|---|---|---|
| [nome] | entrada | R$[da teia] | [degrau] | [paga só a diferença em até N dias · A CONFIRMAR] |
| [oferta óbvia] | principal | R$[da teia] | [degrau ou degraus] | |
| [nome] | avançado | R$[da teia] | [continuidade ou fim] | |
| [nome] | continuidade | R$[da teia] por [período] | | |

Ainda a construir: [degrau · ferramenta dona] · não é oferecido até existir

## Degrau por degrau

### [nome do degrau] · [camada] · R$[preço]
- A vitória: [o que o cliente tem na mão] · [em que ponto do degrau]
- O gatilho de subida: [o sinal] · [caso real ou hipótese]
- O que oferecer: [o próximo degrau, R$ do preço, ou a diferença do upgrade até a data]
- Os momentos e o quando:
  - Dentro da entrega: [a ponte e as menções da fatia · ou os próximos passos escritos abaixo] · bônus: [o próximo passo que fecha cada um]
  - O contato: entre 24 e 72 horas depois da compra · [canal]
  - O convite: no gatilho
  - [O depoimento em troca: a amostra do degrau de cima · se ela escolheu]
  - [O encontro de dúvidas: dia e hora · se ela escolheu]
  - [A chamada em grupo: o dia e o grupo · se ela escolheu]
  - [O lembrete da janela: a data · se há upgrade]

As mensagens:

O contato de 24 a 72 horas
"[a mensagem, na voz dela, com as lacunas entre colchetes]"

O convite no gatilho
"[a mensagem, com o próximo degrau, o preço ou a diferença e o link do doc]"

[Os próximos passos, se o degrau não tem ponte]
"[o texto do fim do degrau]"

[O pedido de depoimento em troca · o convite do encontro · a chamada em grupo · o lembrete da janela, se ela escolheu]
"[a mensagem]"

[repete o bloco pra cada degrau]

## A fila de subida
| Cliente | Degrau | Comprou em | Próximo momento | Quando | Oferecido em | Resposta | Subiu |
|---|---|---|---|---|---|---|---|
| [nome ou inicial] | [degrau] | [data] | [contato · convite · lembrete] | [data] | [data ou vazio] | [o que ele disse] | [degrau e R$ · não · ainda] |

Totais da semana, que vão pro placar: [N] oferecidos · [N] subidas

## O que quebra a subida
- [degrau sem próximo, próximo sem doc, upgrade sem regra, gatilho sem caso real, com a ferramenta dona]

## Pontos a confirmar
- [cada A CONFIRMAR, com o que falta e quem resolve]
```

---

## Regras do arquivo

- **A escada é a teia, sem mudar nada.** Nome, preço, camada e ordem dos degraus são idênticos aos da seção "A teia" do `oferta.md`. A escada não cria degrau, não muda preço e não inventa upgrade.
- **Degrau "Ainda a construir"** aparece só na linha de baixo da escada e em "O que quebra a subida", nunca com mensagem de convite.
- **As mensagens são peça.** Saem na voz dela, sob os três contratos, e só entram no arquivo depois do OK dela. Lacuna que ela preenche na hora fica entre colchetes.
- **O gatilho diz de onde vem.** Caso real de cliente, ou hipótese marcada.
- **A fila é dela e fica no arquivo dela.** Nome, apelido ou inicial, como ela preferir. Telefone, e-mail ou documento de cliente nunca entram.
- **Enviado só com a confirmação dela.** A coluna "Oferecido em" só ganha data quando ela diz que mandou.
- **A fila só cresce.** Cliente que subiu ou que saiu limpo fica na linha, com o resultado. Nada é apagado.
- **Valor sempre em R$,** número exato.

---

## Checklist antes de gravar

- Todo degrau da teia com preço tem o seu bloco: a vitória, o gatilho, o que oferecer, os momentos e as mensagens.
- Os dois momentos obrigatórios estão em todo degrau: dentro da entrega e o contato de 24 a 72 horas. Todo bônus fecha com o próximo passo.
- Cada convite aponta o degrau da coluna "Depois dele" da teia, com o preço de lá.
- Nenhuma escassez que não exista na teia: a janela e as vagas são as que ela travou.
- Toda mensagem passou nos três contratos e no teste do genérico: serviria igual pra outra pessoa do nicho? Serviria, refaz.
- A fila tem pelo menos o primeiro cliente com o próximo momento marcado, ou nasce vazia porque ainda não há venda.
- A prosa passou por `references/placar/revisao-antes-de-gravar.md`.
