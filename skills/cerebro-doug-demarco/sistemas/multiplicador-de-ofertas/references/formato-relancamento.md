# Formato · `entregaveis/multiplicador-de-ofertas/relancamento-[nome-do-produto].md`

O documento de relançamento de UM produto parado. Oito blocos mais os pontos a confirmar, na ordem da etapa 3, passo 4. Os blocos 03, 05 e 07 saem só no ramo do vetor escolhido. Os outros ramos não aparecem no arquivo.

O nome do arquivo segue o nome do produto relançado, em kebab-case sem acento. No vetor reembalo, o nome é o do produto novo, e o arquivo não cita a origem em nenhuma parte que vá pro cliente.

---

## A anatomia

```
# Relançamento · [nome do produto] [2.0, se for evolução]

## Como usar este arquivo
O plano de como o [produto] volta ao mercado, pelo vetor [vetor]. A IA usa este arquivo pra escrever as peças do relançamento sem mudar a tese, o escopo nem a promessa daqui. A posição e o preço do produto na teia estão no teia.md.

Vetor: [evolução · reembalo · fatia]
Degrau na teia: [camada] · R$[preço cravado ou A CONFIRMAR]

## 01 · Análise do produto atual
[A tese em uma frase.]

### A leitura de mercado
[Linha do tempo do mercado que o produto lê, ou o parágrafo do momento atual, ou A CONFIRMAR.]

### A mecânica
- [Elemento]: [o que faz, em uma frase]
- [2 a 4 elementos]

### O que já está pronto
- [o que funciona e não precisa ser refeito, com os números literais do material]

### As lacunas
- [Lacuna]: [onde trava ou tem teto] · resolvida no bloco [N]
- [5 a 7 lacunas]

## 02 · O vetor
[O escolhido e por que é o certo pra este produto.]
- Descartado · [vetor]: [a razão]
- Descartado · [vetor]: [a razão]
O que este vetor obriga: [no bloco 03, no 05 e no 07]

## 03 · A oferta nova
[O que entra de novo, conforme o ramo do vetor.]
| [O original ou o produto grande] | [A oferta nova ou a fatia] |
|---|---|
| [o que cobre] | [o que cobre] |
[No reembalo, sem esta tabela e sem citar a origem.]

### A camada de IA, se houver
- [Ativo]: [o que faz] · trava que remove: [a lacuna]

## 04 · O escopo
| Módulo | O que ensina | Resultado |
|---|---|---|
| [nome] [novo, se for] | [3 subtópicos reais] | [a capacidade que o aluno ganha] |
[A leitura do escopo, conforme o vetor.]

## 05 · A narrativa
[O gancho, conforme o ramo do vetor.]
O arco, em cinco batidas:
1. **[Batida]**. [Uma frase.]
2. [...]
5. [...]
O fio condutor: [o conceito que amarra tudo]. A promessa honesta: [uma frase].

## 06 · Os ângulos de venda
[O princípio: como o produto se demonstra sendo usado, e o canal.]
| Dia | Ângulo | O que a peça mostra |
|---|---|---|
| 1 | [ângulo] | [uma linha] |
| [até 7] | | |
Os stories escritos saem no Conversor de Stories em Venda. A abertura com data e hora, no Lançador de 48 Horas.

## 07 · [A base antiga · ou · O público novo]
[Evolução e fatia com base:]
- Comprou e executou: [quem é] · o gancho: [qual]
- Comprou e travou: [quem é] · o gancho: [qual]
A sequência de toques:
1. [canal] · [ângulo do toque]
2. [...]
O princípio: [nunca passar a impressão de que a primeira versão foi incompleta]
[Reembalo: como o público frio descobre e entra no produto novo, sem citar quem já comprou.]

## 08 · A prévia da página
Pra quem é: [eyebrow]
Headline: [a promessa central]
Subheadline: [os diferenciais do relançamento]
O que você recebe:
- **[Ativo]**. [O que ele resolve.]
- [6 a 8 itens]
O que a página inteira ainda precisa: [a história, a prova, o fechamento]

## Pontos a confirmar
- [cada A CONFIRMAR, com o que falta]
```

---

## Pisos do documento

- Os oito blocos e os pontos a confirmar, na ordem. Nenhum bloco vazio. Bloco sem material aparece com `[A CONFIRMAR]` e a explicação, nunca apagado nem inventado.
- Bloco 01: a tese em uma frase, a mecânica destrinchada, o que já está pronto com os números do material e no mínimo 5 lacunas concretas.
- Bloco 02: UM vetor, escolhido por ela.
- Blocos 03, 05 e 07: só o ramo do vetor escolhido.
- Bloco 04: cada módulo com subtópicos reais, nunca genéricos.
- Bloco 08: headline, subheadline e no mínimo 6 itens, cada um um ativo real do produto.

---

## Checklist antes de gravar

- O vetor foi escolhido por ela, e os ramos dos blocos 03, 05 e 07 batem com ele.
- No reembalo, zero menção ao produto de origem nas partes que vão pro cliente.
- Profundidade de consultoria em todo bloco: dado concreto do produto, lacunas que apontam pros blocos seguintes, módulos com subtópicos reais.
- Nada inventado: preço, tamanho da base, estado da base e ativos não detalhados viraram `[A CONFIRMAR]` e estão no fim.
- O produto tem degrau e preço na teia, e a teia foi atualizada com o OK dela.
- Nenhuma peça de outra ferramenta escrita aqui por inteiro: os stories (Conversor de Stories em Venda), a abertura com data (Lançador de 48 Horas), o doc da oferta (Montador de Oferta Óbvia).
- A prévia e os ângulos passaram por `nucleos/contratos-da-peca.md` e `nucleos/voz-pecas.md`. A análise passou pela escrita dos documentos e pelo gate de `revisao-antes-de-gravar.md`.
