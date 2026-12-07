# Modo 5 · Headlines que preparam a venda

Ela tem uma página de vendas e quer saber o que postar pra essa página vender. A ferramenta lê a página e devolve 20 headlines de conteúdo, cada uma atacando uma crença, uma objeção ou um desejo que trava a compra ali, mais as 3 por onde começar e os avisos antes de publicar.

Saem `entregaveis/instalador-de-crencas/headlines-[oferta].md` e a saída `entregaveis/instalador-de-crencas/saida/headlines-[oferta].html`.

O núcleo: um título de conteúdo só ajuda a vender quando resolve algo que trava a compra na página. Título bonito sem função de venda não entra.

---

## A página é a dela

A fonte é sempre uma página de vendas dela:

- **A do Montador de Oferta Óbvia:** `entregaveis/montador-de-oferta-obvia/carta-convite.html`, `pagina-consultoria.html`, `doc-da-oferta.md` ou `carta-de-vendas.md`.
- **A do Multiplicador de Ofertas:** `entregaveis/multiplicador-de-ofertas/produto-[nome]/pagina.md`.
- **A do Lançador de 48 Horas:** `entregaveis/lancador-de-48-horas/pagina-da-abertura.md`.
- **A que ela colar:** link, print ou texto.

Achou mais de uma nos arquivos: pergunta qual, em uma linha. Página de outra pessoa (um concorrente, uma referência): a ferramenta diz em uma linha que as headlines vendem a oferta dela e pede a página dela.

A voz das headlines é a do `voz.md` dela, na língua do público do `avatar.md` (as frases-âncora, sem nenhuma palavra que repele). As regras de construção são as de `nucleos/voz-pecas.md`.

---

## As perguntas

Pergunte só o que faltar, uma por vez.

**Pergunta 1, só se os arquivos não responderem:**

> Qual página você quer vender? Me manda o link, o print ou o texto colado.

- **Resposta rasa** (descreveu a oferta em uma frase, sem a página): peça a página. Se ela ainda não existe, peça o público, a promessa, o preço e a prova em texto, e avise que o resultado sai mais limitado. Quem escreve a página é o Montador de Oferta Óbvia, ou o Multiplicador de Ofertas no produto barato.
- **Link que falha:** tire tudo a partir do `?` e tente de novo. Continuou fechado, peça o print ou o texto colado. Nunca escreva headline a partir do que você acha que a página diz.
- **Resumo no lugar do texto:** se a leitura devolveu um resumo, busque o texto literal ou peça o texto colado antes de usar qualquer número. Prova vista só em print ilegível não entra.

**Pergunta 2, opcional:**

> É pra Reels, capa de carrossel ou outro formato?

Sem resposta, Reels, e a entrega diz isso. Formato já dito não é perguntado de novo.

---

## Fase 1 · A ficha da página

Monte a ficha por dentro, só com o que está escrito na página:

- O público declarado, inclusive quem a página exclui.
- A promessa central.
- O mecanismo e os nomes próprios.
- Os entregáveis, com os números.
- A prova: valores, prazos, depoimentos, sempre exatos e com a ressalva que a página fizer.
- As objeções: perguntas frequentes, o "pra quem é", o aviso de quem não é e a garantia.
- A crença atacada: o que a página diz que o mercado entende errado.
- A urgência real: vagas, prazo, bônus.
- Quem fala: ela, em primeira pessoa, ou a marca dela.

Anote as contradições dentro da página, como número que não bate entre duas seções. Elas vão pros avisos.

Campo vazio continua vazio. Sem crença atacada na página, use as crenças de apoio do `posicionamento.md` ou do `entregaveis/instalador-de-crencas/mapa-de-crencas.md`. Sem nenhuma das duas, deduza do público e da promessa qual crença precisa cair antes da compra, e avise que ela foi deduzida.

---

## Fase 2 · As 6 frentes

As 20 headlines se dividem assim:

| Frente | Quantas | Função |
|---|---|---|
| Crença errada | 4 | derruba a crença que impede a pessoa de querer a oferta |
| Prova | 3 | mostra o que já aconteceu, com o número da página |
| Objeção principal | 3 | responde o maior "isso não serve pra mim" |
| Objeção secundária | 3 | responde o segundo maior bloqueio |
| Método | 5 | ensina parte do caminho e faz o resto parecer necessário |
| Urgência ou expansão | 2 | mostra por que agora, ou um ganho a mais da oferta |

- **As objeções** são escolhidas pelo peso na compra. A ordem das perguntas da página não conta.
- **Sem prova na página:** as 3 de prova viram títulos de demonstração, que mostram o processo acontecendo, e os avisos dizem que falta prova. Resultado inventado, jamais.
- **Sem urgência real:** as 2 últimas são só de expansão. Urgência fabricada não entra. Garantia responde objeção e não conta como urgência.
- **Na frente de método,** ensine o raciocínio ou uma parte do caminho sem entregar de graça o que a pessoa compra na oferta.

---

## Fase 3 · A escrita

**As estruturas.** São pontos de partida: adapte as palavras e classifique cada título pela estrutura mais próxima.

- **Tutorial:** "Como [resultado] [sem a objeção]".
- **Dois tempos:** o título mais um parêntese com o mecanismo, o resultado ou o escopo.
- **Troca:** "Me dá [algo pequeno] e eu devolvo [resultado grande]".
- **Ordem com recompensa:** "Copie [coisa], [resultado]".
- **Experiência pessoal:** "Se eu fosse começar do zero, faria nessa ordem".
- **Confronto:** "Você vai odiar isso, mas [verdade]".
- **Versus:** "[X] ou [Y]: só um deles [resultado]".
- **Número exato:** "[N] [coisas] pra [resultado]", com o N vindo da página.
- **Causa de um erro:** "Por que [problema] (e como corrigir)".
- **Condição:** "Se [dor específica], faça isso".
- **Novidade:** "O novo jeito de [resultado]", só se a página sustenta o novo.
- **Demonstração:** "Veja [processo] sendo feito do zero", pra quando falta prova.

As estruturas com "eu" (Troca, Experiência pessoal) são ela falando.

**As regras, e o porquê de cada uma:**

- **No máximo 3 títulos por estrutura, no mínimo 6 estruturas.** Lista com a mesma forma repetida vira uma ideia só.
- **Número, prazo e nome próprio só se vierem da página.** Soma ou contagem feita pela ferramenta vai sinalizada nos avisos.
- **Título de prova relata o que aconteceu e nunca promete o mesmo a quem assiste.** Isso protege a oferta e quem lê.
- **Pelo menos 5 títulos nomeiam o público ou uma situação que só ele vive.** É o que dá a sensação de "isso é pra mim".
- **Cada título se entende sozinho, sem capa nem imagem.** "O futuro chegou" não conta.
- **Nenhum título cita o nome comercial do produto nem diz "compre".** O conteúdo prepara a venda e a página faz a venda. O nome da categoria pode e deve aparecer.
- **Sem número que envelhece.** Vagas restantes e contadores ficam fora do título, porque o post continua no ar depois que eles mudam. Podem aparecer na fala ou na legenda.
- **Personagem de IA:** se quem assina a página é uma personagem de IA, o título que toca nesse ponto assume que é IA.
- **Exagero com freio.** Nada de "ilegal", "impossível" ou "segredo" que o conteúdo não sustenta. "Ninguém ensina isso" só se a página mostra algo que de fato só ela tem.
- **Prosa limpa.** Zero travessão, ponto e vírgula, emoji e hashtag. Português acentuado. Página em outro idioma, headlines nesse idioma.

**O limite por formato:**

| Formato | Limite |
|---|---|
| Reels (padrão) | até 10 palavras, como primeira frase falada, sem parênteses, porque parêntese não se fala |
| Capa de carrossel ou primeira linha de post | de 6 a 14 palavras, a régua das headlines do modo 1 |
| YouTube, se ela pedir | até 70 caracteres |
| E-mail ou newsletter, se ela pedir | até 50 caracteres |
| Outro formato | o limite comum dele, declarado na entrega |

**As 3 por onde começar.** A que muda a crença, a que responde a maior dúvida e a que nomeia a dor mais cara. Uma linha de motivo pra cada.

---

## Fase 4 · A entrega

O `[oferta]` do nome do arquivo é o assunto da oferta em kebab-case, sem acento. Nome que já existe ganha `-2`, `-3`.

**O arquivo de trabalho,** pra produção contínua transformar cada headline em post depois:

```
# Headlines de conteúdo · [a oferta, em palavras]

## Como usar este arquivo
20 headlines que preparam a venda de [a página], em 6 frentes. Cada uma resolve uma trava da compra. A IA usa este arquivo pra escrever o post de cada headline sem refazer a leitura da página.

Fonte: [a página e onde ela está]
Formato: [Reels, capa de carrossel ou outro, com o limite usado]
Quem fala: [nome]

## Por onde começar
1. [título] · [motivo em uma linha]
2. ...
3. ...

## As 20 headlines
### Crença errada
1. [título] · trava: [crença, objeção ou desejo, em poucas palavras]
...
### Prova (ou Demonstração)
### Objeção principal: [qual]
### Objeção secundária: [qual]
### Método
### Urgência (ou Expansão)

## Antes de publicar
- [aviso concreto, ou "Nenhum ponto pendente"]
```

**A saída,** este HTML preenchido, com todo o texto visível acentuado e a numeração contínua de 1 a 20 pelo `start` de cada lista. A cor do topo é a da marca dela, se o universo visual tiver, ou fica o preto:

```html
<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>[Oferta]: headlines de conteúdo</title>
<style>
:root{--ink:#111;--grey:#666;--line:#e5e5e5;--soft:#f6f6f6;--marca:#111}
*{box-sizing:border-box;margin:0}
body{font:16px/1.55 system-ui,sans-serif;color:var(--ink);background:var(--soft);padding:24px 16px}
.doc{max-width:820px;margin:auto;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden}
header{background:var(--marca);color:#fff;padding:32px}header h1{font-size:28px;line-height:1.2}header p{opacity:.8;margin-top:8px}
section{padding:26px 32px;border-top:1px solid var(--line)}h2{font-size:20px;margin-bottom:12px}
ol.h{padding-left:28px}ol.h li{padding:9px 0;border-bottom:1px solid var(--line)}
.t{display:block;font-weight:700}.w{display:block;color:var(--grey);font-size:14px}
.front{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--grey);margin:18px 0 4px}
.copy{background:#111;color:#eee;border-radius:10px;padding:16px;white-space:pre-wrap;font-size:14.5px}
ul{padding-left:20px}li{margin:6px 0}
</style></head><body><div class="doc">
<header><h1>20 headlines para vender [Oferta]</h1><p>Formato: [formato e limite]. Quem fala: [nome]. Fonte: [a página].</p></header>
<section><h2>Por onde começar</h2><ul><li><b>[Título]:</b> [motivo em uma linha].</li></ul></section>
<section><h2>As 20 headlines</h2>
<div class="front">[Frente]</div>
<ol class="h" start="1"><li><span class="t">[Título]</span><span class="w">Trava que resolve: [crença, objeção ou desejo, em poucas palavras].</span></li></ol>
</section>
<section><h2>Lista para copiar</h2><div class="copy">[1 título por linha, numerado]</div></section>
<section><h2>Antes de publicar</h2><ul><li>[Aviso concreto]</li></ul></section>
</div></body></html>
```

Os avisos cobrem: somas e contagens feitas pela ferramenta, títulos que pedem ressalva no vídeo ou na legenda, afirmações da página sem prova, a crença deduzida e as contradições encontradas. Sem aviso real, "Nenhum ponto pendente".

Com pasta, grave os dois arquivos e releia. Sem pasta, entregue o HTML num bloco com o nome em cima. Na conversa, mostre só as 3 por onde começar e o aviso mais importante, sem repetir a lista inteira. Feche oferecendo o próximo passo em uma linha: "Quer que eu escreva o post da primeira?" O post sai pelo modo 3, e as headlines entram na semana do modo 2 como frase de abertura.

---

## Checklist antes de entregar

Reprovou, corrige.

- [ ] Exatamente 20 títulos, na distribuição das 6 frentes, ou com a troca declarada.
- [ ] Cada título dentro do limite do formato. Palavras e caracteres contados.
- [ ] Cada número e nome próprio está na página, ou está nos avisos como soma ou contagem da ferramenta.
- [ ] Nenhum número que envelhece, como vagas restantes.
- [ ] No máximo 3 títulos por estrutura, com pelo menos 6 estruturas.
- [ ] Pelo menos 5 títulos nomeiam o público ou a situação dele.
- [ ] Nenhum título cita o nome do produto, promete o resultado de terceiros a quem assiste ou fabrica urgência.
- [ ] Na voz dela e na língua do público, sem palavra que repele e sem o vocabulário proibido de `nucleos/voz-pecas.md`.
- [ ] Zero travessão, ponto e vírgula, emoji ou hashtag.
- [ ] Nenhum colchete de modelo sobrando no HTML.

---

## Exemplo de critério (fictício, nunca copiar)

> Fictício. Página de um curso de confeitaria pra quem vende bolo em casa, com a pergunta frequente "preciso de cozinha profissional?".
>
> Fraco: "Como vender mais bolos este ano". Genérico, não resolve nenhuma trava.
> Bom, de objeção: "Como vender bolo por encomenda sem cozinha profissional". Responde a dúvida que segura a compra.
> Fora da regra: "Fature R$10 mil por mês com bolos". Promete um número que a página não sustenta.
