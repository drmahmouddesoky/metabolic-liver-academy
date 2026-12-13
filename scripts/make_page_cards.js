/* Makes the share pictures for each page that has its own content:
   the patient questions (content/learn.py), the course modules (modules/),
   the doctors' reference pages (ref/), the printable guides (guides.html,
   square cards only) and a few main pages.
     images/og/<page>-<lang>.png     1200 x 630, the preview shown under a
                                     shared link (build.py uses it on its own),
                                     e.g. images/og/learn-biopsy-en.png
     images/cards/<name>-<lang>.jpg  1080 x 1080, the "Share as picture" card
                                     (questions: <slug>; others: modules-<slug>, ref-<slug>, guides-<id>)
   Each shows the logo, the title and its short summary.

   Run it after changing a title or summary, or adding a page.
   It needs Node.js and Playwright, the built site, and the site served locally:
     python3 build.py
     python3 -m http.server 8765          (in the repository folder)
     npm install playwright
     node scripts/make_page_cards.js      (or: node scripts/make_page_cards.js <name>, for one)
   Then run python3 build.py again. */
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const BASE = 'http://127.0.0.1:8765/';

/* Questions come from content/learn.py; the other pages from the built
   English and Arabic pages (title, summary and the label above the title). */
const PY = String.raw`
import json, sys
sys.path.insert(0, "content")
from bs4 import BeautifulSoup
import learn as L
out = []
cats = dict(L.CATEGORIES)
for i in L.ITEMS:
    out.append({"name": i["slug"], "og": "learn-" + i["slug"], "card": True, "path": "learn/" + i["slug"], "pro": False,
                "tag": cats[i["cat"]], "title": i["q"], "text": i["short"]})
def read(f):
    s = BeautifulSoup(open(f, encoding="utf-8"), "html.parser")
    t = lambda el: el.get_text(" ", strip=True) if el else ""
    tag = t(s.select_one(".mod-no"))
    crumbs = s.select(".crumbs a")
    if tag in ("Quick reference", "مرجع سريع") and crumbs:
        tag = t(crumbs[0]) + " · " + t(crumbs[-1])
    return {"tag": tag, "title": t(s.h1), "text": s.find("meta", attrs={"name": "description"})["content"]}
import glob, os
pages = [("modules", f) for f in sorted(glob.glob("modules/*.html"))] + [("ref", f) for f in sorted(glob.glob("ref/*.html"))]
pages += [("main", f) for f in ("advisory.html", "ask.html", "expert.html", "join.html", "legal.html", "links.html")]
for kind, f in pages:
    en, ar = read(f), read("ar/" + f)
    name = f[:-5].replace("/", "-")
    out.append({"name": name, "og": name, "card": kind != "main", "path": f[:-5], "pro": kind != "main",
                "tag": {"en": en["tag"], "ar": ar["tag"]}, "title": {"en": en["title"], "ar": ar["title"]},
                "text": {"en": en["text"], "ar": ar["text"]}})
for lang in ("en", "ar"):
    g = BeautifulSoup(open(("ar/" if lang == "ar" else "") + "guides.html", encoding="utf-8"), "html.parser")
    for art in g.select("article.guide"):
        name = "guides-" + art["id"]
        it = next((o for o in out if o["name"] == name), None)
        if it is None:
            it = {"name": name, "og": None, "card": True, "path": "guides#" + art["id"], "pro": False,
                  "tag": {}, "title": {}, "text": {}, "guide": True}
            out.append(it)
        it["tag"][lang] = "Printable guide" if lang == "en" else "دليل قابل للطباعة"
        it["title"][lang] = art.h2.get_text(" ", strip=True)
        it["text"][lang] = art.get("data-share-" + lang) or art.select_one(".sub").get_text(" ", strip=True)
print(json.dumps(out))
`;
const DATA = JSON.parse(execFileSync('python3', ['-c', PY], { cwd: ROOT, encoding: 'utf8', maxBuffer: 1 << 26 }));

const b64 = f => fs.readFileSync(path.join(ROOT, f)).toString('base64');
const logo = 'data:image/png;base64,' + b64('images/brand/mla-logo.png');
const livo = 'data:image/webp;base64,' + b64('images/livo/mr-livo-240.webp');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const T = {
  en: { name: 'Metabolic Liver Academy', more: 'Read the full answer:', morePage: 'Read more:', moreGuide: 'See and print the full guide:',
        note: 'For general education. Talk to your doctor about your own health.',
        notePro: 'For healthcare professionals. Education only; it does not replace clinical judgement.' },
  ar: { name: 'أكاديمية الكبد والتمثيل الغذائي', more: 'اقرأ الإجابة كاملة:', morePage: 'اقرأ المزيد:', moreGuide: 'شاهد الدليل كاملًا واطبعه:',
        note: 'للتثقيف العام. تحدّث مع طبيبك عن حالتك الصحية.',
        notePro: 'للعاملين في المجال الصحي. للتعليم فقط، ولا يغني عن التقدير السريري.' }
};

/* size: 'wide' (1200 x 630) or 'square' (1080 x 1080) */
function html(lang, it, size) {
  const ar = lang === 'ar', sq = size === 'square';
  const W = sq ? 1080 : 1200, H = sq ? 1080 : 630;
  const link = 'metabolicliveracademy.org/' + (ar ? 'ar/' : '') + it.path;
  const qa = (it.og || '').indexOf('learn-') === 0, cat = it.tag[lang];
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
${cat ? `<span class="tag">${esc(cat)}</span>` : ''}
<div class="fit"><h1>${esc(it.title[lang])}</h1><div class="ans">${esc(it.text[lang])}</div></div>
<div class="foot"><div class="more">${qa ? T[lang].more : it.guide ? T[lang].moreGuide : T[lang].morePage}<b>${link}</b>${sq ? `<div class="note">${it.pro ? T[lang].notePro : T[lang].note}</div>` : ''}</div><img class="livo" src="${livo}" alt=""></div>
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
    if (box.scrollHeight <= box.clientHeight + 1) return true;
    if (q <= minQ && a <= minA) return false;
    if (q > minQ) q -= 2;
    if (a > minA) a -= 1;
  }
}

(async () => {
  const only = process.argv[2]; /* optional: one picture name, for a quick look */
  fs.mkdirSync(path.join(ROOT, 'images/cards'), { recursive: true });
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const p = await b.newPage();
  /* same address as the fonts, so they load; a plain file, because site pages carry a
     Content Security Policy that would block this template's inline styles */
  await p.goto(BASE + 'robots.txt');
  for (const it of DATA) {
    if (only && it.name !== only) continue;
    for (const lang of ['en', 'ar']) {
      for (const size of [it.og && 'wide', it.card && 'square'].filter(Boolean)) {
        const sq = size === 'square';
        await p.setViewportSize(sq ? { width: 1080, height: 1080 } : { width: 1200, height: 630 });
        await p.setContent(html(lang, it, size), { waitUntil: 'networkidle' });
        await p.evaluate(() => document.fonts.ready);
        const fits = await p.evaluate(fit, sq);
        if (!fits) console.log('Text is too long to fit well: ' + it.name + ' (' + lang + ', ' + size + ')');
        const file = sq ? `images/cards/${it.name}-${lang}.jpg` : `images/og/${it.og}-${lang}.png`;
        await p.screenshot(sq ? { path: path.join(ROOT, file), type: 'jpeg', quality: 88 } : { path: path.join(ROOT, file) });
      }
    }
  }
  await b.close();
  console.log('Share pictures written.');
})();
