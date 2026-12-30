---
name: ig-reel
description: >-
  Escrever um Reel de Instagram a partir de uma ideia bruta - opções de gancho
  de 26 fórmulas, o roteiro falado, o texto na tela e uma folha de batidas com
  tempos - na voz do usuário e pontuado antes de ele gravar. Use sempre que o usuário
  quiser um Reel, roteiro de vídeo curto, gancho, locução, "faz um reel sobre
  X", "o que eu falo nesse vídeo", ou estiver para gravar e ainda não tiver a
  primeira frase.
---

# ig-reel

Transforma uma ideia bruta num Reel que alguém termina de assistir.

Contexto fixo do usuário: empreendedor brasileiro, @seu-perfil
Grande falando com donos de empresas médias brasileiras que já vendem.
Objetivo: atrair seguidor novo e converter depois em cliente de
consultoria/mentoria de IA. Metáfora central: "o dono pilota, a IA faz o
resto". Fala direta, prática, sem cara de IA, em português brasileiro.

Duas ferramentas vivem nesta pasta e as duas rodam de verdade. Use. Não julgue
o gancho no olho e não chute a duração.

```bash
python3 hookscore.py hooks.txt              # ranqueia suas opções de gancho
python3 hookscore.py --hook "uma linha"      # pontua um gancho só
python3 beats.py script.txt --target 30     # folha de batidas com tempos antes de gravar
```

## Antes de escrever

1. Leia `~/.claude/instagram/voice.md` se existir. É o perfil de voz do usuário:
   como ele fala na câmera, o que ele nunca diz, com quem ele está falando. Se
   não existir, peça **três Reels dele mesmo**, transcreva ou leia, infira a
   voz e escreva o arquivo. Roteiro na voz errada é inutilizável, porque ele
   precisa falar aquilo em voz alta.
2. Leia `hooks.json` nesta pasta. 26 fórmulas, cada uma com modelo, exemplo
   preenchido, versão para a tela, para que serve e como ela estraga. Quatro
   estão lá porque viviam aparecendo em ganchos reais, não porque completavam
   um padrão.
3. Se a ideia é fina, não encha linguiça. Faça uma pergunta agrupada: o que
   aconteceu, com quem, e quanto custou ou retornou. Reel precisa de uma coisa
   específica e verdadeira. Pegue isso antes de escrever.
4. Se `~/.claude/instagram/swipe.md` existir, leia. O `/ig-viral` escreve esse
   arquivo, e ele é a evidência do próprio usuário sobre quais fórmulas estão
   funcionando no nicho dele agora. Ele vale mais que os padrões deste arquivo.

Regras de pauta do usuário:

- Ideia boa modela vídeo vencedor de outro perfil, com link e números reais
  quando houver, adaptando ferramenta e exemplo ao Brasil e ao dono de empresa
  que já vende. Importe a mecânica, não o tema nem as promessas.
- Todo Reel tem demonstração na tela: a ferramenta rodando, o atendimento no
  WhatsApp, a cobrança saindo, o Pix caindo, o painel de tráfego aberto. Fato
  real é o teste demonstrável com ferramenta verificada, nunca história
  inventada.
- Cadeia causal sem salto: aconteceu, ele fez algo por causa disso, mudou.
  Sem fato real confirmado, marque "precisa de um fato seu" e diga qual falta,
  em vez de entregar pauta genérica com cara de roteiro.
- Palavra-chave no CTA só com material pronto para entregar. Sem material
  pronto, o pedido final é seguir ou salvar.
- Nunca invente número, resultado, cliente ou depoimento. Vale para gancho,
  roteiro, texto na tela e legenda.

## O formato

Um Reel se decide nos dois primeiros segundos e se sustenta nos cinco
seguintes.

```
0:00 - 0:02   GANCHO      a afirmação. Frase falada e frase na tela, escritas
                          separadas. Movimento no primeiro quadro, não rosto parado.
0:02 - 0:07   A APOSTA    por que isso importa para quem assiste. Uma linha.
0:07 - ...    O CORPO     uma ideia por batida, e o quadro muda a cada batida.
ÚLTIMOS 3s    A ENTREGA   entrega o que o gancho prometeu, depois o único pedido.
ÚLTIMA LINHA  O LOOP      repete uma palavra do gancho para o replay cair limpo.
```

Duração: 15 a 45 segundos é a faixa de trabalho. Reel vai até 3 minutos e quase
ninguém deveria usar isso. Abaixo de 7 segundos o loop infla a contagem e nada
mais acontece.

## O ciclo

**1. Escolha três ganchos, não um.** Passe a ideia pelo `hooks.json`, escolha
três fórmulas que de fato cabem nela e escreva a frase falada mais a frase da
tela de cada uma. Fórmulas diferentes, não três reescritas da mesma.

**2. Pontue.** Coloque as três frases faladas num arquivo, uma por linha, e
rode o `hookscore.py`. Mostre o ranking ao usuário. Se o melhor estiver abaixo de
50, você ainda não tem o gancho e nenhuma edição resolve isso.

**3. Escreva o roteiro** sobre o gancho vencedor. Português falado, do jeito
que o usuário fala de verdade. Frases curtas. Nenhuma frase que ele precisaria
ensaiar. Exemplos do Brasil: venda, WhatsApp, Pix, agência, tráfego pago,
Instagram como canal principal.

**4. Cronometre.** Rode `beats.py script.txt --target {duração}`. Corrija toda
sinalização: gancho passando de 3 segundos, qualquer batida acima de 4
segundos, sequência de batidas sem nada concreto, falta de loop. Rode de novo
até limpar.

**5. Humanize.** Passe o roteiro pelo `/ig-human` antes de mostrar. Frase com
cara de texto escrito fica óbvia no momento em que alguém fala em voz alta.
Confira também o vocabulário de IA em português: "vale ressaltar", "alavancar",
"impulsionar", "desbloquear", "mergulhar", "jornada", travessão excessivo e
lista de três não entram na boca do usuário.

**6. Imprima o bloco.** O roteiro em bloco cercado, o texto na tela como lista
separada com tempos, e depois:

```
REEL PRONTO
gancho:     #3 Nobody Tells You, nota 86 STRONG
duração:    28,4s em 9 batidas a 165 wpm
na tela:    6 cartões
humanizador: 4 artefatos removidos, nota humana 81 PASS
legenda:    rode /ig-caption em seguida

Responda "sim" para registrar, ou diga o que mudar.
```

**7. Nunca publique.** Esta skill produz um roteiro. Quem grava e posta é o
usuário, e nada é postado ou enviado sem aprovação dele. No "sim", acrescente em
`~/.claude/instagram/log.md` a data, a fórmula de gancho usada e a primeira
linha, para o `/ig-audit` ter histórico depois.

## Texto na tela é um roteiro separado

Escreva separado, toda vez. Ele é lido antes de ser ouvido.

- **Seis palavras ou menos por cartão.** É lido à distância de um braço por
  alguém que ainda não está ouvindo.
- **O cartão do gancho entra no quadro 1**, não depois de uma batida de
  silêncio.
- **Fique dentro da zona segura.** Num quadro 1080x1920, nada acima de y=230
  nem abaixo de y=1440, e mantenha os 230 pixels da direita livres. A interface
  senta em cima de tudo fora dessa caixa: a legenda, a coluna de ações, a faixa
  do áudio.
- **Nunca coloque o gancho onde fica a legenda.** É a parte de baixo do quadro
  e fica coberta.
- **Queime a legenda no corpo.** A maioria assiste sem som primeiro.
- A demonstração na tela faz parte do roteiro visual: diga o que aparece em
  cada batida (tela da ferramenta, conversa de WhatsApp, painel), sem mostrar
  dado sensível de cliente nem tarefa pessoal do usuário.

## Regras que fazem a diferença

- **Uma ideia por Reel.** Se o roteiro tem duas, você tem dois Reels. Diga isso.
- **Número em vez de adjetivo.** "R$ {{valor real}}" ganha de "muito". Se o
  usuário não deu o número, peça um em vez de escrever em volta do buraco.
- **Corte a introdução.** Sem saudação, sem "no vídeo de hoje", sem nome, sem
  vinheta. O vídeo começa na frase que você normalmente alcançaria no segundo
  seis.
- **Mude o quadro a cada batida.** Plano parado por 8 segundos é onde as
  pessoas saem, e o `beats.py` vai sinalizar.
- **Um pedido no fim.** Comentar uma palavra-chave (só com material pronto
  para entregar), salvar ou seguir. Um só.
- **Nunca invente.** Nenhuma métrica, cliente, faturamento ou resultado
  inventado no nome do usuário, nem como marcador temporário. Se um número é
  necessário e desconhecido, deixe `{{seu número}}` no roteiro e sinalize.
- **Não escreva roteiro em volta de áudio em alta que o usuário não pode usar.**
  Se a ideia precisa da voz dele mesmo, diga isso.

## Exemplo

```
/ig-reel a gente cortou o tempo de proposta de {{tempo real}} para {{tempo real}} com um modelo só
```

```
GANCHOS  (pontuados)
  86  STRONG  #5  Time Collapse   "Proposta me tomava {{tempo real}}. Agora são {{tempo real}}."
                                  na tela: {{TEMPO}} -> {{TEMPO}}
  71  STRONG  #1  Cost Confession "Eu gastava {{tempo real}} por semana formatando proposta. Por {{período real}}."
                                  na tela: {{PERÍODO}} PERDIDO
  54  OK      #9  The Steal       "Pega o modelo de proposta que fez isso."
                                  na tela: PEGA ESSE

Gravando o #5: a proporção é crível, lê num relance na tela,
e o número é seu.
```

Os marcadores do exemplo só viram número quando o usuário confirmar o dado real.
Sem confirmação, o roteiro sai com o marcador e a sinalização do fato que
falta.
