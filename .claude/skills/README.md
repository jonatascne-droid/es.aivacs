# Skills do projeto

Carregadas automaticamente pelo Claude Code em toda sessão aberta neste repositório (o que está no `main`). As de terceiros foram revisadas antes de entrar; para atualizar uma, substitua a pasta pela versão nova do repositório de origem (revise antes).

**Descrições curtas:** a lista de skills (nome + descrição) vai no contexto de toda sessão e, se passar do limite, as últimas aparecem sem descrição. Em 25/11/2026 as descrições de 79 skills foram reescritas para até ~380 caracteres (de ~60 mil para ~31 mil no total), mantendo as frases que acionam cada uma; o corpo das skills não mudou. Ao atualizar uma skill de terceiros, encurte a descrição de novo. Os plugins da conta que repetem ou não usamos (`marketing-skills`, que duplica as 50 de marketing daqui, `engineering`, `product-management`, `cowork-plugin-management`, `auth0`, `postiz`) estão desligados só neste repositório em `.claude/settings.json` (`enabledPlugins`); para religar um, troque `false` por `true`. O `modern-web-guidance` vem direto do marketplace oficial do Chrome (`GoogleChrome/modern-web-guidance`, declarado em `extraKnownMarketplaces`), porque a cópia que vinha pela conta ficou para trás (0.0.194 contra 1.0.5 em 16/12/2026, aviso da sessão Confortia); a cópia da conta está desligada.

## Grupos

Diga "use as skills do grupo X" e o Claude carrega o roteiro do grupo: o que usar em cada situação, o que precisa estar conectado e as regras da casa.

| Grupo | Skill | Reúne |
|---|---|---|
| Vídeos | `grupo-videos` | `aivacs-estudio`, `voz-clonada`, `efeitos-video`, `ffmpeg-skill`, `hyperframes` e família, `media-use`, `gsap`, `short-form-edit`, `cut-silences`, `cut-mistakes`, `edit-video`, `motion-showreel`, `copy-video-style`, `motion-library`, `reverse-any-video`, `style-sampling`, `watch`, `legenda`, `video`, as 11 de animação (`graph`, `map-route`...), `sfx-kit`, `earshot`, `roteiro`, `radar-de-nicho` |
| Instagram e Facebook | `grupo-instagram` | `insta`, `watch`, `perfil`, `carrossel`, `legenda`, `comentarios`, `content-strategy`, `social`, `radar-de-nicho`, `roteiro`, conector Metricool |
| ADS | `grupo-ads` | `ads`, `ad-creative`, `ab-testing`, `analytics`, `attribution`, `cro`, `offers`, conectores Meta Ads e Google Ads (com o roteiro "Espiar concorrentes" na Biblioteca de Anúncios) |
| Documentos | `grupo-documentos` | `anthropic-skills:pdf`, `docx`, `pptx`, `xlsx`, `google-workspace`, Claude Docs, `canvas-design` |
| Design | `grupo-design` | `frontend-design`, `ui-ux-pro-max`, `estilo-por-nicho`, `impeccable`, `animate` e família, `image`, plugin `design` |
| Site e SEO | `grupo-site` | `seo-cliente`, `threejs`, `seo-audit`, `ai-seo`, `seo-local`, `schema`, `site-architecture`, `cro`, `analytics`, `clone-website`, `untangle-codebase`, conectores Lovable e Supabase |
| Estratégia | `grupo-estrategia` | `marketing-plan`, `product-marketing`, `offers`, `pricing`, `emails`, `prospecting`, `llm-council`, `radar-de-nicho` e as demais de marketing e vendas |

`python3 .claude/skills/aivacs-estudio/scripts/verificar.py <grupo>` confere o que a sessão tem (ffmpeg, Chromium, Gemini, HeyGen, Google Ads...) e diz como corrigir o que faltar.

## Kit da agência

| Skill | Origem | Como usar |
|---|---|---|
| `roteiro` | criada para nós (ideia das skills "hooks", "roteiro" e "voz" de @guilhermemorais.ia, que só saem por DM) | Ganchos que seguram o scroll, auditoria Gancho → Problema → Solução → Prova → CTA e perfil de voz da pessoa. A voz da AIVACS está em `roteiro/vozes/aivacs.md` (rascunho para completar com textos do Jhony); a voz de cliente fica no repositório privado, em `aivacs/vozes/`. |
| `radar-de-nicho` | criada para nós (ideia do "Viral Brand Analyst" de @gabrieltomaz.ia, que só sai por DM) | Acha os vídeos do YouTube e do TikTok que passaram muito da média do próprio canal (`scripts/radar.py`, yt-dlp, sem chave), assiste os campeões e devolve padrões e ideias de vídeo. Instagram só reel a reel, com `insta`. |
| `aivacs-estudio` | criada para nós | Reels em motion com narração em espanhol (Gemini TTS), montagem em HyperFrames, revisão automática com os critérios do motionmaxxing, capas, carrosséis, fotos recortadas com contorno branco, identidade e lições. Os quatro Reels de terça e quinta e as capas estão em `examples/`. |


Este repositório também tem as skills de marketing que já estavam aqui (`copywriting`, `seo-audit`, `ads`, `ad-creative`, `social`, `launch` e as demais), além de `frontend-design`, `ui-ux-pro-max` e `canvas-design`. Elas não foram alteradas e não estão listadas abaixo.

## Design de interface

| Skill | Origem | Como usar |
|---|---|---|
| `estilo-por-nicho` | criada para nós (Reels de @sergeimonkey, @tuwebconalegria e @leroysamuel_, 27/12/2026) sobre os dados da `ui-ux-pro-max` | Nicho do cliente → 2 ou 3 opções de estilo, paleta 60-30-10 com hex e fontes, com o que evitar; `scripts/contraste.py` confere o contraste (WCAG) |
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) @ cf3d2fa (Apache 2.0) | `/impeccable [comando] [alvo]`: 23 comandos de design (`polish`, `typeset`, `layout`, `bolder`, `quieter`, `audit`, `critique`…). O hook de detecção automática dele **não** vem ativado (`/impeccable hooks on` liga). |
| `animate` · `improve-animations` · `review-animations` · `emil-design-eng` · `find-animation-opportunities` · `mobile-native` · `break-ui` | [emilkowalski/skills](https://github.com/emilkowalski/skills) @ e8a175d (MIT) | Animações com movimento e tempo certos, auditoria de animações, polimento de UI, app web com cara de nativo no celular e teste de UI com dados extremos. `review-animations` só roda quando chamada. |

## Site e SEO

| Skill | Origem | Como usar |
|---|---|---|
| `threejs` | os 18 guias de [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) @ 9dd1234 (MIT) como `references/` | Three.js atual (r188) para sites com 3D, vídeo 3D em código e o projeto de imobiliárias; uma skill só com um roteador, para não pesar a lista |
| `seo-cliente` | criada para nós (Reel de @tiagohenriqueon, 27/12/2026: 10 ferramentas grátis de SEO) | Passo a passo de SEO do cliente. `scripts/varrer.py` faz o papel do Screaming Frog, `scripts/perguntas.py` o do Answer the Public (autocompletar do Google) e `scripts/velocidade.js` o do PageSpeed (Lighthouse local; Playwright quando o servidor recusa) |
| `clone-website` | [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) @ 5426e0e (MIT) | `/clone-website <url>`: mapeia, inspeciona no desktop e no celular, reconstrói e compara até bater. Ajuste local: escolher o destino (HTML estático, Next.js com o template original ou Lovable) e dois scripts nossos, `capturar.js` (prints da página inteira + inventário de fontes, imagens e seções) e `comparar.py` (original e clone lado a lado). Só para sites que o cliente tem direito de copiar. |
| `seo-local` | criada para nós, com 11 skills de [garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills) @ c3b7a25 (MIT) como `references/` | Por que o negócio não aparece no mapa e no resumo de IA do Google: auditoria em 8 frentes (ficha, avaliações, páginas de serviço, perguntas, schema, citações, concorrentes, busca com IA) e adaptação para a Espanha (diretórios espanhóis, regras de avaliações). Ficaram de fora as skills que dependem de ferramentas pagas (LocalSEOData, Local Falcon, BrightLocal, DataForSEO, Semrush...). |
| `untangle-codebase` · `prune-tests` | [caldoai/skills](https://github.com/caldoai/skills) @ d5b68da (MIT) | Só quando chamadas: refatoração completa de um código bagunçado (lista os acoplamentos escondidos, registra as decisões e arruma) e limpeza de testes que não protegem nada. `prune-tests` ganhou `disable-model-invocation` aqui. |

## LinkedIn

| Skill | Origem | Como usar |
|---|---|---|
| `linkedin` | as 11 skills de [avi691/linkedin-agent-skill](https://github.com/avi691/linkedin-agent-skill) @ e4ec4fb (MIT), juntas numa só (`li-post`, `li-carousel`, `li-repurpose`, `li-plan`, `li-comment`, `li-reply`, `li-dm`, `li-inbox`, `li-profile`, `li-audit`, `li-human`) | Posts, carrosséis, comentários, DMs, plano, auditoria de perfil e limpeza de texto com cara de IA. Não posta sozinho (automatizar o LinkedIn bloqueia a conta). Ajustes: voz, log e plano nos repositórios privados em vez de `~/.claude`, espanhol da Espanha e CTA do WhatsApp. |

## Decisões e opinião sincera

| Skill | Origem | Como usar |
|---|---|---|
| `llm-council` | [tenfoldmarc/llm-council-skill](https://github.com/tenfoldmarc/llm-council-skill) @ 0dc0327 (MIT, segundo o README) | "council this", "pressure-test this", "coloca isso no conselho": 5 conselheiros (Contrário, Primeiros Princípios, Expansionista, Outsider, Executor) avaliam a ideia, revisam uns aos outros às cegas e um presidente dá o veredito. |

## Conteúdo para Instagram

| Skill | Origem | Como usar |
|---|---|---|
| `reel` · `carrossel` · `legenda` · `perfil` · `comentarios` | [andreoliveiras/skills-de-conteudo](https://github.com/andreoliveiras/skills-de-conteudo) @ 95b05ae (MIT) | Reel renderizado (Remotion; narração opcional com `ELEVENLABS_API_KEY`), carrossel 1080×1350 em PNG, legenda, auditoria de perfil e respostas a comentários. Não postam sozinhas. O Remotion exige licença paga para empresas com mais de 3 pessoas. |

## Vídeo

| Skill | Origem | Como usar |
|---|---|---|
| `ffmpeg-skill` | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) @ 460e629 (MIT), programa fixado em `ffmpeg-skill@5.5.2` | Consertos rápidos em um comando que confere o próprio resultado: vertical seguindo o rosto, ruído, volume, cortes, legenda, GIF, miniatura. Ajustes locais: descrição mais curta e versão fixa |
| `efeitos-video` | criada para nós (Reels de @guivilas.ia e @victorbianchini.ia, 27/12/2026; a skill original só sai por DM) | Glass Widgets, Orbit, Spotlight, Todo, Timeline, Match Cut e toggles sobre a pessoa falando, com o recorte do `remove-background`; `modelos/tres-efeitos.html` testado e `scripts/tempos.py` para cravar na palavra |
| `hyperframes` · `hyperframes-cli` · `hyperframes-registry` · `media-use` · `slideshow` · `reverse-any-video` · `style-sampling` · `remotion-to-hyperframes` · `figma` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) @ 0f6ed7d (Apache 2.0) | `hyperframes` é a porta de entrada para qualquer vídeo (lançamento, explicativo, vertical, música, 3D, legendas): as antigas `hyperframes-core/-animation/-audio/-creative/-keyframes/-studio`, `general-video`, `faceless-explainer`, `motion-graphics`, `product-launch-video`, `embedded-captions` e `talking-head-recut` viraram referências dentro dela. Novas: recriar um vídeo de referência, episódio num estilo pronto, portar Remotion/Lottie e trazer Figma. A telemetria fica desligada em `.claude/settings.json`. |
| `copy-video-style` | [jasonc00person/claude-copy-style](https://github.com/jasonc00person/claude-copy-style) @ 82e9a04 (MIT) | «Copia esse estilo»: estuda o vídeo de referência, escreve o cartão de estilo (`style-card.md`) e faz um exemplo original de até 20 s em HyperFrames. Do Instagram, o download costuma ser bloqueado: peça o arquivo ao Jhony. `kit/style.mjs` roda só ffmpeg, yt-dlp e npx. |
| `motion-library` | [ronkenx9/motion-library-skill](https://github.com/ronkenx9/motion-library-skill) @ 20056ff (MIT, v3.0) | Biblioteca de 69 filmes de marca decompostos por movimento: estudar uma referência de motion e inventar movimentos e storyboards originais. Scripts locais (ffmpeg, numpy); o `onboard.sh` só sugere instalar ferramentas, não instala. Blender é opcional e não está na nuvem. |
| `short-form-edit` · `cut-silences` · `cut-mistakes` · `edit-video` · `motion-showreel` · `gsap` | [nateherkai/herk-edit-kit](https://github.com/nateherkai/herk-edit-kit) @ 10511e5 (MIT; os materiais da marca AIS do repositório não vieram) | Editar gravações: Reel/Short com gancho e payoff, tirar pausas e erros (com revisão antes de cortar), vídeo longo, showreel de marca no ritmo da música e referência de GSAP. A transcrição usa `aivacs-estudio/scripts/transcribe.py` (Whisper local, sem chave) no lugar do ElevenLabs. `kie.mjs` e `sfx.mjs` do showreel só funcionam com chaves pagas da Kie.ai e ElevenLabs. |
| `graph` · `map-route` · `breakdown` · `minimalistic-graphics` · `dan-koe` · `kurzgesagt` · `low-poly` · `minecraft` · `stick-figure` · `zach-d-films` · `zach-3d-films` | [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) @ 86f7010 (MIT) | Animações para Reels sem gravação, em HyperFrames + GSAP + three.js: gráfico que se desenha, rota em mapa 3D, aparelho desmontado, linhas minimalistas, explicativos com bonecos de palito ou 3D cartoon. O kit compartilhado está em `.claude/kit/` (`bash .claude/kit/setup.sh`). Ajustes locais: usa o Playwright da sessão e o HyperFrames atual (o 0.8.34 fixado não instala mais), números e cartões em espanhol (`graph` e `map-route`), e `kit/palavras_es.py` para marcar as palavras de uma narração em espanhol (o original só entende inglês). Testados aqui: `graph` (45 s) e `map-route` (1 min 50 s). `stick-figure` só foi testada pelo autor, em inglês. |
| `hypit` | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) @ 11ddf34 (Apache 2.0 modificada: uso livre na agência, inclusive para clientes; não pode ser revendido como serviço) | Recria a estrutura de um vídeo viral (legendas, cortes, imagens de apoio, efeitos) num projeto editável e gera variações em lote, bom para criativos de anúncio. Executável `npm install -g @hypit/hypit@0.3.8`; render com o Chrome da sessão (`chromePath`). Modelos de geração pagos só com o ok do Jhony. Render completo ainda não testado na nuvem. |
| `voz-clonada` | criada para nós, com o [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) @ ab55923 (MIT) | Narração em espanhol com voz clonada de 10 a 20 s de áudio, no processador da sessão (sem chave, sem cota, nada no computador do Jhony; ~3 min para um Reel de 35 s). `instalar.sh` cria o ambiente em `~/.cache/voz-clonada`; `narrar.py --projeto` gera o `full.wav` que o `tts_align.py --reuse` corta por fala. Amostras de voz só no repositório privado (`aivacs/vozes/`); voz de cliente só com autorização por escrito. |
| `sfx-kit` | [wyzowl/sfx-kit](https://github.com/wyzowl/sfx-kit) @ 92780e7 (CC0) | 320 efeitos sonoros com ponto de sincronia e volume sob narração. Só o catálogo fica aqui; `scripts/sfx.py` baixa os .wav usados. `scripts/openverse.py` (nosso) busca sons reais de licença aberta no Openverse. |
| `earshot` | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) @ 4ac3d2a (MIT) | Dá ouvidos ao Claude: descreve um som, escolhe entre candidatos, acha o melhor trecho e critica a mixagem de um vídeo (`earshot critique`). Instalação de uma linha, fixada no commit, em `earshot/SKILL.md` (~1 min + 1,1 GB de modelos, só CPU). O comando `llm` (manda áudio para o Gemini) não é usado. |
| `watch` | [bradautomates/claude-video](https://github.com/bradautomates/claude-video) @ 03ceb42 (MIT; ajustes locais: `gemini.py` usa a chave injetada pelo proxy; `watch.py` tenta outros modelos do Gemini quando um está sobrecarregado (`WATCH_GEMINI_FALLBACK_MODELS`), cai sozinho para os quadros locais se todos falharem e monta uma folha de quadros para ler numa imagem só) | `/watch <link ou arquivo> [pergunta]`: assiste vídeos de Instagram, YouTube, TikTok etc. |
| `insta` | criada para nós | Mande o link de um reel/post do Instagram (ou `/insta <link>`): legenda, autor, métricas e conteúdo do vídeo, com leitura de marketing. |

## Produtividade

| Skill | Origem | Como usar |
|---|---|---|
| `handoff` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) @ d81f3a1 (MIT) | `/handoff [foco da próxima sessão]`: resume a conversa para continuar numa sessão nova. |

## Avaliados e não incluídos

- [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) (MIT): auditoria de contas de anúncios em 12 plataformas, só leitura, com saída em JSON. Serve para contas com histórico; para campanha nova virou o roteiro `grupo-ads/references/meta-servicos-locais.md`. Instalar quando um cliente tiver 30+ dias de dados.
- BlitzMetrics "Meta Ad Agent": artigo sem código público; a ideia (custo por contato qualificado e devolver vendas ao Meta) entrou no mesmo roteiro.
- [openfilm/openfilm](https://github.com/openfilm/openfilm) (MIT): outro motor de vídeo em HTML com um editor visual no navegador. Faz o mesmo que o HyperFrames; o editor roda no computador local, não na sessão na nuvem. Vale rever se quisermos ajustar vídeos à mão.
- [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) (AGPL-3.0): sistema enorme de produção com IA, focado em gerar cenas com modelos pagos (Veo, Kling, ElevenLabs). A licença AGPL obrigaria a abrir o que for derivado dele, e o nosso estilo (motion na identidade) já está coberto.
- Do Herk Edit Kit ficaram de fora: a biblioteca de 406 cartões (estilo de outra marca), `video-storytelling` (depende de scripts que não vêm no repositório), `make-a-video`, `short-form-video` e as cópias antigas do HyperFrames.

### Lote de 19/11/2026 (Reels enviados pelo Jhony)

- [shinyobjectz/raea](https://github.com/shinyobjectz/raea) (FSL-1.1): motor de render de vídeo, 3D e jogos em React, com 8 dias de vida e que precisa de placa de vídeo. Repete o HyperFrames; rever em alguns meses.
- [elder-plinius/G0DM0D3](https://github.com/elder-plinius/G0DM0D3) (AGPL): interface de *jailbreak* com vários modelos pela OpenRouter. Viola os termos das empresas de IA; a comparação entre modelos o `llm-council` já faz.
- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) (MIT): agente completo e separado (servidor 24 h, IA paga por uso). Não serve de base para o que temos; só se um dia quisermos um assistente no WhatsApp ou Telegram, como projeto à parte.
- [facebook/astryx](https://github.com/facebook/astryx) (MIT, beta): sistema de design da Meta; exige React 19 + StyleX e não encaixa no HTML estático nem no Lovable.
- [hieunc229/mailflare](https://github.com/hieunc229/mailflare) (AGPL): e-mail com domínio próprio, agenda e drive na Cloudflare. Funciona, mas entrega, backup e segurança do e-mail ficariam por nossa conta; se for testar, com um domínio secundário.
- [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) (MIT): grava o tráfego de um site e gera o cliente da API. Instalar quando surgir o caso (só em sistemas com autorização).
- [RamsesAguirre777/facebook-ads-library-mcp](https://github.com/RamsesAguirre777/facebook-ads-library-mcp) (MIT): lê a Biblioteca de Anúncios pelo navegador, sem conta. Na Espanha o conector Meta Ads já traz os anúncios; útil só para clientes fora da UE.
- [bradautomates/head-of-content](https://github.com/bradautomates/head-of-content) (MIT): pesquisa de conteúdo com Apify e TubeLab (pagos) e Mac; fizemos o `radar-de-nicho` no lugar.
- [ReceitaFederal/calculadora-rtc-regime-regular](https://github.com/ReceitaFederal/calculadora-rtc-regime-regular) (MIT): calculadora oficial da reforma tributária; guardada para um projeto futuro, não é skill.
- Os 9 apps open source do vídeo "9 apps pagos" (Open Higgsfield, Chatterbox, OpenSEO, AppFlowy, Handy, Plane, Cal.com, Chatwoot, Cap) são aplicativos, não skills. Chatwoot e Cal.com podem virar serviço para clientes.
- Só por DM, sem código público: `/search` (@felipetambara.ia), `/ads` (@raphaelmassagardi), `maquina-de-vsl` (@lucasgarciapit), "Viral Brand Analyst" (@gabrieltomaz.ia) e "hooks/roteiro/voz" (@guilhermemorais.ia). `/search` está coberta pelo `seo-local`; `/ads`, pelo conector Meta Ads e pelo roteiro "Espiar concorrentes" do `grupo-ads`; as duas últimas viraram `radar-de-nicho` e `roteiro`. A `maquina-de-vsl` (vídeo com rosto e voz clonados) não tem equivalente: depende de serviço pago de avatar e voz, de autorização por escrito do cliente e, na UE, do aviso de conteúdo gerado por IA.

### Lote de 25/11/2026

- `/search` (@matheusfonseca.ia): a mesma skill do lote anterior, só por DM; coberta pela `seo-local`.
- [meituan-longcat/LongCat-Video](https://github.com/meituan-longcat/LongCat-Video) (MIT), LongCat-Video-Avatar 1.6: foto + áudio viram a pessoa falando, por mais de 10 minutos. Precisa de placa NVIDIA grande (~40 GB); não roda na nuvem nem no Mac. A testar por um serviço hospedado (WaveSpeedAI, Magiclight) antes de virar skill. Com cliente: autorização por escrito e aviso de IA (AI Act).
- [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) (Apache 2.0): mapa do código em grafo. O ganho de "71x" foi medido num conjunto de 52 arquivos e cai em projeto pequeno; instala ganchos que interceptam leitura e busca de arquivos. Só para código grande de cliente, instalado no projeto dele.
- Economia de tokens: [caveman](https://github.com/JuliusBrussee/caveman) (respostas telegráficas; o próprio autor mede ~3% além de "seja conciso"), [RTK](https://github.com/rtk-ai/rtk) (encolhe só saídas de terminal), [context-mode](https://github.com/mksglu/context-mode) (licença Elastic; intercepta todas as ferramentas e pode travar a sessão) e [ccusage](https://github.com/ryoppippi/ccusage) (só mede). No lugar deles: descrições curtas, plugins duplicados desligados e as regras de economia do `CLAUDE.md`.

### Lote de 11/12/2026 (voz)

- [jamiepine/voicebox](https://github.com/jamiepine/voicebox) (MIT): aplicativo de computador que se apresenta como alternativa grátis ao ElevenLabs (9 motores, inclusive Chatterbox e Qwen3-TTS). Provavelmente a "cópia do ElevenLabs" que o Jhony usou antes; ficou de fora porque roda instalado no computador e preferimos tudo na nuvem. A `voz-clonada` usa o mesmo motor (Chatterbox) na sessão.
- [QwenLM/Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) (Apache 2.0): alternativa ao Chatterbox com clonagem e espanhol; fica como plano B.
- [debpalash/VoiceStudio](https://github.com/debpalash/voicestudio) (AGPL): aplicativo completo de clonagem e dublagem; licença com obrigações se oferecido como serviço.
- F5-TTS, XTTS e Fish Speech: os pesos dos modelos não permitem uso comercial.

### Lote de 15/12/2026

- Trazidos: `hypit` e `linkedin` (acima).
- Já tínhamos: Modern Web Guidance (plugin `modern-web-guidance`), as dicas de CLAUDE.md enxuto e modo automático, LongCat Avatar (lote de 25/11).
- [antiwork/gumroad](https://github.com/antiwork/gumroad) (MIT): loja de infoprodutos inteira para hospedar; pesada de manter.
- Muse (Meta) + Claude via Google Drive: publicação e DMs já cobertos por Metricool e Insta-Automation; rever quando estiver oficial na Espanha.
- [microsoft/FreeHand](https://github.com/microsoft/FreeHand), [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm), [iamajmeena/neonclipping](https://github.com/iamajmeena/neonclipping): não precisamos (agente próprio, LLM local, cortes que o `short-form-edit` já faz).

### Lote de 27/12/2026

- Criadas: `seo-cliente`, `estilo-por-nicho` e `efeitos-video` (acima), mais `grupo-site/references/efeitos-web.md` (10 efeitos de site do @talescavalcanti.ia e 10 hacks de página de vendas do @omatheus.augusto).
- O conector do Google Ads está em acesso *Explorer*: o Planejador de Palavras-chave devolve `DEVELOPER_TOKEN_NOT_APPROVED`. Para usar pelo Claude, pedir o acesso *Basic* (grátis) no Centro de API do Google Ads.
- A CDN da Hostinger recusa o Lighthouse (403) no es.aivacs.online; o `velocidade.js` mede pelo Playwright nesse caso.
- [Lupa](https://lupa.art/pricing): no plano grátis só sai imagem com marca d'água; vídeo a partir de US$ 18/mês (~5 vídeos de 5 s). Fica para o projeto 3D, com OK do Jhony.
- [uberdesigner.ai](https://uberdesigner.ai/pricing): a conta grátis é só para uso pessoal; para clientes, US$ 29/mês ou US$ 249/ano. A licença proíbe revender os modelos.
- [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) (MIT): agente que clica na tela, só para Mac com chip Apple e sem assinatura; o Claude desktop já faz isso.
- [public-apis/public-apis](https://github.com/public-apis/public-apis): lista de APIs grátis, guardada como referência para ideias.
- Pagas x grátis (@moneytrendz.ai): só o n8n (instalado em servidor próprio) interessa; OpenCode, Cline, Obsidian e LanguageTool não acrescentam ao que já usamos.
- Ficaram sem análise detalhada por serem carrosséis de imagem (o Instagram não deixa ler sem login): 15 ferramentas de animação (@guilhermemorais.ia), 12 repositórios de edição (@juanbertorello.ia), 15 repositórios de edição (@digitalpractico) e os prompts de motion (@o.bonatti). Com os prints, comparamos item por item.
- A edição do vídeo do Obama (@vibha.in.progress) tem restrição de idade; com o arquivo, `copy-video-style` copia o estilo.
- Carrossel de @juanbertorello.ia (12 repositórios, prints do Jhony): trazidos `ffmpeg-skill` e `threejs` (acima). yt-dlp, Whisper e HyperFrames já usamos. [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) (MIT): testado só em Mac com chip Apple; publicação pelo Zernio. [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) (MIT): longo → vários shorts com nota por trecho e GPU; o `short-form-edit` já tem o modo longo → short. [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) (MIT): repete o HyperFrames. [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) (MIT): comparar `motion-broll` e `sound-effects` com `efeitos-video` e `sfx-kit` quando precisar. mattypark/Motion-graphics-skill: sem licença. LPengYang/MotionClone: pesquisa, sem licença, GPU.
- [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills): 180 repositórios de vídeo para agentes com nota de segurança e um ranking testado. Consultar antes de trazer uma skill de vídeo nova.
- Carrossel da VDM Social ("15 repos" para o Antigravity): nomes genéricos sem dono; a lista real só sai por comentário. As funções já estão cobertas.

### Projeto futuro: 3D, renders e vídeos para construtoras e imobiliárias

Ideia do Jhony (15/12/2026): um software que transforma fotos, vídeos ou projetos dos programas dos arquitetos em modelos 3D animados, renders e vídeos, para vender a construtoras e imobiliárias. Material já visto para começar:
- **Lupa MCP** (`https://mcp.lupa.art/mcp`, pago por créditos): render fotorrealista e vídeo a partir do print de um modelo 3D, dentro do Claude.
- **Do lote de 15/12:** [facebookresearch/map-anything](https://github.com/facebookresearch/map-anything) (fotos/vídeo → cena 3D), [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) (Claude controlando o Blender), Hunyuan3D (foto → modelo 3D; a licença da Tencent costuma excluir a União Europeia, confirmar), UniRig (esqueleto para animar), [Poly Haven](https://polyhaven.com) (texturas e iluminação CC0) e [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) (modelagem 3D leve para agentes, GPL-3.0).
- **Para o vídeo final:** as skills de animação 3D (`map-route`, `breakdown`) e o LongCat Avatar (apresentador falante; precisa de GPU).
- Precisa de placa de vídeo (alugada ou em nuvem) para a maior parte; começar por um protótipo com o Lupa e o Blender MCP.

## Configuração (sessões na nuvem)

O hook `.claude/hooks/session-start.sh` instala `ffmpeg` e `yt-dlp` e configura o `/watch` em cada sessão. Nas configurações do ambiente:

- **Acesso à rede:** liberar `instagram.com`, `cdninstagram.com`, `fbcdn.net` e `generativelanguage.googleapis.com`.
- **Credencial de API "Gemini"** (site `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`): o Gemini assiste ao vídeo inteiro, com áudio. Sem ela, o `/watch` usa quadros + legendas.
- **Segredo `INSTAGRAM_COOKIES_B64`** (opcional, quando o Instagram pedir login): `cookies.txt` de uma conta secundária, em base64.

Nunca cole chaves ou cookies no chat.

## Auditoria de 16/12/2026

Rodamos a auditoria oficial da Anthropic (`/claude-api prompt-audit`) no `CLAUDE.md` e nas skills. Ajustes que ficaram:

- O site é **es.aivacs.online** (o `canonical` do `index.html` e o deploy); o `CLAUDE.md`, o `grupo-site`, a identidade e o `clone-website` foram corrigidos.
- O Google Ads vem do `.mcp.json` deste repositório, não dos conectores da conta.
- `watch` e `insta` (ajuste local sobre o original): com o motor local, começar pela folha de quadros e abrir quadros soltos só para detalhes.
- `canvas-design` (ajuste local sobre o original da Anthropic): sem os avisos em maiúsculas e sem a fala inventada do usuário ("It isn't perfect enough"); ficou a conferência concreta antes de exportar.
- `seo-local`: as frentes da auditoria rápida rodam na conversa principal, sem um subagente por frente.
- `handoff` e `review-animations` só rodam quando o Jhony digita o comando; os grupos agora dizem isso.

Ao atualizar uma dessas skills a partir do original, refaça os ajustes locais.
