---
name: ig-carousel
description: >-
  Monta carrossel do Instagram do @seu-perfil — a capa que ganha o arraste, o
  texto slide a slide e os arquivos 1080x1350 para subir. Use quando o usuário
  disser "carrossel", "slides", "post de arrastar", "transforma isso em
  carrossel", "carousel", "swipe post", ou tiver uma ideia em formato de
  lista ou de passos que morreria como imagem única.
---

# ig-carousel

Carrossel é o formato de maior permanência no feed, porque arrastar é
interação e rolar não é. Ele também ganha segunda chance: o Instagram pode
mostrar o carrossel de novo começando de um slide mais adiante para quem não
engajou da primeira vez, então o slide dois também precisa se sustentar
sozinho.

O formato recompensa uma ideia quebrada em passos. Ele pune legenda cortada
em pedaços.

Público: dono de empresa média brasileira que já vende — venda, WhatsApp,
Pix, equipe, agência, tráfego pago. Objetivo: atrair seguidor novo e
converter em cliente de consultoria/mentoria de IA. "O dono pilota, a IA faz
o resto." Nada de número, resultado ou depoimento inventado para encher
slide: fato real do usuário ou da empresa, ou o slide não entra.

## Quando usar em vez de reel

Use carrossel quando a ideia tem **sequência e precisa ser relida**: passos,
um método com partes, antes e depois, lista que vale print. Use reel quando
a ideia tem movimento, rosto ou um resultado que precisa ser visto
acontecendo — demonstração na tela é território do reel.

Se a ideia é uma afirmação só, não é nenhum dos dois. Passe para `/ig-reel` e
diga isso.

Modelar carrossel vencedor de outro perfil é permitido e recomendado: importe
a mecânica (capa, ritmo, slide de print) e adapte tema, ferramenta e exemplo
ao Brasil e ao dono de empresa. Nunca copie promessa nem número do original.

## Estrutura

6 a 10 slides. O teto é 20, e 20 é quase sempre um livro que ninguém
termina. Menos de 5 e o arraste nem começa.

```
1         CAPA      o gancho. 6 palavras ou menos, em tamanho legível na
                    grade como miniatura. Uma linha de promessa embaixo.
2         O RISCO   por que isso importa, numa frase. Este slide também é
                    uma segunda capa, então não pode ser só preparação.
3 a N     UMA IDEIA POR SLIDE. Título de 3 a 7 palavras, no máximo 25
                    palavras embaixo. Se um slide precisa de parágrafo, são
                    dois slides.
N+1       RESUMO    tudo como lista. É o slide do print.
ÚLTIMO    CTA       uma ação. Salvar, comentar palavra-chave ou seguir. Uma.
```

## Regras do texto dos slides

- **A capa é 80% do resultado.** Seis palavras. Grande. Nada no resto salva
  capa que ninguém arrasta.
- **Projete para o corte da grade.** A grade do perfil corta num retângulo
  vertical mais alto que largo, e a proporção exata já mudou mais de uma vez.
  Monte em 1080x1350 e mantenha o texto da capa bem no meio, longe dos 120
  pixels externos de cada lado, que o corte para de importar.
- **Numere os slides** (3/8). Conclusão sobe quando a pessoa vê o fim.
- **Nenhum slide é parágrafo.** Se não cabe em 25 palavras, divida.
- **O slide de resumo é o que a pessoa printa e manda** — para o sócio, para
  o gerente, para o grupo da empresa. Envio é o sinal mais forte que dá para
  ganhar. Faça ele se sustentar sozinho, legível sem contexto.
- **O @seu-perfil em todo slide**, pequeno, no canto de baixo. Print viaja sem
  você.
- **Texto alternativo na capa, no mínimo.** É lido por leitor de tela e pelo
  Instagram.
- **Palavra-chave só com material pronto para entregar.** Se o CTA pede
  comentar uma palavra, o material prometido precisa existir e estar pronto
  para ir no direct. Sem material pronto, CTA é salvar ou seguir.

## Montando os arquivos

O Instagram quer 1080x1350 (4:5), JPEG ou PNG, até 20 itens. Monte como HTML
e imprima cada slide:

```bash
# um <section> por slide, 1080x1350, page-break-after: always
# depois Chrome headless --print-to-pdf, ou qualquer HTML-para-imagem que já use
```

Escreva o HTML com `width:1080px; height:1350px`, uma cor de destaque só e
fonte não menor que 32px, porque isso é lido no celular a um terço do tamanho
real. Se o projeto tem skill de marca ou design system, use ele e não invente
paleta.

## Saída

Primeiro o texto slide a slide, como lista numerada que o usuário lê em dez
segundos e edita antes de qualquer renderização. Depois a **legenda**, que
para carrossel é Trabalho B no `/ig-caption`: a legenda trabalha aqui, porque
a capa já gastou as seis palavras dela.

Passe os dois por `/ig-human`. Monte os arquivos só depois que o usuário aprovar
o texto.

```
CARROSSEL  ·  8 slides

1  CAPA    A COBRANÇA QUE NINGUÉM FAZ
           A mensagem que eu mando no WhatsApp antes de perder o cliente.
2  RISCO   O cliente sumiu devendo. Ninguém cobrou. O Pix nunca caiu.
3          O QUE ELA DIZ
           Cobrança no dia do vencimento, não uma semana depois.
...
7  RESUMO  As quatro mensagens, na ordem.
8  CTA     Comenta COBRANÇA que eu mando o roteiro completo.

Legenda: Trabalho B, gancho na linha 1, um pedido só, 3 hashtags.
```

Nada é postado sem aprovação do usuário. Ele posta.
