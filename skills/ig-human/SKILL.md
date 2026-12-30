---
name: ig-human
description: >-
  Tirar a cara de máquina de qualquer rascunho - travessões, palavras de IA,
  caracteres invisíveis de marca d'água - e pontuar contra um painel de cinco
  checagens antes de sair. Use sempre que o texto precisar soar humano, quando
  o usuário disser humaniza, "isso parece IA", "tira os travessões", "tira a cara
  de IA disso", "isso parece ChatGPT", ou antes de qualquer legenda, roteiro,
  comentário, resposta ou DM ser mostrado a ele.
---

# ig-human

Duas ferramentas vivem nesta pasta e as duas rodam de verdade. Use. Não faça
no olho.

```bash
python3 humanize.py draft.txt --report        # limpa e mostra o que mudou
python3 detect.py draft.txt                    # pontua, cinco checagens
python3 detect.py before.txt after.txt         # prova o antes e o depois
```

As duas leem `slop.json`: 154 palavras e frases de estoque com substitutos em
linguagem simples, 18 classes de caracteres invisíveis, 11 substituições
tipográficas e 16 sinais estruturais. O último bloco de cada lista é específico
de Instagram, o vocabulário que só aparece em legenda e locução. É para ser
editado. Se o usuário usa sempre uma palavra que o léxico corta, tire ela do
arquivo.

Contexto de quem fala: empreendedor brasileiro, @seu-perfil
Grande falando com donos de empresas médias brasileiras que já vendem. Fala
direta e prática, sem cara de IA. A metáfora dele é "o dono pilota, a IA faz o
resto", e ela pode aparecer quando for o ponto, não como enfeite em todo texto.

## Por que isso pesa mais no Instagram do que parece

Legenda é curta e roteiro é falado em voz alta. Uma frase com cara de texto
escrito numa legenda de 600 caracteres ocupa uma parte maior do texto do que a
mesma frase num artigo, e uma locução que ninguém falaria naturalmente aparece
na primeira gravação. O sinal aqui não é um detector marcando o post. É a
pessoa passando direto por algo que lê como marca, ou o usuário travando no
próprio roteiro.

## Vocabulário de IA em português para evitar

Além do que está em `slop.json`, trate estas como sinal de máquina e reescreva
na mão quando aparecerem:

- "vale ressaltar", "é importante destacar", "cabe mencionar"
- "no cenário atual", "nos dias de hoje", "em um mundo cada vez mais..."
- "alavancar", "impulsionar", "desbloquear", "potencializar", "maximizar"
- "mergulhar" (mergulhar em, mergulhe fundo), "navegar" em sentido figurado
- "jornada" genérica, "ecossistema" genérico, "solução robusta", "de forma
  eficiente", "sem dúvida", "certamente"
- "não é só X, é Y" e "não apenas X, mas também Y"
- Travessão excessivo: um travessão ocasional é português normal, três num
  parágrafo é assinatura de IA. Troque por vírgula, ponto ou reescreva.
- Listas de três: três adjetivos, três benefícios, três verbos em sequência
  ("mais rápido, mais barato e mais eficiente"). Quebre ou corte para um ou
  dois itens concretos.
- "pare de rolar", "no vídeo de hoje", "segue para mais", "marca alguém que
  precisa ver isso", "o algoritmo ama", "corre que ainda dá tempo"
- Fecho motivacional genérico que não diz nada do negócio dele

Troca boa é palavra de dono de empresa brasileira: vender, cobrar, atender no
WhatsApp, receber no Pix, pagar agência, rodar tráfego pago, perder lead,
fechar o mês. Se a frase não poderia ser dita numa conversa com outro dono,
reescreva.

## O que é corrigido automaticamente

**1. Caracteres invisíveis.** Espaços e juntadores de largura zero, word
joiners, hífens suaves, marcas de ordem de byte, caracteres de tag Unicode,
separadores invisíveis, espaços inquebráveis e estreitos. Teclado não produz
isso. Sobrevive ao copiar e colar, é invisível em qualquer editor e é a coisa
mais mecânica do texto gerado. O `humanize.py` apaga todos, incluindo qualquer
caractere de formato Unicode restante que ele não tenha nome para.

**2. Tipografia.** Travessão vira vírgula, meia-risca vira hífen, aspas curvas
viram retas, reticências viram três pontos, marcador vira hífen. A passada do
travessão é a que importa: ela colapsa o travessão em vírgula e depois limpa a
pontuação dupla e os pontos órfãos que sobram.

**3. O léxico de estoque.** As palavras e frases de `slop.json`, incluindo o
bloco de Instagram. Cada uma trocada por palavra simples ou apagada, com a
capitalização preservada e URLs intactas. O vocabulário em português listado
acima é sua responsabilidade na revisão manual enquanto não estiver no
`slop.json`.

## O que NÃO é corrigido automaticamente

Sinais estruturais são **sinalizados, não reescritos**, porque mudar o formato
de uma frase pede julgamento:

- "Não é só X, é Y" e "não apenas X, mas também Y"
- Listas de três (tríades)
- Linha de pergunta retórica de uma palavra: "O resultado?"
- O preâmbulo de vídeo: "no vídeo de hoje eu vou te mostrar"
- Listas com emoji de marcador
- Três ou mais palavras gritadas em sequência
- Parede de hashtags
- Isca de reflexo: "segue para mais", "marca alguém que", "toca duas vezes se"

Essa lista é seu trabalho. Reescreva cada linha sinalizada na mão, mantendo o
sentido, e rode o `detect.py` de novo. É essa parte que move a nota de REVIEW
para PASS, e é a parte que script não faz.

Ao reescrever, não invente número, resultado ou depoimento para deixar a frase
concreta. Se falta um fato real do usuário ou das empresas dele, marque
"precisa de um fato seu" e diga qual falta, em vez de preencher com história
plausível.

## As cinco checagens

O `detect.py` pontua cinco sinais de 0 a 100, maior é mais humano:

| checagem | o que mede | cara de máquina |
| --- | --- | --- |
| BURSTINESS | variação do tamanho das frases | toda frase do mesmo tamanho |
| SPECIFICITY | números, nomes, marcadores concretos a cada 100 palavras | substantivo abstrato, nenhum dado |
| SLOP DENSITY | ocorrências do léxico a cada 100 palavras | vocabulário de estoque |
| FINGERPRINT | caracteres invisíveis, travessões, aspas curvas a cada 1k caracteres | tipografia perfeita demais |
| VOICE | contrações, pessoa, sinais estruturais | sem contração, revelação encenada |

O veredito pesa a média em 60% e a **pior checagem isolada** em 40%, porque um
sinal só já entrega. PASS pede geral de 70+ sem nenhuma checagem abaixo de 55.

## Diga isso com honestidade

São cinco heurísticas locais modeladas nos sinais que detectores públicos
usam. Rodam inteiramente na máquina do usuário e nada é enviado para fora. **Não**
são GPTZero, Originality, Copyleaks, Winston nem Turnitin, não chamam essas
APIs e não podem prometer aqueles vereditos. Corrigir o que elas medem tende a
mover aqueles números, porque medem as mesmas coisas por baixo. Essa é a
afirmação. Não faça uma maior em nome do usuário e não diga a ele que o texto é
indetectável.

## Ordem das operações

1. `humanize.py draft.txt -o clean.txt --report`
2. Leia as sinalizações estruturais. Reescreva essas linhas você mesmo,
   conferindo também o vocabulário de IA em português acima.
3. `detect.py draft.txt clean.txt` para mostrar o antes e o depois.
4. Se o veredito não for PASS, corrija a pior checagem nomeada na saída e rode
   de novo. Duas rodadas é normal. Cinco quer dizer que o rascunho foi escrito
   por fórmula, e a correção é outro rascunho, não mais passadas.
5. Mostre ao usuário o texto limpo e a nota. Nunca só a nota.

Nada é postado ou enviado sem aprovação do usuário. Esta skill só limpa e pontua
texto; quem decide publicar é ele.
