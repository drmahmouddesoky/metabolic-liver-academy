/* Makes the pictures for each patient question (content/learn.py):
     images/og/learn-<slug>-<lang>.png   1200 x 630, the preview shown under a
                                         shared link (build.py uses it on its own)
     images/cards/<slug>-<lang>.jpg      1080 x 1080, the "Share as picture" card
                                         (Instagram, WhatsApp Status and others)
   Each shows the logo, the question and its short answer.

   Run it after changing a question or its short answer, or adding one.
   It needs Node.js and Playwright, and the site served locally:
     python3 -m http.server 8765          (in the repository folder)
     npm install playwright
     node scripts/make_question_cards.js
   Then run python3 build.py. */
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const BASE = 'http://127.0.0.1:8765/';

const DATA = JSON.parse(execFileSync('python3', ['-c',
  'import json,sys; sys.path.insert(0,"content"); import learn as L; ' +
  'print(json.dumps({"cats": dict(L.CATEGORIES), "items": [{"slug": i["slug"], "cat": i["cat"], "q": i["q"], "short": i["short"]} for i in L.ITEMS]}))'],
  { cwd: ROOT, encoding: 'utf8' }));

const b64 = f => fs.readFileSync(path.join(ROOT, f)).toString('base64');
const logo = 'data:image/png;base64,' + b64('images/brand/mla-logo.png');
const livo = 'data:image/webp;base64,' + b64('images/livo/mr-livo-240.webp');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const T = {
  en: { name: 'Metabolic Liver Academy', more: 'Read the full answer:', note: 'For general education. Talk to your doctor about your own health.' },
  ar: { name: 'أكاديمية الكبد والتمثيل الغذائي', more: 'اقرأ الإجابة كاملة:', note: 'للتثقيف العام. تحدّث مع طبيبك عن حالتك الصحية.' }
};

/* size: 'wide' (1200 x 630) or 'square' (1080 x 1080) */
function html(lang, it, cat, size) {
  const ar = lang === 'ar', sq = size === 'square';
  const W = sq ? 1080 : 1200, H = sq ? 1080 : 630;
  const link = 'metabolicliveracademy.org/' + (ar ? 'ar/' : '') + 'learn/' + it.slug;
  return `<!doctype html><html lang="${lang}" dir="${ar ? 'rtl' : 'ltr'}"><head><meta charset="utf-8">
<link rel="stylesheet" href="${BASE}fonts/fonts.css"><style>
*{margin:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;background:#F5F9FC;font-family:'IBM Plex Sans','IBM Plex Sans Arabic',sans-serif;color:#0E2238;
  display:flex;flex-direction:column;padding:${sq ? '64px 72px 58px' : '46px 64px 40px'};position:relative;overflow:hidden}
.bar{position:absolute;inset:auto 0 0 0;height:${sq ? 16 : 12}px;display:flex}.bar i{flex:1}
.top{display:flex;align-items:center;gap:20px}.top img{height:${sq ? 84 : 64}px;width:auto}
.name{font-size:${sq ? 34 : 28}px;font-weight:600;color:#0F5FA8;line-height:1.2}
.tag{display:inline-block;align-self:flex-start;margin-top:${sq ? 44 : 22}px;background:#E3EEF8;color:#0A437A;border-radius:999px;
  font-size:${sq ? 26 : 20}px;font-weight:500;padding:${sq ? '6px 22px' : '4px 16px'}}
.fit{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0;gap:${sq ? 30 : 18}px}
h1{font-weight:600;color:#0F5FA8;line-height:${ar ? 1.4 : 1.18};letter-spacing:${ar ? 0 : -0.3}px}
.ans{background:#fff;border:2px solid #D6E3EF;border-${ar ? 'right' : 'left'}:10px solid #E07A3F;border-radius:22px;
  padding:${sq ? '30px 36px' : '20px 28px'};line-height:${ar ? 1.6 : 1.42};color:#24384C}
.foot{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-top:${sq ? 26 : 14}px}
.more{font-size:${sq ? 25 : 20}px;color:#4F6275;line-height:1.4}
.more b{display:block;color:#0F5FA8;font-weight:600;direction:ltr;unicode-bidi:isolate;text-align:${ar ? 'right' : 'left'}}
.note{font-size:${sq ? 20 : 16}px;color:#6A7C8E;margin-top:6px}
.livo{height:${sq ? 150 : 0}px;width:auto;flex:none;border-radius:28px;${sq ? '' : 'display:none'}}
</style></head><body>
<div class="top"><img src="${logo}" alt=""><div class="name">${T[lang].name}</div></div>
<span class="tag">${esc(cat)}</span>
<div class="fit"><h1>${esc(it.q[lang])}</h1><div class="ans">${esc(it.short[lang])}</div></div>
<div class="foot"><div class="more">${T[lang].more}<b>${link}</b>${sq ? `<div class="note">${T[lang].note}</div>` : ''}</div><img class="livo" src="${livo}" alt=""></div>
<div class="bar"><i style="background:#0F5FA8;flex:3"></i><i style="background:#E07A3F"></i></div>
</body></html>`;
}

/* Largest text sizes that still fit the space */
function fit(sq) {
  const box = document.querySelector('.fit'), h1 = document.querySelector('h1'), ans = document.querySelector('.ans');
  let q = sq ? 66 : 50, a = sq ? 40 : 28;
  const minQ = sq ? 40 : 30, minA = sq ? 26 : 19;
  for (;;) {
    h1.style.fontSize = q + 'px'; ans.style.fontSize = a + 'px';
    if (box.scrollHeight <= box.clientHeight + 1 || (q <= minQ && a <= minA)) break;
    if (q > minQ) q -= 2;
    if (a > minA) a -= 1;
  }
}

(async () => {
  const only = process.argv[2]; /* optional: one slug, for a quick look */
  fs.mkdirSync(path.join(ROOT, 'images/cards'), { recursive: true });
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const p = await b.newPage();
  /* same address as the fonts, so they load; a plain file, because site pages carry a
     Content Security Policy that would block this template's inline styles */
  await p.goto(BASE + 'robots.txt');
  for (const it of DATA.items) {
    if (only && it.slug !== only) continue;
    for (const lang of ['en', 'ar']) {
      const cat = DATA.cats[it.cat][lang];
      for (const size of ['wide', 'square']) {
        const sq = size === 'square';
        await p.setViewportSize(sq ? { width: 1080, height: 1080 } : { width: 1200, height: 630 });
        await p.setContent(html(lang, it, cat, size), { waitUntil: 'networkidle' });
        await p.evaluate(() => document.fonts.ready);
        await p.evaluate(fit, sq);
        const file = sq ? `images/cards/${it.slug}-${lang}.jpg` : `images/og/learn-${it.slug}-${lang}.png`;
        await p.screenshot(sq ? { path: path.join(ROOT, file), type: 'jpeg', quality: 88 } : { path: path.join(ROOT, file) });
      }
    }
  }
  await b.close();
  console.log('Question pictures written.');
})();
