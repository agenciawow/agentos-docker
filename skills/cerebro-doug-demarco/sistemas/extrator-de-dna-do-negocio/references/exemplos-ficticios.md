# Exemplos fictícios · a régua de densidade do Extrator

Três casos FICTÍCIOS, um por entrega do Extrator que os núcleos não cobrem: a abertura do contexto a partir da varredura, a voz extraída de textos reais e o diagnóstico do modelo. Mostram o nível de detalhe: nem raso, nem inchado.

**NUNCA COPIAR.** Nomes, frases, números, estruturas e amostras daqui não entram em arquivo de pessoa real, nem adaptados. Não mostrar à pessoa a menos que ela peça um exemplo, e aí deixar claro que é de outra pessoa, inventada. Os especialistas completos de referência estão em `nucleos/calibragem.md`.

---

## Exemplo 1 · a varredura e o `contexto.md` aberto (fictício)

**Otávio, fictício.** Consultor financeiro de clínicas odontológicas.

**A pasta tinha:** `meu-negocio/sobre.md` (a história e o que faz), `ofertas/precos.txt` (duas ofertas com preço), `materiais/proposta-clinica.pdf` (a dor do cliente e o jeito de trabalhar). Não tinha: os números do próprio negócio, os canais, o objetivo, nenhum texto escrito por ele.

**A declaração da varredura:**

> Li 3 arquivos. Já sei quem você é e de onde veio sua autoridade, o que vende e por quanto, e pra quem. Faltam: seus números, seus canais, onde você quer estar em 12 meses, e textos seus pra eu extrair a voz. A proposta também traz o seu jeito de trabalhar e a dor do cliente: isso eu guardo pro Minerador de Moneyskills e pro Eliminador de Comparação.

**A entrevista:** só as lacunas, uma por vez. Os números (a margem ele não soube de cabeça), os canais, o objetivo. Pra voz, ele mandou 2 legendas e um áudio transcrito.

**O arquivo:**

```
# Contexto · Otávio, financeiro de clínicas odontológicas

## Como usar este arquivo
O mapa. Leia primeiro. Os outros 6 arquivos detalham cada parte. Esta é a fonte única da verdade do projeto: quando algo mudar, muda aqui e no arquivo específico, nunca em dez lugares.

## O que é
Consultoria financeira pra dentista dono de clínica de 2 a 8 cadeiras que fatura bem e não sabe quanto sobra. O dono passa a saber a margem real, separa o que é dele do que é da clínica e tira pró-labore fixo sem quebrar o caixa.

## Por que existe
Otávio passou 9 anos no financeiro de uma rede de 14 clínicas e viu o mesmo padrão em todas: faturamento alto, dono exausto, conta pessoal misturada com a da clínica, imposto pago no susto. Clínica pequena não tinha ninguém olhando o caixa com esse nível de detalhe.

## Estágio atual
Rodando por indicação, sem nenhuma aquisição ativa.
- O que vende hoje: Diagnóstico Financeiro · análise com relatório em 15 dias · R$1.500. Consultoria de Gestão · acompanhamento mensal, contrato de 6 meses · R$2.800 por mês.
- Números: faturamento R$32.000 por mês (média dos últimos 6 meses), coletado [A CONFIRMAR], margem [A CONFIRMAR], ticket médio R$2.800 por mês na consultoria, 9 clínicas ativas, solo com uma assistente de meio período.
- Canais: indicação entre dentistas, o principal · Instagram com 4.200 seguidores · lista de email com 600 contatos.

## Objetivo dos próximos 12 meses
Sair de 9 pra 20 clínicas em acompanhamento e passar de R$60.000 por mês, sem virar refém de reunião um a um.

## Mapa rápido
- Especialista: o contador que rodou por dentro o financeiro de uma rede de 14 clínicas → especialista.md
- Avatar: [A CONFIRMAR · Minerador de Moneyskills] material encontrado em proposta-clinica.pdf → avatar.md
- Método: [A CONFIRMAR · Eliminador de Comparação] três movimentos ainda sem nome, descritos em proposta-clinica.pdf → metodo.md
- Oferta: [A CONFIRMAR · Montador de Oferta Óbvia] → oferta.md
- Posicionamento: [A CONFIRMAR · Eliminador de Comparação] → posicionamento.md
- Voz: seca e técnica, fala de caixa sem rodeio, confiança média → voz.md

## De onde veio
- meu-negocio/sobre.md → alimentou: especialista (trajetória, prova), por que existe
- ofertas/precos.txt → alimentou: o que vende hoje
- materiais/proposta-clinica.pdf → alimentou: o que é. Material pro Minerador de Moneyskills (o cliente e a dor) e pro Eliminador de Comparação (os três movimentos)
- Conversa → números, canais, objetivo
- Não consegui ler: nenhum

## A confirmar
- Dinheiro coletado no último mês. Otávio confere no extrato.
- Margem do próprio negócio. Otávio confere com a contabilidade.
```

**Por que é a régua:** a varredura veio antes de qualquer pergunta. A entrevista não repetiu o que os arquivos já diziam. Nenhum número estimado: o que ele não soube virou `[A CONFIRMAR]` naquele número específico. O método e o cliente ficaram registrados pra ferramenta dona, sem o Extrator escrever o canônico dos outros. A prosa está na língua dele (caixa, pró-labore, cadeira), não na do Doug.

---

## Exemplo 2 · o `voz.md` extraído (fictício)

**Renata, fictícia.** Nutricionista, atende mulher de 35 anos ou mais cansada de dieta restritiva.

**O material:** 2 emails da lista dela e 1 legenda longa (escrita editada), mais a transcrição de um áudio de 2 minutos (fala). 4 peças de 2 contextos, confiança alta.

**Intenção (pergunta 2):** "Quero que a cliente sinta raiva do que fizeram com ela, e depois esperança de que dá pra comer sem guerra. Eu falo contra a indústria da dieta restritiva."

**Marca e palavra odiada (pergunta 3):** "Não sei minha marca de cabeça. Odeio 'reeducação alimentar' e 'jornada'."

**O teste de escrita, no gate:** 6 linhas sobre a dieta de 1200 calorias, só com fato do material. Ela leu em voz alta e cortou: "permita-se eu não falo". A palavra foi pras proibidas, e o texto de teste foi descartado.

**O arquivo:**

```
# Voz · Renata, nutricionista

## Como usar este arquivo
Como essa pessoa soa. A IA escreve COM esta voz. Antes de publicar qualquer peça, confere contra as palavras proibidas e os contra-exemplos. Antes de entregar: isso soa como a Renata ou como IA genérica? Soou genérico, reescreve.
Extraída de 4 peças reais: 3 de escrita editada (2 emails, 1 legenda longa), 1 de fala (áudio transcrito), nenhuma de escrita informal. Confiança: alta.

## Tom
Direto e meio bravo, mas a raiva é do lado da cliente, nunca contra ela. Fala de igual pra igual, sem pose de especialista. Acolhe tirando a culpa de cima da cliente e jogando no inimigo. Afirma, não sugere.
Prova: "Para de se culpar. A culpa não é sua. Te venderam um produto quebrado."

## Ritmo e estrutura
Frase curta e seca no soco, mais longa quando explica o dano. Parágrafo de uma a duas linhas, com branco entre os blocos. O caso da cliente vem primeiro, a regra depois.
Prova: "A cliente chega aqui achando que o problema é a força de vontade dela. Nunca é."

## Vocabulário-assinatura
- Marca registrada (pescada do material, confirmada no gate): abrir com "Olha" e prometer honestidade → "Olha, eu vou ser honesta com você."
- A indústria como quem causou o dano: "te venderam", "te mandaram" → "Te venderam um produto quebrado."
- O perdão que vira posição: "a culpa não é sua" → "Para de se culpar. A culpa não é sua."
- O ponto B na língua dela: "comer sem guerra", "sem se punir", "dona da própria comida"
- Registro: coloquial, falado. Usa "cara".

## Palavras proibidas
- O que você odeia ver no seu texto: reeducação alimentar, jornada, permita-se
- O que trai qualquer voz: travessão, ponto e vírgula, emoji, hashtag, contraste montado, mindset, próximo nível, desbloquear potencial

## Aberturas
- "Olha" e promessa de honestidade: "Olha, eu vou ser honesta com você."
- A cena da cliente: "A cliente chega aqui achando que o problema é a força de vontade dela."
- A raiva nomeada: "cara, me dá raiva."

## Fechamentos
- Comando que tira a culpa: "Para de se culpar. A culpa não é sua."
- Apontando o inimigo: "Te venderam um produto quebrado."

## Soa como eu
- "Olha, eu vou ser honesta com você. Aquela dieta de 1200 calorias que te mandaram seguir? Ela foi desenhada pra falhar."
- "A cliente chega aqui achando que o problema é a força de vontade dela. Nunca é. O problema é que ninguém ensinou ela a comer, só a se punir."
- "cara, me dá raiva. A mulher passou a vida inteira contando ponto, pesando comida, se odiando no espelho, e ninguém nunca falou pra ela que isso é a indústria ganhando dinheiro com o fracasso dela."

## NÃO soa como eu
- "Descubra o poder da reeducação alimentar e transforme sua relação com a comida!"
- "Cada corpo é único e merece respeito na sua jornada de autocuidado."

## Só na peça editada
- "Querida leitora", na abertura dos 2 emails. No áudio ela entra direto. Fica registrado, e a IA não copia.

## A voz a serviço do que você defende
- Sensação em quem lê: raiva do que fizeram com ela, depois esperança de que dá pra comer sem guerra.
- Contra o que a voz fala: a indústria da dieta restritiva, nunca a cliente → "isso é a indústria ganhando dinheiro com o fracasso dela."
- Temas que voltam: a culpa não é da cliente ("A culpa não é sua."), força de vontade é mito vendido ("Nunca é."), comer sem guerra é possível ("dona da própria comida").
- A amarra: o tom bravo e o alvo andam juntos. Cada texto põe a indústria como vilã e a cliente como quem vai virar dona da própria comida. Abrir com "Olha" puxa a cliente pra dentro antes do tapa. O "a culpa não é sua" vira a raiva em esperança.

## Regras rápidas
- Faz: cliente primeiro, regra depois. Tira a culpa da cliente. Nomeia a indústria.
- Não faz: culpar a cliente, vender dieta nova como saída, sugerir com "pode ajudar".

## A confirmar
- A marca registrada foi pescada do material e confirmada no gate. Vale acompanhar nas próximas peças pra travar de vez.
```

**Por que é a régua:** a voz é da Renata. Ela abre com "Olha" e fecha tirando a culpa da cliente, sem cena datada e sem dicotomia seca. Toda marca de voz cita um trecho real. O que só apareceu nos emails ficou separado. O teste de escrita corrigiu o arquivo e sumiu. A lista de proibidas saiu do que ELA odeia mais o cheiro de IA, sem copiar a lista do Doug. A amarra liga o tom ao que ela defende. Os contra-exemplos mostram o limite com a mesma ideia no registro errado.

---

## Exemplo 3 · o diagnóstico do modelo (fictício)

**Caio, fictício.** Gestor de tráfego que virou produtor de curso.

- **Negócio em uma frase:** "vendo um curso gravado de R$1.500 de gestão de tráfego pra dono de e-commerce iniciante, entro por anúncio e fecho em call de vendas."
- **Números:** faturou R$40 mil no último mês, coletou R$22 mil (parcela no boleto), sobra uns 35%, ticket R$1.500, ele mais duas pessoas (um editor e uma pessoa que faz as calls).
- **Gargalo:** "passo o dia respondendo cliente no WhatsApp porque junto com o curso eu entrego a implementação das primeiras campanhas. Vendo, mas a margem evaporou."
- **Decisão em jogo:** "estou pensando em contratar mais um pra me ajudar no suporte."
- **Nível:** já vende, está otimizando.

**O arquivo:**

```
# Diagnóstico do modelo · Caio, curso de tráfego
4 de novembro de 2026 · lente: hierarquia da margem, anti-padrões, escada

O seu problema é o modelo.

E está prestes a piorar ele contratando mais gente.

---

Vou te dar a visão real.

Você vende um curso de R$1.500, mas entrega implementação junto. Quer dizer que você vende serviço feito no lugar do cliente, disfarçado de curso, com preço de curso.

Por isso a margem sumiu. Ela foi pro WhatsApp. Cada cliente novo te custa horas que você não cobra. Adicionar cliente exige adicionar esforço humano na mesma proporção. Esse é o sinal de que o modelo está quebrado.

35% de margem num negócio digital é margem de agência. Você está na Zona da Morte e se contando a história de que está na Zona Solo.

---

Agora o número que mais me incomoda.

Você faturou R$40 mil e coletou R$22 mil. Quase metade do que você chama de venda ainda não caiu na conta. Boleto parcelado é faturamento de vaidade até o dinheiro entrar. Se no mês que vem você vira cobrador, o modelo já te transformou no que você não devia ser.

---

O anti-padrão que você está vivendo tem nome: vender implementação. Você quer vender o mapa e está carregando a mochila deles montanha acima.

E o segundo erro estava a um clique: contratar por ego. Mais uma pessoa no suporte de um modelo quebrado só põe mais folha pra comer o que sobra dos seus 35%.

O que resolve é menos entrega humana.

---

Aqui está o caminho.

PRIMEIRO. Para de entregar implementação no R$1.500. O curso ensina, a IA executa junto, o cliente valida. No dia em que a entrega sair do seu WhatsApp, a margem volta.

SEGUNDO. O suporte vira comunidade entre os próprios alunos, ou resposta automatizada. Nunca mais um contratado pra responder.

TERCEIRO. Falta o degrau de cima. Quem quer você perto não tem onde pagar por isso, e o suporte grátis está ocupando esse lugar. Desenhar esse degrau, com preço, é o Multiplicador de Ofertas.

QUARTO. Para de parcelar no boleto o que você não vai cobrar. Mede dinheiro coletado. [A CONFIRMAR: quanto dos R$40 mil é recorrente e quanto é venda única?] Sem isso eu não fecho a leitura do caixa.

---

O modelo errado está segurando os clientes que você já tem.

Escolhe um desses passos e mata ele essa semana. Começa pelo primeiro. É o que mais dói e o que mais paga.

Qual é a sua desculpa pra continuar carregando a mochila dos outros?

## A confirmar
- Quanto do faturamento de R$40 mil é recorrente e quanto é venda única. Muda a leitura do caixa e da recorrência.
```

**Por que é a régua:** os 5 movimentos estão lá sem nenhum rótulo (veredito, problema real, framework aplicado, passos, fechamento). Os números dele estão no centro. A decisão em jogo (contratar) foi lida e derrubada, não validada. O passo que é trabalho de outra ferramenta aponta a ferramenta pelo nome. O único dado que faltou virou `[A CONFIRMAR]`. Fecha em pergunta que força posição, nunca em disponibilidade.
