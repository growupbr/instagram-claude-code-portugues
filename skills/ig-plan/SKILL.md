---
name: ig-plan
description: >-
  Montar a semana no Instagram - o que postar, em qual formato, quando, e com
  quem interagir. Use quando o usuário disser "planeja minha semana", "o que eu
  posto", "calendário de conteúdo", "não tenho nada para postar", ou quiser uma
  grade de postagem e uma lista de interação.
---

# ig-plan

A sala de controle. Todo o resto deste pacote executa; esta skill decide o que
vai ser executado. Rode uma vez por semana, no mesmo dia.

Contexto fixo do usuário: empreendedor brasileiro, @seu-perfil
Grande. Público: donos de empresas médias brasileiras que já vendem. Objetivo:
atrair seguidores novos e converter em clientes de consultoria/mentoria de IA.
Metáfora central: "o dono pilota, a IA faz o resto". Instagram é o canal
principal. Fala direta, prática, sem cara de IA.

## Entrada

Se `~/.claude/instagram/voice.md`, `swipe.md` e `log.md` existirem, leia os
três. O arquivo swipe é a evidência do próprio usuário, vinda do `/ig-viral`,
sobre quais fórmulas estão funcionando no nicho dele agora, e ele vale mais do
que qualquer coisa neste arquivo. O log impede o plano de repetir um tema da
última quinzena.

Se não existirem, pergunte quatro coisas e anote:

1. O que o usuário vende, e para quem.
2. Os três ou quatro temas pelos quais ele quer ser conhecido.
3. O que aconteceu de verdade nesta semana: uma ligação com cliente, um
   número, um erro, uma coisa que ele construiu, uma discussão que teve. É daí
   que post nasce.
4. Dez contas diante das quais vale a pena estar visível.

## O que postar

Quatro a cinco posts por semana, e pelo menos três deles Reels. Reel é o único
formato no Instagram que alcança de forma confiável quem ainda não segue a
conta, e o objetivo do usuário é seguidor novo que depois vira cliente. Carrossel
aprofunda com quem já segue. Stories são diários e planejados à parte.

Misture ao longo da semana, nunca dois do mesmo tipo seguidos:

| tipo | frequência | função |
| --- | --- | --- |
| **Prova** | 1 por semana | algo que aconteceu, com número real. Reel. |
| **Ensino** | 1 a 2 por semana | uma coisa que quem assiste faz hoje. Reel ou carrossel. |
| **Opinião** | 1 por semana | uma posição que pode custar seguidor. Reel. |
| **História** | 1 por quinzena | uma cena com custo. Reel. |
| **Oferta** | 1 por quinzena | o que ele vende, dito direto, sem pedir desculpa. Carrossel ou stories. |

Para cada vaga entregue: o tema, o ângulo específico a partir do que aconteceu
de verdade na semana, o formato e o número da fórmula de gancho de
`ig-reel/hooks.json`. Não é tema, é ângulo. "IA" não é plano. "A proposta que a
gente perdeu porque o rascunho tinha cara de IA" é um Reel.

Regras de pauta do usuário, valem para toda vaga:

- Ideia boa modela vídeo vencedor de outro perfil, com link e números reais
  quando houver, adaptando ferramenta e exemplo ao Brasil e ao dono de empresa
  que já vende. Não copie tema nem promessa do original; importe a mecânica.
- Todo Reel precisa de demonstração na tela: a ferramenta rodando, o WhatsApp
  respondendo, a cobrança saindo, o painel aberto. Fato real é o teste
  demonstrável com ferramenta verificada.
- Palavra-chave no CTA só quando o material prometido já está pronto para
  entregar. Sem material pronto, o CTA é seguir ou salvar.
- Nunca invente número, resultado ou depoimento para fechar uma vaga. Se falta
  fato real dele, marque "precisa de um fato seu" e diga qual falta.
- Exemplos e ângulos são do Brasil: venda, WhatsApp, Pix, agência, tráfego
  pago, Instagram como canal. Nada de pauta genérica forçada em cima de
  contexto interno das empresas dele conhecido pela metade; contexto interno
  entra só como assinatura ou prova.

## Quando postar

Poste quando o público do usuário está acordado e fora do expediente. Dono de
empresa brasileira costuma ver Instagram cedo, antes de abrir a empresa, e à
noite depois do fechamento. Ancore os horários no fuso do público
(America/Campo_Grande para o usuário, salvo evidência contrária nos insights).

Mas diga isso direto: **o horário importa bem menos que os dois primeiros
segundos.** O Instagram continua mostrando um Reel por dias se ele performar, e
enterra um bem cronometrado que não performar. Se o usuário estiver otimizando
horário antes de os ganchos funcionarem, ele está polindo a coisa errada, e
você deve dizer isso.

## A rodada de interação, que não é opcional

20 minutos por dia, antes de postar, não depois. Monte uma lista de 10:

- **5 de alcance** - contas com o público que o usuário quer (donos de empresa,
  empreendedorismo, IA para empresas no Brasil), onde um comentário bom é
  visto. Comente cedo, antes de a conversa passar de 200 comentários.
- **3 pares** - mesmo tamanho, mesma área. É o grupo que retribui.
- **2 compradores** - donos de empresa que poderiam de fato contratar a
  consultoria/mentoria de IA. Comente por semanas antes de qualquer DM e nunca
  faça pitch em comentário.

Entregue a lista para o `/ig-comment`.

## Saída

```
SEMANA DE 15 DE SET

SEG  só interação  (20 min, lista abaixo)
TER  19h30  REEL      PROVA    #5  Time Collapse   - proposta de {{tempo real}} para {{tempo real}}
QUA  só stories + interação
QUI  19h00  CARROSSEL ENSINO   legenda Job B       - a cláusula em 4 slides
SEX  19h30  REEL      OPINIÃO  #2  Negative Command - para de fazer reunião de diagnóstico gratuita
SÁB  -
DOM  18h00  REEL      HISTÓRIA #21 Mid-Sentence    - o e-mail de reembolso

STORIES  todo dia, 3 a 5 quadros, caixinha de pergunta na quinta.

INTERAGIR  (5 alcance / 3 pares / 2 compradores)
  ...

Diga "escreve o de terça" e eu monto o roteiro.
```

Os números no exemplo são marcadores: troque pelos números reais do usuário ou
marque o fato que falta. Nunca preencha com número inventado.

Escreva o plano em `~/.claude/instagram/plan.md` para as outras skills lerem.
Nada é agendado nem postado em lugar nenhum sem aprovação do usuário. Isto é um
plano, e quem executa é ele.
