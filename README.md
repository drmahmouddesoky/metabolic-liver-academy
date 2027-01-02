# Metabolic Liver Academy (MLA)

Free, bilingual (English + Arabic) education on fatty liver disease (MASLD and MASH)
for patients and doctors. Founded by Dr. Mahmoud Al Desoky.

Live at: https://metabolicliveracademy.org/ (the old github.io address forwards here)

## How the site is built

- `src/*.html`: the page sources, with English and Arabic side by side.
- `content/learn.py`: the patient Q&A library (English + Arabic).
- `content/ref.py`: the doctors' reference library (English + Arabic).
- `content/modules.py`: teaching modules (textbook-chapter pages with graded recommendations, figures, a case and a quiz).
- `chrome.py`: the header, main menu and footer shared by every page (and the founder's name, `FOUNDER`).
- `src/_404.html`: the "page not found" page (built into `404.html`, English and Arabic together).
- `build.py`: turns these into the real pages.
  - English pages at the site root (e.g. `patients.html`, `learn/fibroscan.html`)
  - Arabic pages under `ar/` (e.g. `ar/patients.html`), so Google can find them in Arabic
  - `sitemap.xml` for search engines

Run `python3 build.py` after changing anything in `src/` or `content/`, then commit everything.
Do not edit the generated `*.html` files directly; they are overwritten by the build.

**News, events, videos and experts need no build.** Edit `data/news.js`, `data/lectures.js` or
`data/experts.js` on GitHub and commit.

`SECURITY.md` explains the site's security measures and how to report a problem;
The course plan and the medical review checklist are kept privately by the founder, not in this public repository. `ASSETS.md` records where every image comes from and its licence; update it when you add an image.

`tests/test_csp.py` checks that every built page carries its Content Security Policy and has no
inline handlers or styles (the policy would block them). Use classes from `style.css` instead of
`style="..."`, and `data-` attributes plus `main.js` instead of `onclick=`.

`tests/test_fib4.py`, `tests/test_nfs.py` and `tests/test_calcs.py` check the calculators (known values and cut-off edges). Run them before changing a calculator. `tests/test_edges.py` checks that bad inputs (blank, zero, negative, text, extreme) are rejected safely.

Fonts are self-hosted in `fonts/` (IBM Plex, SIL Open Font License), so pages make no requests to Google.

| Source | Page |
| --- | --- |
| `src/index.html` | Home: two doors (patient / doctor), fibrosis scale, events, news, videos |
| `src/patients.html` | Patient Portal: plain guide, risk check, liver journey, questions, urgent care |
| `content/learn.py` | Patient Q&A: `learn.html` plus one page per question (includes Ramadan, regional food and medicine pages). `PAGE_UPDATED` gives a page its own "last updated" date |
| `content/ref.py` | Doctors' reference: `ref.html` plus one page per topic, including the Landmark Trial Explorer (`landmark-trials`) and Case of the Month pages (group `cases`, slug `case-YYYY-MM`) |
| `src/academy.html` | Professional Portal: hubs, learning by role, FIB-4 and NFS calculators, lectures |
| `src/calculators.html` + `calc.js` | Calculator hub: Agile 3+, Agile 4, FAST, FibroScan explainer, FLI, HSI, HOMA-IR, BMI and waist-to-height (each with its original paper) |
| `src/guidance.html` | Fibrosis pathway, lifestyle, drugs, surgery, heart risk, special groups, sources |
| `src/guides.html` | Printable patient guides: plate, shopping, walking plan, Ramadan |
| `src/livo.html` | Mr. Livo's World: family cartoon videos (YouTube code goes in `data-id` on the cover button) |
| `src/lectures.html` | Lectures: Arabic patient videos (play on the page) and professional talks |
| `src/experts.html`, `src/expert.html` | Meet the Expert: expert cards with filters, and one interview page per expert (from `data/experts.js`) |
| `src/radar.html` | Publication Radar: daily PubMed papers (Global and MENA) |
| `src/news.html` | News and events with filters |
| `src/about.html` | Mission, founder, publications |
| `src/links.html` | Useful links: hepatology and gastroenterology societies, foundations, patient groups |
| `src/partners.html` | Partners and independence (no partners yet) |
| `src/contact.html` | Contact: email and LinkedIn only |
| `src/join.html` | Join us: research volunteer roles and an application form (`join.js`) that prepares an email to info@ |
| `src/legal.html` | Disclaimer, privacy, conflicts of interest, editorial policy, terms |

## Locked courses (access codes)

The newer physician courses (lipids, bowel health, obesity; registry in `content/courses.py`)
keep Module 1 open to everyone and lock the others.

- The readable text of locked modules lives only in the founder's **private** repository
  (`courses/<course>.py`), with the course key and the access codes (`access/<course>.json`).
  Never copy those two folders here; `.gitignore` and the CI check refuse them.
- `scripts/lock_modules.py --source ../mla-courses` encrypts every locked module into
  `locked/<course>/` (AES-256-GCM), writes the public title list (`index.json`) and the
  wrapped keys for active codes (`keys.json`), then rebuilds the site.
- A visitor types a code; `unlock.js` checks it in the browser, opens the module and
  remembers the course on that device. Nothing is sent to a server.
- No code yet? The **Request access** form on each locked page prepares an email to the
  Academy with the person's name, email, profession, institution and reason.
- Approving someone: `--new-codes lipids 1 --label "Dr Name, email"` prints a personal code;
  email it to them. `--list lipids` shows who holds which code.
- Withdrawing access: `--revoke CODE`. The course key changes, the code stops working on
  every device, and other learners simply type their own code once more.
- Pocket handbook (optional): put `handbooks/<course>.en.pdf` and/or `handbooks/<course>.ar.pdf`
  in the private repository and run the tool. Each PDF is encrypted with the course key
  (`locked/<course>/handbook.<lang>.json`); once a learner unlocks the course, a
  **Pocket handbook** box with download buttons appears under the learning objectives.
  Withdrawing a code re-encrypts the handbook too.
- A course stays hidden (no pages, no links) until `"live": True` in `content/courses.py`.
- `tests/test_locked.py` checks all of this end to end in a real browser.

## Posting news or an event (the file you will use most)

1. On GitHub, open `data/news.js` and click the pencil icon.
2. Copy the example block at the top (between `{` and `},`).
3. Paste it below the line `window.MLA_NEWS = [`.
4. Fill in the values. Keep the "quotes" and the comma after `}`.
   - `type`: `"health"` (health news), `"events"` (conferences, webinars) or `"mine"` (Academy activities)
   - `date`: `"2026-11-14"` (year-month-day)
   - For events, add `time` (Riyadh time) and `gmt`.
5. Click **Commit changes**. The site updates in a minute or two.

Copyright rule: never paste a whole article. Write two or three sentences in your
own words and link to the source.

## Adding an expert (Meet the Expert)

1. On GitHub, open `data/experts.js` and click the pencil icon.
2. Copy one whole sample block (from `{` to `},`) and paste it below the line `window.MLA_EXPERTS = [`.
3. Fill in the values (the top of the file explains each one). Keep the "quotes".
4. Delete the line `sample: true`.
5. Set `approved: true` only when you hold the expert's **written** approval of their bio,
   photo and interview. Without it, the entry is never shown.
6. For a photo, upload it to `images/experts/` (square, about 600 x 600) and put its path in `photo`.
7. Click **Commit changes**. The expert appears on Meet the Expert in a minute or two, with a page
   at `expert.html?id=...`. If you add a `session` date, it also shows on the home page until that day.

Delete the three sample blocks once you have real experts.

## Adding a video or talk

Open `data/lectures.js`. Videos need the YouTube id (the code after `watch?v=`).

## Writing in two languages

In `src/`, every piece of text is written twice, side by side:

```html
<span data-lang="en">English text</span><span data-lang="ar">النص العربي</span>
```

The build keeps only the English text in the English pages and only the Arabic text in the Arabic pages.

Language rule (decided November 2026):

- Patient content (Q&A, guides, patient pages) is always written in both languages.
- Physician teaching modules are written in English, with an Arabic header, summary and key messages
  (mark the module `en_only` as in `content/gi_modules.py`). The body is translated only when there is
  demand for it.

## Publication Radar (updates itself)

`radar.html` lists new MASLD / MASH and obesity papers from PubMed, with a Global tab and a MENA tab.

- A GitHub robot (`.github/workflows/radar.yml`) runs every day at 06:17 Riyadh time.
- It runs `scripts/radar_fetch.py`, which searches PubMed and rewrites `data/radar.js` (all papers)
  and `data/radar-recent.js` (the last 32 days, loaded first so the page opens fast; the full list
  loads only when a visitor picks 90 days or All).
- You never need to edit these files. To update now: GitHub > **Actions** > **Publication Radar** > **Run workflow**.
- To change the topics or the countries, edit the word lists at the top of `scripts/radar_fetch.py`.
- Visitors' browsers never contact PubMed; they only read `data/radar.js`.

## Privacy

The tools run only in the visitor's browser. Nothing they type is stored or sent.
There is no tracking and no cookies. Pages load nothing from other websites,
except the private visit counter below.

## Private visit counter (only you see the numbers)

The site counts visits with GoatCounter (free, no cookies, no personal data,
so no cookie banner is needed). It works through a single one-pixel image request made by
`main.js`; no GoatCounter script runs on the site, so the page's Content Security Policy
allows no outside code at all. The numbers appear only on your own dashboard,
https://drmahmouddesoky.goatcounter.com, never on the site. It is switched on
(`var GOATCOUNTER = 'drmahmouddesoky';` in `main.js`).

How it was set up:

1. Signed up at https://www.goatcounter.com with the site code `drmahmouddesoky`.
2. Keep "Allow public access to the dashboard" switched off in GoatCounter's settings.
3. In `main.js`, the code sits between the quotes: `var GOATCOUNTER = 'drmahmouddesoky';`.

To switch it off again, empty the quotes.

Founder's desk: https://metabolicliveracademy.org/stats is a private page of control buttons (also Google Search Console, Cloudflare, GitHub, pull requests, Actions and Claude Code),
**Visitors** (the GoatCounter dashboard) and **Mailing list** (beehiiv), and a switch
"Don't count my visits on this device" (sets `mla-no-count` in that browser; `main.js` then
skips the count). Files: `stats/index.html`, `stats/desk.css`, `stats/desk.js`, hand-written,
not touched by `build.py`. It is not in the menu, sitemap or search engines, and both
dashboards ask for their own login, so the numbers stay private.

## Mailing list (beehiiv)

Every page has a "Stay in touch" strip above the footer with **Join our mailing list** and
**Contact us**. "Join our mailing list" opens the Academy's beehiiv page,
`https://metabolic-liver-academy.beehiiv.com/subscribe` (set in `main.js`). If that line is
emptied, the button falls back to an email to
the Academy with "Subscribe" in the subject.

To connect beehiiv (free plan; past issues also become public web pages):
1. Sign up at https://www.beehiiv.com and create a publication called "Metabolic Liver Academy".
2. In **Settings**, switch on **double opt-in** (people confirm by email), and switch **off**
   any ad network, "Boosts" or recommendations, so no adverts appear in Academy emails.
3. Copy your publication's subscribe page link (it looks like
   `https://<your-name>.beehiiv.com/subscribe`).
4. On GitHub, open `main.js`, find `var NEWSLETTER_URL = '';` and paste the link between the quotes.
   Click **Commit changes**. Every "Join our mailing list" button now opens your subscribe page.

To send a newsletter: **Start writing** in beehiiv. Keep each email short, link to the site,
write Arabic and English as separate sections, and never include patient details.

## Menu, dark mode, share pictures and the app

- The header, side menu and footer are written into every page by `build.py`, from `chrome.py`.
  On computers the menu sits down the left side (right side in Arabic); on phones the menu button slides it in.
  To change a menu item, edit `MENU` in `chrome.py` and run `python3 build.py`.
- `main.js` makes the menu, dark mode switch, share buttons and "Install app" button work.
- Dark mode follows the visitor's phone or computer; the moon/sun button switches it and is remembered.
- Share pictures (shown on WhatsApp, LinkedIn, X): `images/og-en.png`, `images/og-ar.png` and one per
  main page in `images/og/`. To redraw them after changing a page title, see `scripts/make_share_images.js`.
  Each patient question, course module and reference page also has its own preview (`images/og/`) and a square
  card; each printable guide has a square
  "Share as picture" card (`images/cards/`). After changing a title or its short
  summary, redraw them with `scripts/make_page_cards.js`, then run `python3 build.py`.
- `manifest.webmanifest`, `sw.js` and `icons/` make the site installable on phones. `sw.js` always loads the newest pages when online and keeps the last copy for offline use.

## Changing the founder's name

Edit `FOUNDER` at the top of `chrome.py` (English and Arabic), run `python3 build.py`, and commit.
The name updates in the footer, page records and search-engine data. The About page text
(`src/about.html`) is edited by hand.

## Your domain (done)

The site lives at https://metabolicliveracademy.org/ (bought on Cloudflare, hosted free on GitHub Pages).

- The `CNAME` file holds the domain. Do not delete it.
- `build.py` has `SITE = "https://metabolicliveracademy.org/"`. Every page address, the sitemap,
  `robots.txt` and share pictures come from this line.
- The DNS records (four `A` records and a `www` `CNAME`) are set in Cloudflare. Leave them as they are.
- GitHub sends visitors from the old github.io address to the new domain, so old links keep working.
  Your personal page at drmahmouddesoky.github.io is not affected.
- Google Search Console: the sitemap to submit is https://metabolicliveracademy.org/sitemap.xml.

## Ask Mr. Livo (AI helper)

`ask.html` (built from `src/ask.html`) with `ask.js`. Questions go to the Academy's own
Cloudflare AI Search instance **mla-site** (dashboard: AI Search > mla-site), which has read
the site's pages (sitemap crawl, `main` content only, re-read every 24 hours) and answers only
from them. Its rules (education only, no personal advice, same language, short answers) are the
instance's **system prompt** in Settings > Generation.

- Public address: `https://2aca7004-64b6-4a4e-ac76-5622b96cca54.search.ai.cloudflare.com`
  (`ASK_ID` in `build.py` and `ASK_HOST` in `ask.js` must match).
- Only the ask page may connect there (its Content Security Policy); no outside code runs.
- Answers are shown as plain text; source links are kept to this site only.
- Named **Mr. Livo** (the Academy's cartoon liver, `images/livo/`): "Ask Mr. Livo" in the side menu (chrome.py, `nav-ai`) and the top-bar button; his face also marks each answer (`style.css`, `.ask-msg.bot`). The page itself is `noindex` and not in the sitemap (it has no content of its own).
- Model: `MODEL` in ask.js (DeepSeek V4 Flash; the default model mixed stray foreign words into Arabic).
- To switch it off: Cloudflare > AI Search > mla-site > Public endpoint.
