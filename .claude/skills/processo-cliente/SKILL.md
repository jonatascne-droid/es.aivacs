---
name: processo-cliente
description: Processo AIVACS para cada cliente, do primeiro dia à rotina mensal: entrada e acessos, pesquisas (mercado, concorrentes, anunciantes), estratégia, base (perfis, site, medição), conteúdo, anúncios e relatórios. Use para cliente novo, para saber "o que vem agora" num cliente ou para planejar o mês.
---

# Processo AIVACS por cliente

Roteiro único para todo cliente que entra na AIVACS. Foi montado a partir do primeiro ciclo completo (um instalador de climatização e energia em Madri, out–dez 2026) e dos clientes que vieram depois. Cada fase diz **o que fazer, com qual skill ou agente, o que entregar e quando passar para a próxima**.

Fale com o Jhony em português do Brasil, simples. Tudo o que vai ao cliente é em espanhol da Espanha (texto público com «tú» se a marca usa «tú»; relatórios e propostas com «vosotros»), sem citar ferramentas internas.

## Onde fica cada coisa

- Dados do cliente: **só** no repositório privado `jonatascne-droid/aivacs-clientes`, pasta `clientes/<cliente>/`. Nunca neste repositório (é público).
- Estrutura da pasta (copiar de `modelos/estrutura-pasta.md`): `FICHA-Y-PENDIENTES.md`, `fuentes/`, `entregables/`, `contenidos/`, `ads/`, `informes/`, `img/`, `videos/`.
- A ficha (`modelos/FICHA-Y-PENDIENTES.md`) é lida no início de toda sessão do cliente e atualizada no fim. Ela é a memória do cliente.
- Uma sessão do Claude por cliente, com o título `<Cliente> CLIENTE`.

## Visão geral

| Fase | Quando | Entrega principal | Passa para a próxima quando |
|---|---|---|---|
| 0. Entrada | dias 1–3 | ficha + acessos + materiais | acessos mínimos ok |
| 1. Pesquisa | semana 1 | Estudo de mercado e concorrência (PDF) | Jhony aprovou o estudo |
| 2. Estratégia | semana 1–2 | Estratégia da temporada (PDF) + metas | cliente aprovou |
| 3. Base | semana 2 | perfis arrumados, site/landing, medição de leads | contagem de leads combinada |
| 4. Conteúdo | da semana 2 em diante | calendário mensal + peças aprovadas + agendamento | rotina semanal rodando |
| 5. Anúncios | da semana 3 em diante | plano, criativos, campanha | 7 dias de dados |
| 6. Relatórios | toda semana / fim de campanha / ano | relatórios em link + PDF | sempre |
| 7. Revisão | todo mês e a cada temporada | plano do mês seguinte | sempre |

## Fase 0 · Entrada (dias 1–3)

1. Criar `clientes/<cliente>/` e a ficha a partir de `modelos/FICHA-Y-PENDIENTES.md`.
2. Pedir ao cliente (lista pronta em `modelos/pedido-inicial.md`, em espanhol):
   - dados fiscais, endereço, área de atendimento real, horário, quem responde WhatsApp e telefone;
   - serviços com **preços reais** ("desde"), garantias, certificados, marcas oficiais (só com certificado), capacidade por mês;
   - logo em boa qualidade, fotos e vídeos de obras reais (antes, durante, depois);
   - verba mensal de anúncios e se há oferta real que possa ser divulgada.
3. Acessos (ver checklist na ficha): portfólio do Meta Business com página, Instagram, conta de anúncios **com forma de pagamento**, WhatsApp Business vinculado à página; marca no Metricool; Perfil de Empresa no Google; domínio, hospedagem e site; Search Console; Google Ads sob o MCC da AIVACS.
4. Na conta de anúncios: idioma de faturação em espanhol, dados fiscais do cliente nas faturas, limite de gasto da conta.
5. Combinar desde o primeiro dia **como os leads vão ser contados** (ver Fase 3). Sem isso, nenhum relatório mostra resultado.

Regra: nunca pedir senha, token ou cartão no chat. Acesso é por convite no Meta Business, no Google e no Metricool.

## Fase 1 · Pesquisa (semana 1)

Agente `estudio-mercado` (repositório de clientes, `.claude/agents/`), que gera o PDF de 12 páginas. Antes de chamá-lo, junte:

| Pesquisa | Como | Skill / ferramenta |
|---|---|---|
| Mercado e demanda | Google Trends por serviço e região, 5 anos, para achar a temporada de cada serviço | `.claude/tools/estudios/trends.js` + `trends_parse.py`; volume de buscas com `google_ads_generate_keyword_historical_metrics` |
| Concorrentes orgânicos | 5–8 concorrentes da mesma área: site, preços públicos, avaliações no Google, Instagram (frequência, formatos, o que engaja) | `competitor-profiling`, `perfil`, `insta`, `watch` (vídeos) |
| Concorrentes anunciantes | Biblioteca de Anúncios do Meta (país ES, termos do serviço e nomes dos concorrentes): quem anuncia, há quanto tempo, formato, oferta, chamada | `ads_library_search`; anúncio ativo há mais de 30 dias = provavelmente funciona |
| Concorrente-referência | Um concorrente que já consegue resultados: copiar a lógica, nunca o conteúdo | `competitor-profiling` |
| Diagnóstico do cliente | Site (telefone, WhatsApp, velocidade, SEO, píxel), Instagram (bio, destaques, ritmo), Google (perfil e avaliações) | `check.py`, `sniff.js`, `seo-audit`, `perfil`, `seo-local` |

Saída: dados brutos em `fuentes/`, PDF em `entregables/`, resumo de 5 linhas na ficha. Mostrar ao Jhony antes de enviar.

## Fase 2 · Estratégia (semana 1–2)

Agente `estrategia-marketing` (PDF de 12 páginas, por temporada), partindo do estudo, da demanda por temporada e do concorrente-referência.

Deve deixar decidido:
- **serviço-foco por temporada** (ex.: calefação no inverno, solar na primavera, ar no verão) e serviços de apoio;
- **oferta e chamada** (consulta gratuita, visita técnica, orçamento sem compromisso), só com o que o cliente realmente oferece;
- **público**: zona fixa (região ou raio onde atende), faixa de idade como sugestão, sempre para quem é dono da casa e decide, não para profissionais do setor;
- **canais e verba** (ex.: 10 €/dia em Meta, Google Ads quando a demanda de busca justificar);
- **metas e como medir**: leads por semana, custo por lead aceitável, quantos viram orçamento e venda.

Usar `marketing-plan`, `offers`, `pricing` e `marketing-psychology` como apoio. Se a decisão for difícil (verba, foco), `llm-council`.

## Fase 3 · Base (semana 2)

- Instagram e Facebook: bio com zona e chamada (`perfil`), foto e capa, destaques, **carrossel com todos os serviços fixado** no perfil, WhatsApp no botão.
- Site ou landing: telefone e WhatsApp visíveis, preços "desde" se o cliente aprovar, SEO técnico, `llms.txt`, Search Console e Bing (`grupo-site`). Sem site próprio, uma landing simples.
- WhatsApp Business: mensagem de boas-vindas, respostas rápidas, etiquetas «Anuncio», «Orgánico», «Presupuesto enviado», «Cerrado».
- **Contagem de leads** (obrigatória antes de anunciar), escolher uma:
  1. formulário instantâneo do Meta com pergunta que qualifica («¿Es para tu vivienda o eres profesional del sector?», município, tipo de imóvel);
  2. planilha simples que a pessoa do atendimento preenche: data, origem («¿Cómo nos has conocido?»), serviço, presupuesto enviado, cerrado e valor.
  O Meta não conta de forma confiável as conversas de WhatsApp. Não depender só dele.

## Fase 4 · Conteúdo orgânico (rotina semanal)

Ritmo padrão (ajustar ao cliente):
- **Reel segunda e sexta**, **estático ou carrossel quarta**, **2 stories por dia útil** (manhã e tarde).
- Pilares: obra real (antes e depois), mito ou verdade, dúvida respondida, serviço explicado, prova (equipe, furgoneta, certificados reais), temporada.
- Cada serviço na sua temporada, sem deixar os outros sumirem.

Fluxo de cada mês:
1. Ler `contenidos/APRENDIZAJES.md` e o último relatório: repetir o formato que mais alcançou.
2. Calendário do mês (`content-strategy`, `social`): página de aprovação para o Jhony.
3. Produção: Reels em motion (`aivacs-estudio`, `reel`, `roteiro`, `grupo-videos`), carrosséis (`carrossel`), legendas (`legenda`), fotos reais do cliente sempre que houver.
4. Aprovação do Jhony (e do cliente, se ele pedir). Nada é publicado sem aprovação.
5. Agendamento no Metricool (`grupo-instagram`) e conferência com `getScheduledPosts`.
6. Datas especiais: perguntar o horário de festas e os dias fechados com 2 semanas de antecedência.

## Fase 5 · Anúncios (a partir da semana 3)

Usar `grupo-ads`. Passos:
1. **Plano** (`ads`, `ad-creative`): objetivo (leads), destino (formulário + WhatsApp), zona, verba diária, datas, mensagem pronta do WhatsApp em espanhol, pergunta de qualificação. Página de aprovação.
2. **Criativos**: 3–4 imagens no formato «mito → FALSO» ou dúvida respondida (as que mais levaram a contato) + 1–2 vídeos para alcance e remarketing. Texto falando com o dono da casa («tu casa», «tu factura»). Evitar conteúdo técnico ou normativo nos anúncios: atrai profissionais do setor.
3. **Configuração inicial** (já com o que aprendemos):
   - zona fixa desde o início (região onde atende, «vive ou está com frequência»), Advantage+ de público ligado com idade sugerida;
   - **sem Audience Network e sem vídeo in-stream**;
   - **não usar como semente** quem interage com o perfil do cliente nem um público semelhante a esse grupo: no setor, boa parte são concorrentes e instaladores;
   - criar sempre **pausado**; publicar só com aprovação do Jhony; ativar só depois da forma de pagamento e do limite de gasto.
4. **Lançamento**: conferir a revisão em 24 h; marcar o rótulo de conteúdo feito com IA quando houver.
5. **Otimização** (1 vez por semana, não todo dia): esperar 3–4 dias antes de julgar; juntar os ajustes numa única mudança, porque cada edição manda os anúncios de novo para revisão e reinicia o aprendizado; pausar o que custa mais de 3× o melhor anúncio por clique ou por lead; vigiar se o Meta está levando a verba para vídeo (barato de ver, pouco contato).
6. **Calendário**: evitar lançar ou ter o pico da campanha na semana antes do Natal e na Semana Santa; preferir começar depois de Reis, no fim do mês e quando chega a conta (luz, gás, calefação).
7. **Fim**: pausar, conferir que o gasto do dia seguinte é zero, avisar o Jhony para pagar o saldo e gerar a última fatura, relatório final, deixar o público aprendido salvo na campanha pausada.

## Fase 6 · Relatórios (rotina)

| Relatório | Quando | Conteúdo |
|---|---|---|
| Semanal orgânico | segunda | alcance por publicação (não o alcance da conta, que mistura anúncios), stories, seguidores, comparação com a semana anterior, o que fazer nesta semana |
| Semanal de anúncios | sexta | gasto, cliques, aberturas de WhatsApp, leads contados pelo cliente, anúncio a anúncio, ajustes feitos |
| Final de campanha | 1 dia depois do fim | dia a dia, semana a semana, por que subiu ou caiu, público salvo, proposta da próxima |
| Anual de redes | dezembro | antes e depois da AIVACS, melhores peças, plano do ano |

Cada relatório: HTML com a identidade, link privado + PDF em `informes/`. Siglas com nome completo e explicação curta. Números só da fonte (Meta, Metricool, cliente); o que não se sabe aparece como «?». Toda sexta, perguntar ao cliente quantos leads chegaram e de onde.

## Fase 7 · Revisão mensal e de temporada

- Fim de cada mês: atualizar `APRENDIZAJES.md` (o que funcionou, o que não), plano de conteúdo do mês seguinte, decidir se a campanha continua, muda ou para.
- Troca de temporada (a cada 3 meses): revisar a estratégia (Fase 2) com os dados reais e o novo serviço-foco.

## Regras que valem sempre

- Nunca inventar preços, números, avaliações, certificações, parcerias ou prazos; ajudas e subsídios sempre condicionais.
- Mudança em conta de anúncios ou publicação só com aprovação explícita do Jhony.
- Nada de dados de cliente neste repositório público.
- Atualizar a ficha do cliente no fim de cada sessão e fazer commit e push do repositório de clientes.
