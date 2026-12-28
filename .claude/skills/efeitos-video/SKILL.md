---
name: efeitos-video
description: "Efeitos sobre vídeo de pessoa falando, em HyperFrames: Glass Widgets, Orbit, Spotlight, checklist (Todo), Timeline, Match Cut e toggles de iPhone, cravados na palavra dita, mais o checklist de motion para tirar a cara de IA. Use para 'põe um efeito', '/effect', 'efeito do Gui Vilas', 'vídeo mais profissional'."
argument-hint: "<vídeo da pessoa falando> [efeitos e em que frase]"
---

# Efeitos de vídeo (pessoa falando)

Os 7 efeitos do Reel do @guivilas.ia (27/12/2026), refeitos por nós em HyperFrames, mais os 12 termos de motion do @victorbianchini.ia como revisão final. A skill dele só é entregue por DM; esta é a nossa versão.

`E=.claude/skills/efeitos-video` e `A=.claude/skills/aivacs-estudio/scripts` (a partir da raiz do repositório). Leia antes `hyperframes` (contrato), `hyperframes/references/overlays.md` e a parte "Text behind the speaker" de `hyperframes/references/captions.md`.

## 1. Preparar

```bash
npx hyperframes init <projeto> --skip-skills --skill=hyperframes
ffmpeg -i bruto.mp4 -vf "scale=1080:1920,fps=30" -c:v libx264 -g 30 -pix_fmt yuv420p -c:a aac <projeto>/assets/fala.mp4
npx hyperframes remove-background <projeto>/assets/fala.mp4 -o <projeto>/assets/recorte.webm
python3 $A/transcribe.py <projeto>/assets/fala.mp4 -o <projeto>/fala.json --language es
python3 $E/scripts/tempos.py <projeto>/fala.json "iluminado" "guion" "publicar"
```

- `-g 30` evita o vídeo congelar quando o HyperFrames pula de quadro.
- O recorte roda no processador a ~2,4 quadros/s: 30 s de vídeo levam ~6 min. Baixa 168 MB na primeira vez.
- `tempos.py` diz o segundo em que cada palavra é dita; o efeito entra nesse segundo ou até 0,2 s antes. O Whisper erra palavras ("ao seu redor" virou "ao cerredor"): procure uma palavra vizinha.

## 2. As camadas (o segredo dos efeitos "atrás da pessoa")

| z-index | Camada | O que vai aqui |
|---|---|---|
| 1 | `fala.mp4` | O vídeo original (com o som: `data-has-audio="true"`) |
| 2 | Atrás da pessoa | Escurecimento do Spotlight, metade de trás da órbita, cartões que passam atrás |
| 3 | `recorte.webm` | A pessoa recortada, exatamente por cima do vídeo, `muted` e com `data-layout-allow-occlusion` |
| 4+ | Na frente | Cartões, checklist, toggles, timeline, legenda |

O recorte é idêntico ao vídeo, então ninguém percebe que ele está lá; ele só aparece quando há algo entre os dois. Zoom ou tremida: aplique no vídeo e no recorte juntos, num mesmo wrapper.

`modelos/tres-efeitos.html` é um `index.html` 1080x1920 testado (check sem erros, render conferido) com Spotlight, Orbit e Todo em sequência. Copie para o projeto, troque textos, cores, tempos e imagens. Para entregar, passe cada efeito para a sua própria sub-composição em `compositions/` (o `check` avisa `nested_structure_needs_subcomposition` até isso).

## 3. Os 7 efeitos

| Efeito | Quando usar na fala | Como fazemos | Cuidados |
|---|---|---|---|
| **Glass Widgets** | Apresentação, números, "olha o que dá para fazer" | 2 a 4 cartões de vidro (nome, um número grande, barra de progresso, selo "4K") em volta da pessoa; uns na camada 2, outros na 4. Vidro: `background: rgba(15,16,22,.62); backdrop-filter: blur(36px); border: 2px solid rgba(255,255,255,.18)`. Entram com stagger de 0,08 s e flutuam ±8 px (seno de um proxy do GSAP) | Os blocos `liquid-glass-*` do registry exigem WebGPU e não renderizam aqui; use o CSS. Fundo claro: escureça atrás do vidro (`overlays.md`) |
| **Orbit** | "Tudo ao seu redor", lista de serviços, portfólio | Cartões ou miniaturas numa elipse em volta da cabeça (modelo). O z-index de cada um troca entre 2 e 5 conforme `sin(ângulo)`: passa atrás do cabelo e na frente do rosto. Escala 0,86 a 1 | Centro na linha da testa; `rx` até ~380 px em 1080 de largura, senão sai da área segura. Texto ≥ 28 px já na escala menor |
| **Spotlight** | Frase de impacto, revelação, "você em destaque" | Gradiente radial escuro na camada 2, com um halo quente atrás da cabeça; o recorte por cima fica aceso (modelo). Entra em 0,6 s, sai em 0,35 s | Use 1 ou 2 vezes por vídeo. Junte com um push-in leve (1 → 1,06) no wrapper |
| **Todo** (checklist) | Passos, "o que você precisa", lista de entregas | Cartão de vidro com 3 a 5 itens; cada caixa enche e o ✓ se desenha (SVG com `stroke-dashoffset`) no segundo em que o item é dito (modelo) | Um som curto por item (`sfx-kit`: click ou pop). Até 5 itens, ≥ 34 px |
| **Timeline** | Falar de edição, de processo, "do gancho ao CTA" | Faixa de linha do tempo de editor: régua, 2 ou 3 trilhas com blocos coloridos rotulados ("Gancho", "Prova", "CTA") e um playhead com brilho (`box-shadow`) andando pela faixa em função do tempo | Acima dos 20% de baixo da tela (legenda e descrição do Reels). Brilho com `box-shadow`, nunca `filter` |
| **Match Cut** | "Todo mundo está falando de X", prova social, notícia | 6 a 10 páginas em tela cheia trocadas a cada 3 ou 4 quadros (0,1 a 0,13 s); a palavra-chave fica exatamente no mesmo lugar e tamanho em todas; a última segura 0,6 s e volta para a pessoa | Páginas feitas por nós em HTML ou do próprio cliente. Print de veículo real só como referência interna, nunca em anúncio. Um tick por corte |
| **Toggles de iPhone** | "Ativa isso, ativa aquilo", benefícios, configurações | Linha de 2 a 4 interruptores estilo iOS abaixo do rosto, cada um com rótulo; a bolinha desliza em 0,25 s (`back.out`) e o fundo vai de cinza a verde quando o item é dito | Abaixo do queixo e acima dos 20% de baixo. Click curto em cada um |

## 4. Revisão "sem cara de IA" (12 termos do @victorbianchini.ia)

Passe por todos antes de renderizar. O detalhe técnico de cada um está em `hyperframes/references/motion.md`.

1. **Easing:** nada linear, exceto rotação contínua e playhead. Entradas `power3.out` ou `expo.out` (0,4 a 0,7 s); saídas mais curtas, `power2.in`.
2. **Motion blur:** movimento rápido leva blur (`data-motion-blur="on"` na raiz ou blur no próprio ease).
3. **Pullback:** abrir o enquadramento para revelar contexto (zoom out do wrapper vídeo + recorte).
4. **Parallax:** camadas em velocidades diferentes, como 0,35x o fundo, 0,70x o meio e 1,25x a frente.
5. **Match cut:** passar de uma cena para outra mantendo forma ou palavra no mesmo lugar.
6. **Track matte:** texto ou imagem que aparece só dentro de outra forma (ou atrás da pessoa, com o recorte).
7. **Wipe:** troca de cena por uma forma que varre a tela (`clip-path`).
8. **Glitch:** só 2 a 4 quadros e só em marca de tecnologia; nunca como transição padrão.
9. **Mask reveal:** revelar texto ou imagem com máscara (`clip-path` num wrapper interno).
10. **Split text:** palavra por palavra ou letra por letra, com stagger de 0,03 a 0,06 s.
11. **Grain:** granulado leve por `npx hyperframes media-treatment` (`media-use`), nunca filtro CSS.
12. **Glow e SFX:** brilho no que importa e um som em cada ação visível (`sfx-kit`, `earshot` para conferir).

Mais: no máximo um efeito "grande" a cada 6 a 8 s; o resto é legenda e corte. Cores, fontes e tom do efeito seguem a identidade do cliente (`estilo-por-nicho`, `clientes/<cliente>/identidade.md` no `aivacs-clientes`).

## 5. Conferir e entregar

1. `npx hyperframes check --json`: zero erros; leia cada aviso (área segura, texto pequeno, contraste).
2. `npx hyperframes snapshot --at <segundos de cada efeito>`: veja se o que passa atrás da pessoa está mesmo atrás (cabelo cobrindo o cartão) e se nada cobre a boca por mais de um instante.
3. `npx hyperframes render -o final.mp4`, depois `python3 $A/mogcheck.py final.mp4 <pasta>` e `earshot` para o som.
4. Vídeo de cliente só com autorização dele. Gravações e recortes ficam fora deste repositório público (scratchpad ou `aivacs-clientes`).
