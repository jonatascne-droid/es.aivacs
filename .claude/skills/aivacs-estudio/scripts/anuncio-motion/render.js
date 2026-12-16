// Uso: node render.js <dir> <spot> [preview|full]. Captura spot.html fotograma a fotograma (30 fps).
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [dir, id, mode = 'full'] = process.argv.slice(2);
  const sp = JSON.parse(fs.readFileSync(dir + '/timing.json'))[id];
  // Iconos Lucide (aivacs-estudio) incrustados como SVG en las escenas que los piden
  const ICD = process.env.ICONS || '/home/user/es.aivacs/.claude/skills/aivacs-estudio/scripts/icons';
  for (const s of sp.scenes) if (s.icons) s.svgs = s.icons.map((n) => fs.readFileSync(`${ICD}/lucide-${n}.svg`, 'utf8').replace(/<!--.*?-->/s, ''));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', (e) => console.log('ERR', e.message));
  await p.goto('file://' + dir + '/spot.html');
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate((s) => window.setup(s), sp);
  if (mode === 'preview') {
    let t = 0; fs.mkdirSync(dir + '/out/prev', { recursive: true });
    for (const [i, s] of sp.scenes.entries()) {
      await p.evaluate((x) => window.seek(x), t + Math.min(s.dur - 0.3, 1.6));
      await p.screenshot({ path: `${dir}/out/prev/${id}-${i}.jpg`, type: 'jpeg', quality: 80 }); t += s.dur;
    }
  } else {
    const out = `${dir}/frames/${id}`; fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
    const n = Math.ceil(sp.total * 30);
    for (let i = 0; i < n; i++) { await p.evaluate((x) => window.seek(x), i / 30); await p.screenshot({ path: `${out}/f${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 88 }); }
    console.log(id, 'frames', n);
  }
  await b.close();
})();
