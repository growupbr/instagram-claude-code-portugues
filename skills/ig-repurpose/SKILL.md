---
name: ig-repurpose
description: >-
  Transformar um material longo — vídeo do YouTube, podcast, live, newsletter,
  post de blog ou call com cliente — em uma semana de reels e carrosséis. Usar
  quando o usuário disser "reaproveita isso", "transforma isso em reels", "tenho
  um vídeo/podcast/transcrição", "corta isso aí", ou colar algo longo e quiser
  isso no Instagram.
---

# ig-repurpose

Um material longo bom contém de quatro a seis posts. A maioria extrai um e
joga o resto fora.

Contexto fixo: empreendedor brasileiro, @seu-perfil
Público: donos de empresas médias brasileiras que já vendem.
Objetivo: atrair seguidores novos e converter em clientes de
consultoria/mentoria de IA. Metáfora central: "o dono pilota, a IA faz o
resto". Fala direta, prática, sem cara de IA. Instagram é o canal principal;
LinkedIn não é canal principal — não montar pauta nem exemplo pensando nele.

## Regras que valem sempre

- **Modelar vídeo vencedor adaptando ao Brasil**: quando o material de origem
  for um vídeo que já performou (dele ou de outro perfil), copiar a mecânica
  — gancho, estrutura, ritmo — e adaptar ferramenta, exemplo e linguagem à
  realidade do dono de empresa brasileira (vendas, WhatsApp, Pix, agência,
  tráfego pago). Nunca copiar o roteiro de outro criador.
- **Demonstração na tela**: sempre que o trecho permitir, o post mostra a
  coisa funcionando na tela (a automação respondendo no WhatsApp, o painel, o
  fluxo rodando), não só o usuário falando sobre ela.
- **Palavra-chave só com material pronto para entregar**: só sugerir CTA de
  palavra-chave nos comentários/DM se já existir o material que será enviado.
  Sem material pronto, sem palavra-chave.
- **Nada é postado ou enviado sem aprovação do usuário.** Esta skill entrega
  rascunho; quem posta é ele, depois de aprovar.
- **Nunca inventar número, resultado ou depoimento.** Número só entra se
  estiver no material de origem ou no `voice.md`. Se faltar, deixar
  `{{seu número}}` e avisar que falta o fato real.

## Entrada

Uma transcrição, um artigo, uma newsletter, um roteiro, um resumo de call,
uma live. Se o usuário passar uma URL e esta sessão tiver ferramenta de
transcrição, usar; senão, pedir para colar o texto. Ler o material inteiro
antes de extrair qualquer coisa.

Se a fonte for um vídeo do próprio usuário, pedir o arquivo também. Um Reel
montado com a imagem real dele ganha de um Reel com as palavras dele lidas de
novo.

## Extrair, não resumir

Resumo de vídeo não é Reel. Ninguém quer o resumo. Passar pelo material e
tirar o que se sustenta sozinho:

| extrair | o que é |
| --- | --- |
| **Afirmações** | toda frase que começaria uma discussão |
| **Números** | todo valor, custo, duração, percentual que já esteja no material |
| **Histórias** | todo momento com pessoa, cena e custo |
| **Mecanismos** | todo "o jeito que isso funciona de verdade é..." |
| **Erros** | toda admissão de algo que deu errado |
| **Frases prontas** | toda frase que já dá para citar como está |

Listar o que foi encontrado, com as contagens, antes de escrever qualquer
coisa. Se o material render menos de quatro itens, ele é fino, e quatro posts
espremidos dele vão sair finos também. Dizer isso na cara.

## Depois, escolher o formato de cada extração

Nem tudo é Reel.

- **Afirmação, erro, história** viram Reel. Precisam de voz e de rosto.
- **Mecanismo, lista numerada** viram carrossel. Precisam ser relidos.
- **Frase pronta** vira frame de story, não post.

## Depois, montar a semana

Cada extração vira um post e cada post se sustenta completamente sozinho. Quem
assiste não viu a fonte e nunca vai ver. Nunca escrever "como eu falei no meu
último vídeo". O post é a coisa.

Atribuir uma fórmula de gancho de `ig-reel/hooks.json` a cada post e variar
entre elas. Cinco posts da mesma fonte com o mesmo formato de gancho têm cara
de fábrica de conteúdo, porque são uma fábrica de conteúdo.

Se a fonte for vídeo do próprio usuário, **usar a imagem real**. O trecho em que
ele falou a coisa, com a reação de verdade, ganha de regravar sempre. Cortar
na frase, não na respiração.

Ordenar a semana com a afirmação mais forte primeiro, a história no meio da
semana e o mecanismo por último, quando quem gostou dos anteriores está
esperando por ele. Exemplos de tema que fazem sentido para o público dele:
parar de responder o WhatsApp da empresa na mão, cobrança de cliente
inadimplente no Pix sem constranger, agência de tráfego pago que entrega
relatório bonito e venda nenhuma, dono que virou o gargalo de tudo porque
nada anda sem ele aprovar.

## Saída

```
FONTE: "Por que parei de responder o WhatsApp da empresa na mão" (podcast de 42 min, 8.900 palavras)

ENCONTRADO  5 afirmações, 9 números, 3 histórias, 4 mecanismos, 2 erros, 7 frases prontas

SEMANA
TER  REEL      #2  Negative Command  Para de responder cliente no WhatsApp na mão
                                     usar o trecho dos 14:20, ele ri no final
QUA  CARROSSEL Job B caption         O fluxo que responde, qualifica e só te chama no Pix
SEX  REEL      #21 Mid-Sentence      "...e o cliente pediu reembolso nove dias depois"
DOM  REEL      #5  Time Collapse     Horas da semana de volta, um link apagado

Diz "escreve o de terça" que eu rascunho.
```

(O bloco acima é exemplo de formato, não fato do usuário: os números e trechos
reais vêm do material de origem.)

Depois, rascunhar sob pedido, um de cada vez, cada um passando por `/ig-reel`
e `/ig-human`. Não despejar quatro roteiros prontos de uma vez. Vão soar todos
iguais e o usuário não grava nenhum.

Nada é postado nem enviado sem aprovação do usuário.
