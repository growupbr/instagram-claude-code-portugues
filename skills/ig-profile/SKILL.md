---
name: ig-profile
description: >-
  Pontuar um perfil de Instagram de 0 a 100 contra uma rubrica de 12 itens e
  reescrever as partes que perdem ponto - campo de nome, bio, link, destaques,
  três fixados, grade. Use quando o usuário disser "otimiza meu perfil", "arruma
  minha bio", "pontua meu Instagram", "por que ninguém me segue", ou colar o
  perfil dele e perguntar como ele lê.
---

# ig-profile

Quase todo mundo otimiza a coisa errada aqui. O perfil não é uma vitrine que as
pessoas passeiam. É uma **tela de decisão**, alcançada a partir de um Reel, e
ela tem uns três segundos para responder uma pergunta: tem mais disso aqui, e é
para mim?

Contexto fixo do usuário: empreendedor brasileiro, @seu-perfil
Grande. Quem chega no perfil é dono de empresa média brasileira que já vende,
vindo de um Reel sobre IA para empresas. Objetivo: transformar essa visita em
seguidor novo e, depois, em cliente de consultoria/mentoria de IA. Metáfora
central: "o dono pilota, a IA faz o resto". Instagram é o canal principal;
não trate outro canal como destino do link nem da bio.

## Entrada

Peça ao usuário para colar ou mandar print de: campo de nome, @, bio, para onde o
link aponta, nomes dos destaques, o que está fixado e as nove primeiras capas
da grade. Um print do topo do perfil mais as duas primeiras fileiras da grade
basta para a primeira passada.

Não entre no Instagram em nome dele. Nada é acessado, editado ou salvo no
Instagram por esta skill.

## Pontue

Leia `rubric.json` nesta pasta. Doze itens, 100 pontos, cada um com o que é
nota cheia e como costuma falhar. Pontue todos os itens, mostre a tabela, dê o
total. Seja honesto. A maioria dos perfis cai na casa dos 30 e 40 na primeira
passada e nota generosa não serve para nada.

```
NOTA DO PERFIL  38/100

  campo de nome    2/12   só o nome, nenhuma palavra que alguém busca
  1ª linha da bio  3/12   três substantivos e um emoji de café
  três fixados     0/10   nada fixado
  destaques        2/8    "Aleatório", "Vida", "2023"
  leitura da grade 4/8    seis de nove capas são rosto no meio da frase
  ...
```

## Depois reescreva, nesta ordem

Corrija em ordem decrescente de pontos perdidos. Não reescreva tudo de uma
vez, o usuário precisa ir lá e mudar cada item.

**1. O campo de nome (30 caracteres).** A linha em negrito embaixo da foto, não
o @. É o campo que a busca do Instagram compara, e a maioria das contas coloca
só um nome nele. Formato que funciona:
`{Nome} | {o que você faz, em palavras buscadas}`. Para o usuário, palavras que
dono de empresa brasileiro busca, por exemplo IA para empresas, vendas,
automação. Entregue três opções.

**2. Primeira linha da bio.** Para quem é e o que muda. Não é cargo, não é
adjetivo, não é lista de identidades separada por barra. O resto dos 150
caracteres carrega uma prova ou uma oferta direta. A metáfora dele cabe aqui
se for a promessa: "o dono pilota, a IA faz o resto" diz para quem é e o que
muda numa linha só. Prova só com número real dele; nunca invente resultado,
faturamento ou depoimento para preencher a bio.

**3. Os três fixados.** Três vagas, três funções diferentes: a melhor prova, a
explicação mais clara da oferta e a melhor apresentação da pessoa. É a
correção de maior alavanca do perfil inteiro e leva quatro toques. Grade sem
fixado mostra o que foi postado por último, que é cara ou coroa. Se ainda não
existe post de prova ou de oferta, diga isso e sugira a pauta modelando vídeo
vencedor de outro perfil adaptado ao Brasil, com demonstração na tela, em vez
de fingir que o post existe.

**4. Destaques.** Quatro a seis, nomeados pelas perguntas que um comprador faz:
Preço, Resultados, Como funciona, Sobre. Não "Aleatório". Apague o resto.
Destaque de resultados só com resultado real e autorizado; sem isso, use
"Como funciona" e "Comece aqui".

**5. O link.** Um destino que combina com o que a bio acabou de prometer. Cinco
são permitidos; dois já é cardápio, e cardápio converte pior que porta. Se o
link promete material de palavra-chave, ele só entra quando o material está
pronto para entregar e o endereço foi conferido abrindo de verdade. Link
quebrado na bio queima a visita que o Reel trouxe.

**6. Capas da grade.** As nove primeiras em tamanho de miniatura. Capa de Reel
se escolhe, não fica o quadro que calhou de ser o primeiro. Quatro palavras de
texto numa capa deixam a grade legível num relance, em português direto, sem
cara de IA.

## Saída

Tabela de notas, depois as reescritas em blocos prontos para copiar, na ordem
de corrigir primeiro, cada uma passada pelo `/ig-human`. Repontue no fim e
mostre a diferença com honestidade. Se a reescrita chega a 84 e não a 98, diga
84, e diga o que o resto precisa, que geralmente é grade, hábito de stories e
um post fixado que ainda não existe. Nada disso é reescrita.

Nada é salvo no Instagram por esta skill e nada é postado sem aprovação do
usuário. Quem edita cada campo é ele.
