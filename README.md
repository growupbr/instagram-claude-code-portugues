# Instagram no Claude Code em Português 🇧🇷

**13 skills gratuitas do Claude Code para criar conteúdo no Instagram em português brasileiro**: roteiro de Reel com nota de gancho, pesquisa de vídeos virais do nicho, legenda, carrossel, stories, plano da semana, humanizador que tira a cara de IA, comentários, respostas, DM, reaproveitamento de conteúdo, auditoria do perfil e nota do perfil.

Feito para quem vende pelo Instagram no Brasil: dono de empresa, prestador de serviço, loja, clínica, barbearia, agência e criador de conteúdo. Exemplos com WhatsApp, Pix, tráfego pago e venda pelo direct. Sem cadastro, sem chave de API, sem conectar sua conta. **Nada é postado sem você aprovar: as skills escrevem, quem posta é você.**

## O que cada skill faz

| Comando | O que faz |
| --- | --- |
| `/ig-reel` | Uma ideia vira Reel: 3 ganchos de 26 fórmulas em português, com nota antes de gravar, roteiro completo, texto na tela e tempos de cada parte |
| `/ig-viral` | Encontra os reels que estão funcionando no seu nicho e ranqueia pelo quanto cada um superou a própria conta |
| `/ig-caption` | Legenda que sobrevive ao corte do "... mais", com linter que confere gancho, hashtags e chamada para ação |
| `/ig-carousel` | Carrossel slide a slide: capa que ganha o arraste, texto de cada slide e arquivos 1080x1350 |
| `/ig-story` | Sequência de stories do dia, qual figurinha usar em cada quadro e funil para a DM |
| `/ig-profile` | Nota de 0 a 100 para o perfil e o que corrigir primeiro: nome, bio, fixados, destaques e link |
| `/ig-plan` | A semana de conteúdo: o que postar, em qual formato, que horas e com quais contas interagir |
| `/ig-human` | Humanizador: tira o vocabulário de IA em português ("vale ressaltar", "alavancar", "no cenário atual") e dá nota de humanidade |
| `/ig-comment` | Comentários em posts de outras contas que leem como pessoa com opinião, não como robô |
| `/ig-reply` | Organiza os comentários do seu post em palavra-chave, cliente, pergunta e ruído, e responde nessa ordem |
| `/ig-dm` | Entrega de palavra-chave no direct, primeira mensagem, proposta de collab e follow-ups |
| `/ig-repurpose` | Um vídeo, podcast, live ou aula vira uma semana de reels e carrosséis |
| `/ig-audit` | Pós-morte do que você já postou: o que funcionou, o que flopou e o que repetir |

## Como instalar

### Como plugin do Claude Code (recomendado)

```
/plugin marketplace add growupbr/instagram-claude-code-portugues
/plugin install instagram-portugues
```

### Manual

```bash
git clone https://github.com/growupbr/instagram-claude-code-portugues.git
cp -r instagram-claude-code-portugues/skills/ig-* ~/.claude/skills/
```

Depois copie `templates/voice.md` para `~/.claude/instagram/voice.md` e preencha com o seu contexto: quem você é, para quem vende, o que vende e como você fala. Todas as skills leem esse arquivo.

## Ferramentas que rodam de verdade

Sem dependência e sem rede: rodam na sua máquina, no seu texto.

- `hookscore.py` — dá nota para o gancho do Reel em português, reconhecendo custo e tensão ("você paga", "salário", "perde") e punindo abertura fraca ("oi gente, hoje eu quero falar...")
- `beats.py` — estima o tempo de cada fala e monta os tempos do Reel antes de gravar
- `caption.py` — confere a legenda contra o corte de 125 caracteres do feed, hashtags e chamada para ação
- `humanize.py` e `detect.py` — limpam o texto com cara de IA e dão nota de humanidade
- `swipe.py` — organiza a pesquisa de vídeos virais do nicho

## Regras do pacote

- Modelar vídeo que já provou resultado, adaptando ferramenta e exemplo ao Brasil, em vez de pauta genérica.
- Demonstração na tela: mostrar acontecendo, não só falar.
- Palavra-chave só com material pronto para entregar.
- Nunca inventar número, resultado ou depoimento.
- Nada é postado ou enviado sem aprovação de quem usa.

## Créditos e licença

Adaptação para o português brasileiro do [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill), de Jake Schincariol. Licença MIT, igual ao original.

Palavras-chave: Claude Code, Claude skills, Instagram, Reels, roteiro de Reel, gancho viral, legenda Instagram, carrossel, stories, marketing digital, conteúdo para Instagram, humanizador de texto IA, social media, dono de empresa, vendas pelo Instagram, WhatsApp, português brasileiro, pt-BR.
