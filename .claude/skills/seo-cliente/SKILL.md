---
name: seo-cliente
description: "Passo a passo de SEO para o site de um cliente com 10 ferramentas grátis: Search Console, palavras-chave, Trends, perguntas, varredura de erros, velocidade, schema, Yoast e Perfil da Empresa. Use para 'subir o site no Google', 'SEO do cliente', 'por que o site não aparece', 'relatório de SEO'."
argument-hint: "<site do cliente> [cidade] [serviço principal]"
---

# SEO do cliente, passo a passo

Rotina da casa para pôr o site de um cliente na frente no Google, montada a partir das 10 ferramentas grátis do Reel do @tiagohenriqueon (27/12/2026). Onde dá, a ferramenta roda aqui na sessão; onde não dá, diga ao Jhony exatamente o que pedir ao cliente ou o que exportar.

`S=.claude/skills/seo-cliente/scripts` (a partir da raiz do repositório). Trabalhe numa pasta do scratchpad, `$W/seo/<cliente>`; o que for do cliente (relatório final, dados do Search Console) vai para o repositório privado `aivacs-clientes`, em `clientes/<cliente>/seo/`.

## 0. Ficha (pergunte só o que faltar)

Domínio, cidade ou área atendida, 3 a 5 serviços que mais dão dinheiro, 2 ou 3 concorrentes que aparecem na frente, onde o site é feito (WordPress, Lovable, HTML nosso, Wix…), se o cliente tem Search Console e Perfil da Empresa no Google e quem tem acesso.

## 1. As 10 ferramentas

| # | Ferramenta | Para quê | Como fazemos |
|---|---|---|---|
| 1 | **Google Search Console** | O que já traz visita: buscas, cliques, posição, páginas fora do índice | O cliente adiciona a conta Google do Jhony como usuário (Configurações → Usuários) ou exporta Desempenho → Exportar → CSV dos últimos 3 meses. Sem a conta, crie e verifique pelo DNS ou pela tag no `<head>`. |
| 2 | **Planejador de Palavras-chave** | Quantas pessoas buscam cada termo, por mês | O conector Google Ads está em acesso *Explorer*, que não libera o Planejador (erro `DEVELOPER_TOKEN_NOT_APPROVED`). Enquanto o Jhony não pedir o acesso *Basic* (grátis, Google Ads → Ferramentas → Centro de API), ele abre o Planejador na interface, cola os termos do passo 4 e baixa o CSV. Com o *Basic*: `google_ads_generate_keyword_ideas` com `geoTargetIds` da cidade (`google_ads_suggest_geo_targets`; Espanha `2724`) e `languageId` `1003` (espanhol), numa conta de cliente, não na MCC. |
| 3 | **Google Trends** | Se o termo está subindo e em que meses pesa | trends.google.es, Espanha, 5 anos. Com o CSV do Planejador, os volumes mês a mês já mostram a sazonalidade (aquecimento e caldeiras sobem de outubro a janeiro). |
| 4 | **Answer the Public** | As perguntas que as pessoas fazem | `python3 $S/perguntas.py "<serviço>" --cidade <Cidade> --out $W/seo/<cliente>` (autocompletar do Google, sem limite diário; `--letras` para mais ideias). Vira FAQ, títulos de blog e seções da página de serviço. |
| 5 | **Ubersuggest** | Termo fácil de ganhar | Grátis só 3 buscas por dia: use para os 3 termos principais. Fora isso, olhe quem está no top 5 do termo: diretórios (Habitissimo, Páginas Amarillas) e sites pequenos = dá para passar; marcas grandes e portais = escolha uma variação mais longa (serviço + bairro, serviço + problema). |
| 6 | **Screaming Frog** | Erros do site | `python3 $S/varrer.py <site> --max 300 --out $W/seo/<cliente>` → `varredura.md` por prioridade: links quebrados, noindex, títulos e descrições faltando ou repetidos, H1, canonical, http/https e www, sitemap, robots, imagens sem alt ou sem tamanho, schema com erro, páginas com pouco texto. |
| 7 | **PageSpeed Insights** | Se abre rápido no celular | `node $S/velocidade.js <url> --out $W/seo/<cliente>` na home e nas 2 ou 3 páginas de serviço principais. Roda o Lighthouse aqui; se o servidor recusar (a CDN da Hostinger devolve 403), mede com o Playwright, sem nota, só as métricas. Meta: LCP ≤ 2,5 s, CLS ≤ 0,1. |
| 8 | **Teste de pesquisa aprimorada** | Se o Google entende a página (schema) | A varredura lista os tipos de schema e os JSON-LD quebrados; a skill `schema` escreve o que falta (LocalBusiness ou o tipo do negócio, Service, FAQPage, BreadcrumbList). Depois, confira 1 ou 2 páginas em search.google.com/test/rich-results. |
| 9 | **Yoast** | Ajustar título, descrição e sitemap página por página | Só em WordPress: Yoast ou Rank Math. Em HTML nosso ou Lovable, fazemos à mão: `<title>`, meta description, canonical, `sitemap.xml`, `robots.txt` e Open Graph, conferidos de novo pela varredura. |
| 10 | **Perfil da Empresa no Google** | Aparecer nas buscas da cidade e no mapa | Skill `seo-local` (categorias, serviços, fotos, avaliações, publicações, NAP igual em todo lugar). |

## 2. Diagnóstico

Junte tudo num plano só, ordenado por impacto ÷ esforço:

1. **Bloqueios** (o Google não consegue ver): noindex errado, robots, páginas fora do índice no Search Console, versões do domínio sem redirecionamento.
2. **Quase lá**: buscas do Search Console em posição 4 a 20 com muitas impressões. Melhorar a página que já aparece (título com o termo, texto que responde a pergunta, FAQ, link interno) rende mais rápido que criar página nova.
3. **CTR baixo**: página na primeira página do Google com poucos cliques → reescrever título e descrição (benefício, preço "desde", cidade, prova).
4. **Faltam páginas**: uma por serviço principal e, se atende várias cidades, por cidade com conteúdo próprio (skill `seo-local`, `references/local-landing-pages.md`).
5. **Velocidade e celular**, **schema** e **Perfil da Empresa**.
6. **Buscas com IA** (resumo do Google, ChatGPT): skill `ai-seo`.

## 3. Entrega

- Para o Jhony, em português: o plano com o que fazemos nós, o que o cliente faz e o que depende de acesso.
- Para o cliente, em espanhol da Espanha: relatório curto (o que está bem, os 5 a 10 problemas que mais pesam, o plano por mês e como vamos medir). Documento pela `grupo-documentos`.
- Mudanças no site: por branch e PR, conferidas no celular, e varredura de novo depois.
- Medir: Search Console mês a mês (cliques, impressões e posição dos termos do plano) e chamadas ou formulários.

## Cuidados

- `varrer.py` respeita o `robots.txt` e espera 0,5 s entre pedidos; não suba a velocidade em site de cliente pequeno.
- O autocompletar mostra o que se busca, não o volume: nunca prometa número sem o Planejador ou o Search Console.
- Nunca prometa posição nem prazo fixo ao cliente; o que se promete é o plano e a medição.
