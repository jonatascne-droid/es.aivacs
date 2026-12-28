---
name: threejs
description: "Three.js atual (r188, React Three Fiber 9.8, drei 10.7) para cenas 3D no navegador: começo do projeto, materiais, luz, texturas, modelos glTF, animação, física, shaders, pós-processamento, interação, desempenho, WebXR e exportar. Use para site com 3D, produto girando, tour 3D, efeito WebGL ou vídeo 3D em código."
---

# Three.js

Os 18 guias de [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) @ 9dd1234 (MIT, `LICENSE` ao lado), juntados numa skill só para não pesar a lista de skills. Eles corrigem o que o Claude lembra de versões antigas do three.js (por exemplo, `RGBELoader` virou `HDRLoader` e `Clock` deu lugar a `Timer`). Versões-alvo: `three@0.188`, React Three Fiber 9.8 com drei 10.7, gltf-transform 4.5.

Leia `references/threejs-fundamentals.md` primeiro em qualquer cena nova; depois só o guia do assunto. Quando um guia cita outro pelo nome (`threejs-loaders`), é o arquivo `references/threejs-loaders.md`.

| Assunto | Guia (`references/`) |
|---|---|
| Começar: versão, imports, cena, câmera, renderer, loop, redimensionar | `threejs-fundamentals.md` |
| Formas, texto 3D, instancing, pontos e linhas | `threejs-geometry.md` |
| Materiais (PBR, toon, vidro, linhas) | `threejs-materials.md` |
| Texturas, espaço de cor, render targets | `threejs-textures.md` |
| Luzes, sombras, HDR de ambiente | `threejs-lighting.md` |
| Carregar glTF/GLB (Draco, meshopt, KTX2), HDR | `threejs-loaders.md` |
| Deixar modelos leves (gltf-transform) | `threejs-asset-pipeline.md` |
| Animação por keyframe, esqueleto, morph | `threejs-animation.md` |
| Clique, arrastar, controles de câmera | `threejs-interaction.md` |
| Física com Rapier (objetos que quicam e empurram) | `threejs-physics.md` |
| Shaders GLSL e TSL | `threejs-shaders.md` |
| Bloom, profundidade de campo, AO | `threejs-postprocessing.md` |
| Rótulos e HTML dentro da cena | `threejs-labels.md` |
| Som 3D | `threejs-audio.md` |
| Desempenho (draw calls, LOD, memória) | `threejs-performance.md` |
| React Three Fiber e drei | `threejs-react-three-fiber.md` |
| VR e AR (WebXR) | `threejs-webxr.md` |
| Salvar GLB, STL, USDZ, prints | `threejs-exporters.md` |

## Onde usamos

- **Sites de clientes:** os efeitos 2, 3, 6 e 7 de `grupo-site/references/efeitos-web.md` (voo 3D com o scroll, objetos com física, produto girando, túnel). Modelo leve (até ~1 MB com `threejs-asset-pipeline`), carregado só quando aparece na tela, imagem estática no lugar quando há `prefers-reduced-motion`, e LCP conferido com `seo-cliente/scripts/velocidade.js`. No celular, menos luzes e sem sombras pesadas (`threejs-performance`).
- **Vídeo em código:** `zach-d-films` e as composições 3D do HyperFrames (`hyperframes/references/types/3d.md`). Ali cada quadro é desenhado a partir do tempo da timeline, no ouvinte `hf-seek` (`hyperframes/references/runtimes.md`), nunca de `Timer` ou `requestAnimationFrame`, como os guias fazem para sites.
- **Projeto 3D para imobiliárias** (README, "Projeto futuro"): carregar o modelo do arquiteto em glTF, luz de ambiente HDR e passeio de câmera.
