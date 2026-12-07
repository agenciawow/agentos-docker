# Dossiê · a consolidação, quando a pessoa pede

**Objetivo:** quando a pessoa pede, consolidar a fonte da verdade com os canônicos que existirem. O Extrator lê o que há, atualiza o mapa rápido do `contexto.md` e gera o dossiê visual em HTML. Não exige que outra ferramenta tenha rodado: canônico que não existe sai do dossiê e fica no mapa com o nome da ferramenta que faz. Espelho fiel e aprofundado: expande com fidelidade, **não inventa nada novo**.

O Extrator só reescreve o que é dele (`contexto.md`, `voz.md`). Os outros canônicos ele lê. Achou problema num arquivo de outra ferramenta, aponta a ferramenta dona e não corrige.

---

## Antes de rodar

Confere quais canônicos de outras ferramentas existem:

| Canônico | Ferramenta dona |
|---|---|
| `avatar.md` | Minerador de Moneyskills |
| `metodo.md` e `posicionamento.md` | Eliminador de Comparação |
| `oferta.md` (com "A teia" do Multiplicador de Ofertas, se ela existir) | Montador de Oferta Óbvia |

O que existir entra. O que não existir não trava o dossiê: a seção dele sai, a linha dele no mapa rápido e no sumário diz qual ferramenta faz, e a ferramenta avisa isso em uma linha antes de rodar.

Os três arquivos do Extrator são a espinha do dossiê. Se algum deles ainda não existe, a ferramenta oferece abrir agora, que é trabalho dela mesma. Se a pessoa prefere o dossiê já, os campos dele entram como `[A CONFIRMAR]`.

Avisa o que vai sair: os canônicos revisados, prontos pra jogar na base de conhecimento de qualquer IA, mais um documento visual de verdade. Confirma antes de rodar.

---

## Passo 1 · ler o que existe e conferir

Lê na ordem, pulando o que não existe: contexto, especialista, avatar, metodo, oferta, posicionamento, voz. Confere, em cada arquivo que existe:

- Cada arquivo abre com o bloco "Como usar este arquivo".
- Nada que não foi travado. Nenhum campo inventado pra fechar buraco.
- As 6 camadas do avatar completas, não resumidas.
- As 5 frases-âncora exatamente como o Minerador de Moneyskills travou.
- A voz com amostras reais.
- Coerência entre arquivos: a skill central do especialista bate com o método? A promessa da oferta fala com o micro-nicho do avatar? A big idea conversa com o que o especialista defende?
- Os `[A CONFIRMAR]` que sobraram em cada arquivo.
- A frase de posicionamento pra bio é do Eliminador de Comparação, em `entregaveis/eliminador-de-comparacao/frase-da-bio.md`. Se ela existe, é essa frase que entra no mapa rápido do `contexto.md`. Se não existe, o mapa segue sem ela.

Incoerência ou lacuna em arquivo de outra ferramenta: lista em uma linha cada, com a ferramenta dona. Exemplo: "A promessa do oferta.md fala com clínica de 10 cadeiras, o avatar.md trava de 2 a 8. Quem acerta isso é o Montador de Oferta Óbvia."

## Passo 2 · atualizar o `contexto.md`

- **Mapa rápido:** uma linha de cada canônico que existe, tirada do próprio arquivo, sem reescrever o sentido. O que não existe fica com o nome da ferramenta que faz.
- **Estágio atual e objetivo:** atualiza se mudou desde a abertura.
- **A confirmar:** tira o que as outras ferramentas já responderam.

Mostra o que muda e pede o OK antes de gravar.

## Passo 3 · completar a amarra da voz

Se o `posicionamento.md` existe e a seção "A voz a serviço do que você defende" do `voz.md` ficou presa só à tese do especialista, completa agora com a big idea e o inimigo comum dele. Sem `posicionamento.md`, a amarra fica como está. A amarra mostra como o tom, o vocabulário e as aberturas da pessoa servem esse posicionamento. Mostra e pede o OK.

---

## Passo 4 · o dossiê visual

1. Lê o modelo em `sistemas/extrator-de-dna-do-negocio/assets/dossie-template.html`.
2. Substitui TODOS os placeholders pelo conteúdo dos canônicos, pelo mapa abaixo.
3. Faz as remoções condicionais descritas no comentário do topo do modelo, inclusive a seção inteira de cada canônico que não existe, e remove o próprio comentário de instruções.
4. Valida: nenhuma chave dupla `{{` sobrando no arquivo final.
5. Com pasta: salva em `entregaveis/extrator-de-dna-do-negocio/dossie.html` e abre no navegador quando o ambiente deixa (`open` no macOS, `start` no Windows, `xdg-open` no Linux).
6. Sem pasta: entrega o HTML completo num bloco de código, com o nome `dossie.html` em cima, e diz pra pessoa colar num arquivo com esse nome e abrir no navegador.

### O mapa dos placeholders

| Placeholder | Vem de |
|---|---|
| `NOME` | o título do `contexto.md` |
| `DATA` | o dia de hoje, por extenso |
| `PROMESSA` | a promessa primária do `oferta.md` |
| `CONTEXTO_RESUMO` | "O que é" do `contexto.md`, em uma linha |
| `ESPECIALISTA_RESUMO`, `AVATAR_RESUMO`, `OFERTA_RESUMO`, `POSICIONAMENTO_RESUMO`, `VOZ_RESUMO` | as linhas do mapa rápido |
| `CTX_O_QUE_E`, `CTX_POR_QUE`, `CTX_ESTAGIO`, `CTX_META` | os campos do `contexto.md` |
| `ESP_QUEM`, `ESP_TRAJETORIA`, `ESP_PROVA`, `ESP_SKILL` | os campos do `especialista.md` |
| `ESP_DEFENDE_ITENS`, `ESP_REJEITA_ITENS` | cada crença numa `div` de classe `item` |
| `AVT_NICHO` | o micro-nicho do `avatar.md` |
| `CAMADA_1` a `CAMADA_6` | as 6 camadas, com a mesma lista de itens |
| `AVT_CONSCIENCIA` | o nível de consciência |
| `OBJ1` a `OBJ4` (`DECL`, `REAL`, `VIRADA`) | as objeções reais do avatar |
| `FRASE_1` a `FRASE_5` | as frases-âncora, sem aspas |
| `AVT_REPELEM_CHIPS` | as palavras que repelem, cada uma num `span` de classe `chip` |
| `METODO_NOME`, `MET_FRASE`, `MET_PORQUE` | nome, o método em uma frase e por que funciona |
| `PILAR_1` a `PILAR_4` (`NOME`, `PAPEL`) | os pilares e a função de cada um |
| `DOR_ATUAL`, `ESTADO_DESEJADO` | os dois lados do framework visual do `metodo.md` |
| `MET_DESC_BAIXA`, `MET_DESC_ALTA` | as descrições do mecanismo |
| `OFR_FORMATO`, `OFR_PRECO`, `OFR_ENTREGAVEIS`, `OFR_MECANISMO`, `OFR_GARANTIA`, `OFR_QUICKWIN` | os campos do `oferta.md` |
| `OOBJ1` a `OOBJ3` (`DECL`, `RESP`) | as objeções da oferta |
| `TEIA_ITENS` | os degraus da seção "A teia", cada um numa `div` de classe `item` com nome, preço e papel |
| `POS_BIGIDEA`, `POS_INIMIGO`, `POS_DIFERENCIAL`, `POS_PORQUE`, `POS_CATEGORIA` | os campos do `posicionamento.md` |
| `CONC1` a `CONC3` (`OPCAO`, `CUNHA`) | concorrentes e alternativas |
| `VOZ_TOM`, `VOZ_RITMO` | tom e ritmo do `voz.md` |
| `VOZ_VOCAB_CHIPS`, `VOZ_PROIBIDAS_CHIPS` | vocabulário-assinatura e palavras proibidas, em chips |
| `VOZ_SOA1` a `VOZ_SOA4`, `VOZ_NAO1` a `VOZ_NAO3` | amostras reais e contra-exemplos, sem aspas |

Campo que veio `[A CONFIRMAR]` entra no dossiê com o mesmo colchete. O dossiê nunca esconde lacuna. Canônico que não existe não é lacuna de campo: a seção dele sai inteira, e a linha do sumário diz "ainda não existe · [ferramenta que faz]".

### Versão em texto (só se a pessoa pedir)

Pra colar num documento ou num bloco de notas, o mesmo conteúdo sai em texto estruturado. Canônico que não existe aparece com uma linha só: "ainda não existe · [ferramenta que faz]".

```
FONTE DA VERDADE · [NOME]

1 · CONTEXTO
O QUE É: [...] · POR QUE EXISTE: [...] · ESTÁGIO: [...] · META 12 MESES: [...]

2 · ESPECIALISTA
QUEM É: [...] · TRAJETÓRIA: [...] · PROVA: [...] · SKILL: [...]
DEFENDE: [...] · REJEITA: [...]

3 · AVATAR
MICRO-NICHO: [frase]
C1 DEMOGRAFIA: [...] · C2 CONTEXTO: [...] · C3 DORES VISÍVEIS: [...]
C4 DORES INVISÍVEIS: [...] · C5 TENTATIVAS: [...] · C6 DESEJO: [...]
NÍVEL DE CONSCIÊNCIA: [...]
OBJEÇÕES: declarada → real → virada [...]
FRASES-ÂNCORA: 1."[...]" 2."[...]" 3."[...]" 4."[...]" 5."[...]"
PALAVRAS QUE REPELEM: [...]

4 · MÉTODO
NOME: [...] · EM UMA FRASE: [...]
PILARES: 1.[nome · função] 2.[...] 3.[...] 4.[se houver]
POR QUE FUNCIONA: [...]
[framework: promessa no topo · dor → pilares → estado]

5 · OFERTA
PROMESSA: [frase] · FORMATO: [...] · ENTREGÁVEIS: [...]
MECANISMO: [...] · PREÇO: [...] · GARANTIA: [...] · QUICK WIN: [...]
A TEIA: [degraus, se houver]

6 · POSICIONAMENTO
BIG IDEA: [...] · INIMIGO: [...] · DIFERENCIAL: [...]
CONCORRENTES (opção → cunha): [...] · POR QUE VOCÊ: [...] · CATEGORIA: [...]

7 · VOZ
TOM: [...] · RITMO: [...] · VOCABULÁRIO: [...]
PROIBIDAS: [...]
SOA COMO EU: [amostras] · NÃO SOA: [contra-exemplos]
```

---

## Passo 5 · a entrega

Mensagem curta. Não despeja arquivo no chat. Diz:

- os canônicos que existem estão prontos: a fonte da verdade, pra jogar na base de conhecimento de qualquer IA,
- o dossiê está pronto, e onde,
- o comando: baixar os arquivos, abrir o dossiê, ler INTEIRO, imprimir, colar na parede,
- o fechamento com tensão: "É onde a maioria para. Você vai parar ou vai usar?"

## Checklist da consolidação

- Cada canônico que existe com "Como usar este arquivo".
- Nada que não foi travado.
- Mapa rápido do `contexto.md` com as 6 linhas: tirada do arquivo quando o canônico existe, com a ferramenta que faz quando não existe.
- Amarra da voz completada com o posicionamento quando ele existe.
- Incoerências entre arquivos listadas com a ferramenta dona.
- Zero chave dupla no HTML. Remoções condicionais feitas, inclusive as seções dos canônicos que não existem. Comentário de instruções removido.
- Arquivos salvos ou entregues em bloco.
- Mensagem de entrega curta.
