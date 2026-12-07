# A revisão separada · antes de gravar qualquer arquivo

Escrever e revisar são duas tarefas. Redija inteiro, depois revise peça por peça, corrija e só então mostre ou grave. Nada sai sem passar.

As regras de construção da peça moram em `nucleos/voz-pecas.md` (regras formais, ritmo, aberturas, fechamentos, vocabulário proibido) e os três contratos em `nucleos/contratos-da-peca.md`. Este arquivo é o gate que confere tudo isso na ordem, mais o que é próprio do feed.

Os gates não impõem a voz de ninguém. Caçam o cheiro de IA e protegem a voz de quem assina.

---

## O que passa por qual gate

| Arquivo | Gates |
|---|---|
| `semana-de-conteudo.md` | os seis em cada peça, mais as 4 perguntas e as contas da semana |
| `post-[tema].md` | os seis no texto pronto e nas variações que houver, mais as 4 perguntas |
| `texto-reescrito.md` | os seis no depois. O antes fica intacto |
| `mapa-de-crencas.md` | os seis nas headlines. O resto, os gates 0 e 1 e o passo 1 do gate 3 |
| `cofre.md` | os gates 0 e 1 no que a ferramenta escreveu. O bruto dela fica intacto, fora o nome de cliente, que sai |

Tabela, cabeçalho de peça e nome de estilo não precisam soar humanos, mas também não carregam travessão, ponto e vírgula, emoji nem hashtag.

---

## Gate 0 · Acentuação (primeiro, bloqueante)

Uma palavra do português sem o acento certo reprova a peça inteira, antes de qualquer outro gate. Confira palavra a palavra: não, você, é, está, três, prática, conteúdo, método, negócio, número, próprio, preço, também, então, já, só, até, vídeo, página, público, lição, sensação, posição, mês. Til, circunflexo, crase e cedilha onde precisam. Valor sempre em R$ com cifrão.

Radar (as palavras estão sem acento de propósito, são o alvo). Cada ocorrência como palavra inteira pede conferência no contexto:

```
grep -nwE 'nao|voce|esta|tres|pratica|conteudo|licao|metodo|negocio|numero|proprio|preco|tambem|entao|so|ja|ate|video|pagina|publico|posicao|sensacao|polarizacao|materia|historia|atencao|mes' ARQUIVO
```

Só nome de arquivo, slug e campo técnico ficam sem acento. A peça que ela publica é português acentuado de verdade.

## Gate 1 · O esqueleto

A peça bate com a especificação dela?

- **Estilo 01:** cena, o que aconteceu, lição. Sem CTA, ou só uma pergunta que força posição.
- **Estilo 02:** gancho e entrega parcial, promessa do material com nome e tamanho, a palavra em linha seca. A entrega existe.
- **Estilo 03:** posição e argumento, de 30 a 80 palavras na lâmina.
- **Legenda de bastidor:** de 2.000 a 2.200 caracteres, começa num momento específico, fecha num princípio, sem assinatura.
- **Post de feed:** os 4 blocos, a variante dita.
- **Carrossel:** os 10 slides na ordem, hook sem pergunta, slide 8 real.
- **A semana:** as 4 partes do formato, 7 peças, as regras de distribuição de `modo-2-a-semana.md`.
- **O post único:** os 7 campos. No atalho do dia, estilo, texto pronto e sugestão de foto.
- **A reescrita:** antes, depois, de 3 a 6 itens no "o que mudei".

O que define o formato faltando reprova direto.

## Gate 2 · A voz

Lê em voz alta. Soa como ela, com o tom, o vocabulário e o ritmo do `voz.md` ou dos textos que ela deu, ou como IA escrevendo sobre o tema?

- Respiração vertical: frase curta, branco entre os blocos, parágrafo de até 3 linhas.
- Certeza em vez de condicional.
- Prova concreta em vez de argumento solto.
- Mostra antes de argumentar: a cena vem antes da tese.
- Sem modo coach: menos de 10 "você" a cada 1.500 caracteres.
- Observação, não aula. Zero tom de guru.
- Soa como uma pessoa específica, ou como assistente genérico?

Soou IA: reprova e volta.

## Gate 3 · Anti-IA

**Passo 1, as violações formais.** Qualquer uma reprova na hora:

- Travessão (o longo e o médio), ponto e vírgula, emoji, hashtag, aspas curvas (troque por aspas retas).
- Dólar como moeda.
- Saudação de abertura: "oi, pessoal", "bom dia, galera".
- CTA de engajamento: "curte, comenta e compartilha", "salva esse post", "marca um amigo", "arrasta pro lado".
- Pressão falsa: "garanta já", "não perca", "última chance", "últimas vagas" quando não é verdade.
- Conector formal de enchimento, vocabulário de coach, de hype, de IA ou corporativo da lista de `nucleos/voz-pecas.md`. Somam-se: delve, robusto, capacitar, empoderar, soluções inovadoras, ferramentas de ponta.
- Jargão de marketing dentro do post: "crença limitante", "virada de chave", "técnica secreta", e a própria palavra "crença".

**Passo 2, as estruturas que cheiram a IA:**

| Cheiro | Exemplo | Como mata |
|---|---|---|
| Contraste montado | "Não é só uma dieta, é uma virada." | Proibido em qualquer dose, uma vez já reprova. Vale também pra "X, não Y" e "você não tem problema de X, tem problema de Y". Afirma direto o que é. Negação seca, sem a virada, pode |
| Regra de três forçada | "Claro, leve e definitivo." | Fica só o que tem peso |
| Falso intervalo decorativo | "Perde 2kg, 5kg, 10kg." | O número real dela, ou nada |
| Cópula evitada | "Esse protocolo serve como uma ponte." | Verbo direto: "esse protocolo tira o inchaço" |
| Gerúndio vago em série | "Organizando a agenda, garantindo resultado." | Frase com sujeito e verbo |
| Frase de virada teatral | "E aqui mora o segredo." | Corta a muleta e vai direto na frase seguinte |
| Passiva que esconde o sujeito | "Foi feita uma análise." | Voz ativa: "eu analisei" |
| Rótulo com dois-pontos em série na legenda | três ou mais "Palavra: explicação" seguidos | A anatomia do estilo já é a estrutura. Vira frase |
| Pergunta retórica forçada | "Deu pra sentir?", "O curioso é..." | Corta. Se a pergunta não força posição, sai |
| Lição de autoajuda | "O importante é acreditar em você." | Lição específica do caso, que só ela tiraria |
| Conclusão de palestra | "O futuro é promissor." | Fecha com o princípio do caso ou com a pergunta que força posição |
| Filler | "de certa forma", "basicamente", "vale lembrar" | Teste do corte: se sai e o sentido não muda, sai |
| CTA no estilo 01 | bastidor que termina em "comenta aí" | Tira o CTA, ou a peça vira estilo 02 com entrega real |

**Passo 3, a nota de 0 a 100:** voz dela 30, proibições respeitadas 25, encaixe no público 25, profundidade e prova real 20. Abaixo de 85, reescreve. Abaixo de 50, descarta e refaz do zero.

## Gate 4 · Saturação

Pega o texto que empilha tique até virar caricatura.

**A alma presente, pelo menos 4 de 6, com o 1 e o 5 obrigatórios:**

1. Cena ou contexto específico e concreto, nunca "outro dia um cliente".
2. Detalhe que acusa, mundano, que dá textura.
3. Afirmação ancorada em número, data ou caso real.
4. Fala literal entre aspas, quando cabe.
5. Insight que nasce do concreto, que o leitor descobre junto.
6. Recusa de explicar demais. Corta seco e confia em quem lê.

Na lâmina, o item 1 é a âncora situacional do bloco 1.

**Os tetos por peça:** frase de efeito no máximo 1, anáfora no máximo 1 bloco, dicotomia de fechamento ("ou X, ou Y") no máximo 1 e nunca depois de outro contraste no corpo, caixa alta de palavra inteira no máximo 2 fora dos nomes próprios.

**O teto da semana:** frase de virada teatral no máximo 1 nas 7 peças, e só se a cena pediu.

Tique que entrou porque "assim fica forte" sai. A peça é boa pela cena real e pela sensação que gera, nunca pelo tique.

## Gate 5 · Indistinguível

Coloque a peça ao lado de 3 ou 4 textos reais dela (as amostras do `voz.md`, os posts que ela aprovou, os textos que ela mandou) e pergunte: um leitor que procura a impostora aponta esta de primeira? Apontou, reprova com o motivo concreto ("as reais abrem em cena, a sua em tese", "a sua tem 3 frases de efeito, as reais nenhuma"). Um tique numa dose que nenhum texto real dela tem reprova sozinho.

---

## As 4 perguntas antes de postar

Em toda peça de feed, depois dos gates (`sensacoes-e-estilos.md`): o que ela pensa de verdade, se pode incomodar alguém, se ela está disposta a perder seguidor, quantas sensações a peça gera. Zero sensação, a peça volta pra matéria-prima. A peça de mundo não passa por estas quatro: passa pela régua de cinco perguntas de `a-peca-de-mundo.md`.

---

## A conferência de precisão

Junto com os gates, peça por peça:

- **Nada inventado.** Cliente, fala, número, print, resultado, data, passo técnico, nome de material. Faltou, [A CONFIRMAR] no ponto onde aparece.
- **Os nomes batem** com os canônicos: a bandeira, o nome do método e dos pilares, a oferta e o preço do `oferta.md`, a palavra e o nome da entrega.
- **Contrato 1:** a voz é dela, a prova é da operação dela, a dor do cliente é o alvo. Ela nunca veste a dor do cliente.
- **Teste do genérico:** se fosse de outra pessoa do mesmo nicho, serviria igual? Serviria, refaz com o que só ela tem.
- **Cliente anônimo,** sempre.
- **Nenhum exemplo** de `nucleos/calibragem.md` ou de `exemplos-ficticios.md` entrou, nem adaptado de leve.
- **Os números do Doug** nunca entram na peça dela.

---

## O loop

Reprovou em qualquer gate, a peça volta com a nota concreta, é reescrita e passa de novo desde o gate 0. No máximo 3 reescritas no mesmo gate. Reprovou 3 vezes, descarta o rascunho e refaz por outro ângulo, sem insistir no mesmo texto.
