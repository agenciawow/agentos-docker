---
type: template-output
status: canonico
date: 2026-06-28
tags: [cerebro-doug-demarco, produtizador-de-servicos, template]
fonte_metodo: produtizador-de-servicos
---

# Template do entregável · o pacote do produto produtizado

A forma exata que a Fase 3 PREENCHE com os inputs da pessoa aplicados ao framework. Nunca escreve do zero, preenche os slots `[...]`. Cada arquivo rastreia a uma etapa da fonte. Onde a fonte ou o input não cobre, marca `[A CONFIRMAR: <o que falta>]` e leva pra "Pontos a confirmar" do `_INDICE.md`.

O pacote é uma pasta-mãe com `_INDICE.md` mais 6 arquivos, em `entregaveis/produtizador-de-servicos/<slug-do-produto>-AAAA-MM-DD/`. Frontmatter igual em todos. Sem pasta, cada arquivo sai num bloco destacado com o nome do arquivo em cima (`nucleos/contrato.md`).

```yaml
---
type: produto-produtizado
status: pronto
date: AAAA-MM-DD
tags: [cerebro-doug-demarco, produtizador-de-servicos]
fonte_metodo: produtizador-de-servicos
---
```

---

## Arquivo `_INDICE.md`

```
# Produto produtizado · [Nome do Produto]

Pacote completo do produto, montado nas 6 etapas: Matriz de Decisão, Estruturação, Mapa de Pilares, Vídeo, Oferta e Aquisição dos primeiros clientes.

- Produto: [Nome do Produto]
- Público: [nicho, nível, momento]
- Resultado prometido: [transformação + número + prazo]
- Preço: R$ [valor fixo]
- Prazo: [duração]
- Suporte: [formato de acompanhamento]

## As peças do pacote

- `1-decisao-matriz.md` · a Matriz de Decisão e o serviço escolhido pra produtizar.
- `2-estruturacao-produto.md` · nome, público, metodologia, etapas, formato, resultado.
- `3-mapa-de-pilares.md` · os [3 a 5] pilares nomeados com entregas, formato e prazo.
- `4-roteiro-video.md` · o roteiro do vídeo de apresentação de 5 a 7 minutos.
- `5-oferta.md` · a oferta escrita completa, pronta pra página ou DM.
- `6-prospeccao.md` · as mensagens dos primeiros 1 a 3 clientes mais o roteiro do ad.

## Próximo movimento

1. Grava o vídeo pelo roteiro do arquivo 4.
2. Põe numa página simples: headline que identifica o público, vídeo, botão "Solicitar preço".
3. Dispara a prospecção do arquivo 6 pros 3 primeiros clientes.

## Pontos a confirmar

[Cada item `[A CONFIRMAR]` do pacote, em uma linha, com o que falta e por quê.]
```

---

## Arquivo `1-decisao-matriz.md` (Etapa 1)

```
# Etapa 1 · Decisão: Matriz de Produtização

## Os serviços avaliados

| Serviço | Impacto no Cliente | Complexidade de Entrega | Comentário |
|---|---|---|---|
| [serviço 1] | [Alto/Médio/Baixo] | [Alta/Média/Baixa] | [nota] |
| [serviço 2] | [...] | [...] | [...] |
| [serviço 3] | [...] | [...] | [...] |
| [serviço ...] | [...] | [...] | [...] |

## O serviço escolhido

[Serviço vencedor], de ALTO impacto e BAIXA complexidade. [Uma a duas frases de por quê: resolve um problema específico, é fácil de repetir igual pro nicho, o cliente valoriza e paga bem.]

## O caso de sucesso que ancora a promessa

[Cliente real, o que ele tinha antes, o que mudou depois, com número e prazo.]
```

---

## Arquivo `2-estruturacao-produto.md` (Etapa 2)

```
# Etapa 2 · Estruturação do produto

1. **Nome do Produto:** [nome marcante que comunica transformação e exclusividade]
2. **Público-Alvo:** [nicho, nível, momento, e a principal dor que o produto resolve]
3. **Metodologia Exclusiva:** [o sistema ou abordagem que torna o produto único]
4. **Etapas do Processo:** [as principais etapas da entrega, em ordem]
5. **Formato de Entrega:** [como entrega, com prazo e frequência claros]
6. **Resultado Prometido:** [a transformação final, com número e prazo]

## As 6 características fechadas

- **Público Específico:** [...]
- **Problema Único:** [...]
- **Preço Fixo:** R$ [valor]
- **Prazos Fixos:** [cronograma]
- **Escopo Fixo:** [tudo que está incluído, e o que NÃO está]
- **Suporte Fixo:** [grupo, reports, calls, etc.]
```

---

## Arquivo `3-mapa-de-pilares.md` (Etapa 3)

```
# Etapa 3 · Mapa de Pilares

## Resultado final

[A mudança que o cliente quer, a dor que elimina ou o sonho que realiza. Específico, com número e prazo.]

## Os pilares ([3 a 5])

### Pilar 1: [Nome único e memorável]
- Descrição: [o que é feito nesta etapa]
- Entrega tangível: [o que o cliente recebe, concreto]
- Formato de entrega: [como]
- Prazo: [quando]

### Pilar 2: [Nome único]
- Descrição: [...]
- Entrega tangível: [...]
- Formato de entrega: [...]
- Prazo: [...]

### Pilar 3: [Nome único]
- [...]

### Pilar 4 (se houver): [Nome único]
- [...]

### Pilar 5 (se houver): [Nome único]
- [...]

## Framework visual (descrição pra mandar desenhar)

[Formato sugerido (pirâmide, círculos conectados, passos lineares), os nomes dos pilares na ordem, a linha do tempo (qual pilar em qual fase dos X dias) e os entregáveis resumidos de cada um. Só a descrição em texto. A arte é outro caminho.]
```

---

## Arquivo `4-roteiro-video.md` (Etapa 4)

```
# Etapa 4 · Roteiro do vídeo de apresentação (5 a 7 min)

Na voz da pessoa e do nicho dela. Falado, autêntico, sem jargão.

## 1. Abertura que conquista
[Pergunta ou afirmação que prende. Foca na dor ou no número do nicho.]

## 2. O problema
[A dor específica do cliente, com empatia. "Se você está [dor], você não está sozinho."]

## 3. A solução
[Como o produto resolve. O diferencial.]

## 4. Os pilares
[Cada pilar da Etapa 3 em uma a duas frases, o que ele entrega.]

## 5. A transformação
[O resultado final. "Imagine [cenário] em [prazo]."]

## 6. Convite à ação
[Chamada clara e direta pro próximo passo.]

## Página simples (pro vídeo)
- Headline: [identifica o público]
- Vídeo: [o roteiro acima gravado]
- Botão com CTA: "Solicitar preço"

## Versão DM (lead ultra qualificado)
[Roteiro do vídeo personalizado: fala o nome do lead, mostra o método, aborda as dores específicas dele. Loom gravando a tela, link direto.]
```

---

## Arquivo `5-oferta.md` (Etapa 5)

```
# Etapa 5 · A oferta

Na voz da pessoa e do nicho dela. Limpa de cheiro de IA.

[Promessa-título: "Em [prazo], você vai [resultado]."]

## 1. Conecte com a dor
[A frustração do cliente e como ela afeta o dia a dia dele.]

## 2. O cenário transformado
[O que muda na vida do cliente ao resolver. "Imagine [cenário desejado]."]

## 3. A solução
[Como o serviço produtizado resolve, com o diferencial. A equipe cuida de cada etapa.]

## 4. Benefícios diretos
- [ganho 1]
- [ganho 2]
- [ganho 3]

## 5. O que está incluído na execução
- [entrega 1, com nome e descrição curta]
- [entrega 2]
- [entrega 3]
- [entrega ...]

## 6. Valor e diferenciais
[O preço. O que torna único: execução completa, foco em resultado, acompanhamento. O cliente não precisa aprender nem implementar sozinho.]
Investimento: R$ [valor]

## 7. Convite para ação
[O próximo passo. Incentivo a agir agora.]
```

---

## Arquivo `6-prospeccao.md` (Etapa 6)

```
# Etapa 6 · Prospecção dos primeiros 1 a 3 clientes

Na voz da pessoa. Mensagens prontas pra copiar, colar e personalizar o [nome].

## 1. Base de clientes atuais
[Mensagem oferecendo o produto como extensão do que já foi feito.]

## 2. Leads do CRM

### Leads quentes (interagiram nas últimas 2 semanas)
[Mensagem direta e personalizada, citando o conteúdo com que ele interagiu.]

### Leads frios (mais tempo), em duas etapas
- Mensagem 1: [reengaja perguntando se ainda busca resolver a dor]
- Mensagem 2 (após a resposta): [apresenta o produto e a transformação, pede pra contar mais]

## 3. Ad direto pro vídeo do produto
[Roteiro do vídeo curto e nativo: começa pela dor, mostra a transformação, CTA pra assistir o vídeo completo ou mandar mensagem.]

## Depois dos primeiros clientes
[Documentar o feedback, ajustar a abordagem, plano pra replicar e escalar o que funcionou.]
```

---

## Regras de preenchimento

- Cada arquivo rastreia a uma etapa do `fonte.md`. Mesma ordem.
- A Matriz é RODADA de verdade na Etapa 1: cada serviço avaliado, o escolhido justificado.
- 3 a 5 pilares na Etapa 3, cada um com nome único, descrição, entrega, formato e prazo.
- A oferta, o roteiro e as mensagens saem na voz da PESSOA e do nicho dela, e passam pelo `anti-ia.md` e pelos auditores antes de fechar.
- Preço, prazo e suporte vêm da pessoa (confirmados no gate), nunca do espelho.
- Todo o pacote em português acentuado. Zero travessão, emoji, hashtag e ponto e vírgula.
- Buraco que só a pessoa preenche vira `[A CONFIRMAR]` no ponto e entra no "Pontos a confirmar" do `_INDICE.md`.
