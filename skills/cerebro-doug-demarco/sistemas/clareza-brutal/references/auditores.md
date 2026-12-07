---
type: referencia
escopo: auditoria
status: portavel
date: 2026-06-28
tags: [cerebro-doug-demarco, auditoria, anti-ia, acentuacao]
---

# Os auditores · gate de qualidade portável

O gate que QUALQUER entregável em prosa roda antes de sair pronto. Portável e serve pra qualquer especialista: ele NÃO impõe a voz de ninguém, só caça o cheiro de IA universal e protege a voz de quem escreve. Quando a skill carrega um guia de voz do especialista, a régua de voz é esse guia. Quando o entregável for na voz de um mentor (a própria skill diz), a régua é o núcleo de voz que a skill carrega.

São seis auditores, NESTA ordem fixa. Rodam em sequência. Qualquer reprovação devolve a peça pro autor com a nota concreta, ele reescreve, e roda tudo de novo desde o Auditor 0 até passar nos seis. Nada é entregue sem passar nos seis.

A ordem não é arbitrária: o Auditor 0 (acentuação) vem primeiro, sempre. Os auditores 1 a 3 medem a peça isolada (tem estrutura? tem prova? zero símbolo de IA?). O Auditor 4 pega o texto que empilha tique até virar caricatura, e o Auditor 5 é o juiz cego que pergunta se dá pra distinguir de um texto humano de verdade.

Este arquivo roda SOZINHO: o grep de cheiros de IA do Auditor 3 está inline aqui embaixo, e o gate fecha só com ele. Quando a skill também carrega um `./anti-ia.md`, ele estende a lista, mas não é obrigatório.

---

## AUDITOR 0 · ACENTUAÇÃO (primeiro, inegociável, bloqueante)

Roda ANTES de qualquer outro. É o portão de entrada. Texto sem acento é erro grave: reprova na hora, antes de qualquer outro auditor olhar, mesmo que o resto seja perfeito.

Acentuação é binária: passa ou reprova, sem score parcial. UMA palavra do português sem o acento correto reprova a peça inteira e devolve pro autor.

Confere, palavra a palavra, que TODA palavra está com o acento certo: til (não, então, lição, são, mão, milhão, opinião, posição, manhã, relação, coração), agudo (é, está, três, prática, conteúdo, método, negócio, número, próprio, preço, também, já, só, até), circunflexo (você, três, mês, câmera), crase (à, às, àquele) e cedilha (ção, força, começa). Valor sempre em R$ com cifrão.

Grep radar (as palavras-sentinela ficam sem acento DE PROPOSITO, são o alvo, qualquer hit como palavra inteira pede conferência):

```
grep -nwE 'nao|voce|esta|tres|pratica|conteudo|licao|metodo|negocio|numero|proprio|preco|tambem|entao|so|ja|ate|sera|atras|familia|video|pagina|publico|relacao|posicao|manha|amanha|atencao|acao|milhao|gestao|sao' ARQUIVO
```

Cada hit é conferido no contexto (algumas formas sem acento são palavras válidas). O julgamento final é do auditor, não do regex.

Saída: PASSA (tudo acentuado) ou REPROVA (lista as palavras sem acento). Sem o Auditor 0 limpo, os demais nem rodam.

REGRA QUE FECHA A BRECHA: a convenção de escrever sem acento vale SÓ pros arquivos de INSTRUÇÃO da skill (o SKILL.md, os references, os nomes de arquivo). O ENTREGÁVEL que o especialista recebe e publica, manda ou lê como conteúdo (um post, uma carta, uma legenda, uma DM, um diagnóstico) é português ACENTUADO de verdade. Prosa de entregável sem acento REPROVA, mesmo que os arquivos da skill sejam accent-free. Nunca use o estilo dos arquivos da skill como desculpa pra entregar a peça do especialista sem acento. Só tokens de máquina (slug, nome de arquivo, campos de frontmatter, código) ficam ASCII.

---

## AUDITOR 1 · ESQUELETO

Confere a peça contra a ESTRUTURA do entregável desta skill (a forma que a skill define, no template-output.md ou no exemplo-pronto.md que ela carrega). Cada seção obrigatória do entregável está presente e no lugar? Cada item nuclear (o que define o formato) reprova direto se faltar. Os demais são ajuste.

Saída: PASSA (estrutura completa) ou REPROVA (lista a seção que faltou).

---

## AUDITOR 2 · VOZ

Lê a peça em voz alta e pergunta: soa como um humano específico pensando, ou como IA escrevendo sobre o tema?

A régua depende do entregável:
- Se a skill carrega um guia de voz do especialista e a peça é um ativo que o especialista publica: confere contra ele. A peça tem que soar como o ESPECIALISTA, com o tom, o vocabulário e o ritmo dele.
- Se a peça é na voz de um mentor (a skill carrega um núcleo de voz próprio): confere contra esse núcleo.
- Se não há guia nenhum: a régua é humano vs IA. Soa como gente de verdade falando, ou como assistente genérico?

Itens sim ou não, válidos pra qualquer régua:
- [ ] Respiração vertical (frase curta, branco entre os blocos), não parede de texto?
- [ ] Certeza em vez de condicional ("isso resolve", não "isso pode ajudar")?
- [ ] Prova concreta (número, cena, diálogo) em vez de argumento solto?
- [ ] Mostra antes de argumentar (a realidade vem antes da tese)?
- [ ] Sem modo coach (não martela "você" o tempo todo, menos de 10 por 1500 caracteres)?
- [ ] Soa como uma pessoa específica, ou como IA genérica?

Soou IA no teste de leitura em voz alta = reprova e volta.

---

## AUDITOR 3 · ANTI-IA (grep bloqueante + score)

Dois movimentos. O grep abaixo já roda o gate sozinho. Se a skill também carrega um `./anti-ia.md`, ele estende a lista, mas o que está aqui já reprova.

Passo 1, grep de violações formais (qualquer hit reprova na hora): travessão, ponto-e-vírgula, emoji, hashtag, USD ou cifrão de dólar como moeda (só R$ vale), saudação de abertura ("oi pessoal", "fala galera", "bom dia"), CTA robótico ("curte comenta compartilha", "salva esse post", "marca um amigo"), conector formal ("além disso", "por outro lado", "em conclusão", "em suma", "contudo", "portanto", "dessa forma"), vocabulário de coach ou hype ("jornada", "mindset", "propósito", "próximo nível", "abundância", "incrível", "revolucionário", "transformador", "game-changer"), jargão corporativo ("sinergia", "alavancagem", "stakeholder", "roadmap"). Os acima já reprovam na hora; um `./anti-ia.md`, quando existe, só acrescenta mais casos.

Passo 2, score 0 a 100: voz nativa de quem escreve 30, proibições respeitadas 25, encaixe no público 25, profundidade e prova real 20. Abaixo de 85 volta pro autor reescrever. Abaixo de 50 descarta e refaz do zero. Acima de 85, zero violação formal e Auditor 0 limpo: aprova.

---

## AUDITOR 4 · SATURAÇÃO (pega a caricatura)

Os auditores 0 a 3 medem a peça isolada. Não pegam o erro mais comum: empilhar tique de estilo (CAPS, anáfora, frase-de-efeito repetida, dicotomia de fechamento) até virar paródia. Este auditor mede DOSE e ALMA.

Passo 1, ALMA presente (pelo menos 4 dos 6, com 1 e 5 obrigatórios):
- [ ] 1. Cena ou contexto específico e concreto (não genérico tipo "outro dia um cliente").
- [ ] 2. Detalhe que acusa (mundano, sensorial, que dá textura).
- [ ] 3. Afirmação ancorada em número, data ou caso real (sem dado é performance).
- [ ] 4. Diálogo ou fala literal entre aspas, quando cabe.
- [ ] 5. Insight que emerge do concreto (o leitor descobre junto, não é martelado de fora).
- [ ] 6. Recusa de explicar demais (corta seco, confia no leitor).

Passo 2, teto de tempero (estouro reprova): frase-de-efeito assinatura no máximo 1 por peça, anáfora no máximo 1 bloco, dicotomia de fechamento no máximo 1, CAPS palavra inteira no máximo 2 por peça. Regra de ouro: se o tique entrou porque "é assim que fica forte", corta. Só fica se o conteúdo pediu. Nenhum tique pode ser a razão pela qual a peça tem personalidade. A razão é a alma (Passo 1).

Saída: PASSA (alma >= 4/6 com 1 e 5, tetos respeitados) ou REPROVA (lista o item de alma que faltou ou o tique que estourou).

---

## AUDITOR 5 · INDISTINGUIBILIDADE (juiz cego, gate final)

O teste decisivo: se o texto não soa humano de verdade, não sai. Roda por último, só depois de 0 a 4 passarem.

A pergunta: colando esta peça no meio de textos humanos reais do mesmo tipo (do especialista, do mentor, ou de bons exemplos do nicho), um leitor consegue apontar qual é a gerada?

Mecânica: um leitor adversarial ("ache a impostora") compara a peça contra 3 ou 4 textos humanos reais do mesmo calibre, sem rótulo, e aponta a suspeita. PASSA se a gerada NÃO for a suspeita número 1. REPROVA se for apontada de primeira, com o motivo concreto ("a sua tinha 3 CAPS, as reais zero", "as reais abrem em cena, a sua em tese").

Reprova automática (tell): independente do ranking, reprova se a peça tem um tique numa dose que nenhum texto real do corpus tem.

Saída: PASSA (não é a impostora) ou REPROVA (com o tell).

---

## LOOP DE REESCRITA

Reprovou em qualquer auditor, a peça NÃO segue. Volta pro autor com a nota concreta do que falhou, ele reescreve, e roda os auditores de novo DESDE o Auditor 0.

```
0. ACENTUAÇÃO          -> falhou? reprova na hora, acentua tudo, roda 0 de novo
1. ESQUELETO           -> falhou? volta com a nota, reescreve, roda desde o 0
2. VOZ                 -> falhou? volta com a nota, reescreve, roda desde o 0
3. ANTI-IA             -> grep + score (<85 volta, <50 refaz)
4. SATURAÇÃO           -> alma < 4/6 ou tique estourou o teto? volta e corta o excesso
5. INDISTINGUIBILIDADE -> apontada como impostora? volta com o tell, roda desde o 0
```

Repete até passar nos seis. Máximo 3 reescritas por peça: reprovou 3 vezes no mesmo gate, descarta o rascunho e refaz de outro ângulo, não insiste no mesmo texto.
