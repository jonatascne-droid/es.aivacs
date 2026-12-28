# Efeitos de site: referências para projetos novos

Catálogo dos Reels do @talescavalcanti.ia ("10 efeitos de site", 12/2026) e do @omatheus.augusto ("10 hacks para página de vendas", 12/2026). Serve para propor um efeito ao cliente e saber como fazer. Regra da casa: no máximo um efeito "uau" por página. O resto da página tem que ser rápido, legível e funcionar no celular. Todo efeito respeita `prefers-reduced-motion` e não pode piorar o LCP: confira com `seo-cliente/scripts/velocidade.js` antes e depois.

## Os 10 efeitos (com o site de referência)

| # | Efeito | O que acontece | Referência | Como fazemos | Peso |
|---|---|---|---|---|---|
| 1 | Liquid cursor reveal | O cursor "derrete" a foto de cima e revela outra embaixo | landonorris.com (estúdio Offbrand) | Canvas/WebGL com máscara que segue o mouse (shader de ruído); no celular, revela com o dedo ou fica estático | Alto |
| 2 | 3D page flythrough | A câmera voa por uma cena 3D conforme a pessoa rola | Shopify (campanhas) | Three.js + GSAP ScrollTrigger com a câmera presa ao scroll | Alto |
| 3 | Object click momentum | Objetos 3D que a pessoa empurra e que quicam com física | lusion.co | Three.js + física (cannon-es ou rapier) | Alto |
| 4 | Particle disintegration | Imagem ou texto se desfaz em partículas | jhey.dev (demos) | Canvas ou WebGL com partículas amostradas da imagem | Médio |
| 5 | Genie scroll | Seção que "suga" para dentro, como o minimizar do macOS | (demos de CSS) | `clip-path` ou deformação em SVG/WebGL ligada ao scroll | Médio |
| 6 | 3D product flip | O produto gira em 3D conforme o scroll | manayerbamate.com (Synchronized Studio) | Sequência de imagens no canvas (o mais leve) ou modelo GLB com `<model-viewer>` | Médio |
| 7 | Hyperspace tunnel | Túnel de estrelas ou luzes, a pessoa "atravessa" a página | igloo.inc | WebGL (shader de túnel) | Alto |
| 8 | Clip-path reveal | Imagem ou seção que abre por uma forma (círculo, faixa, diagonal) | joshpuckett.me, MetaLab | CSS `clip-path` animado com scroll (`animation-timeline: view()` ou GSAP) | Baixo |
| 9 | Cylinder carousel | Cartões girando num cilindro 3D | outpacestudios.com | CSS 3D (`transform-style: preserve-3d`, `rotateY`) + arrastar | Baixo |
| 10 | Agentic build | A página "se monta sozinha" na frente da pessoa, como se uma IA estivesse construindo | portfólio de Sahir Veerancheri, joelcalifa.com | Sequência de entrada (texto digitando, blocos aparecendo) com GSAP; ótimo para a AIVACS | Baixo |

## Os 10 hacks de página de vendas

1. **Animação ao rolar:** seções entram em fade e sobem 16 a 24 px, com stagger. Use `animation-timeline: view()` ou GSAP ScrollTrigger.
2. **Imagem em 3D:** o produto ou mockup inclina com o mouse (`perspective` + `rotateX/Y`). No celular, fica parado.
3. **Efeito líquido:** botão ou fundo com blob que se deforma (SVG com filtro gooey ou shader). Use em um ponto só.
4. **Card minimalista:** cartão de benefício com ícone, título curto e uma linha. Muito espaço e borda de 1 px.
5. **Scroll diagonal:** faixa de texto ou logos girada 3° a 6° que corre na horizontal (marquee). Pausa com `prefers-reduced-motion`.
6. **Preço em vidro:** a tabela de preço em glassmorphism sobre fundo colorido. É o único vidro da página.
7. **Vídeo expansivo:** o vídeo começa pequeno e cresce até tela cheia com o scroll (`scale` + `border-radius` no ScrollTrigger).
8. **Sobreposição:** elementos que invadem a seção vizinha (foto saindo do card, título por cima da imagem), para dar profundidade.
9. **Efeitos 3D:** um objeto 3D leve (GLB com menos de 1 MB) girando no hero. `<model-viewer>` carrega só quando aparece.
10. (Não deu para ler no Reel.)

A biblioteca de 200 modelos do autor é paga e não foi comprada.

## Por nicho

- **Serviço local com urgência** (caldeiras, encanador): no máximo o hack 1 e o 4. Velocidade e telefone visível valem mais que efeito.
- **Imobiliária, arquitetura, construtora:** efeitos 2 e 6, e o hack 7 (tour em vídeo que expande). É onde o 3D faz sentido; ligar com o futuro produto de renders 3D.
- **Moda, beleza, restaurante:** efeitos 8 e 9, e os hacks 1, 7 e 8.
- **AIVACS e tecnologia:** efeito 10 e um só entre 1, 4 e 7.

Antes de propor, escolha o estilo com `estilo-por-nicho`, implemente com `frontend-design` ou `impeccable` (os efeitos em 3D com a skill `threejs`) e revise a animação com `animate` e `emil-design-eng`.
