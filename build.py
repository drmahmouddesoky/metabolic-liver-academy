#!/usr/bin/env python3
"""
Build the Metabolic Liver Academy site.

  src/*.html          bilingual page sources (English + Arabic side by side)
  content/learn.py    patient Q&A library (English + Arabic)
  content/ref.py      physician reference library (English + Arabic)

Output (what GitHub Pages serves):
  *.html, learn/*.html, ref/*.html     English pages
  ar/...                              Arabic pages (right-to-left)
  sitemap.xml, robots.txt

Run:  python3 build.py
"""
import base64
import hashlib
import html as H
import json
import os
import re
import sys
from bs4 import BeautifulSoup, Comment

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://metabolicliveracademy.org/"
# security.txt must carry a future date; bump it once a year (checked by tests/test_csp.py)
SECURITY_TXT_EXPIRES = "2027-11-01T00:00:00.000Z"
sys.path.insert(0, os.path.join(ROOT, "content"))
import learn as L  # noqa: E402
import figures as FG  # noqa: E402  (drawn infographics for patient pages)
import ref as R  # noqa: E402
import modules as M  # noqa: E402
import gi_modules as G  # noqa: E402  GI & Microbiome series
import courses as C  # noqa: E402  newer courses (lipids, bowel health, obesity); see content/courses.py
sys.path.insert(0, ROOT)
import chrome  # noqa: E402  header, menu and footer (chrome.py)

LANGS = ("en", "ar")
OTHER = {"en": "ar", "ar": "en"}
SKIP = re.compile(r"^(https?:|mailto:|tel:|#|data:|//|javascript:)")


def bi(en, ar, tag="span"):
    return '<%s data-lang="en">%s</%s><%s data-lang="ar">%s</%s>' % (tag, en, tag, tag, ar, tag)


def esc(s):
    # quote=True: titles and descriptions also go inside attributes (data-title-en="..."),
    # where an unescaped " would break the page head.
    return H.escape(s, quote=True)


# ------------------------------------------------------------------ head
HEAD_T = """<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title data-title-en="{t_en}" data-title-ar="{t_ar}">{t_en}</title>
<meta name="description" content="{d_en}" data-ar="{d_ar}">
<link rel="stylesheet" href="{up}fonts/fonts.css">
<link rel="stylesheet" href="{up}style.css">
{extra_head}</head>
<body data-page="{page}" data-root="{up}">
<main id="main">
"""
class _Head(str):
    def format(self, **kw):
        kw.setdefault("extra_head", "")
        return str.format(self, **kw)


HEAD = _Head(HEAD_T)
FOOT = """
</main>
<script src="{up}main.js"></script>
</body>
</html>
"""


def cat_name(key):
    return dict(L.CATEGORIES)[key]


def item_by_slug():
    return {i["slug"]: i for i in L.ITEMS}


REPO = "https://github.com/drmahmouddesoky/metabolic-liver-academy"

# The founder's name lives in chrome.py (FOUNDER); change it there and rebuild.
FOUNDER = dict(chrome.FOUNDER, same_as=[chrome.ORCID])


def upd(mod, slug):
    """Last-updated date: a page's own date in PAGE_UPDATED, else the library's UPDATED."""
    return getattr(mod, "PAGE_UPDATED", {}).get(slug, mod.UPDATED)


def page_record(mod, slug, src_file):
    rev = mod.REVIEWED.get(slug)
    ver = mod.VERSIONS.get(slug, "1.0")
    hist = "%s/commits/main/%s" % (REPO, src_file)
    rows = [
        (("Written by", "إعداد"), ("%s, Founder" % FOUNDER["en"], "%s، المؤسس" % FOUNDER["ar"])),
        (("Version", "الإصدار"), (ver, ver)),
        (("Last updated", "آخر تحديث"), (upd(mod, slug), upd(mod, slug))),
        (("Next review due", "موعد المراجعة القادمة"), (mod.NEXT_REVIEW, mod.NEXT_REVIEW)),
    ]
    if rev:  # the author-check row appears only once the author has signed the page off
        rows.insert(1, (("Author check", "تدقيق المؤلف"),
                        ("Checked by the author, %s, on %s" % (FOUNDER["en"], rev), "دقّقها المؤلف %s بتاريخ %s" % (FOUNDER["ar"], rev))))
    # Independent peer review is shown separately, and only claimed once it has happened.
    # Add it in content/*.py as  PEER = {"slug": ("Dr. Name, Title", "YYYY-MM-DD")}
    peer = getattr(mod, "PEER", {}).get(slug)
    rows.insert(2 if rev else 1, (("Independent peer review", "مراجعة الأقران المستقلة"),
                 ("%s, %s" % peer, "%s، %s" % peer) if peer else ("Not yet peer reviewed", "لم تخضع بعد لمراجعة الأقران")))
    out = ['<aside class="record small" aria-label="Page record"><h2 class="h-small">%s</h2><dl>' % bi("Page record", "سجل الصفحة")]
    for k, v in rows:
        out.append("<dt>%s</dt><dd>%s</dd>" % (bi(*k), bi(esc(v[0]), esc(v[1]))))
    out.append("</dl><p>%s</p></aside>" % bi(
        '<a href="%s" target="_blank" rel="noopener">See every change to this content (public history)</a> · <a href="../legal.html#governance">How we review content</a>' % hist,
        '<a href="%s" target="_blank" rel="noopener">اطّلع على كل تعديل في هذا المحتوى (سجل علني)</a> · <a href="../legal.html#governance">كيف نراجع المحتوى</a>' % hist))
    return "".join(out)


# ------------------------------------------------------------------ Q&A pages
def read_min(it, lang):
    txt = " ".join([it["q"][lang], it["short"][lang]] + list(it["body"][lang]) + list((it.get("bullets") or {}).get(lang, [])))
    words = len(re.findall(r"\w+", txt))
    return max(1, round(words / (200 if lang == "en" else 150)))


def share_btn(href, title_en, title_ar, text_en="", text_ar="", card=""):
    """Share button. The shared message is the question, its short answer, then the link.
    card: the question's slug, when it has a picture (images/cards/<slug>-<lang>.jpg)."""
    if card and not os.path.exists(os.path.join(ROOT, "images/cards/%s-en.jpg" % card)):
        card = ""
    return ('<button type="button" class="share-btn" data-share="%s" data-title-en="%s" data-title-ar="%s"'
            ' data-text-en="%s" data-text-ar="%s"%s>'
            '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/></svg>'
            '%s</button>') % (href, H.escape(title_en), H.escape(title_ar), H.escape(text_en), H.escape(text_ar),
                                       ' data-card="%s"' % card if card else "", bi("Share", "مشاركة"))


def guide_share_buttons(page):
    """A Share button under the summary of each printable guide (guides.html).
    The shared summary is the guide's <p class="sub">, or its data-share-en / data-share-ar."""
    def en_ar(fragment):
        got = dict(re.findall(r'<span data-lang="(en|ar)">(.*?)</span>', fragment, re.S))
        return [H.unescape(re.sub(r"<[^>]+>", "", got.get(k, ""))).strip() for k in ("en", "ar")]

    def add(m):
        art = m.group(0)
        gid = m.group(1)
        h2 = re.search(r"<h2>(.*?)</h2>", art, re.S)
        sub = re.search(r'(<p class="sub">(.*?)</p>)', art, re.S)
        if not h2 or not sub:
            return art
        (t_en, t_ar), (d_en, d_ar) = en_ar(h2.group(1)), en_ar(sub.group(2))
        # a guide can give its own share summary when its .sub does not stand alone
        own = dict(re.findall(r'data-share-(en|ar)="([^"]*)"', m.group(0).split(">", 1)[0]))
        d_en, d_ar = H.unescape(own.get("en", d_en)), H.unescape(own.get("ar", d_ar))
        btn = '<p class="guide-share no-print">%s</p>' % share_btn("guides.html#" + gid, t_en, t_ar, d_en, d_ar, "guides-" + gid)
        return art.replace(sub.group(1), sub.group(1) + btn, 1)
    return re.sub(r'<article class="guide" id="([\w-]+)"[^>]*>.*?</article>', add, page, flags=re.S)


def learn_pic(pic):
    """Picture under a patient page title; each language may use its own file."""
    figs = []
    for lang in ("en", "ar"):
        name = pic[lang]
        w, h, alt_en, alt_ar = L.PICS[name]
        alt = alt_en if lang == "en" else alt_ar
        img = ('<img data-lang="%s" src="../images/learn/%s-1200.webp" srcset="../images/learn/%s-800.webp 800w, '
               '../images/learn/%s-1200.webp 1200w" sizes="(max-width: 760px) 100vw, 720px" width="%d" height="%d" '
               'loading="lazy" decoding="async" alt="%s">' % (lang, name, name, name, w, h, esc(alt)))
        if name in L.PICS_FULL:  # small text inside the picture: link to a larger copy (<name>-1536.webp)
            img = ('<a data-lang="%s" class="pic-zoom" href="../images/learn/%s-1536.webp">%s<span class="small">%s</span></a>'
                   % (lang, name, img.replace(' data-lang="%s"' % lang, ""),
                      "Tap to open the full-size picture" if lang == "en" else "اضغط لفتح الصورة بالحجم الكامل"))
        figs.append(img)
    return '<figure class="learn-pic">%s</figure>' % "".join(figs)


def learn_page(it):
    by = item_by_slug()
    c = cat_name(it["cat"])
    out = [HEAD.format(
        t_en=esc(it["q"]["en"]) + " | Metabolic Liver Academy",
        t_ar=esc(it["q"]["ar"]) + " | أكاديمية الكبد والتمثيل الغذائي",
        d_en=esc(it["short"]["en"]), d_ar=esc(it["short"]["ar"]), up="../", page="learn")]
    out.append('<header class="page-head"><div class="wrap read">')
    out.append('<nav class="crumbs small" aria-label="Breadcrumb"><a href="../learn.html">%s</a> › <a href="../learn.html#%s">%s</a></nav>'
               % (bi("Patient Q&amp;A", "أسئلة وأجوبة للمرضى"), it["cat"], bi(esc(c["en"]), esc(c["ar"]))))
    out.append("<h1>%s</h1>" % bi(esc(it["q"]["en"]), esc(it["q"]["ar"])))
    out.append("</div></header>")
    out.append('<article class="section"><div class="wrap learn-grid"><div class="wrap read">')
    if it.get("pic"):
        out.append(learn_pic(it["pic"]))
    out.append('<div class="shortbox"><p class="small"><strong>%s</strong></p><p>%s</p></div>'
               % (bi("In short", "باختصار"), bi(esc(it["short"]["en"]), esc(it["short"]["ar"]))))
    out.append('<p class="qmeta small muted">%s %s</p>' % (bi("%d min read" % read_min(it, "en"), "قراءة %d دقيقة" % read_min(it, "ar")),
               share_btn("%s.html" % it["slug"], it["q"]["en"], it["q"]["ar"], it["short"]["en"], it["short"]["ar"], it["slug"])))
    if it["slug"] in FG.FIGS:  # drawn infographic, see content/figures.py
        out.append(FG.FIGS[it["slug"]])
    for en, ar in zip(it["body"]["en"], it["body"]["ar"]):
        out.append("<p>%s</p>" % bi(esc(en), esc(ar)))
    if it.get("bullets"):
        out.append('<ul class="ticks">')
        for en, ar in zip(it["bullets"]["en"], it["bullets"]["ar"]):
            out.append("<li>%s</li>" % bi(esc(en), esc(ar)))
        out.append("</ul>")
    nxt = it.get("next", {"en": [], "ar": []})
    out.append('<div class="shortbox mt-20"><p><strong>%s</strong></p><ul class="ticks">' % bi("What can I do next?", "ما الذي يمكنني فعله الآن؟"))
    for en, ar in list(zip(nxt["en"], nxt["ar"])) + [
            ("Write down your questions and take this page to your next appointment with your doctor, nurse or pharmacist.",
             "اكتب أسئلتك واحمل هذه الصفحة إلى موعدك القادم مع طبيبك أو ممرضك أو الصيدلي."),
            ("Whatever your results, the steps that protect the liver are in your hands: losing weight if you are overweight, moving more, eating well and avoiding alcohol.",
             "أيًّا كانت نتائجك، فالخطوات التي تحمي الكبد بين يديك: خسارة الوزن عند زيادته، والحركة أكثر، والأكل الصحي، وتجنّب الكحول.")]:
        out.append("<li>%s</li>" % bi(esc(en), esc(ar)))
    out.append('</ul><p class="small"><a href="../patients.html#next">%s</a></p></div>' % bi(
        "More on what to do next, including when tests are hard to get", "المزيد عن الخطوة التالية، حتى عندما يصعب الوصول إلى الفحوص"))
    if it.get("see"):
        out.append('<h2 class="h-small">%s</h2><ul class="qlist">' % bi("Related questions", "أسئلة ذات صلة"))
        for s in it["see"]:
            r = by[s]
            out.append('<li><a href="%s.html">%s</a></li>' % (s, bi(esc(r["q"]["en"]), esc(r["q"]["ar"]))))
        out.append("</ul>")
    out.append('<h2 class="h-small">%s</h2><ol class="pubs small" lang="en" dir="ltr">' % bi("Sources", "المصادر"))
    for k in it["src"]:
        text, url = L.SOURCES[k]
        out.append('<li>%s <a href="%s" target="_blank" rel="noopener">Link</a></li>' % (esc(text), url))
    out.append("</ol>")
    out.append('<p class="fine">%s</p>' % bi(
        "Last updated %s. Based on international guidelines and those of the Middle East and North Africa. Education only: it does not replace your doctor. <a href=\"../legal.html#disclaimer\">Read the disclaimer</a>." % upd(L, it["slug"]),
        "آخر تحديث %s. مبني على الإرشادات الدولية وإرشادات الشرق الأوسط وشمال أفريقيا. للتثقيف فقط ولا يغني عن طبيبك. <a href=\"../legal.html#disclaimer\">اقرأ إخلاء المسؤولية</a>." % upd(L, it["slug"])))
    out.append(page_record(L, it["slug"], "content/learn.py"))
    out.append("</div>")
    # side panel (wide screens): the other questions of this topic, and the risk check
    same = [x for x in L.ITEMS if x["cat"] == it["cat"]]
    out.append('<aside class="read-side" aria-label="%s"><div class="side-card"><h2>%s</h2><ul>' % (
        "More in this topic", bi("More in %s" % esc(c["en"]).lower(), "المزيد في %s" % esc(c["ar"]))))
    for x in same:
        cur = ' aria-current="page"' if x["slug"] == it["slug"] else ""
        out.append('<li><a href="%s.html"%s>%s</a></li>' % (x["slug"], cur, bi(esc(x["q"]["en"]), esc(x["q"]["ar"]))))
    out.append('</ul></div><div class="side-card side-cta"><p>%s</p><a class="btn" href="../patients.html#risk">%s</a></div></aside>' % (
        bi("Not sure if this applies to you? A one-minute check of your risk.", "لست متأكدًا إن كان هذا يخصّك؟ فحص سريع لعوامل الخطر في دقيقة."),
        bi("Am I at risk?", "هل أنا معرّض للخطر؟")))
    out.append("</div></article>")
    out.append(FOOT.format(up="../"))
    return "".join(out)


def learn_index():
    out = [HEAD.format(
        t_en="Patient Q&amp;A on fatty liver | Metabolic Liver Academy",
        t_ar="أسئلة وأجوبة عن الكبد الدهني | أكاديمية الكبد والتمثيل الغذائي",
        d_en="Plain answers to %d common questions about fatty liver (MASLD and MASH), based on international guidelines and those of the Middle East and North Africa." % len(L.ITEMS),
        d_ar="إجابات مبسطة عن %d سؤالًا شائعًا حول الكبد الدهني، مبنية على الإرشادات الدولية وإرشادات الشرق الأوسط وشمال أفريقيا." % len(L.ITEMS),
        up="", page="learn")]
    out.append('<header class="page-head"><div class="wrap">')
    out.append("<h1>%s</h1>" % bi("Patient questions and answers", "أسئلة وأجوبة للمرضى"))
    out.append("<p>%s</p>" % bi(
        "%d short answers to the questions patients ask most, in plain words. Each answer lists the official guidelines it is based on." % len(L.ITEMS),
        "%d إجابة قصيرة عن أكثر الأسئلة التي يطرحها المرضى، بكلمات بسيطة، وتذكر كل إجابة الإرشادات الرسمية التي اعتمدت عليها." % len(L.ITEMS)))
    out.append("</div></header>")
    out.append('<section class="section"><div class="wrap">')
    out.append('<div class="field searchbox"><label for="q-search">%s</label><input id="q-search" type="search" autocomplete="off"></div>'
               % bi("Search the questions", "ابحث في الأسئلة"))
    out.append('<p id="q-none" class="empty" hidden>%s</p>' % bi("No question matches. Try another word.", "لا يوجد سؤال مطابق. جرّب كلمة أخرى."))
    out.append('<div class="qgrid cards">')
    for key, name in L.CATEGORIES:
        items = [i for i in L.ITEMS if i["cat"] == key]
        out.append('<section class="qcat" id="%s"><h2 class="h-small">%s <span class="count">%d</span></h2><div class="qcards">'
                   % (key, bi(esc(name["en"]), esc(name["ar"])), len(items)))
        for it in items:
            out.append('<article class="qcard"><a class="qcard-link" href="learn/%s.html"><span class="tag">%s</span><h3>%s</h3><p>%s</p></a>'
                       '<div class="qcard-foot"><span class="small muted">%s</span>%s</div></article>'
                       % (it["slug"], bi(esc(name["en"]), esc(name["ar"])), bi(esc(it["q"]["en"]), esc(it["q"]["ar"])),
                          bi(esc(it["short"]["en"]), esc(it["short"]["ar"])),
                          bi("%d min read" % read_min(it, "en"), "قراءة %d دقيقة" % read_min(it, "ar")),
                          share_btn("learn/%s.html" % it["slug"], it["q"]["en"], it["q"]["ar"], it["short"]["en"], it["short"]["ar"], it["slug"])))
        out.append("</div></section>")
    out.append("</div>")
    out.append('<div class="panel mt-32"><h2 class="h-small">%s</h2><p class="muted small">%s</p><ul class="plain" lang="en" dir="ltr">'
               % (bi("Official organisations", "الجهات الرسمية"),
                  bi("Our answers follow guidance from these societies and patient charities. Visit them for more.",
                     "تتبع إجاباتنا إرشادات هذه الجمعيات والجمعيات الخيرية للمرضى. زرها لمزيد من المعلومات.")))
    for name, url in L.ORGS:
        out.append('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (url, esc(name)))
    out.append("</ul></div>")
    out.append("""<script>
(function () {
  var box = document.getElementById('q-search'), none = document.getElementById('q-none');
  box.addEventListener('input', function () {
    var q = box.value.trim().toLowerCase(), any = false;
    document.querySelectorAll('.qcat').forEach(function (cat) {
      var shown = 0;
      cat.querySelectorAll('.qcard').forEach(function (li) {
        var ok = !q || li.textContent.toLowerCase().indexOf(q) > -1;
        li.hidden = !ok; if (ok) shown++;
      });
      cat.hidden = !shown; if (shown) any = true;
    });
    none.hidden = any;
  });
})();
</script>""")
    out.append("</div></section>")
    out.append(FOOT.format(up=""))
    return "".join(out)


# ------------------------------------------------------------------ physician reference library
EXTRA_SOURCES = {}  # filled by scripts/lock_modules.py with the private modules' sources


def all_sources():
    d = dict(L.SOURCES)
    d.update(R.SOURCES)
    d.update(M.SOURCES)
    for k, v in list(G.SOURCES.items()) + list(C.SOURCES.items()) + list(EXTRA_SOURCES.items()):
        if k in d and d[k][1] != v[1]:
            raise ValueError("source key clash: " + k)
        d.setdefault(k, v)
    return d


def cell(c):
    if isinstance(c, tuple):
        return bi(esc(c[0]), FG.ltr_cmp(esc(c[1])))
    return '<span dir="ltr">%s</span>' % esc(c)


def pair(p, tag="span"):
    return bi(esc(p[0]), FG.ltr_cmp(esc(p[1])), tag)


REF_MODULE = {
    "definitions": "fibrosis-assessment", "case-finding": "fibrosis-assessment", "fibrosis-pathway": "fibrosis-assessment",
    "nit-reference": "fibrosis-assessment", "fib4-method": "fibrosis-assessment", "nfs-method": "fibrosis-assessment",
    "follow-up": "fibrosis-assessment", "drugs": "drug-treatment", "lifestyle": "lifestyle-prescription",
    "surgery": "lifestyle-prescription", "cardiometabolic": "diabetes-clinic", "cirrhosis": "cirrhosis-care",
}


def ref_page(pg):
    by = {p["slug"]: p for p in R.PAGES}
    mods = {m["slug"]: m for m in M.MODULES}
    g = dict(R.GROUPS)[pg["group"]]
    src = all_sources()
    out = [HEAD.format(
        t_en=esc(pg["title"]["en"]) + " | MLA Reference",
        t_ar=esc(pg["title"]["ar"]) + " | مرجع أكاديمية الكبد والتمثيل الغذائي",
        d_en=esc(pg["lead"]["en"]), d_ar=esc(pg["lead"]["ar"]), up="../", page="ref",
        extra_head='<link rel="stylesheet" href="../fonts/serif.css">\n')]
    ver = R.VERSIONS.get(pg["slug"], "1.0")
    rev = R.REVIEWED.get(pg["slug"])
    out.append('<header class="mod-head"><div class="wrap">')
    out.append('<nav class="crumbs small" aria-label="Breadcrumb"><a href="../ref.html">%s</a> › <a href="../ref.html#%s">%s</a></nav>'
               % (bi("Doctors&#39; reference", "مرجع الأطباء"), pg["group"], bi(esc(g["en"]), esc(g["ar"]))))
    out.append('<p class="mod-no">%s</p>' % bi("Quick reference", "مرجع سريع"))
    out.append("<h1>%s</h1>" % bi(esc(pg["title"]["en"]), esc(pg["title"]["ar"])))
    out.append('<p class="mod-sub">%s</p>' % bi(esc(pg["lead"]["en"]), esc(pg["lead"]["ar"])))
    meta = [
        (("For", "موجّه إلى"), ("Healthcare professionals", "العاملون في المجال الصحي")),
        (("Author", "المؤلف"), (FOUNDER["en"], FOUNDER["ar"])),
        (("Version", "الإصدار"), ("%s, updated %s" % (ver, upd(R, pg["slug"])), "%s، حُدّث في %s" % (ver, upd(R, pg["slug"])))),
    ]
    if rev:  # the review row appears only once a page has been signed off
        meta.insert(2, (("Author check", "تدقيق المؤلف"), ("Checked by the author " + rev, "دقّقها المؤلف " + rev)))
    _peer = getattr(R, "PEER", {}).get(pg["slug"])
    meta.append((("Peer review", "مراجعة الأقران"), ("%s, %s" % _peer, "%s، %s" % _peer) if _peer else ("Not yet peer reviewed", "لم تخضع بعد لمراجعة الأقران")))
    out.append('<dl class="mod-meta">' + "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (bi(*k), bi(esc(v[0]), esc(v[1]))) for k, v in meta) + "</dl>")
    out.append('<p class="mod-share">%s</p>' % share_btn("%s.html" % pg["slug"], pg["title"]["en"], pg["title"]["ar"],
                                                     pg["lead"]["en"], pg["lead"]["ar"], "ref-" + pg["slug"]))
    out.append("</div></header>")
    toc = []
    for n, sec in enumerate(pg["sections"], 1):
        toc.append('<li><a href="#s%d">%s</a></li>' % (n, pair(sec["h"])))
    out.append('<div class="wrap mod-layout">')
    out.append('<nav class="mod-toc" aria-label="Contents"><p class="toc-title">%s</p><ol>%s<li><a href="#references">%s</a></li></ol></nav>'
               % (bi("Contents", "المحتويات"), "".join(toc), bi("References", "المراجع")))
    out.append('<article class="mod-body">')
    out.append('<section class="objectives"><h2 class="h-small">%s</h2><ul class="ticks">' % bi("Key points", "النقاط الأساسية"))
    for k in pg["key"]:
        out.append("<li>%s</li>" % pair(k))
    out.append("</ul>")
    ms = REF_MODULE.get(pg["slug"])
    if ms and ms in mods:
        m = mods[ms]
        out.append('<p class="small">%s</p>' % bi(
            'For the evidence, graded recommendations, a case and self-test questions, read <a href="../modules/%s.html">Module %d: %s</a>.' % (ms, m["number"], esc(m["title"]["en"])),
            'للاطلاع على الأدلة والتوصيات المصنّفة وحالة سريرية وأسئلة للتقييم الذاتي، اقرأ <a href="../modules/%s.html">الوحدة %d: %s</a>.' % (ms, m["number"], esc(m["title"]["ar"]))))
    out.append("</section>")
    if pg["slug"] in FG.REF_FIGS:  # drawn infographic, see content/figures.py
        out.append(FG.REF_FIGS[pg["slug"]])
    for n, sec in enumerate(pg["sections"], 1):
        out.append('<h2 id="s%d"><span class="num">%d</span>%s</h2>' % (n, n, pair(sec["h"])))
        for p in sec.get("p", []):
            out.append("<p>%s</p>" % pair(p))
        if sec.get("ul"):
            out.append('<ul class="ticks">' + "".join("<li>%s</li>" % pair(x) for x in sec["ul"]) + "</ul>")
        t = sec.get("table")
        if t:
            out.append('<div class="table-wrap"><table class="ref-table"><thead><tr>')
            out.append("".join('<th scope="col">%s</th>' % cell(c) for c in t["head"]))
            out.append("</tr></thead><tbody>")
            for row in t["rows"]:
                out.append("<tr>" + "".join(('<th scope="row">%s</th>' if i == 0 else "<td>%s</td>") % cell(c) for i, c in enumerate(row)) + "</tr>")
            out.append("</tbody></table></div>")
        if sec.get("note"):
            out.append('<p class="fine">%s</p>' % pair(sec["note"]))
    if pg.get("see"):
        out.append('<h2 class="h-small">%s</h2><ul class="qlist">' % bi("Related topics", "موضوعات ذات صلة"))
        for s_ in pg["see"]:
            out.append('<li><a href="%s.html">%s</a></li>' % (s_, bi(esc(by[s_]["title"]["en"]), esc(by[s_]["title"]["ar"]))))
        out.append("</ul>")
    out.append('<h2 id="references">%s</h2><ol class="pubs small refs" lang="en" dir="ltr">' % bi("References", "المراجع"))
    for k in pg["src"]:
        text, url = src[k]
        out.append('<li>%s <a href="%s" target="_blank" rel="noopener">%s</a></li>' % (esc(text), url, esc(url.replace("https://doi.org/", "doi:"))))
    out.append("</ol>")
    url = SITE + "ref/%s.html" % pg["slug"]
    out.append('<div class="cite-box"><h2 class="h-small">%s</h2><p lang="en" dir="ltr">Desoky M. %s. Metabolic Liver Academy quick reference, version %s. Updated %s. Available from: <a href="%s">%s</a></p></div>'
               % (bi("How to cite this page", "كيفية الاستشهاد بهذه الصفحة"), esc(pg["title"]["en"]), ver, upd(R, pg["slug"]), url, url))
    out.append('<p class="fine">%s</p>' % bi(
        "A summary of published guidelines for healthcare professionals. It does not replace clinical judgement, the full guidelines or local drug labels. <a href=\"../legal.html#disclaimer\">Disclaimer</a>.",
        "ملخص للإرشادات المنشورة موجّه للعاملين في المجال الصحي، ولا يغني عن التقدير السريري أو الإرشادات الكاملة أو نشرات الأدوية المحلية. <a href=\"../legal.html#disclaimer\">إخلاء المسؤولية</a>."))
    out.append(page_record(R, pg["slug"], "content/ref.py"))
    out.append("</article></div>")
    out.append(FOOT.format(up="../"))
    return "".join(out)


def ref_index():
    out = [HEAD.format(
        t_en="Doctors&#39; reference library on MASLD and MASH | Metabolic Liver Academy",
        t_ar="مرجع الأطباء عن الكبد الدهني | أكاديمية الكبد والتمثيل الغذائي",
        d_en="Guideline-based summaries for clinicians: diagnosis, fibrosis tests, drugs, cirrhosis care, follow-up and special groups.",
        d_ar="ملخصات مبنية على الإرشادات للأطباء: التشخيص، وفحوص التليّف، والأدوية، ورعاية التشمّع، والمتابعة، والفئات الخاصة.",
        up="", page="ref", extra_head='<link rel="stylesheet" href="fonts/serif.css">\n')]
    out.append('<header class="page-head"><div class="wrap">')
    out.append("<h1>%s</h1>" % bi("Doctors&#39; reference library", "مرجع الأطباء"))
    out.append("<p>%s</p>" % bi(
        "Short, practical summaries of the main MASLD and MASH guidelines, with cut-offs, tables and references. For healthcare professionals.",
        "ملخصات قصيرة وعملية لأهم إرشادات الكبد الدهني والتهابه، مع الحدود والجداول والمراجع. للعاملين في المجال الصحي."))
    out.append("</div></header>")
    out.append('<section class="section"><div class="wrap">')
    out.append('<div class="panel modules-panel"><h2 class="h-small">%s</h2><p class="muted small">%s</p><ol class="plain">%s</ol></div>' % (
        bi("Education Hub", "المركز التعليمي"),
        bi("Chapter-length modules with graded recommendations, a clinical case and self-test questions.", "وحدات بطول فصل دراسي مع توصيات مصنّفة وحالة سريرية وأسئلة للتقييم الذاتي."),
        "".join('<li><a href="modules/%s.html">%s</a></li>' % (m["slug"], bi("Module %d. %s" % (m["number"], esc(m["title"]["en"])), "الوحدة %d. %s" % (m["number"], esc(m["title"]["ar"])))) for m in M.MODULES)))
    out.append('<h2 class="h-small mt-28">%s</h2><div class="grid three">' % bi("Quick reference pages", "صفحات المرجع السريع"))
    for key, name in R.GROUPS:
        out.append('<section class="panel" id="%s"><h2 class="h-small">%s</h2><ul class="qlist">' % (key, pair((name["en"], name["ar"]))))
        for pg in [p for p in R.PAGES if p["group"] == key]:
            out.append('<li><a href="ref/%s.html">%s</a><br><span class="muted small">%s</span></li>'
                       % (pg["slug"], pair((pg["title"]["en"], pg["title"]["ar"])), pair((pg["lead"]["en"], pg["lead"]["ar"]))))
        out.append("</ul></section>")
    out.append("</div>")
    out.append('<div class="panel mt-32"><h2 class="h-small">%s</h2><p class="muted small">%s</p><ul class="plain" lang="en" dir="ltr">'
               % (bi("Guidelines we follow", "الإرشادات التي نعتمد عليها"),
                  bi("Read the full guidelines before making decisions. Links open the official publication.",
                     "اقرأ الإرشادات كاملة قبل اتخاذ القرار. تفتح الروابط النشر الرسمي.")))
    src = all_sources()
    for k in ("easl2024", "easl2026", "aasld2023", "resm2024", "aga2021", "aace2022", "apasl2025", "china2024", "egypt2022", "delphi2023", "global2025", "global2026", "saudi2026", "baveno7", "nit2021", "peds2025"):
        text, url = src[k]
        out.append('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (url, esc(text)))
    out.append("</ul></div>")
    out.append('<p class="fine">%s</p>' % bi(
        "Last updated %s. Summaries only; they do not replace clinical judgement or the full guidelines." % R.UPDATED,
        "آخر تحديث %s. ملخصات فقط، ولا تغني عن التقدير السريري أو الإرشادات الكاملة." % R.UPDATED))
    out.append("</div></section>")
    out.append(FOOT.format(up=""))
    return "".join(out)


# ------------------------------------------------------------------ teaching modules
CITE = re.compile(r"\[\[([\w,\s]+)\]\]")
GRADE = {
    "strong": ("Strong recommendation", "توصية قوية"),
    "weak": ("Weak recommendation", "توصية ضعيفة"),
    "open": ("Open recommendation", "توصية مفتوحة"),
}
CONS = {"strong": ("Strong consensus", "إجماع قوي"), "consensus": ("Consensus", "إجماع")}


def _pairs(mod):
    """English-only modules (gi_modules.py) use plain strings; turn them into (en, en) pairs."""
    if not mod.get("en_only"):
        return mod
    P = lambda x: x if isinstance(x, tuple) else (x, x)  # noqa: E731
    blocks = []
    for b in mod["blocks"]:
        k = b[0]
        if k == "h2":
            blocks.append(("h2", P(b[1]), b[2]))
        elif k in ("p", "aside"):
            blocks.append((k, P(b[1])))
        elif k == "ul":
            blocks.append(("ul", [P(x) for x in b[1]]))
        elif k == "img":
            blocks.append(("img", b[1], P(b[2])))
        elif k == "figure":
            blocks.append(("figure", b[1], P(b[2])))
        elif k == "h3":
            blocks.append(("h3", P(b[1])))
        elif k == "box":
            blocks.append(("box", b[1], P(b[2])))
        elif k == "gl":
            blocks.append(("gl", P(b[1])) + tuple(b[2:]))
        elif k == "case":
            c = b[1]
            blocks.append(("case", {"title": P(c["title"]), "parts": [(P(l), P(t)) for l, t in c["parts"]]}))
        elif k == "table":
            t = b[1]
            blocks.append(("table", dict(t, caption=P(t["caption"]))))
        elif k == "mcq":
            blocks.append(("mcq", [{"q": P(q["q"]), "options": [P(o) for o in q["options"]], "answer": q["answer"], "why": P(q["why"])} for q in b[1]]))
        else:
            blocks.append(b)
    return dict(mod, blocks=blocks, objectives=[P(o) for o in mod["objectives"]])


# ------------------------------------------------------------------ course series
EXTRA_FIGURES = {}  # private course drawings, added by scripts/lock_modules.py


def figure_svg(key):
    for table in (EXTRA_FIGURES, getattr(C, "FIGURES", {}), M.FIGURES):
        if key in table:
            return table[key]
    raise KeyError("unknown figure " + key)


GRADE_STRENGTH = ("Strong", "Conditional", "Qualified")

BOXES = {
    "pharm": ("For the pharmacist", "للصيدلي"),
    "adv": ("Advanced", "للمستوى المتقدّم"),
    "pearl": ("Clinical pearl", "لؤلؤة سريرية"),
    "mena": ("Middle East and North Africa", "الشرق الأوسط وشمال أفريقيا"),
    "drug": ("Where drugs act", "أين تعمل الأدوية"),
}


def locked_index(series):
    """Titles of a course's locked modules (public), written by scripts/lock_modules.py."""
    path = os.path.join(ROOT, "locked", series, "index.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)["modules"]
    for it in items:
        it["objectives"] = [tuple(o) for o in it["objectives"]]
    return items


def course_modules(series):
    """Every module of a course in order: the open Module 1 (and any other open ones) plus the locked ones."""
    mods = [dict(m) for m in C.PUBLIC_MODULES if m["series"] == series]
    mods += [dict(m, locked=True) for m in locked_index(series)]
    return sorted(mods, key=lambda m: m["number"])


def series_ctx(series):
    """Labels, anchor on the Professional Portal, module count and record-keeping module for a series."""
    if series == "gi":
        return {"S": G, "en": G.SERIES["en"], "ar": G.SERIES["ar"], "anchor": "gi-series",
                "total": len(G.MODULES), "src": "content/gi_modules.py"}
    if series in C.SERIES:
        c = C.SERIES[series]
        return {"S": C, "en": esc(c["en"]), "ar": esc(c["ar"]), "anchor": c["anchor"],
                "total": len(course_modules(series)), "src": "content/courses.py"}
    return {"S": M, "en": "MASLD &amp; MASH series", "ar": "سلسلة الكبد الدهني MASLD وMASH", "anchor": "modules",
            "total": len(M.MODULES), "src": "content/modules.py"}


def lock_panel(series):
    """Shown in place of a locked module: enter a code, or ask the founder for one."""
    c = C.SERIES.get(series, {"en": series, "ar": series})
    return (
        '<section class="lock-panel" aria-labelledby="lock-h">'
        '<h2 class="h-small" id="lock-h">%s</h2><p>%s</p>'
        '<form class="lock-form" id="lock-form" novalidate>'
        '<div class="field"><label for="lock-code">%s</label>'
        '<input id="lock-code" name="code" type="text" autocomplete="off" autocapitalize="characters" spellcheck="false" '
        'placeholder="XXXX-XXXX-XXXX" dir="ltr" maxlength="40"></div>'
        '<button class="btn" type="submit">%s</button>'
        '<p class="lock-msg" id="lock-msg" role="status" aria-live="polite"></p></form>'
        '<details class="lock-request"><summary>%s</summary><p class="small">%s</p>'
        '<form class="request-form" id="request-form" novalidate>'
        '<div class="field"><label for="rq-name">%s</label><input id="rq-name" type="text" autocomplete="name" required maxlength="120"></div>'
        '<div class="field"><label for="rq-email">%s</label><input id="rq-email" type="email" autocomplete="email" required maxlength="160" dir="ltr"></div>'
        '<div class="field"><label for="rq-role">%s</label><select id="rq-role" required>'
        '<option value="">%s</option><option>Physician</option><option>Resident / trainee</option><option>Pharmacist</option>'
        '<option>Dietitian</option><option>Nurse</option><option>Other healthcare professional</option></select></div>'
        '<div class="field"><label for="rq-specialty">%s</label><input id="rq-specialty" type="text" maxlength="120"></div>'
        '<div class="field"><label for="rq-place">%s</label><input id="rq-place" type="text" required maxlength="160"></div>'
        '<div class="field"><label for="rq-why">%s</label><textarea id="rq-why" rows="3" maxlength="600"></textarea></div>'
        '<label class="check"><input id="rq-consent" type="checkbox" required> <span>%s</span></label>'
        '<button class="btn ghost" type="submit">%s</button>'
        '<p class="lock-msg" id="request-msg" role="status" aria-live="polite"></p>'
        '<a class="visually-hidden" id="request-send" href="#">%s</a></form></details>'
        '<p class="fine">%s</p></section>'
    ) % (
        bi("This module is for registered learners", "هذه الوحدة للمتعلّمين المسجّلين"),
        bi("Module 1 of %s is open to everyone. To read this module, enter your access code, or request one below." % esc(c["en"]),
           "الوحدة الأولى من %s متاحة للجميع. لقراءة هذه الوحدة أدخل رمز الدخول، أو اطلب رمزًا من النموذج أدناه." % esc(c["ar"])),
        bi("Access code", "رمز الدخول"),
        bi("Open the module", "افتح الوحدة"),
        bi("Request access", "اطلب الدخول"),
        bi("Your request is sent by email to the Academy. %s reviews each request and replies with your personal access code." % FOUNDER["en"],
           "يُرسل طلبك بالبريد الإلكتروني إلى الأكاديمية. يراجع %s كل طلب ويرسل إليك رمز الدخول الشخصي." % FOUNDER["ar"]),
        bi("Full name", "الاسم الكامل"), bi("Email", "البريد الإلكتروني"), bi("Profession", "المهنة"),
        bi("Choose one", "اختر"), bi("Specialty (optional)", "التخصص (اختياري)"),
        bi("Institution and country", "جهة العمل والدولة"), bi("How will you use the course? (optional)", "كيف ستستفيد من الدورة؟ (اختياري)"),
        bi('I agree that the Academy keeps this request to decide on access and to send me my code. <a href="../legal.html#privacy">Privacy</a>',
           'أوافق على احتفاظ الأكاديمية بهذا الطلب للبتّ في الدخول وإرسال الرمز إليّ. <a href="../legal.html#privacy">الخصوصية</a>'),
        bi("Prepare my request email", "جهّز رسالة الطلب"),
        bi("Open the email", "افتح الرسالة"),
        bi("Your code is checked inside your browser and is never sent to us or anyone else. Once accepted, this browser remembers it for this course.",
           "يُتحقَّق من الرمز داخل متصفحك ولا يُرسل إلينا أو إلى أي جهة. وبعد قبوله يتذكّره هذا المتصفح لهذه الدورة."),
    )


def module_page(mod, locked=False):
    ctx = series_ctx(mod.get("series"))
    S = ctx["S"]  # where this module's version, review and dates live
    mod = _pairs(dict(mod, blocks=mod.get("blocks", [])))  # a locked page carries no text
    en_only = ' lang="en" dir="ltr"' if mod.get("en_only") else ""
    # English-only modules: everything inside the article stays in English on the Arabic page too
    A = (lambda en, ar, tag="span": bi(en, en, tag)) if mod.get("en_only") else bi  # noqa: E731
    src = all_sources()
    order = []

    def note(keys):
        for k in keys:
            k = k.strip()
            if k not in src:
                raise KeyError("unknown source " + k)
            if k not in order:
                order.append(k)

    for b in mod["blocks"]:
        texts = [x for x in b[1:] if isinstance(x, tuple)]
        if b[0] == "ul":
            texts += b[1]  # bullet lists can carry citations too
        if b[0] == "case":
            texts += [t for _, t in b[1]["parts"]]  # and the steps of a case
        for txt in texts:
            for m in CITE.finditer(txt[0]):
                note(m.group(1).split(","))
        if b[0] in ("rec", "gl"):
            note([b[5]])

    def cites(txt):
        def sub(m):
            nums = [order.index(k.strip()) + 1 for k in m.group(1).split(",")]
            return '<sup class="cite">[%s]</sup>' % ",".join('<a href="#ref-%d">%d</a>' % (n, n) for n in nums)
        return CITE.sub(sub, esc(txt))

    def pc(p, tag="span"):
        return A(cites(p[0]), cites(p[1]), tag)

    def cell(c):
        return A(esc(c[0]), esc(c[1])) if isinstance(c, tuple) else '<span dir="ltr">%s</span>' % esc(c)

    toc, body = [], []
    n = 0
    for b in mod["blocks"]:
        kind = b[0]
        if kind == "h2":
            n += 1
            toc.append('<li><a href="#%s">%s</a></li>' % (b[2], A(esc(b[1][0]), esc(b[1][1]))))
            body.append('<h2 id="%s"><span class="num">%d</span>%s</h2>' % (b[2], n, A(esc(b[1][0]), esc(b[1][1]))))
            if (mod["slug"], b[2]) in FG.MOD_FIGS:  # drawn infographic, see content/figures.py
                body.append(FG.MOD_FIGS[(mod["slug"], b[2])])
        elif kind == "p":
            body.append("<p>%s</p>" % pc(b[1]))
        elif kind == "ul":
            body.append('<ul class="ticks">' + "".join("<li>%s</li>" % pc(x) for x in b[1]) + "</ul>")
        elif kind == "aside":
            body.append('<aside class="sidenote">%s</aside>' % pc(b[1]))
        elif kind == "rec":
            _, text, loe, strength, cons, key = b
            tags = ['<span class="g-loe">%s</span>' % A("Evidence level %d" % loe, "مستوى الدليل %d" % loe)]
            if strength:
                tags.append("<span>%s</span>" % A(*GRADE[strength]))
            tags.append("<span>%s</span>" % A(*CONS[cons]))
            num = order.index(key) + 1
            body.append('<div class="rec"><p class="rec-tags"><a href="#grading">%s</a></p><p class="rec-text">%s <sup class="cite">[<a href="#ref-%d">%d</a>]</sup></p></div>'
                        % ("".join(tags), A(esc(text[0]), esc(text[1])), num, num))
        elif kind == "h3":
            body.append("<h3>%s</h3>" % pc(b[1]))
        elif kind == "box":
            body.append('<aside class="box box-%s"><p class="box-h">%s</p><p>%s</p></aside>' % (b[1], A(*BOXES[b[1]]), pc(b[2])))
        elif kind == "gl":
            _, text, soc, cls, loe, key = b
            tags = ['<span class="g-loe">%s</span>' % esc(soc)]
            if cls in GRADE_STRENGTH:  # GRADE: strength of recommendation and certainty of evidence
                tags.append("<span>%s</span>" % A(cls + " recommendation", cls + " recommendation"))
                if loe:
                    tags.append("<span>%s</span>" % A(loe + " certainty", loe + " certainty"))
            else:
                if cls:
                    tags.append("<span>%s</span>" % A("Class " + cls, "الفئة " + cls))
                if loe:
                    tags.append("<span>%s</span>" % A("Level " + loe, "المستوى " + loe))
            num = order.index(key) + 1
            body.append('<div class="rec"><p class="rec-tags"><a href="#grading">%s</a></p><p class="rec-text">%s <sup class="cite">[<a href="#ref-%d">%d</a>]</sup></p></div>'
                        % ("".join(tags), cites(text[0]) if mod.get("en_only") else A(cites(text[0]), cites(text[1])), num, num))
        elif kind == "arsum":
            body.append('<section class="ar-summary" lang="ar" dir="rtl"><h2 class="h-small">ملخص بالعربية</h2>%s</section>'
                        % "".join("<p>%s</p>" % esc(x) for x in b[1]))
        elif kind == "table":
            t = b[1]
            body.append('<div class="table-wrap"><table class="ref-table"><caption>%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                A(esc(t["caption"][0]), esc(t["caption"][1])),
                "".join('<th scope="col">%s</th>' % cell(c) for c in t["head"]),
                "".join("<tr>" + "".join(('<th scope="row">%s</th>' if i == 0 else "<td>%s</td>") % cell(c) for i, c in enumerate(r)) + "</tr>" for r in t["rows"])))
        elif kind == "img":
            body.append('<figure class="fig fig-img"><img src="../images/modules/gi/%s.webp" alt="%s" width="1400" height="788" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>'
                        % (b[1], esc(b[2][0]), A(esc(b[2][0]), esc(b[2][1]))))
        elif kind == "figure":
            body.append('<figure class="fig">%s<figcaption>%s</figcaption></figure>' % (figure_svg(b[1]), A(esc(b[2][0]), esc(b[2][1]))))
        elif kind == "case":
            c = b[1]
            rows = "".join("<dt>%s</dt><dd>%s</dd>" % (A(esc(l[0]), esc(l[1])), pc(t)) for l, t in c["parts"])
            body.append('<section class="case"><h3>%s</h3><dl>%s</dl></section>' % (A(esc(c["title"][0]), esc(c["title"][1])), rows))
        elif kind == "mcq":
            items = []
            for i, q in enumerate(b[1], 1):
                opts = "".join('<button type="button" class="opt" data-i="%d">%s</button>' % (j, A(esc(o[0]), esc(o[1]))) for j, o in enumerate(q["options"]))
                items.append('<div class="mcq" data-answer="%d"><p class="q"><span class="qn">%d.</span> %s</p><div class="opts">%s</div><p class="why" hidden>%s</p></div>'
                             % (q["answer"], i, A(esc(q["q"][0]), esc(q["q"][1])), opts, A(esc(q["why"][0]), esc(q["why"][1]))))
            body.append('<p class="muted small">%s</p>%s' % (A("Choose an answer to see the explanation. Nothing is recorded.", "اختر إجابة لترى الشرح. لا يُسجَّل أي شيء."), "".join(items)))

    out = [HEAD.format(
        t_en=esc(mod["title"]["en"]) + " | MLA Education Hub",
        t_ar=esc(mod["title"]["ar"]) + " | المركز التعليمي، أكاديمية الكبد والتمثيل الغذائي",
        d_en=esc(mod["subtitle"]["en"]), d_ar=esc(mod["subtitle"]["ar"]), up="../", page="academy",
        extra_head='<link rel="stylesheet" href="../fonts/serif.css">\n')]
    ver = mod.get("version") or S.VERSIONS.get(mod["slug"], "1.0")
    updated = mod.get("updated") or S.UPDATED
    rev = S.REVIEWED.get(mod["slug"])
    out.append('<header class="mod-head"><div class="wrap">')
    out.append('<nav class="crumbs small" aria-label="Breadcrumb"><a href="../academy.html">%s</a> › <a href="../academy.html#%s">%s</a></nav>'
               % (bi("Professional Portal", "بوابة المهنيين الصحيين"), ctx["anchor"], bi(ctx["en"], ctx["ar"])))
    out.append('<p class="mod-no">%s</p>' % bi("%s · Module %d of %d" % (ctx["en"], mod["number"], ctx["total"]),
                                               "%s · الوحدة %d من %d" % (ctx["ar"], mod["number"], ctx["total"])))
    out.append("<h1>%s</h1>" % bi(esc(mod["title"]["en"]), esc(mod["title"]["ar"])))
    out.append('<p class="mod-sub">%s</p>' % bi(esc(mod["subtitle"]["en"]), esc(mod["subtitle"]["ar"])))
    meta = [
        (("Author", "المؤلف"), (FOUNDER["en"], FOUNDER["ar"])),
        (("For", "موجّهة إلى"), (mod["audience"]["en"], mod["audience"]["ar"])),
        (("Reading time", "مدة القراءة"), ("About %d minutes" % mod["minutes"], "نحو %d دقيقة" % mod["minutes"])),
        (("Version", "الإصدار"), ("%s, updated %s" % (ver, updated), "%s، حُدّثت في %s" % (ver, updated))),
    ]
    if rev:  # the review row appears only once a page has been signed off
        meta.insert(2, (("Author check", "تدقيق المؤلف"), ("Checked by the author " + rev, "دقّقها المؤلف " + rev)))
    _peer = getattr(S, "PEER", {}).get(mod["slug"])
    meta.append((("Peer review", "مراجعة الأقران"), ("%s, %s" % _peer, "%s، %s" % _peer) if _peer else ("Not yet peer reviewed", "لم تخضع بعد لمراجعة الأقران")))
    out.append('<dl class="mod-meta">' + "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (bi(*k), bi(esc(v[0]), esc(v[1]))) for k, v in meta) + "</dl>")
    out.append('<p class="mod-share">%s</p>' % share_btn("%s.html" % mod["slug"], mod["title"]["en"], mod["title"]["ar"],
                                                     mod["subtitle"]["en"], mod["subtitle"]["ar"], "modules-" + mod["slug"]))
    if en_only:
        out.append('<p class="lang-note" data-lang="ar">هذه الوحدة متاحة حاليًا باللغة الإنجليزية فقط، وستتوفر النسخة العربية قريبًا.</p>')
    out.append("</div></header>")
    if locked:  # the text arrives encrypted (locked/<series>/<slug>.<lang>.json) and unlock.js opens it
        out.append('<div class="wrap mod-layout is-locked" id="locked-root" data-series="%s" data-slug="%s">' % (esc(mod["series"]), esc(mod["slug"])))
        out.append('<article class="mod-body"><section class="objectives"><h2 class="h-small">%s</h2><p>%s</p><ol%s>%s</ol></section>' % (
            bi("Learning objectives", "أهداف التعلّم"), bi("After this module you should be able to:", "بعد هذه الوحدة ستكون قادرًا على:"), en_only,
            "".join("<li>%s</li>" % A(esc(o[0]), esc(o[1])) for o in mod["objectives"])))
        out.append(lock_panel(mod["series"]))
        out.append("</article></div>")
        out.append('\n</main>\n<script src="../main.js"></script>\n<script src="../unlock.js"></script>\n</body>\n</html>\n')
        return "".join(out)
    out.append('<div class="wrap mod-layout">')
    out.append('<nav class="mod-toc" aria-label="Contents"><p class="toc-title">%s</p><ol%s>%s<li><a href="#references">%s</a></li></ol></nav>'
               % (A("Contents", "المحتويات"), en_only, "".join(toc), A("References", "المراجع")))
    out.append('<article class="mod-body"%s>' % en_only)
    out.append('<section class="objectives"><h2 class="h-small">%s</h2><p>%s</p><ol>%s</ol>' % (
        A("Learning objectives", "أهداف التعلّم"), A("After this module you should be able to:", "بعد هذه الوحدة ستكون قادرًا على:"),
        "".join("<li>%s</li>" % A(esc(o[0]), esc(o[1])) for o in mod["objectives"])))
    if any(b[0] == "gl" for b in mod["blocks"]):
        gls = [b for b in mod["blocks"] if b[0] == "gl"]
        note = ["Boxed recommendations are paraphrased from the guideline named on each box, with that guideline's own grades."]
        if any(b[3] in GRADE_STRENGTH for b in gls):
            note.append("GRADE (used by AGA, ACG and the British Dietetic Association): a strong recommendation means most patients should receive the intervention; a conditional (or qualified) one means the choice depends on the patient's values, preferences and circumstances. Certainty of evidence is high, moderate, low or very low.")
        if any(b[3] and b[3] not in GRADE_STRENGTH for b in gls):
            note.append("ESC/EAS and ACC/AHA: Class I = recommended, IIa = should be considered (reasonable), IIb = may be considered, III = not recommended or harmful; Level A = several randomised trials or meta-analyses, B = one trial or large non-randomised studies, C = expert opinion or small studies.")
        note.append("Always read the full guideline before applying a recommendation.")
        out.append('<p class="small" id="grading">%s</p></section>' % A(
            " ".join(note), "التوصيات المؤطّرة مُعاد صياغتها من الإرشادات المذكورة على كل إطار مع درجاتها."))
    elif not any(b[0] == "rec" for b in mod["blocks"]):
        out.append("</section>")
    else:
        out.append('<p class="small" id="grading">%s</p></section>' % A(
            "Boxed recommendations are paraphrased from the EASL–EASD–EASO 2024 guideline, with its grades: evidence level from 1 (strongest) to 5; recommendation strong, weak or open; consensus is the panel's agreement (strong means at least 95%).",
            "التوصيات المؤطّرة مُعاد صياغتها من إرشادات EASL–EASD–EASO لعام 2024 مع درجاتها: مستوى الدليل من 1 (الأقوى) إلى 5؛ والتوصية قوية أو ضعيفة أو مفتوحة؛ والإجماع هو مدى اتفاق اللجنة (القوي يعني 95% على الأقل)."))
    out.extend(body)
    out.append('<h2 id="references">%s</h2><ol class="pubs small refs" lang="en" dir="ltr">' % A("References", "المراجع"))
    for i, k in enumerate(order, 1):
        text, url = src[k]
        out.append('<li id="ref-%d">%s <a href="%s" target="_blank" rel="noopener">%s</a></li>' % (i, esc(text), url, esc(url.replace("https://doi.org/", "doi:"))))
    out.append("</ol>")
    url = SITE + "modules/%s.html" % mod["slug"]
    out.append('<div class="cite-box"><h2 class="h-small">%s</h2><p lang="en" dir="ltr">Desoky M. %s. Metabolic Liver Academy, version %s. Updated %s. Available from: <a href="%s">%s</a></p></div>'
               % (A("How to cite this module", "كيفية الاستشهاد بهذه الوحدة"), esc(mod["title"]["en"]), ver, updated, url, url))
    out.append('<p class="fine">%s</p>' % A(
        "For education only. This module summarises published evidence and guidelines; it does not replace clinical judgement, full guidelines or local drug labels. It is not accredited for CME credit. <a href=\"../legal.html#disclaimer\">Disclaimer</a>.",
        "للتعليم فقط. تلخّص هذه الوحدة الأدلة والإرشادات المنشورة، ولا تغني عن التقدير السريري أو الإرشادات الكاملة أو نشرات الأدوية المحلية، وهي غير معتمدة لساعات التعليم الطبي المستمر. <a href=\"../legal.html#disclaimer\">إخلاء المسؤولية</a>."))
    out.append(page_record(S, mod["slug"], mod.get("src_file", ctx["src"])))
    out.append("</article></div>")
    out.append(FOOT.format(up="../"))
    return "".join(out)


# ------------------------------------------------------------------ share previews + search-engine data
def social_tags(soup, rel, lang):
    """Open Graph / Twitter tags: the title, text and picture shown when a page
    is shared on WhatsApp, LinkedIn, X or Telegram."""
    head = soup.head
    for el in head.find_all("meta", property=re.compile(r"^og:(title|description|image|url|type|site_name)")):
        el.decompose()
    title = soup.title.get_text() if soup.title else "Metabolic Liver Academy"
    d = head.find("meta", attrs={"name": "description"})
    desc = d["content"] if d is not None else ""
    url = SITE + ("ar/" if lang == "ar" else "") + rel
    # a main page uses its own picture (images/og/<page>-<lang>.png) when there is one
    own = "images/og/%s-%s.png" % (rel.replace(".html", "").replace("/", "-"), lang)
    img = SITE + (own if os.path.exists(os.path.join(ROOT, own)) else "images/og-%s.png" % lang)
    site = "أكاديمية الكبد والتمثيل الغذائي" if lang == "ar" else "Metabolic Liver Academy"
    kind = "article" if rel.startswith(("learn/", "ref/", "modules/")) else "website"
    for prop, val in (("og:type", kind), ("og:site_name", site), ("og:title", title), ("og:description", desc),
                      ("og:url", url), ("og:image", img), ("og:image:width", "1200"), ("og:image:height", "630"),
                      ("og:image:alt", site)):
        head.append(soup.new_tag("meta", attrs={"property": prop, "content": val}))
    for name, val in (("twitter:card", "summary_large_image"), ("twitter:title", title),
                      ("twitter:description", desc), ("twitter:image", img)):
        head.append(soup.new_tag("meta", attrs={"name": name, "content": val}))


def structured_data(soup, rel, lang):
    """JSON-LD for search engines: who publishes the site (Organization), who
    writes the pages (Person) and, on clinical pages, that the page is a
    MedicalWebPage with its audience and last update."""
    import json
    url = SITE + ("ar/" if lang == "ar" else "") + rel
    org = {"@type": "Organization", "@id": SITE + "#org",
           "name": "Metabolic Liver Academy", "alternateName": ["MLA", "أكاديمية الكبد والتمثيل الغذائي"],
           "url": SITE, "logo": SITE + "icons/icon-512.png",
           "founder": {"@id": SITE + "#founder"},
           "sameAs": [href for _, href in chrome.MLA_SOCIAL]}
    person = {"@type": "Person", "@id": SITE + "#founder", "name": FOUNDER["en"],
              "alternateName": [FOUNDER["ar"], "Mahmoud Desoky", "Desoky MS"],  # names used on publications
              "jobTitle": "Founder, Metabolic Liver Academy",
              "sameAs": FOUNDER["same_as"]}
    title = soup.title.get_text() if soup.title else ""
    d = soup.head.find("meta", attrs={"name": "description"})
    page = {"@id": url, "url": url, "name": title, "description": d["content"] if d is not None else "",
            "inLanguage": lang, "isPartOf": {"@id": SITE + "#website"}, "publisher": {"@id": SITE + "#org"}}
    if rel.startswith(("learn/", "ref/", "modules/")):
        lib = L if rel.startswith("learn/") else (R if rel.startswith("ref/") else M)
        page.update({"@type": "MedicalWebPage", "author": {"@id": SITE + "#founder"},
                     "dateModified": upd(lib, rel.rsplit("/", 1)[-1][:-5]),
                     "audience": {"@type": "PeopleAudience", "audienceType": "Patients and families"}
                     if rel.startswith("learn/") else {"@type": "MedicalAudience", "audienceType": "Clinician"},
                     "about": {"@type": "MedicalCondition", "name": "Metabolic dysfunction-associated steatotic liver disease (MASLD)"}})
    else:
        page["@type"] = "WebPage"
    graph = [org, person, page]
    if rel == "index.html":
        graph.append({"@type": "WebSite", "@id": SITE + "#website", "url": SITE,
                      "name": "Metabolic Liver Academy", "inLanguage": ["en", "ar"], "publisher": {"@id": SITE + "#org"}})
    tag = soup.new_tag("script", type="application/ld+json")
    tag.string = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    soup.head.append(tag)



# ------------------------------------------------------------------ security headers (as <meta>)
# GitHub Pages cannot send custom HTTP headers, so the Content Security Policy
# travels inside each page. It is strict: scripts and styles only from this
# site, plus the exact hash of each small inline script and style the build
# itself writes (the dark-mode boot, the Q&A search, the print stylesheet).
# Anything else inline is refused by the browser, so an injected script or
# a pasted onclick= cannot run. See SECURITY.md.
COUNTER_HOST = "https://drmahmouddesoky.goatcounter.com"  # the visit-counter pixel (main.js)
VIDEO_HOST = "https://www.youtube-nocookie.com"            # videos play here after the visitor presses play
# "Ask the Academy" (ask.html + ask.js): the Academy's own Cloudflare AI Search, which answers
# only from this website's pages. Only the ask page may connect to it. Keep in step with ask.js.
ASK_ID = "2aca7004-64b6-4a4e-ac76-5622b96cca54"
ASK_HOST = "https://%s.search.ai.cloudflare.com" % ASK_ID


def sha256_src(text):
    return "'sha256-%s'" % base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode("ascii")


def is_ask_page(soup):
    return soup.body is not None and soup.body.get("data-page") == "ask"


def csp_for(soup):
    """The policy for one page, with a hash for each inline <script> and <style>."""
    script_hashes, style_hashes = [], []
    for el in soup.find_all("script"):
        if el.get("src"):
            continue
        if el.get("type") and el["type"] != "text/javascript":
            continue  # application/ld+json is data for search engines, never run
        h = sha256_src(el.string or "")
        if h not in script_hashes:
            script_hashes.append(h)
    for el in soup.find_all("style"):
        h = sha256_src(el.string or "")
        if h not in style_hashes:
            style_hashes.append(h)
    return "; ".join([
        "default-src 'self'",
        "script-src 'self' " + " ".join(script_hashes),
        "style-src 'self' " + " ".join(style_hashes),
        "img-src 'self' data: " + COUNTER_HOST,
        "font-src 'self'",
        "connect-src 'self'" + (" " + ASK_HOST if is_ask_page(soup) else ""),
        "frame-src " + VIDEO_HOST,
        "media-src 'self'",
        "manifest-src 'self'",
        "worker-src 'self'",
        "object-src 'none'",
        # the "page not found" page is served at any address, so it carries <base href="/">;
        # 'self' still forbids pointing the base at another site
        "base-uri " + ("'self'" if soup.find("base") is not None else "'none'"),
        "form-action 'self'",
        "upgrade-insecure-requests",
    ]).strip()


def add_security_meta(soup):
    """Content Security Policy and referrer policy, right after <meta charset>."""
    head = soup.head
    for el in head.find_all("meta", attrs={"http-equiv": re.compile("^Content-Security-Policy$", re.I)}):
        el.decompose()
    for el in head.find_all("meta", attrs={"name": "referrer"}):
        el.decompose()
    charset = head.find("meta", charset=True)
    ref = soup.new_tag("meta", attrs={"name": "referrer", "content": "strict-origin-when-cross-origin"})
    csp = soup.new_tag("meta", attrs={"http-equiv": "Content-Security-Policy", "content": csp_for(soup)})
    if charset is not None:
        charset.insert_after(csp)
        csp.insert_after(ref)
    else:
        head.insert(0, ref)
        head.insert(0, csp)


# ------------------------------------------------------------------ split one bilingual page
def split(src_html, rel, lang):
    """rel = output path relative to the language root, e.g. 'learn/biopsy.html'."""
    soup = BeautifulSoup(src_html, "html.parser")
    for el in soup.select('[data-lang="%s"]' % OTHER[lang]):
        el.decompose()
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    h = soup.html
    h["lang"] = lang
    h["dir"] = "rtl" if lang == "ar" else "ltr"
    t = soup.title
    if t is not None and t.get("data-title-" + lang):
        t.string = t["data-title-" + lang]
    if t is not None:
        for a in ("data-title-en", "data-title-ar"):
            if a in t.attrs:
                del t[a]
    d = soup.find("meta", attrs={"name": "description"})
    if d is not None:
        if lang == "ar" and d.get("data-ar"):
            d["content"] = d["data-ar"]
        if "data-ar" in d.attrs:
            del d["data-ar"]

    # form hints: placeholder="English" data-placeholder-ar="Arabic"
    for el in soup.select("[data-placeholder-ar]"):
        if lang == "ar":
            el["placeholder"] = el["data-placeholder-ar"]
        del el["data-placeholder-ar"]

    # Arabic pages live one folder deeper: shared files need "../"
    if lang == "ar":
        for tag, attr in (("link", "href"), ("script", "src"), ("img", "src"), ("a", "href")):
            for el in soup.find_all(tag):
                v = el.get(attr)
                if not v or SKIP.match(v):
                    continue
                path = v.split("#")[0].split("?")[0]
                if path.endswith(".html") or path == "":
                    continue  # page links stay inside the Arabic site
                el[attr] = "../" + v
        for el in soup.find_all(["img", "source"], srcset=True):
            el["srcset"] = ", ".join(
                s if SKIP.match(s) else "../" + s
                for s in (x.strip() for x in el["srcset"].split(",")))

    # wide tables scroll sideways on phones: let keyboard users reach and scroll them
    for w in soup.select("div.table-wrap"):
        cap = w.find("caption")
        prev = w.find_previous(["h2", "h3", "h4"])
        label = (cap or prev).get_text(" ", strip=True) if (cap or prev) else ("جدول" if lang == "ar" else "Table")
        w["tabindex"] = "0"
        w["role"] = "region"
        w["aria-label"] = label

    # installable web app: manifest, theme colour, home-screen icon
    head = soup.head
    up_site = "../" * rel.count("/") + ("../" if lang == "ar" else "")
    head.append(soup.new_tag("link", rel="manifest", href=up_site + "manifest.webmanifest"))
    head.append(soup.new_tag("meta", attrs={"name": "theme-color", "content": "#0F5FA8"}))
    head.append(soup.new_tag("link", rel="apple-touch-icon", href=up_site + "icons/apple-touch-icon.png"))

    # dark mode: apply a saved choice before the page paints (no white flash)
    for el in head.find_all("meta", charset=True) + head.find_all("meta", attrs={"name": "viewport"}):
        el.decompose()  # re-added first, ahead of the dark-mode script
    boot = soup.new_tag("script")
    boot.string = chrome.THEME_BOOT
    head.insert(0, boot)
    head.insert(0, soup.new_tag("meta", attrs={"name": "color-scheme", "content": "light dark"}))
    head.insert(0, soup.new_tag("meta", attrs={"name": "viewport", "content": "width=device-width, initial-scale=1"}))
    head.insert(0, soup.new_tag("meta", charset="utf-8"))

    # the small font list files go straight into the page (one less request
    # before the first paint); their font paths are made relative to this page
    for el in head.find_all("link", rel="stylesheet"):
        href = el.get("href", "")
        if href.endswith(("fonts/fonts.css", "fonts/serif.css")):
            with open(os.path.join(ROOT, "fonts", href.rsplit("/", 1)[1]), encoding="utf-8") as f:
                css_txt = f.read()
            css_txt = re.sub(r"/\*.*?\*/", "", css_txt, flags=re.S).strip()
            css_txt = re.sub(r"url\(([^)]+)\)", lambda m: "url(%sfonts/%s)" % (up_site, m.group(1)), css_txt)
            style = soup.new_tag("style")
            style.string = css_txt
            el.replace_with(style)

    # scripts at the end of the page: download in the background, run in order
    # once the page is read (they no longer hold up the first paint)
    for el in soup.find_all("script", src=True):
        el["defer"] = ""

    # fonts the first screen needs: fetch them straight away, so the text does not
    # change font (and move) a moment after the page appears
    # (Arabic pages also use the bold Latin font: headings often contain MASLD, MASH, FIB-4)
    first_fonts = (("ibm-plex-sans-arabic-arabic-400-normal", "ibm-plex-sans-arabic-arabic-600-normal",
                    "ibm-plex-sans-latin-600-normal")
                   if lang == "ar" else ("ibm-plex-sans-latin-400-normal", "ibm-plex-sans-latin-600-normal"))
    if rel.startswith("modules/"):  # teaching modules are set in a serif face
        first_fonts += (("noto-naskh-arabic-arabic-400-normal",) if lang == "ar"
                        else ("source-serif-4-latin-400-normal", "source-serif-4-latin-600-normal"))
    if rel == "index.html":  # the home headline ends in a decorative face
        first_fonts += (("noto-naskh-arabic-arabic-600-normal",) if lang == "ar"
                        else ("source-serif-4-latin-400-italic",))
    if lang == "ar" and rel == "radar.html":  # the paper list is in English
        first_fonts += ("ibm-plex-sans-latin-400-normal",)
    css = head.find("link", rel="stylesheet") or head.find("style")
    for name in first_fonts:
        css.insert_before(soup.new_tag("link", rel="preload", href=up_site + "fonts/%s.woff2" % name,
                                       attrs={"as": "font", "type": "font/woff2", "crossorigin": ""}))

    # tab icon: one SVG file (plus a PNG for older browsers) instead of an inline data link
    for el in soup.find_all("link", rel="icon"):
        el.decompose()
    head.append(soup.new_tag("link", rel="icon", href=up_site + "favicon.svg", type="image/svg+xml"))
    head.append(soup.new_tag("link", rel="icon", href=up_site + "icons/favicon-32.png", type="image/png", sizes="32x32"))

    social_tags(soup, rel, lang)
    structured_data(soup, rel, lang)

    # language alternates + canonical
    url_en = SITE + rel
    url_ar = SITE + "ar/" + rel
    for hl, href in (("en", url_en), ("ar", url_ar)):
        head.append(soup.new_tag("link", rel="alternate", hreflang=hl, href=href))
    head.append(soup.new_tag("link", rel="alternate", hreflang="x-default", href=url_en))
    head.append(soup.new_tag("link", rel="canonical", href=url_ar if lang == "ar" else url_en))
    head.append(soup.new_tag("meta", property="og:locale", content="ar_SA" if lang == "ar" else "en_GB"))
    add_security_meta(soup)  # last: the hashes must cover the final inline scripts and styles
    return str(soup)


def courses_listing(live):
    """Professional Portal sections for the courses that are live (none while they are hidden)."""
    out = []
    for series in live:
        c = C.SERIES[series]
        out.append('<section class="section" id="%s"><div class="wrap"><h2>%s</h2><p class="read muted">%s</p><ol class="module-list">'
                   % (c["anchor"], bi(esc(c["en"]), esc(c["ar"])), bi(esc(c["lead_en"]), esc(c["lead_ar"]))))
        for m in course_modules(series):
            tag = (bi("Access code", "برمز دخول") if m.get("locked") else bi("Open to all", "متاحة للجميع"))
            out.append('<li class="ready"><a href="modules/%s.html"><strong>%s</strong><span class="muted small">%s · %s</span></a></li>'
                       % (m["slug"], bi("Module %d. %s" % (m["number"], esc(m["title"]["en"])), "الوحدة %d. %s" % (m["number"], esc(m["title"]["ar"]))),
                          bi("About %d minutes" % m["minutes"], "نحو %d دقيقة" % m["minutes"]), tag))
        out.append("</ol></div></section>")
    return "\n".join(out)


_SKIP = re.compile(r"(<(script|style|title|option|textarea)\b.*?</\2>|<[^>]*>)", re.S)


def ltr_signs(page):
    """Arabic pages: keep "<", ">", "≤", "≥" with their numbers left-to-right, so a
    right-to-left line never shows them mirrored (">=65" turning into "<=65")."""
    out, i = [], 0
    for m in _SKIP.finditer(page):
        out.append(FG.ltr_cmp(page[i:m.start()]))
        out.append(m.group(0))
        i = m.end()
    out.append(FG.ltr_cmp(page[i:]))
    page = "".join(out)
    return re.sub(r'<bdi dir="ltr">(<bdi dir="ltr">[^<]*</bdi>)</bdi>', r"\1", page)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def search_entry(html_text, rel):
    """Title, headings and the start of the text of one built page."""
    if rel in ("search.html", "expert.html", "ask.html"):
        return None
    main_el = BeautifulSoup(html_text, "html.parser").find("main")
    h1 = main_el.find("h1") if main_el else None
    if not h1:
        return None
    for el in main_el.select("script, style, noscript"):
        el.decompose()
    clean = lambda s: " ".join(s.split())
    return {"u": rel, "t": clean(h1.get_text()),
            "h": clean(" ".join(h.get_text(" ") for h in main_el.find_all(["h2", "h3"])))[:600],
            "x": clean(main_el.get_text(" "))[:1800]}


def main():
    pages = {}
    for name in sorted(os.listdir(os.path.join(ROOT, "src"))):
        if name.endswith(".html") and not name.startswith("_"):
            with open(os.path.join(ROOT, "src", name), encoding="utf-8") as f:
                pages[name] = f.read()
    pages["learn.html"] = learn_index()
    for it in L.ITEMS:
        pages["learn/%s.html" % it["slug"]] = learn_page(it)
    for mod in M.MODULES + G.MODULES:
        pages["modules/%s.html" % mod["slug"]] = module_page(mod)
    live = [s for s, c in C.SERIES.items() if c.get("live")]  # hidden courses get no pages at all
    n_course = 0
    for series in live:
        for mod in course_modules(series):
            pages["modules/%s.html" % mod["slug"]] = module_page(mod, locked=mod.get("locked", False))
            n_course += 1
    pages["academy.html"] = pages["academy.html"].replace("%%COURSES%%", courses_listing(live))
    pages["guides.html"] = guide_share_buttons(pages["guides.html"])
    pages["ref.html"] = ref_index()
    for pg in R.PAGES:
        pages["ref/%s.html" % pg["slug"]] = ref_page(pg)

    # live counts for the home page tiles
    with open(os.path.join(ROOT, "calc.js"), encoding="utf-8") as f:
        calc_src = f.read()
    n_calc = len(re.findall(r"^      id: '", calc_src, re.M)) + len(re.findall(r"^    \{ g: '", calc_src, re.M))
    counts = {"N_LEARN": len(L.ITEMS), "N_MOD": len(M.MODULES) + len(G.MODULES) + n_course, "N_REF": len(R.PAGES), "N_CALC": n_calc,
              "N_GUIDES": pages["guides.html"].count('class="guide"')}
    for k, v in counts.items():
        for name in ("index.html", "patients.html"):
            pages[name] = pages[name].replace("%%" + k + "%%", str(v))

    index = {"en": [], "ar": []}  # for the site search (search.html)
    for rel, src in pages.items():
        src = chrome.add_chrome(src, rel)
        for lang, prefix in (("en", ""), ("ar", "ar/")):
            out = split(src, rel, lang)
            if lang == "ar":
                out = ltr_signs(out)
            write(prefix + rel, out)
            entry = search_entry(out, rel)
            if entry:
                index[lang].append(entry)
    for entries in index.values():
        entries.sort(key=lambda e: e["u"])
    write("data/search-index.js", "/* made by build.py - do not edit */\nwindow.MLA_SEARCH = %s;\n"
          % json.dumps(index, ensure_ascii=False, separators=(",", ":")))

    urls = []
    for rel in sorted(pages):
        if rel in ("expert.html", "ask.html", "search.html"):
            continue  # expert.html: a template filled from data/experts.js; ask.html: the AI helper, not content
        loc = "" if rel == "index.html" else rel
        urls.append(
            "  <url><loc>%s%s</loc>"
            '<xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
            '<xhtml:link rel="alternate" hreflang="ar" href="%sar/%s"/></url>' % (SITE, loc, SITE, loc, SITE, loc))
        urls.append(
            "  <url><loc>%sar/%s</loc>"
            '<xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
            '<xhtml:link rel="alternate" hreflang="ar" href="%sar/%s"/></url>' % (SITE, loc, SITE, loc, SITE, loc))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(urls) + "\n</urlset>\n")
    # "page not found": English chrome, both languages in the body, no Arabic copy
    with open(os.path.join(ROOT, "src", "_404.html"), encoding="utf-8") as f:
        nf = f.read().replace("%%THEME_BOOT%%", chrome.THEME_BOOT)
    nf = chrome.add_chrome(nf, "404.html")
    nf = re.sub(r'<span data-lang="ar">.*?</span>', "", nf)
    nf = nf.replace('<span data-lang="en">', "<span>")
    nf = nf.replace('href="ar/404.html"', 'href="ar/index.html"')
    nf_soup = BeautifulSoup(nf, "html.parser")
    add_security_meta(nf_soup)
    write("404.html", str(nf_soup))
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % SITE)
    # RFC 9116: where security researchers should report a problem (see SECURITY.md)
    write(".well-known/security.txt",
          "Contact: mailto:%s\n"
          "Expires: %s\n"
          "Preferred-Languages: en, ar\n"
          "Canonical: %s.well-known/security.txt\n"
          "Policy: %s/blob/main/SECURITY.md\n" % (chrome.CONTACT_EMAIL, SECURITY_TXT_EXPIRES, SITE, REPO))
    print("Built %d pages x 2 languages" % len(pages))


if __name__ == "__main__":
    main()
