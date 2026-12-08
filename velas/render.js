const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = '/home/user/Ana-Ortiz/velas';
  const shots = '/tmp/claude-0/s/506688086696/scratchpad';
  const b = await chromium.launch();
  for (const [name, w, h] of [['infografia', '11in', '17in'], ['archivo', '11in', '8.5in']]) {
    const p = await b.newPage({ viewport: { width: 1056, height: 1000 } });
    await p.goto('file://' + path.join(dir, name + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    await p.pdf({ path: path.join(dir, name + '.pdf'), width: w, height: h, printBackground: true, preferCSSPageSize: true });
    await p.emulateMedia({ media: 'print' });
    const els = await p.$$(name === 'infografia' ? '.poster' : '.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: `${shots}/${name}-${i + 1}.png` });
  }
  await b.close();
})();
