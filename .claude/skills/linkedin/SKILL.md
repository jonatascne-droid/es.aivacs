---
name: linkedin
description: "LinkedIn da AIVACS e de clientes B2B: posts com ganchos, carrosséis em PDF, comentários, convites e DMs, triagem da caixa de entrada, respostas, plano da semana, auditoria de perfil e de resultados, reaproveitar vídeo ou texto, e limpar a cara de IA do texto. Não posta sozinho: entrega pronto para colar. Use para 'post no LinkedIn', 'perfil do LinkedIn', 'carrossel LinkedIn'."
---

# LinkedIn

As 11 skills de [avi691/linkedin-agent-skill](https://github.com/avi691/linkedin-agent-skill) @ e4ec4fb (MIT), juntas numa só para não encher a lista de skills. Cada pasta `li-*` tem o roteiro (`instrucoes.md`) e os dados dela; leia só o da tarefa.

| Pedido | Leia |
|---|---|
| Post a partir de uma ideia (21 fórmulas de gancho em `li-post/hooks.json`) | `li-post/instrucoes.md` |
| Carrossel (documento em PDF) | `li-carousel/instrucoes.md` |
| Uma semana de posts a partir de um vídeo, podcast, newsletter ou transcrição | `li-repurpose/instrucoes.md` |
| Plano da semana: o que postar, quando e com quem interagir | `li-plan/instrucoes.md` |
| Comentar no post de outra pessoa | `li-comment/instrucoes.md` |
| Responder os comentários dos nossos posts | `li-reply/instrucoes.md` |
| Convite de conexão e DMs de follow-up | `li-dm/instrucoes.md` |
| Triagem da caixa de entrada (leads, recrutadores, colegas, spam) | `li-inbox/instrucoes.md` |
| Nota do perfil de 0 a 100 e reescrita do título, sobre e experiência (`li-profile/rubric.json`) | `li-profile/instrucoes.md` |
| O que funcionou e o que não funcionou nos posts publicados | `li-audit/instrucoes.md` |
| Tirar a cara de IA de qualquer texto e dar nota (`li-human/humanize.py`, `li-human/detect.py`) | `li-human/instrucoes.md` |

`SKILL_DIR` é a pasta deste arquivo; os scripts rodam com `python3 "$SKILL_DIR/li-human/detect.py" rascunho.txt`.

## Na AIVACS (ajuste local)

- **Nada é postado sozinho.** Automatizar o LinkedIn viola os termos e bloqueia a conta. A entrega é sempre um bloco pronto para o Jhony (ou o cliente) colar e publicar, depois do "sim" dele.
- **Arquivos de estado:** as instruções originais citam `~/.claude/linkedin/voice.md`, `log.md` e `plan.md`. Nas sessões na nuvem `~/.claude` some, então use:
  - **Voz:** AIVACS em `.claude/skills/roteiro/vozes/aivacs.md`; cliente no repositório privado `Mi-auto-trading`, `aivacs/vozes/<cliente>.md` (modelo em `templates/voice.md` ou `roteiro/vozes/modelo.md`).
  - **Log e plano:** no repositório privado `aivacs-clientes`, em `clientes/<cliente>/linkedin/log.md` e `plan.md` (para a própria agência, `clientes/aivacs/linkedin/`).
- **Idioma:** espanhol da Espanha para o público da AIVACS e dos clientes daqui; português ou inglês só se o perfil for nessa língua. O `li-human` foi feito para inglês: o léxico de clichês (`slop.json`) e parte das notas valem pouco em espanhol. Em espanhol, use os critérios de voz e de ganchos genéricos da skill `roteiro` e confira o texto à mão.
- **Chamada para ação:** WhatsApp (+34 603 82 96 57) nos posts da AIVACS, como nas outras redes; nunca "comenta X que te mando".
- **Carrossel:** a copy sai daqui; o visual na identidade da AIVACS sai do `aivacs-estudio` (o carrossel do Instagram exporta em PNG; para o LinkedIn, junte em PDF).
