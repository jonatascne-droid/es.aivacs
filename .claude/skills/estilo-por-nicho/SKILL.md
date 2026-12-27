---
name: estilo-por-nicho
description: "Sugere o estilo de design, as cores (60-30-10) e as fontes certas para o nicho do cliente (boutique, padaria, clínica, caldeiras...), com 2 ou 3 opções explicadas e o que evitar. Use para 'que estilo usar para', 'identidade para uma boutique', 'paleta do cliente', 'qual design combina com'."
argument-hint: "<nicho do cliente> [público, faixa de preço, cores atuais]"
---

# Estilo por nicho

Responde perguntas como "vou fazer o site de uma boutique: que estilo, cores e fontes?". Junta três fontes:

- `references/nichos.md`: tabela da casa, nicho → estilos, cores, fontes, o que evitar.
- `references/estilos.md`: os 28 estilos legíveis do Reel "29 Design Styles" do @sergeimonkey, mais quatro nossos, como reconhecer cada um e onde funciona.
- `references/cores.md`: a regra 60-30-10 e os trios de cor complementar dos Reels da @tuwebconalegria e do @leroysamuel_.

`E=.claude/skills/estilo-por-nicho` (a partir da raiz do repositório).

## 1. Ficha

Pergunte só o que faltar: nicho e o que vende, público (idade, cidade), faixa de preço (popular, médio, premium), tom (próximo, técnico, divertido, sofisticado), onde vai usar (site, Instagram, identidade completa), logo e cores atuais, 2 concorrentes ou referências que o cliente gosta e que não gosta.

## 2. Candidatos

1. Ache o nicho em `references/nichos.md` (ou o mais parecido) e ajuste pelas linhas de "Ajustes rápidos".
2. Segunda opinião da `ui-ux-pro-max`, com os termos em inglês da tabela:
   ```bash
   python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<termos>" --design-system -p "<Cliente>"
   ```
   Aproveite o que fizer sentido (padrão de landing, efeitos, checklist) e descarte o que não combinar com o nicho.
3. Leia em `references/estilos.md` as linhas dos estilos candidatos para explicar a escolha.

## 3. Entrega: 2 ou 3 opções

Cada opção com:

- **Estilo** (principal + tempero) e **por que** funciona para este público e este preço, em 2 frases.
- **Paleta 60-30-10** com hex, conferida: `python3 $E/scripts/contraste.py "#base" "#apoio" "#acento" --nomes base apoio acento`. Diga a cor do texto no botão.
- **Fontes** do Google Fonts (título + texto).
- **Referências:** 2 ou 3 marcas ou sites reais no mesmo estilo.
- **Evite:** o que deixaria a marca genérica ou fora do nicho.

Ordene da mais segura para a mais ousada e diga qual você recomenda. Para o Jhony mostrar ao cliente, monte um mini-hero de cada opção (título, subtítulo, botão, uma foto ou forma) numa página HTML com as opções lado a lado, tire o print com o Playwright e publique como Artifact; os textos do cliente em espanhol da Espanha.

## 4. Depois da escolha

- Grave a decisão (estilo, hex, fontes, o que evitar) em `clientes/<cliente>/identidade.md` no repositório privado `aivacs-clientes`, para o site, os carrosséis e os Reels saírem iguais.
- Site: `frontend-design` ou `impeccable` com esses tokens; peças: `canvas-design`; marca completa: `grupo-design`.
