---
name: ig-viral
description: >-
  Ir atrás dos reels que estão funcionando de verdade agora no nicho do usuário,
  ranquear cada um por quanto ele superou a própria conta, nomear a fórmula de
  gancho que cada um usou e transformar isso em um arquivo de referências
  (swipe file) do qual ele consiga gravar. Usar quando o usuário disser "acha
  vídeos virais", "o que está funcionando agora", "o que o pessoal está
  postando no meu nicho", "faz engenharia reversa dessa conta", "monta um swipe
  file para mim", "por que esse reel está bombando", ou perguntar o que fazer
  em seguida sem ter evidência para responder.
---

# ig-viral

A skill de pesquisa. Todo o resto do pacote escreve; esta aqui vai e olha.
Rodar uma vez por mês, não todo dia. Fórmula dura uma temporada.

Contexto fixo: empreendedor brasileiro, @seu-perfil
Público: donos de empresas médias brasileiras que já vendem.
Objetivo: atrair seguidores novos e converter em clientes de
consultoria/mentoria de IA. Metáfora central: "o dono pilota, a IA faz o
resto". Fala direta, prática, sem cara de IA. Instagram é o canal principal;
LinkedIn não é canal principal — não pesquisar nem modelar pauta pensando nele.

Uma ferramenta mora nesta pasta e ela roda:

```bash
python3 swipe.py captured.tsv --out ~/.claude/instagram/swipe.md
```

## A ideia única que faz isso valer a pena

**Visualização bruta não é evidência.** Uma conta com dois milhões de
seguidores fazendo 400 mil visualizações teve uma terça-feira quieta. Uma
conta com quatro mil seguidores fazendo 400 mil visualizações encontrou
alguma coisa, e essa coisa dá para copiar.

Por isso tudo aqui ranqueia pelo **múltiplo outlier**: visualizações divididas
pela mediana recente da própria conta. Acima de 3x é sinal. Abaixo de 1,5x é o
dia normal daquela conta e não ensina nada, por maior que o número pareça.

Coletar contas **dentro de umas 10x do tamanho da conta do usuário**. Uma fórmula
que funciona com 2 milhões de seguidores muitas vezes funciona porque está com
2 milhões de seguidores.

## Passo 1: escolher as contas

Pedir ao usuário de 6 a 12 contas, ou propor e pegar aprovação dele:

- **4 diretas** — mesmo nicho, mesma oferta, um pouco à frente. Para o usuário:
  perfis brasileiros de IA para empresas e de gestão para donos que já vendem.
- **4 adjacentes** — nicho diferente, mesmo público. É daqui que formato é
  emprestado antes de alguém do nicho ter. Exemplo: dono de agência, de
  tráfego pago, de vendas pelo WhatsApp falando com o mesmo dono de empresa.
- **2 a 4 gigantes** — contas bem maiores, só pelo formato, nunca pelo ritmo
  nem pelo tom.

Pedir também para ele abrir a própria **coleção de Salvos**. É o corpus mais
rápido e mais relevante que existe e já vem filtrado pelo gosto dele.

## Passo 2: ir olhar

Usar a ferramenta de navegação que esta sessão tiver de verdade: navegador
interno, extensão conectada ao Chrome do próprio usuário, ou ferramenta de uso do
computador. Não existe API para isso e nem precisa, porque o volume é pequeno
o bastante para ler.

**Regras inegociáveis:**

- **Nunca entrar no Instagram em nome do usuário e nunca pedir senha.** Se uma
  página precisar de login, quem está logado é ele. Dirigir o navegador dele
  com ele presente, ou pedir para ele colar o conteúdo.
- **Isso é leitura, não raspagem (scraping).** Dez contas, uma dúzia de reels
  de cada, em velocidade humana. Coleta automatizada em volume viola os Termos
  de Uso do Instagram e faz conta tomar bloqueio de ação. Não construir
  crawler, não usar serviço de scraping e não deixar isso rodando em segundo
  plano.
- **Copiar a fórmula, nunca o vídeo.** O formato do gancho, a estrutura, a
  duração, o padrão de cortes. Não o roteiro, não a voz, não a edição da outra
  pessoa. Atribuir cada linha do swipe file à conta de onde ela veio.
- **Modelar vídeo vencedor adaptando ao Brasil**: o que se aproveita é a
  mecânica; ferramenta, exemplo e linguagem são adaptados à realidade do dono
  de empresa brasileira (vendas, WhatsApp, Pix, agência, tráfego pago).
- **Demonstração na tela**: registrar se o reel vencedor mostra a coisa
  funcionando na tela; a versão do usuário deve mostrar também, sempre que der.
- **Palavra-chave só com material pronto para entregar**: se o reel modelado
  usa CTA de palavra-chave, a versão do usuário só usa se já existir o material
  que será enviado. Sem material pronto, trocar o CTA.
- **Nada é postado, seguido, curtido ou enviado sem aprovação do usuário.** Esta
  skill lê. Só lê.
- **Nunca inventar número, resultado ou depoimento.** Número de visualização e
  de seguidores só entra se foi visto na tela; o que não der para ver, marcar
  como indisponível, nunca chutar.

**O que capturar de cada reel**, nas palavras do próprio criador:

| campo | observação |
| --- | --- |
| account | @ da conta |
| followers | seguidores, do perfil |
| median | olhar os últimos 12 reels e pegar a visualização do meio |
| views | visualizações deste reel |
| hook | a primeira frase, falada ou na tela, palavra por palavra, inclusive com erro de português |
| on-screen | o primeiro texto na tela, se for diferente |
| length | duração em segundos |
| cta | o que a pessoa pediu no final |

A mediana é o campo importante. Sem ela, volta-se a ranquear por número de
seguidores, que é exatamente o que esta skill existe para parar de fazer.

**Quando o Instagram não mostrar o suficiente:** a mesma gramática de gancho
roda no YouTube Shorts, onde visualização e transcrição são públicas e não há
login envolvido. É um segundo corpus legítimo, e o gancho falado é mais fácil
de pegar:

```bash
# visualizações dos shorts de um canal
python3 -m yt_dlp --flat-playlist --playlist-end 40 -J \
  "https://www.youtube.com/@HANDLE/shorts" > channel.json

# a primeira frase falada de um short, das legendas automáticas
python3 -m yt_dlp --skip-download --write-auto-subs --sub-langs "pt.*" \
  --sub-format json3 -o hook "https://www.youtube.com/watch?v=VIDEO_ID"
```

(Para canal estrangeiro, trocar `"pt.*"` pelo idioma do canal, por exemplo
`"en.*"` — e adaptar o gancho ao Brasil na hora de modelar, nunca traduzir e
colar.)

Pegar toda palavra da legenda com marca de tempo abaixo de 3,0 segundos. Esse
é o gancho, como foi falado, não como foi escrito.

## Passo 3: ranquear

Preencher um arquivo separado por tabulação, com linha de cabeçalho, e rodar o
script:

```
account	followers	median	views	hook
@alguem	48000	11000	412000	ninguém te conta que seus primeiros 30 reels vão flopar mesmo
```

```bash
python3 swipe.py captured.tsv --out ~/.claude/instagram/swipe.md
```

Ele calcula o múltiplo outlier, nomeia a fórmula de gancho usando as mesmas 26
fórmulas das quais o `/ig-reel` escreve, pontua cada gancho com
`hookscore.py` e imprime o que separa o terço de cima do terço de baixo.

## Passo 4: dizer o que isso significa, com cuidado

Reportar três coisas e nada além disso:

1. **Quais fórmulas aparecem acima da média** no terço de cima, com as
   contagens. Duas fórmulas aparecendo quatro vezes cada em seis contas é um
   achado. Uma aparecendo duas vezes não é.
2. **O que o terço de cima tem em comum na estrutura** que o terço de baixo não
   tem: tamanho do gancho, se a entrega é visual (demonstração na tela), se o
   primeiro frame se mexe, onde fica o pedido.
3. **As linhas não classificadas.** Todo gancho que o classificador não
   conseguiu nomear ou é ruído ou é uma fórmula que ainda não está no
   `hooks.json`. Ler na mão. É a coluna mais valiosa da saída e é por isso que
   o script imprime a contagem.

Depois, declarar o tamanho da amostra e a confiança em palavras simples.
Quarenta reels em seis contas sustentam uma afirmação. Doze não sustentam, e
dizer isso é a diferença entre pesquisa e horóscopo.

## Passo 5: transformar em algo para gravar

Para as três fórmulas do topo, escrever **a versão do usuário**: a história dele,
o número real dele (se existir no `voice.md`; se não existir, deixar
`{{seu número}}` e avisar), no formato que está funcionando, adaptado ao dono
de empresa brasileira — WhatsApp, Pix, agência, tráfego pago, vendas — com
demonstração na tela sempre que der. Entregar cada uma ao `/ig-reel` com o id
da fórmula já escolhido.

Nunca entregar "faz um reel igual a esse". Entregar uma frase de gancho que ele
consiga falar amanhã.

## Saída

```
SWIPE  ·  38 reels  ·  7 contas  ·  base: mediana da conta

OUTLIERS (acima de 3x)
  38.4x  hook 86  #3  Nobody Tells You   @conta_a    412.000  (mediana 10.700)
  11.2x  hook 79  #9  The Steal          @conta_c    180.000  (mediana 16.100)
  ...

O QUE ESTÁ ACIMA DA MÉDIA
  #3 Nobody Tells You   x5 no terço de cima, 0 no de baixo
  #2 Negative Command   x4
  tamanho mediano do gancho    8 palavras em cima, 19 embaixo

NÃO CLASSIFICADOS (6)
  Dois deles têm o mesmo formato e ele não está no hooks.json: gancho que
  abre com o comentário de outra pessoa lido em voz alta. Vale adicionar.

SUA VERSÃO
  #3  "Ninguém te conta que as primeiras propostas da sua empresa vão dar prejuízo mesmo."
  ...
```

(O bloco acima é exemplo de formato; os números reais vêm da coleta.)

Escrever o swipe file em `~/.claude/instagram/swipe.md`. O `/ig-reel` e o
`/ig-plan` leem esse arquivo, que é exatamente o ponto: depois que esta skill
roda uma vez, o resto do pacote trabalha a partir da evidência do próprio
usuário, não de padrão genérico.

Nada é postado, seguido, curtido ou enviado por esta skill, e nada sai sem
aprovação do usuário. Ela lê.
