const { chromium } = require('playwright');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 2100 } });
  await p.goto('file://' + dir + '/statics.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  for (const id of await p.$$eval('section', (s) => s.map((x) => x.id))) await p.locator('#' + id).screenshot({ path: `${dir}/out/${id}.jpg`, type: 'jpeg', quality: 92 });
  await b.close(); console.log('ok');
})();
