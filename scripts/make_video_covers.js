/* Makes the English cover pictures for the Arabic videos on the Lectures page:
   images/videos/<id>-en.webp (480 x 270), in the same style as the Arabic covers
   (logo on the left, because the video length shows on the right).
   The text comes from short_en in data/lectures.js.

   You only need this when you add a video or change short_en.
   It needs Node.js, Playwright and Python with Pillow (for the webp file):
     node scripts/make_video_covers.js
   Then add a row to ASSETS.md for any new picture. */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..');

const win = {};
new Function('window', fs.readFileSync(path.join(ROOT, 'data/lectures.js'), 'utf8'))(win);
const font = (f) => 'data:font/woff2;base64,' + fs.readFileSync(path.join(ROOT, 'fonts', f)).toString('base64');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(ROOT, 'images/brand/mla-logo.png')).toString('base64');

function page(text) {
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
@font-face { font-family: Plex; font-weight: 600; src: url(${font('ibm-plex-sans-latin-600-normal.woff2')}); }
html, body { margin: 0; width: 480px; height: 270px; overflow: hidden; }
body { position: relative; font-family: Plex, sans-serif;
  background: linear-gradient(135deg, #0f223a 0%, #134862 50%, #2d7b6a 100%); }
h1 { position: absolute; left: 22px; top: 18px; width: 330px; margin: 0; color: #fff;
  font-size: 29px; line-height: 1.2; font-weight: 600; }
.logo { position: absolute; left: 18px; bottom: 14px; width: 84px; height: 48px; background: #fff;
  border-radius: 8px; display: flex; align-items: center; justify-content: center; }
.logo img { width: 64px; }
.stripe { position: absolute; left: 0; right: 0; bottom: 0; height: 7px;
  background: linear-gradient(90deg, #45a078, #95b85c, #e2b23e, #d77b38, #a64540); }
</style></head><body><h1>${text}</h1>
<div class="logo"><img src="${logo}" alt=""></div><div class="stripe"></div></body></html>`;
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 480, height: 270 } });
  for (const v of win.MLA_VIDEOS || []) {
    if (!v.short_en || !v.cover_en) continue;
    await p.setContent(page(v.short_en.replace(/[<&]/g, '')), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const png = path.join(ROOT, v.cover_en.replace(/\.webp$/, '.png'));
    await p.screenshot({ path: png });
    execFileSync('python3', ['-I', '-c', 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2], "WEBP", quality=82); import os; os.remove(sys.argv[1])', png, path.join(ROOT, v.cover_en)]);
    console.log('made', v.cover_en);
  }
  await b.close();
})();
