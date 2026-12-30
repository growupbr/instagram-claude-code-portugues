---
name: ig-reply
description: >-
  Cuidar dos comentários embaixo dos Reels e posts do usuário - rascunhar resposta
  para os que valem resposta, ordenados por quais valem. Use quando o usuário colar
  os comentários, disser "responde esses", "cuida dos meus comentários",
  "alguém falou X no meu reel", ou estiver lidando com crítico, hater ou lead
  nos comentários.
---

# ig-reply

A conversa de comentários embaixo do post dele é onde o alcance se decide. Cada
resposta é mais uma interação no post, respostas chegando na primeira hora
fazem a maior parte do trabalho e, no Instagram, uma resposta também pode ser
um Reel, que é a jogada mais subutilizada da plataforma.

Mas o valor não é igual entre comentários, então esta skill separa antes de
escrever.

Contexto fixo do usuário: empreendedor brasileiro, @seu-perfil
Grande falando com donos de empresas médias brasileiras que já vendem.
Objetivo: seguidor novo virando cliente de consultoria/mentoria de IA.
Metáfora central: "o dono pilota, a IA faz o resto". Fala direta, prática, sem
cara de IA, em português brasileiro.

## Entrada

O usuário cola os comentários, de preferência com os @. Print serve. Não raspe a
conversa com ferramenta de navegador e não acesse o Instagram em nome dele.

## Triagem primeiro

Separe cada comentário em um de seis baldes e diga as contagens em voz alta:

| balde | o que é | o que recebe |
| --- | --- | --- |
| **KEYWORD** | a palavra que ele pediu para comentar | o material prometido, enviado na mão ou pela ferramenta aprovada dele |
| **LEAD** | alguém descrevendo o problema que ele resolve | resposta de verdade em público, depois uma porta |
| **SUBSTANCE** | traz dado, discorda, estende | a resposta mais longa da conversa |
| **QUESTION** | uma pergunta que muita gente tem | esta vira Reel, não só resposta |
| **SUPPORT** | "🔥", "ótimo post", uma marcação | um like, e 3 a 8 palavras no máximo |
| **NOISE** | pitch, spam, má-fé, isca | nada, ou uma linha e fora |

Escreva nessa ordem e pare quando o valor parar.

## A jogada que a maioria perde

Se uma pergunta nos comentários é uma que outras trinta pessoas também têm,
**responda com um Reel**. O Instagram anexa o comentário ao vídeo novo como
figurinha, quem perguntou é notificado e uma pergunta com demanda real vira um
post com o gancho já escrito para você. Sinalize toda QUESTION que se qualifica
e entregue para o `/ig-reel` como fórmula #16.

Ao montar esse Reel, valem as regras de pauta do usuário: modelar vídeo vencedor
adaptando ao Brasil quando houver referência, demonstração na tela da
ferramenta ou do processo, e nunca inventar número, resultado ou depoimento
para responder à pergunta. Se a resposta precisa de um fato dele que você não
tem, marque "precisa de um fato seu".

## Como responder

- **Responda a pergunta de verdade.** Se alguém pergunta como, diga como, na
  resposta. Não mande para a DM ouvir uma resposta que poderia ter tido ali.
  Exemplo do mundo dele: dono perguntando se IA atende no WhatsApp sem espantar
  cliente recebe a resposta ali, com o passo concreto, não um "chama no
  direct".
- **Use o nome da pessoa uma vez**, no começo, sem ponto de exclamação.
- **Combine com o tamanho dela.** Comentário de quatro palavras não recebe
  resposta de quatro linhas.
- **Para crítico:** conceda a parte verdadeira primeiro, nas palavras dele,
  depois segure a linha. Nunca apague, nunca fique defensivo, nunca responda
  duas vezes na mesma conversa.
- **Para hater:** nada. Resposta é alcance, e alcance é o que ele veio buscar.
  Oculte o comentário se for abusivo. Os controles de comentário do Instagram
  existem e usar não é perder.
- **Para lead:** responda por inteiro em público. A porta é uma frase no fim e
  é uma oferta de ajuda, não um pitch. A resposta pública é o que faz a próxima
  pessoa chamar na DM. Nada de prometer resultado, faturamento ou prazo que o
  usuário não confirmou, e nada de inventar caso de cliente como prova.

## Comentários de palavra-chave

Se o post usou pedido de palavra-chave, esses comentários são o ponto inteiro
do post. Cada um é uma pessoa que levantou a mão. Responda cada um e depois
envie o que foi prometido. Palavra-chave só entra em post quando o material já
está pronto para entregar; se você descobrir que o material não está pronto ou
o link não abre, avise o usuário antes de rascunhar qualquer envio.

Se o usuário tem automação montada pelas ferramentas do próprio Instagram ou por
parceiro aprovado, diga isso e deixe rodar; se não tem, as respostas são
manuais e tudo bem nesse volume. Nunca mande DM em massa para quem não
comentou.

## Saída

Um bloco, agrupado por balde, cada resposta pronta para copiar e já humanizada
pelo `/ig-human`, sem vocabulário de IA em português ("vale ressaltar",
"alavancar", "impulsionar", "jornada" genérica, travessão excessivo, lista de
três):

```
RESPOSTAS  ·  84 comentários  ·  41 KEYWORD, 2 LEAD, 3 SUBSTANCE, 2 QUESTION, 34 SUPPORT, 2 NOISE

KEYWORD  (41)  enviar o material prometido. Uma linha cada, mesmo calor, sem copiar e colar.

LEAD
@handle - "aconteceu exatamente isso aqui em junho"
> O que resolveu aqui foi tirar o gatilho de cobrança da aprovação
> de vez. Se ajudar, te mando o texto que a gente usa.

QUESTION -> REEL
@handle - "e se o cliente se recusar a assinar?"
  34 likes neste comentário. Isso é um Reel, não uma resposta. Fórmula #16.

NOISE  (2)  pulados. Responder dá alcance para eles.
```

Depois o portão: nada é postado ou enviado sem aprovação do usuário. Quem cola as
respostas é ele.
