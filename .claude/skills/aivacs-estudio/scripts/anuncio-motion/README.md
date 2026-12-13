# Anúncio em motion (9:16) para Meta Ads

Motor leve para spots de 15–30 s: cenas em HTML, voz por cena (Gemini TTS), música original sintetizada e MP4 1080×1920. Nasceu na campanha de inverno de um cliente de caldeiras (dez/2026); o material do cliente fica no repositório privado `aivacs-clientes`.

## Pasta de trabalho

Copie esta pasta para o scratchpad e acrescente:
- `a/`: fontes (`.woff2`), `logo-blanco.svg`, fotos e imagens de produto do cliente. O `spot.html` usa Source Serif 4 + Roboto Flex e as cores em `:root` (troque pelas da marca).
- `spots.json`: um bloco por spot (veja `spots.exemplo.json`). `_brand` = foto, nome e site da tela final; `_fine` = letra pequena que aparece em todas as cenas.

## Cenas (`type`)

`hook` (linhas grandes, `accent` = linhas em destaque), `text`, `boilers` (3 cartões com imagem), `price` (contador; `from` anima de um preço a outro), `list` (`ok: true` = ✓ verde, senão !), `diagram` (esquema animado da caldeira, `step` 1 ou 2), `home` (casa que acende), `stat`, `versus`, `badge`, `models` (linhas com preço), `cta` (foto, botão de WhatsApp, site). Cada cena tem `say`: a fala, com números por extenso.

## Comandos

```bash
python3 build.py            # voz por cena + timing.json (pula as falas já geradas)
node render.js $PWD m1a preview   # 1 quadro por cena em out/prev/ (confira antes)
node render.js $PWD m1a full && ./mix.sh m1a   # out/m1a.mp4
node rstatics.js $PWD       # estáticos: cada <section id> de statics.html vira out/<id>.jpg
```

- O Gemini TTS limita a uns 10 pedidos/min: `tts.py` tenta de novo sozinho (429/500/503) e o `build.py` usa só 2 em paralelo. Conte ~1 min por fala.
- Duração da cena = fala + 0,55 s (mínimo 1,9 s; a final ganha +0,9 s).
- Música: `node buscar_musica.mjs <pasta>` busca 4 faixas por tema no catálogo da HeyGen (precisa de `npx hyperframes auth login --device`; edite as buscas no topo) e `./mix.sh <spot> <faixa.mp3>` mistura. Sem faixa, o `mix.sh` usa `music/synth.py` (112 BPM, original, sem crédito). Use uma faixa diferente por vídeo e confira nos termos da HeyGen se o uso em anúncios pagos está coberto. O `mix.sh` abaixa a música quando há voz e normaliza em −14 LUFS.
- Neve com semente fixa: cada render sai idêntico.

## Lição (dez/2026)

- O `gemini-3.8-flash-tts` às vezes **lê em voz alta a instrução** ("Lee en español…") antes do texto: a fala de "Para un segundo" saiu com 6,6 s. O padrão agora é `gemini-2.5-flash-preview-tts` (variável `TTS_MODEL`). Confira a duração de cada `tts/*.wav`: uma frase curta com mais de 4 s é sinal do problema.
