// Velocidade no celular (o papel do PageSpeed Insights, rodando aqui).
// Uso: node velocidade.js https://site.es/pagina [--out pasta]
//
// 1. Tenta o Lighthouse oficial (npx lighthouse, perfil de celular com rede 4G lenta) no Chromium
//    instalado. Dá as notas de 0 a 100 e as métricas do Google (LCP, CLS, TBT).
// 2. Se o servidor recusar o Lighthouse (a CDN da Hostinger devolve 403), mede com o Playwright:
//    celular emulado, rede 4G lenta e processador 4x mais lento. Sai LCP, CLS, FCP, TTFB, peso e
//    os maiores arquivos, sem nota (não é o mesmo cálculo do Google).
// Sai em <out>/velocidade_<host>.json e imprime um resumo.
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const url = args.find(a => /^https?:\/\//.test(a));
const out = args.includes('--out') ? args[args.indexOf('--out') + 1] : '.';
if (!url) { console.error('uso: node velocidade.js https://site.es/pagina [--out pasta]'); process.exit(2); }
const CHROME = process.env.CHROME_PATH || '/opt/pw-browsers/chromium';
fs.mkdirSync(out, { recursive: true });
const nome = new URL(url).host.replace(/[^a-z0-9]+/gi, '-');
const destino = path.join(out, `velocidade_${nome}.json`);

const limites = { lcp: [2500, 4000], cls: [0.1, 0.25], tbt: [200, 600], fcp: [1800, 3000], ttfb: [800, 1800] };
const nota = (k, v) => v == null ? '' : v <= limites[k][0] ? 'bom' : v <= limites[k][1] ? 'melhorar' : 'ruim';

function lighthouse() {
  const json = path.join(out, `lighthouse_${nome}.json`);
  try {
    execFileSync('npx', ['--yes', 'lighthouse', url, '--quiet', `--chrome-path=${CHROME}`,
      '--chrome-flags=--headless=new --no-sandbox', '--only-categories=performance,accessibility,best-practices,seo',
      '--form-factor=mobile', '--output=json', `--output-path=${json}`], { stdio: 'ignore', timeout: 240000 });
  } catch (e) { /* o JSON ainda pode ter o erro */ }
  if (!fs.existsSync(json)) return null;
  const d = JSON.parse(fs.readFileSync(json, 'utf8'));
  if (d.runtimeError) return { erro: d.runtimeError.message };
  const a = d.audits, num = k => a[k] && a[k].numericValue;
  const oportunidades = Object.values(a)
    .filter(x => x.details && x.details.type === 'opportunity' && (x.details.overallSavingsMs || 0) > 100)
    .sort((x, y) => y.details.overallSavingsMs - x.details.overallSavingsMs)
    .slice(0, 6).map(x => `${x.title} (~${Math.round(x.details.overallSavingsMs / 100) / 10} s)`);
  const falhas = cat => d.categories[cat].auditRefs.map(r => a[r.id])
    .filter(x => x && x.score !== null && x.score < 0.9 && x.scoreDisplayMode !== 'informative' && x.scoreDisplayMode !== 'notApplicable')
    .map(x => x.title).slice(0, 8);
  return {
    fonte: 'lighthouse',
    notas: Object.fromEntries(Object.entries(d.categories).map(([k, v]) => [k, Math.round(v.score * 100)])),
    lcp: num('largest-contentful-paint'), cls: num('cumulative-layout-shift'), tbt: num('total-blocking-time'),
    fcp: num('first-contentful-paint'), ttfb: num('server-response-time'),
    peso_kb: Math.round((num('total-byte-weight') || 0) / 1024), oportunidades,
    falhas_seo: falhas('seo'), falhas_acessibilidade: falhas('accessibility'),
  };
}

async function playwright() {
  const { chromium } = require('playwright');
  const b = await chromium.launch({ args: ['--headless=new'] });
  const c = await b.newContext({ viewport: { width: 412, height: 823 }, deviceScaleFactor: 2.6, isMobile: true, hasTouch: true });
  const p = await c.newPage();
  const cdp = await c.newCDPSession(p);
  await cdp.send('Network.enable');
  await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
  await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 7.5e5 / 8 });
  await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  const arquivos = [];
  p.on('response', async r => {
    try {
      const len = Number(r.headers()['content-length'] || 0) || (await r.body()).length;
      arquivos.push({ url: r.url().slice(0, 140), tipo: r.request().resourceType(), kb: Math.round(len / 1024) });
    } catch (e) { /* respostas sem corpo */ }
  });
  await p.addInitScript(() => {
    window.__lcp = 0; window.__cls = 0;
    new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true });
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true });
  });
  const resp = await p.goto(url, { waitUntil: 'load', timeout: 120000 });
  await p.waitForTimeout(3000);
  await p.mouse.wheel(0, 2000); await p.waitForTimeout(1500);
  const m = await p.evaluate(() => {
    const nav = performance.getEntriesByType('navigation')[0];
    const fcp = performance.getEntriesByName('first-contentful-paint')[0];
    return { lcp: window.__lcp, cls: window.__cls, fcp: fcp && fcp.startTime, ttfb: nav && nav.responseStart,
      imgs_sem_lazy: [...document.images].filter(i => i.getBoundingClientRect().top > innerHeight * 1.5 && i.loading !== 'lazy').length };
  });
  await b.close();
  const peso = arquivos.reduce((s, x) => s + x.kb, 0);
  return { fonte: 'playwright', status: resp && resp.status(), ...m, cls: Math.round(m.cls * 1000) / 1000,
    peso_kb: peso, pedidos: arquivos.length, maiores: arquivos.sort((x, y) => y.kb - x.kb).slice(0, 6) };
}

(async () => {
  let r = lighthouse();
  if (!r || r.erro) {
    const motivo = r ? r.erro : 'o Lighthouse não rodou';
    r = await playwright();
    r.lighthouse = `não rodou: ${motivo.slice(0, 160)}`;
  }
  fs.writeFileSync(destino, JSON.stringify(r, null, 1));
  const ms = v => v == null ? '—' : `${(v / 1000).toFixed(1)} s`;
  console.log(`Fonte: ${r.fonte}${r.lighthouse ? ' (' + r.lighthouse + ')' : ''}`);
  if (r.notas) console.log('Notas:', JSON.stringify(r.notas));
  console.log(`LCP ${ms(r.lcp)} ${nota('lcp', r.lcp)} · CLS ${r.cls == null ? '—' : r.cls.toFixed(3)} ${nota('cls', r.cls)} · ` +
    (r.tbt != null ? `TBT ${Math.round(r.tbt)} ms ${nota('tbt', r.tbt)} · ` : '') + `FCP ${ms(r.fcp)} ${nota('fcp', r.fcp)} · TTFB ${ms(r.ttfb)} ${nota('ttfb', r.ttfb)} · ${r.peso_kb} KB`);
  for (const o of r.oportunidades || []) console.log('  ganho:', o);
  if ((r.falhas_seo || []).length) console.log('  SEO a corrigir:', r.falhas_seo.join(' | '));
  if ((r.falhas_acessibilidade || []).length) console.log('  Acessibilidade a corrigir:', r.falhas_acessibilidade.join(' | '));
  for (const x of r.maiores || []) console.log(`  ${x.kb} KB ${x.tipo} ${x.url}`);
  if (r.imgs_sem_lazy) console.log(`  ${r.imgs_sem_lazy} imagens abaixo da dobra sem loading="lazy"`);
  console.log('->', destino);
})().catch(e => { console.error('falhou:', e.message); process.exit(1); });
