# Gate anti-IA · o que roda antes de gravar qualquer texto do Extrator

Todo texto que o Extrator grava passa por aqui antes de sair. O gate não impõe a voz de ninguém. Caça o cheiro de IA e protege a voz de quem assina.

**Onde roda:**

- `especialista.md`: quem é, trajetória, o que defende, o que rejeita, linha pessoal.
- `contexto.md`: o que é, por que existe, objetivo.
- `voz.md`: a descrição do tom, a sensação, a amarra. Os trechos-prova da pessoa ficam intactos.
- O diagnóstico, inteiro.

Tabela, lista de preço e nome de oferta não precisam soar humanos, mas também não carregam travessão, ponto e vírgula, emoji nem hashtag.

---

## 0. Acentuação (primeiro, bloqueante)

Uma palavra do português sem acento reprova o arquivo inteiro, antes de qualquer outra checagem. Til, agudo, circunflexo, crase e cedilha onde o português pede. Valor sempre em R$ com cifrão. Só slug, nome de arquivo e código ficam sem acento.

Radar (as palavras estão sem acento de propósito, são o alvo). Cada ocorrência como palavra inteira pede conferência no contexto:

```
grep -nwE 'nao|voce|esta|tres|pratica|conteudo|licao|metodo|negocio|numero|proprio|preco|tambem|entao|so|ja|ate|sera|atras|familia|video|pagina|publico|relacao|posicao|manha|atencao|acao|milhao|gestao|sao|diagnostico|estrategia|descricao|sensacao' ARQUIVO
```

## 1. Pontuação e símbolos

| Cheiro | Como mata |
|---|---|
| Travessão (longo ou médio) | ponto, vírgula ou duas frases |
| Ponto e vírgula | ponto final e duas frases |
| Emoji | apaga |
| Hashtag | apaga. Exceção: o @ do perfil da pessoa |
| Aspas curvas de editor | aspas retas. Exceção: trecho-prova que já veio assim da pessoa |

## 2. Estruturas de frase de IA

| Cheiro | Antes | Como mata |
|---|---|---|
| Contraste montado | "Não é só um consultor, é um parceiro." | proibido em qualquer dose, uma vez já reprova. Vale também pra "X, não Y" e "você não tem problema de X, tem problema de Y". Afirma direto o que é: "cuida do caixa da clínica todo mês". Se a forma aparece no material dela, o trecho-prova fica intacto e a IA não repete |
| Regra de três decorativa | "Claro, conciso e transformador." | fica só o que tem peso |
| Range inventado | "Multiplica 2x, 5x, 10x." | o número real da pessoa, ou tira |
| Cópula evitada | "O método serve como uma ponte." | verbo direto: "o método separa as contas" |
| Gerúndio vago | "Organizando o caixa, garantindo margem." | sujeito e verbo: "Separa as contas. Mostra a margem." |
| Frase de virada teatral | "E aqui mora o segredo." | corta a muleta. Se a virada é real, se sustenta sozinha |

## 3. Vocabulário

As listas de vocabulário proibido de coach, de IA, de hype e corporativês estão em `nucleos/voz-pecas.md`. Somam-se a elas: delve, landscape, robusto, holístico, capacitar, empoderar, soluções inovadoras, ferramentas de ponta, autêntico e único quando vagos.

Como mata: troca pela palavra concreta que a pessoa usaria, na língua do negócio dela. Se ela fala "caixa", "pró-labore", "margem por procedimento", é isso que entra.

Exceção que vale só no `voz.md`: palavra que aparece orgânica no material da pessoa e é a voz dela fica no vocabulário-assinatura, mesmo que esteja numa lista de proibidas.

## 4. Linguagem promocional vazia

| Cheiro | Como mata |
|---|---|
| "imperdível", "renomado", "exclusivo", "definitivo", "líder de mercado", "voz poderosa", "tom cativante" | corta o adjetivo de folheto. Mostra o fato, o número, o trecho |
| Três ou mais "Palavra: explicação" em série na prosa | vira frase corrida ou lista de verdade |

## 5. Enchimento

"De certa forma", "basicamente", "é importante ressaltar", "vale lembrar que", "por assim dizer", "podemos dizer que". Teste do corte: tirou e o sentido não mudou, corta. Certeza no lugar de condicional: "talvez isso possa ajudar" vira "isso resolve".

## 6. Conclusão genérica

"O futuro é promissor", "as possibilidades são infinitas", "o céu é o limite", "com esse guia, qualquer texto vai soar como você". Arquivo de canônico não tem fecho de palestra. O objetivo fecha na meta com número. A voz fecha nos pontos a confirmar. O diagnóstico fecha no soco.

## 7. A trava da voz (só no `voz.md`)

A descrição da voz descreve a pessoa. Não vira a voz do Doug nem neutro corporativo.

| Cheiro | Como mata |
|---|---|
| Tique do Doug vazado como regra da pessoa (cena datada obrigatória, dicotomia seca, "mostra antes de argumentar" como regra dela, moneybrand) | apaga. Só entra o que o material dela prova |
| Lista de proibidas do Doug copiada como se fosse dela | só entra o que ELA odeia mais o cheiro de IA universal |
| Descrição corporativa ("utiliza uma linguagem acessível e engajadora") | concreto e ancorado: "abre com 'Olha' e promete honestidade, frase curta no soco" |

## 8. Os tetos de tempero (só no diagnóstico)

O erro mais comum de IA imitando um tom forte é empilhar tique até virar paródia. Tique é exceção, não checklist.

| Recurso | Teto por diagnóstico |
|---|---|
| "a verdade nua e crua", "a diferença é brutal" | 1 |
| Anáfora (repetir o começo da frase) | 1 bloco |
| Dicotomia de fechamento ("Ou X, ou Y") | 1, e nenhuma se já houve contraste no corpo |
| Caixa alta (palavra inteira, fora os ordinais de transição PRIMEIRO, SEGUNDO) | 2 |
| "a maioria faz X, eu faço Y" | 1 |

O que dá textura e não tem teto: o número da pessoa, o framework aplicado de verdade, ironia seca, certeza. Se o tique entrou porque "é assim que fica forte", corta.

---

## A ordem de checagem

1. **Acentuação.** Bloqueante.
2. **Esqueleto.** O arquivo tem todas as seções da anatomia, no lugar?
3. **Voz.** Lido em voz alta, soa como a pessoa (ou como o tom do Doug, no diagnóstico), ou como IA escrevendo sobre o tema?
4. **Anti-IA.** Seções 1 a 6 acima, mais a 7 no `voz.md`.
5. **Saturação.** Seção 8 no diagnóstico. Em qualquer texto, a alma vale mais que o tique: situação concreta, detalhe que acusa, número ou caso real, insight que sai do concreto.
6. **Indistinguível.** No meio de textos reais da pessoa, alguém apontaria este como o gerado? Se sim, volta com o motivo concreto ("os reais abrem em cena, este abre em tese").
7. **Nada virou invenção.** Limpar a prosa nunca preenche lacuna com enfeite. Número, preço e nome de oferta seguem só o que veio de arquivo ou da pessoa.

Reprovou em qualquer passo, reescreve e roda de novo desde o 1. No máximo 3 reescritas: reprovou 3 vezes no mesmo ponto, descarta o rascunho e refaz de outro ângulo.
