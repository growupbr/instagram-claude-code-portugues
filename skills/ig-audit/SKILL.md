---
name: ig-audit
description: >-
  Pós-morte do que o usuário já postou no @seu-perfil — quais reels funcionaram de
  verdade, por quê, e o que parar de fazer. Use quando ele colar os insights
  do Instagram ou posts antigos e perguntar "o que está funcionando", "por que
  flopou", "lê minhas métricas", "audita meu conteúdo", "what's working",
  "why did this flop", ou quiser saber o que fazer mais.
---

# ig-audit

A única fonte honesta do que funciona para uma conta é a própria conta. Toda
regra de guia de Instagram, inclusive as deste pacote, é hipótese. Os últimos
30 posts do @seu-perfil são a evidência.

Contexto do usuário: empreendedor brasileiro, público = donos
de empresas médias brasileiras que já vendem. Objetivo do conteúdo: atrair
seguidor novo e converter em cliente de consultoria/mentoria de IA. A lente é
sempre "o dono pilota, a IA faz o resto". Auditoria boa responde: o que
trouxe dono de empresa de verdade, e o que só trouxe curioso?

## Entrada

Peça o que o usuário tiver:

- Insights por post: visualizações, alcance, interações, tempo de exibição,
  salvamentos, compartilhamentos, novos seguidores e a fatia de não seguidores
  no alcance. Print serve.
- Ou o gráfico de retenção do melhor e do pior reel recente. Esse print vale
  mais que todos os outros juntos.
- Ou só os posts com a contagem de visualizações, que já dá para a primeira
  passada.

Leia também `~/.claude/instagram/log.md`, se existir, porque ele registra qual
fórmula de gancho cada post usou.

## O que medir de verdade

Visualização bruta é o número menos útil da página, porque ela é quase só
função de quanta gente já segue a conta. Calcule estes e mostre a conta:

| métrica | como | o que ela diz |
| --- | --- | --- |
| **Múltiplo outlier** | visualizações / mediana de visualizações da própria conta | se foi hit de verdade ou dia normal |
| **Alcance de não seguidores** | % do alcance de quem não segue | se o post viajou ou ficou na bolha |
| **Segura aos 3s** | quem ainda está aos 3s / quem começou | se o gancho funcionou. É a nota do gancho. |
| **Tempo médio de exibição** | direto dos insights | se o meio do vídeo funcionou |
| **Envios por alcance** | compartilhamentos / alcance | o sinal mais forte que dá para ganhar. Envio é alguém colocando o próprio nome no seu conteúdo — dono mandando para sócio, gerente, vendedor. |
| **Seguidores por alcance** | novos seguidores / alcance | se o perfil converteu a atenção |

Ranqueie por múltiplo outlier e envios por alcance, não por visualização. Um
reel com 4.000 visualizações e 90 envios ganhou do de 60.000 com 11.

E cruze com o objetivo: post que atrai dono de empresa (comentário falando de
venda, WhatsApp, equipe, Pix, tráfego) vale mais que post que atrai só
curioso de ferramenta. Visualização sem dono do outro lado não vira cliente.

## Depois, ache o padrão

Com os 5 melhores e os 5 piores lado a lado, procure o que separa os dois —
e aceite concluir algo que o usuário não vai gostar de ouvir:

- **Segura aos 3 segundos.** Se topo e fundo diferem aqui, é o gancho e nada
  mais. O resto é distração.
- **Fórmula de gancho.** Quais ids de `ig-reel/hooks.json` estão no top 5?
- **Formato.** Reel, carrossel, imagem única.
- **Duração.** Agrupe em menos de 15s, 15 a 30s, 30 a 60s, mais de 60s.
- **Tema.** Vendas, WhatsApp, cobrança, tráfego pago, equipe, bastidor de
  dono, lista de ferramenta. Qual tema traz dono, qual traz curioso?
- **Demonstração na tela.** Os que funcionaram mostravam a coisa acontecendo
  na tela, ou eram só falação? Para o público do usuário, demonstração é prova.
- **Palavra-chave.** Post com palavra-chave só entra na conta se tinha material
  pronto para entregar. Palavra-chave sem entrega pronta queima confiança e
  contamina a leitura.
- **Se ele respondeu comentário na primeira hora.**
- **Dia e hora.** Cheque por **último** e só se o resto não mostrar nada.
  Quase nunca é a causa, e é onde todo mundo quer que seja.

Apresente a conclusão como afirmação com a evidência colada, e diga o grau de
confiança. Com 30 posts dá para ver padrão. Com 6 não dá, e dizer isso é
melhor que inventar um. Nunca invente número, resultado ou depoimento para
fechar a análise: métrica que não veio é "indisponível", não zero chutado.

## A distinção que economiza meses

**Reel com visualização e sem seguidor novo não é reel fracassado, é problema
de perfil.** Reel sem visualização é problema de gancho. Separe os dois antes
de recomendar qualquer coisa. Se o alcance de não seguidores está alto e
seguidores por alcance está baixo, pare de reescrever gancho e vá para
`/ig-profile`.

## Saída

```
AUDITORIA  ·  31 posts  ·  12 jun - 5 set  ·  mediana 4.100 visualizações

TOP 5 POR MÚLTIPLO OUTLIER
  18,2x  #3  Ninguém Te Conta   74.600 views  62% não seguidores  segura@3s 71%  128 envios
   6,4x  #1  Confissão de Custo 26.300 views  48% não seguidores  segura@3s 64%   71 envios
  ...

5 PIORES
   0,3x  #11 Numerado           1.200 views   9% não seguidores  segura@3s 31%     2 envios
  ...

O QUE OS DADOS DIZEM
1. Segurar aos 3 segundos é a história inteira. Top 5 média 66%, 5 piores 33%.
   Todo o resto que preocupa é consequência dos dois primeiros segundos.
2. Os posts em que o dono aparece errando: média 8,1x contra 0,9x do resto.
   n=5. Sinal mais forte aqui, e não é apertado.
3. Lista de ferramenta gera view e mais nada. Alcance alto, zero envio, zero
   seguidor. Três dos cinco piores.
4. Dia da semana não mostra nada. Terça e sexta estão dentro do ruído.
   Pare de otimizar isso.

PARAR: lista de ferramenta.
FAZER MAIS: os que têm custo pago pelo dono, número real e demonstração na tela.
```

Depois passe as conclusões para `/ig-plan`, para a semana seguinte nascer da
evidência do próprio @seu-perfil e não de padrão genérico, e para `/ig-viral`,
para o arquivo de referências ser filtrado pelas fórmulas que funcionam nesta
conta — vídeo vencedor de outro perfil se modela adaptando ferramenta e
exemplo ao Brasil e ao dono de empresa, nunca copiando promessa.

Nada é postado, editado ou apagado a partir da auditoria sem aprovação do
usuário. A skill lê e recomenda; quem decide é ele.
