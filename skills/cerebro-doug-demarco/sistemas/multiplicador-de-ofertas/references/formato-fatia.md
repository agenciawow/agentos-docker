# Formato · `entregaveis/multiplicador-de-ofertas/fatia-[nome-da-fatia].md`

O blueprint de UMA fatia, no papel. Seis blocos, cada um saído de um passo da etapa 2. Os dois que carregam o método são o bloco 4 (a primeira vitória antes da metade) e o bloco 5 (a ponte pro próximo degrau). Esses dois nunca saem vazios nem genéricos.

O nome do arquivo segue o nome que ela travou, em kebab-case sem acento.

---

## A anatomia

```
# Fatia · [nome da fatia]

## Como usar este arquivo
O blueprint da fatia que resolve [o obstáculo] e puxa pra [o próximo degrau]. A IA usa este arquivo pra detalhar o roteiro das aulas, escrever a página e a abertura da fatia e nunca deixar o produto crescer além do que está aqui.

Produto: [nome]
Nível único: [iniciante · intermediário · avançado]
Formato e tamanho: [N aulas, N páginas ou N dias] · [tempo total de consumo]
Preço: R$[cravado na teia] · degrau de entrada da teia

## 1. O caminho e os obstáculos
- Ponto A: [o cliente hoje, nas palavras dele]
- Ponto B: [o problema resolvido]
- A seta inteira: [a oferta óbvia, nome e preço]
- Os obstáculos no meio (mínimo 10, brutos):
  1. [obstáculo]
  2. [...]
  10. [...]

## 2. As candidatas e os sinais
| Candidata | Entrada | Calls | Aplicação | Caixinha | Total | Força |
|---|---|---|---|---|---|---|
| [fatia] | [sim · não · não tem] | ... | ... | ... | [N] | [candidata · forte · quase certeza] |

- Sinais que ela não tinha: [lista, marcados como não tem]
- Escolhida: [qual, e por que ganhou]

## 3. Os três testes
- Teste 1 · resolve UMA coisa: [APROVADO ou REPROVADO]. "Sai sabendo [a frase em uma linha]."
- Teste 2 · não canibaliza: [APROVADO ou REPROVADO]. [Depois de consumir, o cliente ideal da oferta óbvia ainda quer entrar? Por quê.]
- Teste 3 · o avançado compraria: [APROVADO ou REPROVADO]. [Por quê.]
- Veredito: 3 de 3.

## 4. A arquitetura da vitória
- A primeira vitória: [em qual parte, de quantas] · [o que o cliente tem na mão nesse ponto]
- Resultado aplicável antes da metade: [qual resultado, em que ponto]
- Execução, não conceito: [qual é a parte de execução que domina]
- Caminho único: [A → B → C → D da fatia, uma rota só]
- Cabe em uma sessão: [o tempo total e por que cabe]
- O próximo ativo visível no fim: [o degrau, detalhado no bloco 5]
- O teste da primeira tarde: [sim ou não, e o que foi ajustado]

### 4.1 O esqueleto das aulas
- Aula 1 · [título] ([tempo]): introdução [a cena] · objeto "nessa aula você sai sabendo [X]" · contexto [o problema] · aplicação [o framework ou o exemplo] · instruções [a ação de agora] · framework visual [sim, qual · não] · menção ao próximo degrau [sim, qual · não]
- Aula 2 · [título]: [os cinco blocos]
- Aula [N] · [título] · PRIMEIRA VITÓRIA: [os cinco blocos, e o que o cliente sente aqui]
- [demais aulas]
- Adicionais: [o que fica como link no fim, fora do corpo das aulas]

### 4.2 Os três erros, antes de gravar
- [x] Um nível só: [qual]
- [x] A aula 1 com no máximo 7 minutos, já entregando a primeira coisa pra fazer
- [x] Bônus magro ou nenhum: [qual, por que é menor que a fatia e o próximo passo que fecha ele]

## 5. A ponte
- A ponte: [horizontal · vertical · natural]
- Aponta pra: [o degrau da teia, nome e preço]
- A frase do fim, no jeito aponte:
  "[a frase real que fecha a última aula, na voz dela]"
- A ponte dentro das aulas, no máximo uma menção por aula:
  - Aula [N], depois das instruções: "[a frase, na voz dela]" · link: [o link do degrau ou A CONFIRMAR]
  - Aula [N], de passagem, sem link: "[a frase, na voz dela]"

## 6. Os três dias e as três métricas
- [ ] Dia 1 · Estrutura: o roteiro de cada aula detalhado a partir deste blueprint
- [ ] Dia 2 · Gravação corrida: tudo num dia, sem edição no meio
- [ ] Dia 3 · Subida: o essencial editado, a fatia na plataforma
- A recusa: sem estúdio, sem edição pesada, sem roteiro palavra por palavra, sem capa premium, sem campanha, sem equipe
- As métricas, alvo de referência:
  - [ ] 50% chegando na metade ([a aula ou o dia da metade])
  - [ ] 30% consumindo até o fim
  - [ ] 15% comprando [o próximo degrau] em 30 dias

## Pontos a confirmar
- [cada A CONFIRMAR: o sinal que falta com o plano de coleta de 7 dias, o preço se não foi cravado, o que mais faltou]
```

---

## Checklist antes de gravar

- Os seis blocos estão presentes, na ordem.
- 10 obstáculos ou mais no bloco 1.
- De 1 a 3 candidatas cruzadas pelos sinais. Sinal que faltou aparece como não tem, nunca inventado.
- 3 de 3 nos testes, com a frase do teste 1 em uma linha e com verbo concreto.
- A primeira vitória cai antes da metade e o teste da primeira tarde foi respondido.
- Cada aula tem uma ideia só e os cinco blocos.
- Os três erros foram checados.
- Uma ponte escolhida, apontando pra um degrau que existe na teia, com a frase escrita no jeito aponte. Pitch reprova.
- A ponte dentro das aulas tem no máximo uma menção por aula, e nenhum link antes da primeira vitória. Cada aula entrega o que prometeu sem o degrau.
- As três métricas estão como alvo, nunca como promessa.
- O preço é o da teia, cravado por ela.
- A frase do teste 1, a frase da ponte e as menções dentro das aulas passaram pelos contratos de `nucleos/contratos-da-peca.md` e pelas regras de `nucleos/voz-pecas.md`. O resto passou por `revisao-antes-de-gravar.md`.
