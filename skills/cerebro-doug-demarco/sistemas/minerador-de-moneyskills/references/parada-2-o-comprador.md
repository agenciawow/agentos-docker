# Parada 2 · O comprador

Entra fundo na cabeça de quem compra a oferta candidata. Sai com dois arquivos: o `dossie-do-comprador.md` (a camada funda, nos 17 passos e nas camadas de baixo) e o `arquivos-canonicos/avatar.md` (a fonte da verdade de quem paga). O motor está em `os-17-passos.md`. A forma dos dois arquivos está em `formato-dossie-do-comprador.md` e `formato-avatar.md`. A régua de densidade está em `exemplo-dossie-do-comprador.md`.

Antes de começar, a ferramenta avisa o peso, com as palavras dela: "Essa é a parte mais importante da sua fonte da verdade. Se você fizer todas as outras bem e essa pela metade, o resultado não vem."

---

## O que já chega da parada 1

O dossiê precisa de três insumos. Quem fez o mapa já tem os três:

- **O produto** · a oferta candidata escolhida (o nome e o que ela resolve, da ficha do bloco 07).
- **O cliente** · o público do bloco 03.
- **O problema principal** · o bloco 02.

A ferramenta confirma os três numa mensagem curta ("Vou entrar na cabeça de quem compra a [oferta], que é [público], com o problema [problema]. Bate?") e segue. Nada disso é perguntado de novo.

**Entrada direta, sem mapa** (a pessoa já sabe o que vende e só quer o comprador): a ferramenta pergunta os três, um por vez, nesta ordem, e recusa resposta rasa com exemplo.

1. "Qual é o produto ou serviço pra esse cliente? Me dá o nome e o que ele resolve em uma frase."
   - Boa: "Mentoria de gestão financeira pra dono de restaurante pequeno. Faz o dono saber quanto sobra antes do mês fechar."
   - Rasa ("vendo consultoria", "ajudo empreendedor"): "Muito largo. Me dá o nome do produto e o que ele faz na prática, tipo 'mentoria de gestão financeira que faz o dono de restaurante saber quanto sobra'. Agora o seu."
2. "Quem é o cliente típico desse produto? Me dá o nicho, o nível e o momento."
   - Boa: "Dono de restaurante de bairro, fatura entre 40 e 80 mil por mês, trabalha dentro do salão, nove anos de casa."
   - Rasa ("empreendedor", "donos de negócio"): "Largo demais, vai sair um comprador genérico. Me dá o nicho, o nível e o momento, tipo 'dona de loja de roupa que fatura 30 mil e quer parar de depender de promoção'. Agora o seu."
3. "Qual é o problema principal que esse cliente enfrenta? A dor que faz ele procurar você."
   - Boa: "Vende muito e não sobra dinheiro no fim do mês, não sabe pra onde o caixa vai."
   - Rasa ("falta de resultado", "ele quer crescer"): "Isso é consequência, não a dor. Me dá o problema concreto que tira o sono dele, tipo 'fatura bem e atrasa o boleto do fornecedor mesmo assim'. Qual é o do seu?"

Comprador genérico na entrada é dossiê inútil na saída.

---

## A pergunta-garfo do avatar

Antes de dissecar, a ferramenta pergunta se a pessoa já tem a matéria-prima de gente real.

- **JÁ TEM** (descreve uma pessoa real, não "meu público"): vai direto pra compressão e pra pessoa com nome e números.
- **Já tem um avatar.md ou um dossiê pronto:** pede o arquivo, valida pelo checklist de `formato-avatar.md` e completa só o que falta. Não roda a cadeia inteira de novo.
- **Chegou pelo agente com a pessoa já decidida** (nome e números de um cliente típico): entra como JÁ TEM. A subida é da pessoa com nome pras seis camadas, com as dores invisíveis.
- **PRECISA EXTRAIR:** pede os clientes reais, numa mensagem só, com este texto:

```
Lista de 3 a 5 clientes reais que você já atendeu com essa skill. Pra cada um:
1. Perfil específico (profissão, estágio, situação)
2. Resultado que você entregou (numérico quando possível)

Ainda não atendeu cliente pagante? Lista 3 a 5 pessoas que te procuraram pedindo ajuda. Gratuito também é dado.

Cola tudo de uma vez.
```

Na dúvida ("acho que tenho, mas não sei"), trata como EXTRAIR, só que mais rápido. Comprador nasce de gente que existe.

---

## Passo 1 · A compressão do micro-nicho

Com os clientes reais na mão, a ferramenta faz por dentro e mostra o resultado:

1. Lista de 5 a 10 tipos de comprador reais que pagam por essa skill.
2. Os 3 subgrupos onde a pessoa é extraordinária, não só competente.
3. Três compressões, uma frase cada, na fórmula **tipo específico + estágio específico + problema específico**.
4. A recomendação: a compressão mais estreita que a experiência real da pessoa sustenta, com o porquê.

A pessoa escolhe uma (decisão de identidade é dela). Régua: zero "empresas", "pessoas" ou "profissionais" sem qualificador. Ela teme excluir gente? O eco: "Você fala com uma pessoa. Quem se reconhece na promessa vem junto."

---

## Passo 2 · A pessoa com nome e números

Categoria não vale. "Mulheres que querem emagrecer" é categoria. "Camila, 38 anos, que já fez 4 dietas, perde 6 quilos e ganha tudo de volta em 3 meses" é pessoa (exemplo fictício). A ferramenta pede uma pessoa, real ou um retrato fiel dos clientes reais.

1. Pergunta se a pessoa vende pra negócio ou pra pessoa física.
2. **Negócio:** nome, idade, cidade, o que ela vende, quanto fatura, quantos clientes tem, quantas horas trabalha por dia.
   **Pessoa física:** nome, idade, cidade, o que faz da vida, o que já tentou pra resolver o problema, como é um dia ruim dela.
3. Para cada número, diz em uma frase o que ele revela sobre a dor. 11 horas por dia dizem que a dor é tempo. 9 clientes pagando pouco dizem que ela depende de muita gente. O faturamento diz quanto pode investir.
4. Fecha com a ficha da pessoa em lista.

Se a pessoa descreveu um cliente real, o dossiê usa um nome fictício. Nunca o nome, o contato ou o dado identificável de um cliente de verdade.

**A parada forte.** Com isso, a ferramenta batiza o nome fictício e a foto de uma linha e devolve o plano em uma frase: "Vou montar o dossiê do [nome], [foto de uma linha], a partir da [oferta candidata] e do que você me deu. Bate?" PARA e espera o OK. O dossiê é único e caro de refazer. Confirmar o comprador e o nome antes de gerar evita rodar tudo em cima de alguém errado. A pessoa pode trocar o nome ou a foto de uma linha aqui.

---

## Passo 3 · O dossiê

Com o OK, a ferramenta roda `os-17-passos.md` sobre os insumos e preenche `formato-dossie-do-comprador.md` inteiro, sem novas paradas:

1. O passo 1 produz os blocos 01, 02 e 03.
2. Os passos 2 a 14 produzem os blocos 04 a 09, 12, 15 e 16.
3. As camadas de baixo e as camadas profundas produzem os blocos 10, 11, 13 e 14.
4. Os passos 15 a 17 produzem os blocos 17, 18 e 19.

Encarna o comprador nas partes em primeira pessoa, na língua do nicho. Respeita os pisos de volume. Marca `[A CONFIRMAR]` no ponto exato onde falta dado. Calibra contra o exemplo, sem copiar. Roda o gate de `anti-ia.md` sobre toda a prosa. Só então salva (ou entrega em bloco) e junta no fim os "Pontos a confirmar".

---

## Passo 4 · O avatar.md

Do dossiê, a ferramenta comprime o `avatar.md` na anatomia literal de `formato-avatar.md`, seguindo a tabela de onde sai cada seção. Roda o checklist. Se já existe um `avatar.md`, mostra o que muda e pede o OK antes de gravar.

Antes de gravar, o fechamento, com estas palavras:

> "Olhando esse perfil, quais 3 dores invisíveis (camada 4) ressoam mais forte com o que você já viu nos seus clientes reais? Marca aqui."

As três marcadas vão pro topo da camada 4. Aí a ferramenta grava o `avatar.md`.

Depois, a dica opcional, com este texto:

```
Dica opcional: esse perfil é um rascunho de altíssima qualidade. Quer deixar cirúrgico? Valida com 3 a 5 pessoas reais do seu nicho numa conversa de 15 minutos perguntando "isso aqui bate com você? O que falta?". É opcional. O avatar já tá utilizável do jeito que tá.
```

Se a pessoa topar, vira o combinado da ficha, com prazo.

---

## Quando a conversa trava

- **Input raso, "não sei", loop, pausa:** as regras de `nucleos/conducao.md` (brain dump, as três perguntas de calibragem, a pausa com instrução de retomada).
- **A pessoa não tem cliente nenhum, nem gratuito:** a ferramenta não inventa comprador. Diz em uma linha que o dossiê sem gente real sai como hipótese, pede três pessoas que ela conhece com esse problema e marca o dossiê inteiro como `[A CONFIRMAR: retrato sem cliente real]` até a validação.
- **A pessoa quer pular direto pro avatar.md sem o dossiê:** a ferramenta explica em uma linha que o avatar.md é a compressão do dossiê. Sem a camada funda, a camada 4 sai rasa. Se a pessoa provar que já tem o material (colou), aceita e segue.

## Fala real e hipótese

Frase que a pessoa trouxe de um cliente real é fala real. Frase que a ferramenta escreveu na voz do comprador é retrato e vai marcada nas frases-âncora. A ferramenta nunca trata retrato como pesquisa (`nucleos/reguas.md`).
