---
name: ig-caption
description: >-
  Escreve a legenda do Instagram do @seu-perfil — a linha que sobrevive ao
  corte "... mais", o corpo, o pedido único, os termos de busca e as até
  cinco hashtags — e passa o linter antes de sair. Use quando o usuário disser
  "escreve a legenda", "legenda isso", "o que eu ponho na descrição",
  "write the caption", "caption this", tiver reel ou carrossel pronto e
  precisar do texto, ou perguntar sobre hashtag.
---

# ig-caption

Uma ferramenta mora nesta pasta e ela roda:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "proposta comercial,preço de agência"
```

Ela imprime a legenda do jeito que o feed imprime: os primeiros 125
caracteres numa caixa, o resto atrás do toque. Leia essa caixa antes de ler
qualquer outra coisa que você escreveu.

Voz do usuário: direta, prática, sem cara de IA, falando com dono de empresa
brasileira que já vende. "O dono pilota, a IA faz o resto" é a metáfora;
legenda não é lugar de floreio nem de promessa. Nunca invente número,
resultado ou depoimento para deixar a legenda "concreta".

## Primeiro, decida qual é o trabalho desta legenda

É a decisão que estraga legenda quando é pulada.

**Trabalho A: o vídeo já fisgou.** Reel carrega o próprio gancho nos dois
primeiros segundos, falado e na tela — de preferência com demonstração na
tela, que é a prova para esse público. A legenda não é um segundo gancho, e
competir com o vídeo é o jeito de perder os dois. O trabalho dela é o pedido,
o contexto que faz o pedido fazer sentido e as palavras que o dono busca.

**Trabalho B: a legenda é o conteúdo.** Foto, imagem única, capa de carrossel
que abre um loop. Aqui a linha 1 é o gancho e funciona igual a gancho de
reel: concreta, curta e cortada num penhasco, não no meio da frase.

Pergunte qual dos dois você está escrevendo. Se o usuário tem um reel com gancho
forte, escreva A e diga por quê.

## O formato

```
Linha 1     125 caracteres de espaço visível. Trabalho A: o pedido, direto.
            Trabalho B: o gancho.
            Nunca saudação, nunca hashtag, nunca emoji como primeiro
            caractere.
Corpo       parágrafos curtos, uma linha em branco entre cada um. De dois a
            seis. É aqui que moram os termos de busca.
O pedido    um só. Comentar palavra-chave, salvar ou chamar no direct. Um.
Hashtags    até cinco, em linha própria no fim, ou nenhuma.
```

O limite é 2.200 caracteres e quase nada precisa de 2.200. Legenda que ganha
o toque e entrega 600 caracteres ganha da que entrega 1.800.

## Hashtag, com honestidade

Hashtag não é mais alavanca de alcance, e a plataforma já disse isso com
mudança de produto. **O Instagram limitou hashtag a cinco por post em 18 de
dezembro de 2025**, caindo de trinta, dizendo aos criadores que "usar menos
(até 5) hashtags mais direcionadas, em vez de muitas genéricas" performa
melhor. Adam Mosseri já tinha dito em fevereiro de 2025 que hashtag não serve
para aumentar alcance: é etiqueta, não alavanca de distribuição.

Então: até cinco, específicas, como etiqueta de tema. Se o usuário tem um bloco
de vinte salvo no bloco de notas, esse bloco virou peso morto e o linter vai
reprovar.

`#viral`, `#fyp`, `#explorepage`, `#foryou` não descrevem nada. Corte.

## Termo de busca importa mais que hashtag agora

A busca do Instagram lê o texto da legenda. Então a frase pela qual o usuário
quer ser achado entra na legenda como frase que um dono digitaria, numa frase
que lê normal: "cobrança pelo WhatsApp", "vender pelo Instagram", "tráfego
pago para empresa" como palavras na linha três, não "#cobrancawhatsapp" num
bloco no fim.

Peça dois ou três desses termos e passe para o linter:

```bash
python3 caption.py draft.txt --keywords "cobrança pelo WhatsApp,vender pelo Instagram"
```

## Regras

- **Nada de link na legenda.** Legenda não é clicável. URL no corpo é texto
  morto dizendo "não uso esta plataforma". Bio ou direct.
- **Um pedido só.** Dois pedidos é o mesmo que nenhum. O `caption.py` conta.
- **Palavra-chave só com material pronto para entregar.** Se o pedido é
  comentar uma palavra, o material prometido tem que existir e estar pronto
  para ir no direct — sem isso, troque o pedido por salvar ou seguir, e avise
  o usuário. Palavra que dá para digitar: uma palavra, sem espaço, sem emoji, e
  falada em voz alta no vídeo também. `Comenta COBRANÇA` funciona. Comenta
  "o guia de cobrança" não.
- **Escreva o primeiro comentário separado** se houver link. Diga isso no
  recibo.
- **Emoji como pontuação, não decoração.** O linter sinaliza acima de 4 por
  100 caracteres.
- **Texto alternativo vale 20 segundos.** Para carrossel e foto, escreva. É
  lido por leitor de tela e pelo Instagram.
- **Exemplo brasileiro, sempre.** Venda, WhatsApp, Pix, agência, tráfego pago,
  equipe, loja, clínica, barbearia. Instagram é o canal principal do usuário;
  nada de exemplo pensado para LinkedIn.

## O loop

1. Decida Trabalho A ou B e diga qual.
2. Escreva o rascunho.
3. Rode `/ig-human` nele. Legenda é curta, então cara de IA grita mais alto
   aqui que em qualquer outro lugar do pacote.
4. Rode `caption.py` com os termos de busca do usuário. Corrija todo FAIL.
   Decida cada WARN em voz alta, nunca em silêncio.
5. Imprima o bloco pronto para copiar, depois o recibo:

```
LEGENDA PRONTA
trabalho:   A - o reel carrega o gancho
visível:    118 de 125 caracteres usados antes do corte
pedido:     um só, comenta COBRANÇA
hashtags:   3
busca:      "cobrança pelo WhatsApp" na linha 3, "vender pelo Instagram" na linha 5
linter:     PRONTA
```

Nada é postado sem aprovação do usuário. Ele cola.
