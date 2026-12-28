---
name: grupo-videos
description: Grupo "skills de vídeos" da AIVACS - reúne motion, edição, narração, música, legendas, revisão e agendamento de vídeo. Use quando o Jhony disser "use as skills de vídeos", "grupo de vídeos", "grupo vídeo", ou pedir um Reel, Short, vídeo de anúncio, motion, edição de gravação, narração ou capa de vídeo.
---

# Grupo: Vídeos

## Ao ser chamado

1. Rode `python3 .claude/skills/aivacs-estudio/scripts/verificar.py videos` e resolva ou avise o que faltar.
2. Escolha o caminho pela tabela abaixo e leia a skill indicada antes de produzir.
3. Siga as regras da casa (no fim) e entregue numa página de revisão antes de publicar ou agendar.

## Qual skill usar

| Pedido | Skill principal | Apoio |
|---|---|---|
| Reel em motion da AIVACS (sem gravação, com narração) | `aivacs-estudio` (`references/reels.md`) | `hyperframes`, `hyperframes-registry`, `gsap`, `media-use` |
| Reel/Short a partir de uma gravação do Jhony ou de cliente | `short-form-edit` | `cut-silences` → `cut-mistakes`, depois `hyperframes` |
| Efeitos sobre a pessoa falando (vidro, órbita, spotlight, checklist, timeline, match cut, toggles) e revisão "sem cara de IA" | `efeitos-video` | `short-form-edit`, `sfx-kit` |
| Conserto rápido de um vídeo ou áudio: horizontal → vertical seguindo o rosto, tirar ruído, acertar o volume, cortar, juntar, GIF, miniatura | `ffmpeg-skill` | `earshot` para conferir o som |
| Só tirar pausas ou erros de uma gravação | `cut-silences`, `cut-mistakes` | `aivacs-estudio/scripts/transcribe.py` (transcrição sem chave) |
| Vídeo longo (YouTube) a partir de gravação | `edit-video` | `short-form-edit/references/editing-playbook.md` |
| Showreel ou vídeo de marca de 10 a 30 s com música | `motion-showreel` | `hyperframes-registry` |
| Recriar um vídeo de referência | `reverse-any-video` | `watch` para entender o vídeo antes |
| Copiar o estilo de edição de um vídeo de referência (cartão de estilo + exemplo) | `copy-video-style` | `motion-library` para inventar movimentos originais |
| Episódio num estilo pronto (explicativo, finanças, 3D...) | `style-sampling` | `hyperframes` |
| Trazer algo do Figma ou portar Remotion/Lottie | `figma`, `remotion-to-hyperframes` | |
| Apresentação para mostrar ao vivo | `slideshow` | |
| Música, efeitos, voz, imagens, recorte, correção de cor | `media-use` | `aivacs-estudio/scripts/fotos/`, `gem_imagem.py` |
| Capa de Reel | `aivacs-estudio` (`examples/capas_reels.py`) | |
| Assistir a um vídeo de referência (Instagram, YouTube, TikTok) | `watch`, `insta` | |
| Animação curta para apoiar um Reel: gráfico de número, rota no mapa, peça desmontada, linhas minimalistas | `graph`, `map-route`, `breakdown`, `minimalistic-graphics`, `dan-koe` | renderizam em segundos a 2 min; textos em espanhol por padrão |
| Explicativo animado sem gravação ("e se…?", bonecos de palito, 3D cartoon, espaço, voxel, low-poly) | `zach-d-films`, `stick-figure`, `kurzgesagt`, `minecraft`, `low-poly` | voz em espanhol: narração do `aivacs-estudio` + `.claude/kit/palavras_es.py` |
| Clonar a estrutura de um vídeo que bombou e gerar várias versões (criativos de anúncio) | `hypit` | `copy-video-style`, `reverse-any-video` |
| Narração com voz clonada (Jhony ou cliente) ou quando a cota da voz do Google acabar | `voz-clonada` (Chatterbox, grátis, na sessão) | depois `aivacs-estudio/scripts/tts_align.py <projeto> --reuse` |
| Efeitos sonoros | `sfx-kit` (320 efeitos CC0, com ponto de sincronia) | `sfx-kit/scripts/openverse.py` para sons reais; `earshot` para escolher e conferir |
| Conferir o áudio do vídeo antes de entregar (sincronia, volume, mixagem) | `earshot` (`earshot critique video.mp4`) | |
| Ideias do que postar a partir do que bomba no nicho | `radar-de-nicho` | `watch`, `insta` |
| Roteiro, gancho e voz | `roteiro` | `video`, `social`, `marketing-psychology` |
| Legenda do post | `legenda` | |
| Reel com Remotion | `reel` | só se pedirem: Remotion exige licença paga para empresas com mais de 3 pessoas |

## Ferramentas e conexões

| O quê | Para quê | Se faltar |
|---|---|---|
| HyperFrames CLI (`npx hyperframes`) | montar, conferir, renderizar, transcrever | baixa sozinho pelo npx |
| ffmpeg, Playwright/Chromium | cortes, compressão, capas | o hook de início instala o ffmpeg; o Chromium já vem na nuvem |
| Kit das skills de animação (`.claude/kit/`) | three.js, GSAP e o Playwright da sessão para `graph`, `map-route` e as demais | `bash .claude/kit/setup.sh` (um minuto) |
| Chatterbox (`voz-clonada`) | narração com voz clonada, sem cota | `bash .claude/skills/voz-clonada/scripts/instalar.sh` (~1 min + 2 GB de modelo); amostras de voz no repositório privado, `aivacs/vozes/` |
| earshot | ouvir e conferir áudio | instalação de 1 linha em `earshot/SKILL.md` (~1 min + 1,1 GB de modelos) |
| Credencial "Gemini" do ambiente | narração (`tts_align.py`), imagens, `/watch` | configurar em Ambiente → Credenciais (site `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`) |
| Login da HeyGen | música do catálogo (cota gratuita) | `npx hyperframes auth login --device` no começo da sessão; mande o link ao Jhony aprovar |
| Fotos do Jhony | tela final, capas com foto | repositório privado `jonatascne-droid/Mi-auto-trading`, pasta `aivacs/fotos/` (`add_repo`, clonar, `AIVACS_FOTOS`) |
| Conector Metricool | agendar Instagram e Facebook | reconectar em claude.ai → Configurações → Conectores |

## Regras da casa

- Identidade da AIVACS em `aivacs-estudio/references/identidade.md`; para cliente, a marca dele.
- Narração e textos em espanhol da Espanha; CTA só para o WhatsApp +34 603 82 96 57.
- Antes de entregar: `npx hyperframes check` sem erro, folha de contato revisada, `mogcheck.py` em PASS.
- Script, exemplo ou lição nova que sirva de novo vai para `.claude/skills/aivacs-estudio/` (nunca só no scratchpad) e entra no `main` por PR.
