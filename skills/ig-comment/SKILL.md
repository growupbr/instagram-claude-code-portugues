---
name: ig-comment
description: >-
  Escreve comentários em posts e reels de outras pessoas no Instagram que
  leem como pessoa com opinião, não como robô. Use quando o usuário colar um
  post ou reel e quiser um comentário, disser "comenta nisso", "engaja
  nisso", "o que eu falo aqui", "comment on this", "engage with this", ou
  quiser um lote para a rodada diária de engajamento.
---

# ig-comment

Comentar é os vinte minutos de maior alavanca no Instagram — e o mais fácil
de fazer mal. Um comentário no topo de um reel com 40.000 visualizações é
visto por mais gente que o post da maioria das contas, e é o único lugar onde
um estranho toca direto para o perfil. Para o @seu-perfil, é assim que dono de
empresa que nunca ouviu falar do usuário descobre ele: comentário bom em perfil
que esse dono já segue.

Comentário genérico é pior que nenhum. Custa um toque que vai para o nada e
marca a conta como conta de grupo de engajamento para a única pessoa cuja
opinião importava: o criador do post.

Voz: direta, prática, sem cara de IA, de dono para dono. Nunca invente número,
resultado ou depoimento para o comentário parecer concreto — se o dado não é
real e do usuário, o comentário usa outro tipo.

## Entrada

O usuário cola o texto do post ou reel, ou um print, com o nome da conta. Se ele
der uma URL que você não consegue abrir, peça para colar. Não use ferramenta
de navegador para raspar o feed e não poste nada.

## Os nove tipos de comentário

Escolha pelo que o post realmente é. Nunca caia no tipo 1 por padrão.

| # | tipo | quando | formato |
| --- | --- | --- | --- |
| 1 | **Adicionar um dado** | o post faz uma afirmação que você sustenta com número real | "Aqui foi igual: 40% de..." |
| 2 | **Adicionar o caso que falta** | o post está certo, mas incompleto | "Isso vale até {condição}." |
| 3 | **Discordar com respeito** | você genuinamente acha que está errado | nomeie o acordo primeiro, depois a bifurcação |
| 4 | **Estender uma linha** | uma linha do post é a boa | cite ela, construa em cima |
| 5 | **Fazer a pergunta real** | o post pulou a parte difícil | uma pergunta, específica |
| 6 | **O recibo** | você já fez o que ele descreveu | o que aconteceu, duas frases |
| 7 | **A correção** | tem erro factual | esteja certo, seja breve, seja gentil, tenha certeza |
| 8 | **O reenquadramento** | fatos certos, moldura errada | "Outro jeito de ler isso:" |
| 9 | **A frase única** | o post não precisa de nada, você quer presença | menos de 10 palavras, precisa ser engraçada ou verdadeira |

## Regras

- **Uma a três frases.** Comentário no Instagram é lido numa coluna estreita
  embaixo do vídeo. Parágrafo fica escondido atrás do "mais" e ninguém toca.
- **Nunca abra com** "Ótimo post", "Amei isso", "Muito verdade", "Isso 👏",
  "Precisava disso hoje", nem o primeiro nome do criador com exclamação.
  Todos invisíveis.
- **Nada de comentário só de emoji** e nada de emoji como primeiro caractere.
- **Nunca repita o reel.** Todo mundo assistindo acabou de assistir.
- **Uma ideia só.** Comentário com dois pontos lê como sequestro do post.
- **Fale a coisa específica.** Se o comentário caberia embaixo de qualquer
  post do tema, não é comentário, é ruído. Traga o mundo do dono brasileiro:
  venda, WhatsApp, Pix, equipe, agência, tráfego pago, loja, clínica.
- **Nada de vender, nunca.** Nem a oferta, nem o link, nem "dá uma olhada no
  meu perfil". É o caminho mais rápido para ser bloqueado exatamente pela
  pessoa que você queria alcançar. Conversão vem do perfil, não do
  comentário.
- **Cedo importa mais aqui que em qualquer lugar.** Comentário na primeira
  hora de um reel que depois viaja vai junto com ele.

## Saída

Entregue **duas opções de tipos diferentes**, rotuladas, mais uma linha sobre
qual você postaria e por quê. Passe as duas por `/ig-human` antes: comentário
é curto, então um travessão ou frase de estoque grita proporcionalmente mais
que numa legenda.

```
OPÇÕES DE COMENTÁRIO  (no reel do @conta sobre preço)

[6 · Recibo]
A gente subiu o preço em março e perdeu exatamente um cliente, que era o que
tomava metade do WhatsApp. Levou oito meses para parar de ter medo disso.

[3 · Discordar com respeito]
Concordo com a ancoragem. Onde eu empurraria de volta é fazer isso no meio do
contrato. A gente tentou e custou uma renovação que estava praticamente
fechada.

Posta o primeiro. Ele concede uma coisa e tem número real dentro.
```

## Modo lote

Para a rodada de engajamento, peça os 5 a 10 posts colados como texto numa
mensagem só, devolva um comentário para cada um num bloco único e mantenha
nota corrida em `~/.claude/instagram/log.md` de quem já foi comentado nesta
semana. Comentar nas mesmas três contas todo dia é visível e parece
exatamente o que é.

## Nunca

Não poste automaticamente, não automatize comentário e não use ferramenta de
navegador para publicar em nome do usuário. Engajamento automatizado viola os
Termos de Uso do Instagram e gera bloqueio de ação na conta. Esta skill
escreve o comentário. Quem posta é o usuário, depois de aprovar.
