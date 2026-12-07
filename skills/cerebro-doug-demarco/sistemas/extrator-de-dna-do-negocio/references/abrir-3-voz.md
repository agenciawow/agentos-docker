# Abrir · parada 3 · a voz → `voz.md`

**Objetivo:** capturar como o ESPECIALISTA soa, pra IA escrever COM essa voz. Tom, ritmo, vocabulário-assinatura, palavras proibidas, aberturas, fechamentos e amostras reais "soa como eu / não soa como eu". Sem isto, toda peça futura sai genérica.

**A distinção que quase todo mundo erra:** as frases-âncora do avatar (Minerador de Moneyskills) são a voz do CLIENTE e moram no `avatar.md`. O `voz.md` é a voz de quem escreve. São coisas diferentes. Esta parada exige material novo: como a PESSOA escreve, não como o cliente fala.

**Princípios:**

1. Voz real não se inventa, se coleta. A voz se EXTRAI do que a pessoa JÁ escreveu, não do que ela acha que é.
2. Palavra proibida vale mais que palavra preferida: a IA erra mais por usar o que a pessoa nunca usaria do que por não achar a palavra certa.
3. Contra-exemplo ensina o limite: a mesma ideia escrita no registro errado calibra melhor que descrever a voz certa.
4. Cada marca de voz ANCORA num trecho real do material. Voz afirmada sem trecho-prova não entra.
5. Não é a voz do Doug. Nenhuma regra, tique ou palavra-assinatura do Doug entra como se fosse da pessoa. Se ela abre com tese e isso é a voz dela, o arquivo registra isso.
6. Voz com estratégia, não tom solto: o arquivo amarra o jeito de falar ao que a pessoa defende.

---

## O material (a fonte primária)

Os três contextos: escrita informal (WhatsApp, DM), fala (áudio, call) e escrita editada (post, email, legenda). O que se repete entre eles é a voz real. O que só aparece na peça editada é performance.

Primeiro, o que a varredura achou. Se já tem 3 a 5 peças da pessoa, de pelo menos 2 contextos, pula direto pra pergunta 2.

**Pergunta 1 (sozinha, quando o material não veio):**

> Cola 3 a 5 coisas suas, de contextos diferentes: uma mensagem de WhatsApp ou DM que você escreveu sem pensar, a transcrição de um áudio ou call sua, e um post ou email publicado. Só as suas falas, sem nome de ninguém. Quanto mais cru e seu, melhor. É daqui que eu extraio a sua voz.

- Resposta boa: 3 a 5 peças reais e inteiras, de pelo menos 2 contextos (uma mensagem longa de DM, a transcrição de um áudio de 2 minutos, um post de feed, um email).
- Resposta rasa: uma peça só, texto de outra pessoa, ou tópicos soltos em vez de texto corrido. Volta: "Preciso de 3 a 5 peças suas, inteiras, do jeito que você escreveu. Uma só não serve, texto de outra pessoa não serve, tópico não serve. Se você escreve pouco, manda a transcrição de um áudio seu falando do seu trabalho por 2 minutos. Isso conta."
- Só peças editadas: pede o informal uma vez. "Esses textos você revisou antes de publicar. Tem alguma mensagem que você mandou sem pensar, ou um áudio seu?" Não veio, segue, e a confiança fica em média.
- Conversa exportada: entram só as mensagens dela. Nome, telefone e email de cliente saem antes de qualquer trecho ir pro arquivo.

**Quando a pessoa diz que não escreve nada:**

Primeiro o informal, que quase todo mundo tem:

> Você manda mensagem todo dia. Cola 3 mensagens longas de WhatsApp ou DM que você escreveu pra cliente, só as suas falas, sem nome de ninguém. Ou me manda a transcrição de um áudio seu.

Se nem isso existe, o brain dump:

> Então me escreve aqui, do jeito que você explicaria seu trabalho pra um amigo no bar. Sem ensaiar, sem corrigir. Manda 2 parágrafos.

Proibido fabricar voz do zero. Sem amostra e sem brain dump, a parada não roda: cobra o material.

**Pergunta 2 (sozinha, a intenção):**

> Quando alguém termina de ler um texto seu, o que você quer que ele sinta? E contra o que você está falando?

- Resposta boa: "Quero que a cliente sinta raiva do que fizeram com ela, e depois esperança. Eu falo contra a dieta restritiva."
- Resposta rasa: "quero que se sintam bem", "ajudo as pessoas a crescer". Volta: "Muito largo, isso some no meio de mil iguais. Me dá a sensação específica e contra o que você fala. Agora a sua."

O que a pessoa defende já está no `especialista.md`. A big idea e o inimigo oficial são do Eliminador de Comparação. Aqui a pergunta só capta a intenção, pra cruzar com o que o material mostra.

**Pergunta 3 (sozinha, a marca registrada):**

> Tem alguma palavra, expressão ou jeito de virar a frase que é a sua marca, que sai só de você? E tem alguma palavra que você ODEIA, que te dá agonia ver no seu texto?

Se ela não sabe de cabeça, não trava. A ferramenta pesca do material e devolve pra confirmar: "Você abriu 3 dos 4 textos com uma pergunta e usou 'pra ser honesto' duas vezes. Isso é sua marca? E qual palavra te dá agonia?"

---

## A extração (prompt interno, executar literal)

> Contexto: voz do especialista. Material: [amostras reais OU brain dump da pessoa]. Intenção: [pergunta 2]. Marca e palavra odiada: [pergunta 3].
> Fazer: (1) separar o material por contexto (escrita informal, fala, escrita editada) e marcar o que se repete entre eles e o que só aparece no editado. (2) descrever o TOM (registro emocional: direto, provocador, caloroso mas duro, técnico, de bar) com base no material, não no desejado. (3) descrever RITMO e estrutura: tamanho de frase, cadência, movimentos-assinatura (pergunta retórica, frase curta de impacto, lista, analogia, caso antes da regra). (4) extrair o vocabulário-assinatura: palavras e expressões que a pessoa usa de propósito, mais a marca registrada. (5) montar a lista de PALAVRAS PROIBIDAS: o que essa pessoa claramente não usa e odeia, mais os cheiros de IA que trairiam a voz dela. (6) catalogar 2 a 4 jeitos de ABRIR e 2 a 4 jeitos de FECHAR, cada um com exemplo real. (7) selecionar 3 a 5 amostras reais "soa como eu" direto do material. (8) escrever 2 a 3 contra-exemplos "NÃO soa como eu": a mesma ideia escrita no registro errado, pra marcar o limite. (9) amarrar a voz ao que a pessoa defende: a sensação, contra o que a voz fala, os temas que voltam. (10) regras rápidas de escrita que a IA segue.

Como extrair cada parte:

- **Tom.** Lê as peças e nomeia o tom em 2 a 4 linhas, com um trecho que prova. Cruza com a sensação da pergunta 2. Se o tom escrito diverge da intenção (quer parecer acolhedora e escreve seco), registra a divergência como ponto a calibrar. Não mascara.
- **Vocabulário-assinatura.** As palavras que mais se repetem, os termos do nicho dela, o tique de linguagem que é a cara dela. Cada item com trecho. Inclui o registro: coloquial, formal, técnico, misto.
- **Palavras proibidas.** Duas listas. O que ELA odeia (pergunta 3). E os cheiros de IA universais de `gate-anti-ia.md`. A lista de vocabulário proibido de `nucleos/voz-pecas.md` não entra cega: se uma palavra dessas aparece orgânica no material e é a voz dela, ela vai pro vocabulário-assinatura. As regras formais da peça (zero travessão, zero emoji, zero hashtag, zero ponto e vírgula, zero contraste montado) valem por cima de qualquer voz.
- **Ritmo e estrutura.** Mede o material: tamanho médio de frase, parágrafo de quantas linhas, respiração vertical ou texto corrido, como ela move do concreto pro princípio. Registra o padrão real dela.
- **Voz real e performance.** O que atravessa os contextos vira regra. O que só aparece na peça editada fica registrado em "Só na peça editada", e a IA não copia. Sem peça informal nem fala pra comparar, o arquivo diz isso em "A confirmar".
- **Aberturas e fechamentos.** Olha como cada peça começa e termina. Agrupa em 2 a 4 padrões cada, com exemplo real.
- **Soa como eu.** Trechos literais do material. Zero invenção, zero "melhorado". Nome de cliente dentro do trecho vira [cliente].
- **A voz a serviço do que você defende.** Cruza a intenção (pergunta 2) com o que o material já faz: contra o que a voz já fala, os 2 a 4 temas que voltam, e como o tom, o vocabulário e as aberturas servem a tese do `especialista.md`. Se o `posicionamento.md` já existe, a amarra usa também a big idea e o inimigo dele. Se ainda não existe, a amarra fica na tese, e o modo DOSSIÊ completa quando o arquivo existir.

## A confiança da extração

- **Alta:** 4 ou 5 peças reais, de 2 contextos ou mais, com pelo menos uma sem edição.
- **Média:** 2 ou 3 peças, ou 4 e 5 peças de um contexto só.
- **Baixa:** 1 peça, só um áudio curto ou só o brain dump.

Confiança média ou baixa entra no arquivo com o plano de coleta, nunca fingindo certeza:

> Manda mais 3 peças suas nos próximos dias: uma mensagem que você escreveu sem pensar, a transcrição de um áudio seu de 2 a 3 minutos falando do seu trabalho, um post ou email publicado. Com 5 peças de contextos diferentes eu fecho a voz com confiança alta. Por enquanto registro o que dá pra ver e marco o resto como a confirmar.

O plano de coleta vira combinado na ficha, com prazo.

---

## O gate da voz

Antes de gravar, mostra o resumo e o arquivo:

- o tom em uma linha,
- 3 a 5 marcas de voz pescadas do material, com o trecho,
- a marca registrada e a palavra odiada (as que ela deu ou as que a ferramenta pescou),
- como a voz serve o que ela defende.

> Isso é você de verdade?

Para e espera. Este gate é forte: voz errada contamina toda peça que qualquer ferramenta escrever com ela. Ajusta o que ela corrigir.

**O teste de escrita.** Confirmado o resumo, a ferramenta escreve de 5 a 8 linhas com a voz extraída, sobre um tema que está no material dela. Só entra fato que está no material, sem número nem cliente novo.

> Lê em voz alta. Soa você? O que você não diria assim?

A correção vai pro arquivo: marca de voz, palavra proibida ou contra-exemplo. O texto de teste é descartado e nunca vira amostra, porque "Soa como eu" só aceita trecho literal dela. Ele serve só pra medir a voz. Peça pra publicar fica com o Instalador de Crenças. Só grava com o OK.

---

## O que vai pro `voz.md` (anatomia)

A anatomia do canônico, com quatro seções a mais vindas da extração de voz: aberturas, fechamentos, o que só aparece na peça editada e a amarra com o que a pessoa defende.

```
# Voz · [Nome]

## Como usar este arquivo
Como essa pessoa soa. A IA escreve COM esta voz. Antes de publicar qualquer peça, confere contra as palavras proibidas e os contra-exemplos. Antes de entregar: isso soa como [Nome] ou como IA genérica? Soou genérico, reescreve.
Extraída de [N peças por contexto: N de escrita informal, N de fala, N de escrita editada]. Confiança: [alta · média · baixa].

## Tom
[O registro emocional, com base no material real.]
Prova: "[trecho real]"

## Ritmo e estrutura
[Tamanho de frase, cadência, movimentos-assinatura.]
Prova: "[trecho real]"

## Vocabulário-assinatura
- Marca registrada: [a expressão ou o jeito] → "[trecho]"
- [palavra ou expressão] → "[trecho]"
- Registro: [coloquial · formal · técnico · misto]

## Palavras proibidas
- O que você odeia ver no seu texto: [lista]
- O que trai qualquer voz: travessão, ponto e vírgula, emoji, hashtag, contraste montado ("não é X, é Y"), [os cheiros de IA que mais ameaçam esta voz]

## Aberturas
- [padrão]: "[exemplo real]"

## Fechamentos
- [padrão]: "[exemplo real]"

## Soa como eu
[3 a 5 amostras reais, direto do material da pessoa.]

## NÃO soa como eu
[2 a 3 contra-exemplos: a mesma ideia no registro errado.]

## Só na peça editada
[O que aparece no texto publicado e nunca nas mensagens nem na fala. Fica registrado, e a IA não copia. Ou "nada", ou "sem peça informal pra comparar".]

## A voz a serviço do que você defende
- Sensação em quem lê: [da pergunta 2]
- Contra o que a voz fala: [o alvo, nunca o cliente] → "[trecho]"
- Temas que voltam: [2 a 4, cada um com trecho]
- A amarra: [2 a 4 linhas ligando tom, vocabulário e aberturas à tese do especialista.md]

## Regras rápidas
[Do / don't que a IA segue ao escrever.]

## A confirmar
[O que o material não mostrou, a marca pescada que falta confirmar, o plano de coleta. Ou "nada, voz completa com confiança alta".]
```

Um exemplo fictício completo está em `exemplos-ficticios.md`. Régua de densidade, nunca molde.

## Antes de gravar

1. Passa a descrição do tom, a sensação e a amarra pelo `gate-anti-ia.md`, incluindo a trava da voz (seção 7). Os trechos-prova da pessoa ficam intactos.
2. Gate da voz e teste de escrita, com o OK.
3. Com pasta: `arquivos-canonicos/voz.md`. Sem pasta: bloco destacado com o nome do arquivo em cima.

## Checklist interno

- Tom descrito do material real, não do desejado.
- Toda marca de voz com trecho-prova. Amostras "soa como eu" literais, zero invenção.
- Lista de proibidas existe e é específica da pessoa, não a lista do Doug copiada.
- Contra-exemplos mostram o limite de verdade.
- A amarra com o que a pessoa defende está cheia, não solta.
- Confiança declarada e plano de coleta quando o material é pouco.
- Material separado por contexto. O que só aparece na peça editada ficou registrado e fora das regras. Nenhum nome de cliente nos trechos.
- Teste de escrita feito só com fato do material. A correção foi pro arquivo e o texto de teste foi descartado.
- Nenhum tique do Doug vazado como regra da pessoa.
- Se a voz descrita serviria pra qualquer especialista, não capturou. Volta ao material.

Travou a voz, segue pro contexto.
