# Anúncio em motion (9:16) para Meta Ads

Motor leve para spots de 15–30 s: cenas em HTML, voz por cena (Gemini TTS), música original sintetizada e MP4 1080×1920. Nasceu na campanha de inverno de um cliente de caldeiras (dez/2026); o material do cliente fica no repositório privado `aivacs-clientes`.

## Pasta de trabalho

Copie esta pasta para o scratchpad e acrescente:
- `a/`: fontes (`.woff2`), `logo-blanco.svg`, fotos e imagens de produto do cliente. O `spot.html` usa Source Serif 4 + Roboto Flex e as cores em `:root` (troque pelas da marca).
- `spots.json`: um bloco por spot (veja `spots.exemplo.json`). `_brand` = foto, nome e site da tela final; `_fine` = letra pequena que aparece em todas as cenas.

## Cenas (`type`)

`hook` (linhas grandes, `accent` = linhas em destaque), `text`, `boilers` (3 cartões com imagem), `price` (contador; `from` anima de um preço a outro), `list` (`ok: true` = fundo verde; `icons: ["shower-head", ...]` = ícones Lucide de `../icons/` no lugar de ✓ / !), `diagram` (esquema animado da caldeira, `step` 1 ou 2), `home` (casa que acende), `stat`, `versus`, `badge`, `models` (linhas com preço), `cta` (foto, botão de WhatsApp, site). Cada cena tem `say`: a fala, com números por extenso.

## Comandos

```bash
python3 build.py            # voz por cena + timing.json (pula as falas já geradas)
node render.js $PWD m1a preview   # 1 quadro por cena em out/prev/ (confira antes)
python3 ../../../sfx-kit/scripts/sfx.py baixar impact-heavy-hard impact-heavy-firm impact-medium-firm whoosh-fast-medium pop-large-in pop-small-in money-coin-drop notification-message-in-soft --para sfx
node render.js $PWD m1a full && ./mix.sh m1a [musica.mp3]   # out/m1a.mp4 (sem música: trilha sintetizada)
node rstatics.js $PWD       # estáticos: cada <section id> de statics.html vira out/<id>.jpg
```

- O Gemini TTS limita a uns 10 pedidos/min: `tts.py` tenta de novo sozinho (429/500/503) e o `build.py` usa só 2 em paralelo. Conte ~1 min por fala.
- Duração da cena = fala + 0,55 s (mínimo 1,9 s; a final ganha +0,9 s).
- Música: `music/synth.py <segundos> <saída.wav>` (112 BPM, sem amostras de terceiros, sem crédito). O `mix.sh` abaixa a música quando há voz e normaliza em −14 LUFS.
- Neve com semente fixa: cada render sai idêntico.

## Lição (dez/2026)

- O `gemini-3.8-flash-tts` às vezes **lê em voz alta a instrução** ("Lee en español…") antes do texto: a fala de "Para un segundo" saiu com 6,6 s. O padrão agora é `gemini-2.5-flash-preview-tts` (variável `TTS_MODEL`). Confira a duração de cada `tts/*.wav`: uma frase curta com mais de 4 s é sinal do problema.

## Versão 2 (dez/2026): regras da skill `motion-library` aplicadas

- **Gancho sem fade-in:** a 1ª linha do `hook` já está na tela no quadro 0 e entra com golpe (escala 1,45 → 1 com rebote); as outras caem a cada 0,34 s, com um tremor de câmera de 0,25 s.
- **Golpes com rebote** (`back()` em `spot.html`): selo do `badge` (gira de −7° a −2°), «=» do `versus`, botão do `cta`; o preço dá um pulo ao chegar no valor.
- **Som só nos momentos-chave** (`sfx_track.py`, efeitos CC0 do `sfx-kit`): golpe do gancho, selo, «=», moeda no preço, aviso de mensagem no WhatsApp e «pops» baixinhos nos itens da lista; tom variado ±5 % e uma sala leve no bus de efeitos. O `mix.sh` junta voz, música (com sidechain) e efeitos e normaliza em −14 LUFS / −1,5 dBTP.
- **Ícones concretos** em vez de ✓ e ! nas listas (princípio «metáfora concreta»).
