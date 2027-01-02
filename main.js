/* ============================================================
   Metabolic Liver Academy – shared script
   - Makes the menu, dark mode and language switch work (they are built by build.py)
   - English / Arabic switch (remembers the choice in this browser)
   - News list, video list, risk checklist, FIB-4 calculator
   Nothing typed into the tools is sent anywhere or stored.
   No code from any other website runs on these pages (see SECURITY.md).
   ============================================================ */
(function () {
  'use strict';

  /* ---------- Not inside another site's frame ----------
     Pages are meant to be opened directly. If another site embeds one in a
     frame (clickjacking), the page jumps out of the frame. GitHub Pages
     cannot send the X-Frame-Options header, so this is done here. */
  if (window.top !== window.self) {
    try { window.top.location.href = window.location.href; } catch (e) { document.documentElement.hidden = true; }
  }

  /* Links that come from the data files (news, talks, experts) may only use
     http(s), mailto or tel, or be a path on this site. Anything else is dropped. */
  function safeUrl(u) {
    u = String(u == null ? '' : u).trim();
    if (!u) return '';
    if (/^(https?:|mailto:|tel:)/i.test(u)) return u;
    if (/^[a-z][a-z0-9+.-]*:/i.test(u)) return '';   /* javascript:, data:, vbscript: ... */
    return u;
  }

  /* ---------- Language ----------
     Each page is built in one language: English pages at the site root,
     Arabic pages under /ar/. The page's own <html lang> decides. */
  var html = document.documentElement;
  if (html.lang !== 'ar') html.lang = 'en';
  html.dir = html.lang === 'ar' ? 'rtl' : 'ltr';
  /* Path from this page back to its language root ("" or "../") */
  var ROOT = document.body.getAttribute('data-root') || '';

  function t(en, ar) { return html.lang === 'ar' ? ar : en; }
  function bi(en, ar) {
    return '<span data-lang="en">' + en + '</span><span data-lang="ar">' + ar + '</span>';
  }

  /* ---------- Header and main menu ----------
     The header, menu and footer are written into every page by build.py
     (see chrome.py). This script only makes them interactive:
     - phones and tablets: the menu button slides the menu in
     - Patients / Physicians / About open in place (the current one starts open)
     - the moon/sun button switches dark mode (remembered in this browser) */
  var nav = document.getElementById('site-nav');
  var menuBtn = document.querySelector('.menu-btn');
  var shade = document.querySelector('.nav-shade');
  function setMenu(open) {
    document.body.classList.toggle('nav-open', open);
    if (menuBtn) menuBtn.setAttribute('aria-expanded', open);
    if (shade) shade.hidden = !open;
  }
  if (nav && menuBtn) {
    menuBtn.addEventListener('click', function () { setMenu(!document.body.classList.contains('nav-open')); });
    if (shade) shade.addEventListener('click', function () { setMenu(false); });
    var closeBtn = nav.querySelector('.nav-close');
    if (closeBtn) closeBtn.addEventListener('click', function () { setMenu(false); menuBtn.focus(); });
    menuBtn.addEventListener('click', function () {
      if (document.body.classList.contains('nav-open') && closeBtn) closeBtn.focus();
    });
    Array.prototype.forEach.call(nav.querySelectorAll('.nav-toggle'), function (b) {
      b.addEventListener('click', function () {
        b.setAttribute('aria-expanded', b.getAttribute('aria-expanded') !== 'true');
      });
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && document.body.classList.contains('nav-open')) { setMenu(false); menuBtn.focus(); }
    });
  }

  /* Dark mode. The page's <head> applies a saved choice before it paints;
     with no saved choice the site follows the phone or computer setting. */
  var themeBtn = document.querySelector('.theme-btn');
  function isDark() {
    var t = html.getAttribute('data-theme');
    return t ? t === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  if (themeBtn) {
    themeBtn.setAttribute('aria-pressed', isDark());
    themeBtn.addEventListener('click', function () {
      var next = isDark() ? 'light' : 'dark';
      html.setAttribute('data-theme', next);
      themeBtn.setAttribute('aria-pressed', next === 'dark');
      try { localStorage.setItem('mla-theme', next); } catch (e) { /* private mode: not remembered */ }
    });
  }

  var yr = document.querySelector('.site-footer .year');
  if (yr) yr.textContent = new Date().getFullYear();

  /* ---------- Share buttons (Q&A cards and pages) ----------
     The message shared is the title (a question, a module or a reference page),
     its short summary, then the link.
     The menu floats above the page (fixed position), so cards below can
     never cover it; it opens upwards when there is no room underneath.
     Facebook and LinkedIn do not accept ready-made text, so for them the
     message is copied first and the person pastes it into the post.
     "Share as picture" sends the question's picture card (made by
     scripts/make_page_cards.js) through the phone's share sheet; on a
     computer it saves the picture and copies the text. Instagram does the
     same, since Instagram posts need a picture. "More apps" (phones and some browsers) opens the
     device's own share sheet with every app installed. */
  function closeShare(back) {
    var old = document.querySelector('.share-pop');
    if (!old) return null;
    old.remove();
    if (back && old._for) old._for.focus();
    return old;
  }
  function placeShare(pop) {
    var r = pop._for.getBoundingClientRect(), gap = 6, edge = 8;
    var w = pop.offsetWidth, h = pop.offsetHeight, vw = document.documentElement.clientWidth, vh = window.innerHeight;
    var left = html.dir === 'rtl' ? r.left : r.right - w;
    left = Math.max(edge, Math.min(left, vw - w - edge));
    var top = r.bottom + gap;
    if (top + h > vh - edge) top = r.top - gap - h >= edge ? r.top - gap - h : Math.max(edge, vh - h - edge);
    pop.style.left = left + 'px';
    pop.style.top = top + 'px';
  }
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, fail) {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      var done = false;
      try { done = document.execCommand('copy'); } catch (e) { /* not allowed */ }
      ta.remove();
      if (done) ok(); else fail();
    });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.share-btn');
    if (!b) {
      var open = document.querySelector('.share-pop');
      if (open && !open.contains(e.target)) closeShare(false);
      return;
    }
    e.preventDefault();
    var old = closeShare(false);
    if (old && old._for === b) return;
    var url = new URL(b.getAttribute('data-share'), location.href).href;
    var title = b.getAttribute('data-title-' + html.lang) || document.title;
    var answer = b.getAttribute('data-text-' + html.lang) || '';
    var lead = answer ? title + '\n\n' + answer : title;
    var message = lead + '\n\n' + t('Read more: ', 'اقرأ المزيد: ') + url;
    var slug = b.getAttribute('data-card');
    var card = slug ? '/images/cards/' + slug + '-' + html.lang + '.jpg' : '';
    var u = encodeURIComponent(url), L = encodeURIComponent(lead), M = encodeURIComponent(message);
    var items = [
      ['WhatsApp', 'واتساب', 'https://wa.me/?text=' + M],
      ['Telegram', 'تيليجرام', 'https://t.me/share/url?url=' + u + '&text=' + L],
      ['Facebook', 'فيسبوك', 'https://www.facebook.com/sharer/sharer.php?u=' + u, 'paste'],
      ['LinkedIn', 'لينكدإن', 'https://www.linkedin.com/sharing/share-offsite/?url=' + u, 'paste'],
      ['X', 'X', 'https://x.com/intent/post?text=' + L + '&url=' + u],
      ['Email', 'البريد الإلكتروني', 'mailto:?subject=' + encodeURIComponent(title) + '&body=' + M]
    ];
    var pop = document.createElement('div');
    pop.className = 'share-pop';
    pop.setAttribute('role', 'menu');
    pop.setAttribute('aria-label', t('Share', 'مشاركة'));
    pop._for = b;
    pop.innerHTML = items.map(function (it) {
      var mail = it[2].indexOf('mailto:') === 0;
      return '<a role="menuitem" href="' + it[2] + '"' + (mail ? '' : ' target="_blank" rel="noopener"') +
        (it[3] ? ' data-paste' : '') + '>' + t(it[0], it[1]) + '</a>';
    }).join('') +
      (card ? '<button type="button" role="menuitem" class="share-pic">' + t('Share as picture', 'مشاركة كصورة') + '</button>' : '') +
      '<button type="button" role="menuitem" class="share-ig">' + t('Instagram', 'إنستغرام') + '</button>' +
      '<button type="button" role="menuitem" class="share-copy">' + t('Copy the text', 'نسخ النص') + '</button>' +
      (navigator.share ? '<button type="button" role="menuitem" class="share-more">' + t('More apps…', 'تطبيقات أخرى…') + '</button>' : '') +
      '<p class="share-note" aria-live="polite"></p>';
    document.body.appendChild(pop);
    placeShare(pop);
    var note = pop.querySelector('.share-note');
    function say(msg) { note.textContent = msg; placeShare(pop); }
    pop.querySelectorAll('[data-paste]').forEach(function (a) {
      a.addEventListener('click', function () {
        copyText(message).then(function () {
          say(t('The text is copied: paste it into your post.', 'تم نسخ النص: الصقه في منشورك.'));
        }, function () {});
      });
    });
    pop.querySelector('.share-copy').addEventListener('click', function () {
      copyText(message).then(function () { say(t('Copied. You can paste it anywhere.', 'تم النسخ. يمكنك لصقه في أي مكان.')); },
        function () { window.prompt(t('Copy this text', 'انسخ هذا النص'), message); });
    });
    /* The picture is fetched as soon as the menu opens, so that a tap can
       hand it to the phone's share sheet at once (phones refuse to share
       if there is a wait between the tap and the share). */
    var picFile = null;
    if (card && window.File && window.fetch) {
      fetch(card).then(function (r) { return r.ok ? r.blob() : null; }).then(function (bl) {
        if (bl) picFile = new File([bl], slug + '.jpg', { type: 'image/jpeg' });
      }).catch(function () {});
    }
    function savePic() {
      var a = document.createElement('a');
      a.href = card; a.download = slug + '.jpg';
      pop.appendChild(a); a.click(); a.remove(); // inside the menu, so the click does not close it
    }
    /* Shares the picture through the phone's share sheet; returns false where
       the device cannot share files (most computers). */
    function sharePic() {
      if (!picFile || !navigator.canShare || !navigator.canShare({ files: [picFile] })) return false;
      navigator.share({ files: [picFile], text: message }).catch(function () {});
      return true;
    }
    var pic = pop.querySelector('.share-pic');
    if (pic) pic.addEventListener('click', function () {
      if (sharePic()) return;
      savePic();
      copyText(message).then(function () {
        say(t('Picture saved, and the text is copied: post the picture and paste the text with it.',
              'تم حفظ الصورة ونسخ النص: انشر الصورة والصق النص معها.'));
      }, function () { say(t('Picture saved. You can post it anywhere.', 'تم حفظ الصورة. يمكنك نشرها في أي مكان.')); });
    });
    pop.querySelector('.share-ig').addEventListener('click', function () {
      if (card && sharePic()) return;
      var phone = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
      if (!card && phone && navigator.share) { navigator.share({ title: title, text: lead, url: url }).catch(function () {}); return; }
      if (card) savePic();
      copyText(message).then(function () {
        say(card ? t('Picture saved and text copied: post the picture on Instagram and paste the text as the caption.',
                     'تم حفظ الصورة ونسخ النص: انشر الصورة على إنستغرام والصق النص كتعليق.')
                 : t('Copied: paste it in Instagram.', 'تم النسخ: الصقه في إنستغرام.'));
        window.open('https://www.instagram.com/', '_blank', 'noopener');
      }, function () { window.prompt(t('Copy this text, then paste it in Instagram', 'انسخ هذا النص ثم الصقه في إنستغرام'), message); });
    });
    var more = pop.querySelector('.share-more');
    if (more) more.addEventListener('click', function () {
      navigator.share({ title: title, text: lead, url: url }).catch(function () {});
    });
    pop.querySelector('[role="menuitem"]').focus({ preventScroll: true });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeShare(true);
  });
  window.addEventListener('resize', function () { closeShare(false); });
  window.addEventListener('scroll', function () {
    var pop = document.querySelector('.share-pop');
    if (pop) placeShare(pop);
  }, { passive: true });

  /* ---------- Mailing list (beehiiv) ----------
     Paste the link of your beehiiv subscribe page between the quotes,
     e.g. 'https://metabolic-liver-academy.beehiiv.com/subscribe'.
     Every "Join our mailing list" button then opens that form.
     While it is empty, the button opens an email to the Academy instead. */
  var NEWSLETTER_URL = 'https://metabolic-liver-academy.beehiiv.com/subscribe';
  if (NEWSLETTER_URL) {
    document.querySelectorAll('[data-newsletter]').forEach(function (a) {
      a.href = NEWSLETTER_URL;
      a.target = '_blank';
    });
  }

  /* ---------- Private visit counter (GoatCounter) ----------
     Counts page views with no cookies and no personal data. The numbers
     are visible only on the founder's GoatCounter dashboard, never on
     the site. To switch it on, put your GoatCounter site code between
     the quotes, e.g. 'mla' for https://mla.goatcounter.com.
     Leave it empty ('') to switch it off. */
  var GOATCOUNTER = 'drmahmouddesoky';
  var dnt = navigator.doNotTrack === '1' || window.doNotTrack === '1' || navigator.globalPrivacyControl === true;
  /* The founder can switch off counting of their own visits on a device
     (button on the private page /stats). */
  try { if (localStorage.getItem('mla-no-count') === '1') dnt = true; } catch (e) { /* private mode */ }
  if (GOATCOUNTER && !dnt && location.protocol === 'https:' && location.hostname !== 'localhost') {
    /* One tiny image request carries the page path, title, referrer and
       screen size. No code from GoatCounter runs on the site, so its
       servers can never read or change anything on the page (the Content
       Security Policy forbids outside scripts altogether). */
    var pixel = new Image(1, 1);
    pixel.alt = '';
    pixel.src = 'https://' + GOATCOUNTER + '.goatcounter.com/count?p=' + encodeURIComponent(location.pathname) +
      '&t=' + encodeURIComponent(document.title) +
      '&r=' + encodeURIComponent(document.referrer) +
      '&s=' + encodeURIComponent(screen.width + ',' + screen.height + ',' + (window.devicePixelRatio || 1)) +
      '&rnd=' + Date.now();
  }

  /* "Print or save as PDF" buttons (printable guides) */
  document.querySelectorAll('[data-print]').forEach(function (b) {
    b.addEventListener('click', function () { window.print(); });
  });

  /* ---------- Install as an app ----------
     Android and desktop Chrome/Edge: the browser's own install prompt.
     iPhone/iPad Safari: a short tip (Share, then Add to Home Screen). */
  var siteRoot = ROOT + (html.lang === 'ar' ? '../' : '');
  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    navigator.serviceWorker.register(siteRoot + 'sw.js').catch(function () {});
  }
  var standalone = window.matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var inst = document.querySelector('.side-install') || document.createElement('div');
  inst.hidden = true;
  inst.innerHTML = '<button type="button" class="install-btn"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>' +
    t('Install app', 'ثبّت التطبيق') + '</button>' +
    '<p class="install-tip" hidden>' + t('On iPhone or iPad: tap the Share button, then "Add to Home Screen".', 'على iPhone أو iPad: اضغط زر المشاركة ثم «إضافة إلى الشاشة الرئيسية».') + '</p>';
  var deferred = null;
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; inst.hidden = false; });
  window.addEventListener('appinstalled', function () { inst.hidden = true; });
  if (!standalone && ios) inst.hidden = false;
  inst.querySelector('.install-btn').addEventListener('click', function () {
    if (deferred) { deferred.prompt(); deferred.userChoice.then(function () { deferred = null; inst.hidden = true; }); }
    else inst.querySelector('.install-tip').hidden = false;
  });

  /* ---------- Helpers ---------- */
  /* Add schema.org data for search engines (used for videos and experts). */
  function addLd(items) {
    if (!items || !items.length) return;
    var sc = document.createElement('script');
    sc.type = 'application/ld+json';
    sc.textContent = JSON.stringify({ '@context': 'https://schema.org', '@graph': items });
    document.head.appendChild(sc);
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function parseDate(s) {
    var p = String(s).split('-');
    return new Date(+p[0], (+p[1] || 1) - 1, +p[2] || 1);
  }
  function fmtDate(s, lang) {
    var parts = String(s).split('-');
    var opts = parts.length === 1 ? { year: 'numeric' } : parts.length === 2 ? { year: 'numeric', month: 'long' } : { year: 'numeric', month: 'short', day: 'numeric' };
    return parseDate(s).toLocaleDateString(lang === 'ar' ? 'ar-SA-u-ca-gregory-nu-latn' : 'en-GB', opts);
  }
  var TYPE_LABEL = {
    health: ['Health news', 'أخبار صحية'],
    events: ['Event', 'فعالية'],
    mine: ['Academy activities', 'أنشطة الأكاديمية']
  };

  /* ---------- News & events ---------- */
  function renderNews(box, opts) {
    var items = (window.MLA_NEWS || []).slice();
    var filter = opts.filter || 'all';
    if (filter !== 'all') items = items.filter(function (n) { return n.type === filter; });
    if (opts.upcomingOnly) {
      var today = new Date(); today.setHours(0, 0, 0, 0);
      items = items.filter(function (n) { return n.type === 'events' && parseDate(n.date) >= today; })
        .sort(function (a, b) { return parseDate(a.date) - parseDate(b.date); });
    } else {
      /* Future events live in the "Upcoming" list only */
      var now = new Date(); now.setHours(0, 0, 0, 0);
      items = items.filter(function (n) { return !(n.type === 'events' && parseDate(n.date) > now); });
      items.sort(function (a, b) { return parseDate(b.date) - parseDate(a.date); });
    }
    if (opts.limit) items = items.slice(0, opts.limit);
    if (!items.length) {
      box.innerHTML = '<p class="empty">' + (opts.upcomingOnly
        ? bi('No upcoming events are listed yet. New conferences and talks appear here as soon as they are added.', 'لا توجد فعاليات قادمة حتى الآن. ستظهر المؤتمرات والمحاضرات الجديدة هنا فور إضافتها.')
        : bi('Nothing in this section yet.', 'لا يوجد محتوى في هذا القسم بعد.')) + '</p>';
      return;
    }
    box.innerHTML = items.map(function (n) {
      var tl = TYPE_LABEL[n.type] || TYPE_LABEL.health;
      var link = safeUrl(n.link) ? '<a href="' + esc(safeUrl(n.link)) + '" target="_blank" rel="noopener">' + bi(n.linkLabel_en || 'Read the original', n.linkLabel_ar || 'اقرأ المصدر الأصلي') + '</a>' : '';
      var when = n.time ? '<span class="when-extra">' + bi(esc(n.time) + ' Riyadh time (' + esc(n.gmt || '') + ' GMT)', esc(n.time) + ' بتوقيت الرياض (' + esc(n.gmt || '') + ' غرينتش)') + '</span>' : '';
      var where = n.place_en ? '<span class="when-extra">' + bi(esc(n.place_en), esc(n.place_ar || n.place_en)) + '</span>' : '';
      return '<article class="post">' +
        '<div><time datetime="' + esc(n.date) + '">' + bi(fmtDate(n.date, 'en'), fmtDate(n.date, 'ar')) + '</time>' + when + where + '</div>' +
        '<div><span class="tag">' + bi(tl[0], tl[1]) + '</span>' +
        '<h3>' + bi(esc(n.title_en), esc(n.title_ar || n.title_en)) + '</h3>' +
        '<p>' + bi(esc(n.summary_en), esc(n.summary_ar || n.summary_en)) + '</p>' + link + '</div></article>';
    }).join('');
  }
  document.querySelectorAll('[data-news]').forEach(function (box) {
    var opts = { limit: +box.getAttribute('data-limit') || 0, upcomingOnly: box.hasAttribute('data-upcoming'), filter: 'all' };
    renderNews(box, opts);
    var bar = document.querySelector('[data-filters-for="' + box.id + '"]');
    if (bar) {
      bar.addEventListener('click', function (e) {
        var b = e.target.closest('button');
        if (!b) return;
        bar.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        opts.filter = b.getAttribute('data-filter');
        renderNews(box, opts);
      });
    }
  });

  /* ---------- Videos ----------
     Home and Professional Portal: cards that open the video on YouTube.
     Lectures page (data-embed): the video plays on the page, but only
     after the visitor presses play (nothing loads from YouTube before). */
  var PLAY = '<svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="currentColor"/><path d="M19 15l15 9-15 9z" fill="#fff"/></svg>';
  function ytId(id) { return /^[A-Za-z0-9_-]{6,20}$/.test(String(id || '')) ? String(id) : ''; }
  document.querySelectorAll('[data-videos]').forEach(function (box) {
    var list = (window.MLA_VIDEOS || []).filter(function (v) { return v && ytId(v.id) && !(v.archive && box.hasAttribute('data-limit')); }).slice(0, +box.getAttribute('data-limit') || 99);
    var embed = box.hasAttribute('data-embed');
    var vEn = html.lang !== 'ar';
    box.innerHTML = list.map(function (v) {
      var vt = (vEn && v.title_en) || v.title;
      var vl = vEn && v.title_en ? ' lang="en" dir="ltr"' : ' lang="ar" dir="rtl"';
      var info = '<div><strong>' + esc(vt) + '</strong>' +
        (vEn && v.title_en ? '<span class="video-lang">Video in Arabic</span>' : '') + '<small>' + esc(v.length) + ' · ' + esc(v.year) + '</small>' +
        (v.archive ? '<span class="video-archive" dir="auto">' + t('Archive talk. Treatment advice may be out of date.', 'محاضرة من الأرشيف، وقد تكون معلومات العلاج قديمة.') + '</span>' : '') + '</div>';
      var cv = safeUrl((vEn && v.cover_en) || v.cover);
      var cover = cv ? '<img class="video-cover" src="' + esc((html.lang === 'ar' ? '../' : '') + cv) + '" alt="" width="480" height="270" loading="lazy" decoding="async">' : '';
      if (embed) {
        return '<div class="video"' + vl + '><button type="button" class="video-thumb video-play" data-id="' + esc(v.id) + '" data-title="' + esc(vt) + '">' + cover +
          PLAY + '<em>' + esc(v.length) + '</em><span class="visually-hidden">' + t('Play video: ', 'شغّل المقطع: ') + esc(vt) + '</span></button>' + info + '</div>';
      }
      return '<a class="video" href="https://www.youtube.com/watch?v=' + esc(v.id) + '" target="_blank" rel="noopener"' + vl + '>' +
        '<span class="video-thumb" aria-hidden="true">' + cover + PLAY + '<em>' + esc(v.length) + '</em></span>' + info + '</a>';
    }).join('');
    if (!embed) return;
    box.addEventListener('click', function (e) {
      var b = e.target.closest('.video-play');
      if (!b) return;
      var f = document.createElement('iframe');
      f.className = 'video-frame';
      if (!ytId(b.getAttribute('data-id'))) return;
      f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(b.getAttribute('data-id')) + '?autoplay=1&rel=0';
      f.title = b.getAttribute('data-title');
      f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
      f.setAttribute('allowfullscreen', '');
      b.replaceWith(f);
      f.focus();
    });
    /* Search engines: describe each video (VideoObject) */
    addLd(list.map(function (v) {
      return { '@type': 'VideoObject', name: v.title, inLanguage: 'ar', uploadDate: String(v.year),
        thumbnailUrl: 'https://i.ytimg.com/vi/' + v.id + '/hqdefault.jpg',
        embedUrl: 'https://www.youtube-nocookie.com/embed/' + v.id,
        contentUrl: 'https://www.youtube.com/watch?v=' + v.id,
        description: v.title, publisher: { '@type': 'Organization', name: 'Metabolic Liver Academy' } };
    }));
  });
  /* Mr. Livo's World: put the YouTube code in data-id on the cover button
     (src/livo.html). The video loads only after the visitor presses play. */
  document.querySelectorAll('.lw-cover').forEach(function (b) {
    b.addEventListener('click', function () {
      var id = ytId(b.getAttribute('data-id'));
      if (!id) return;
      var f = document.createElement('iframe');
      f.className = 'lw-frame';
      f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
      f.title = b.querySelector('.visually-hidden').textContent.trim();
      f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
      f.setAttribute('allowfullscreen', '');
      b.replaceWith(f);
      f.focus();
    });
  });
  document.querySelectorAll('[data-talks]').forEach(function (box) {
    var list = (window.MLA_TALKS || []).slice().sort(function (a, b) { return parseDate(b.date) - parseDate(a.date); });
    if (!list.length) { box.innerHTML = '<p class="empty">' + bi('Talks will be listed here.', 'ستظهر المحاضرات هنا.') + '</p>'; return; }
    box.innerHTML = list.map(function (x) {
      return '<article class="post"><div><time>' + bi(fmtDate(x.date, 'en'), fmtDate(x.date, 'ar')) + '</time></div><div>' +
        '<h3>' + esc(x.title) + '</h3><p class="muted">' + esc(x.event) + '</p>' +
        (safeUrl(x.link) ? '<a href="' + esc(safeUrl(x.link)) + '" target="_blank" rel="noopener">' + esc(x.linkLabel || 'Open') + '</a>' : '') +
        '</div></article>';
    }).join('');
  });

  /* ---------- Meet the Expert ----------
     Everything comes from data/experts.js. An entry is shown only if it is
     a marked sample (sample: true) or the founder has the expert's written
     approval (approved: true). Samples never reach the home page or search
     engines. */
  var EXPERT_TOPICS = {
    'masld': ['MASLD', 'MASLD'],
    'mash-treatment': ['MASH treatment', 'علاج MASH'],
    'obesity': ['Obesity', 'السمنة'],
    'diabetes': ['Diabetes', 'السكري'],
    'nutrition': ['Nutrition', 'التغذية']
  };
  var EXPERT_AUD = { patients: ['For patients', 'للمرضى'], physicians: ['For physicians', 'للأطباء'] };
  var ASSET = html.lang === 'ar' ? '../' : '';   /* expert pages sit at the top of each language folder */
  var EXPERTS = (window.MLA_EXPERTS || []).filter(function (e) { return e && e.id && (e.sample === true || e.approved === true || e.upcoming === true); });
  function xf(e, k) { return e[k + '_' + html.lang] || e[k + '_en'] || ''; }
  function xlist(e, k) { return e[k + '_' + html.lang] || e[k + '_en'] || []; }
  function initials(name) {
    var w = String(name).replace(/\(.*?\)/g, '').replace(/^(prof\.?|dr\.?|د\.|أ\.د\.)\s*/i, '').trim().split(/\s+/);
    return (w[0] || '').charAt(0) + (w.length > 1 ? w[w.length - 1].charAt(0) : '');
  }
  var PERSON_ICON = '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="18" r="8" fill="currentColor" opacity=".55"/><path d="M8 42c2-9 9-13 16-13s14 4 16 13" fill="currentColor" opacity=".55"/></svg>';
  function expertPhoto(e, size) {
    if (safeUrl(e.photo)) return '<img src="' + esc(ASSET + safeUrl(e.photo)) + '" alt="" width="' + size + '" height="' + size + '" loading="lazy" decoding="async">';
    return e.sample ? PERSON_ICON : '<span aria-hidden="true">' + esc(initials(e.name_en || e.name_ar)) + '</span>';
  }
  // Specialty pictures for the "coming soon" cards (data/experts.js: icon)
  var SPEC_ICONS = {
    liver: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 9.5C2.5 6 6 4 11 4c5.5 0 10.5 1 10.5 4.2 0 3-3.4 5-7.2 6.8C11.5 16.3 9.6 19 7 19c-3 0-4.5-4.3-4.5-9.5z"/><path d="M12 4.5c-.6 2.6-.4 5.3 1 7.6"/></svg>',
    scale: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M8 9a5 5 0 0 1 8 0"/><path d="M12 9l1.5-2"/></svg>',
    drop: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11z"/></svg>',
    heart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/></svg>',
    leaf: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.2-6.1C9.5 14.4 12 13 13 12"/></svg>',
    pill: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="9" width="18" height="6" rx="3"/><path d="M12 9v6"/></svg>',
    home: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
    flask: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/></svg>'
  };
  var SOON_BADGE = '<span class="sample-badge soon-badge">' + t('Interview coming soon', 'لقاء قريبًا') + '</span>';
  var SAMPLE_BADGE = '<span class="sample-badge">' + t('Sample entry, not a real person', 'مثال، وليس شخصًا حقيقيًا') + '</span>';
  function expertTags(e) {
    return (e.topics || []).filter(function (k) { return EXPERT_TOPICS[k]; }).map(function (k) { return '<span class="chip">' + t(EXPERT_TOPICS[k][0], EXPERT_TOPICS[k][1]) + '</span>'; }).join('') +
      (e.audience || []).filter(function (k) { return EXPERT_AUD[k]; }).map(function (k) { return '<span class="chip c-aud">' + t(EXPERT_AUD[k][0], EXPERT_AUD[k][1]) + '</span>'; }).join('');
  }

  var exGrid = document.getElementById('ex-grid');
  if (exGrid) {
    var exState = { topic: '', aud: '' };
    var drawExperts = function () {
      if (!EXPERTS.length) {
        document.querySelector('.expert-filters').hidden = true;
        exGrid.innerHTML = '<p class="empty">' + t('New interviews are being prepared.', 'نعمل حاليًا على إعداد لقاءات جديدة.') + '</p>';
        return;
      }
      var list = EXPERTS.filter(function (e) {
        return (!exState.topic || (e.topics || []).indexOf(exState.topic) > -1) && (!exState.aud || (e.audience || []).indexOf(exState.aud) > -1);
      });
      var nReal = list.filter(function (e) { return !e.upcoming; }).length;
      document.getElementById('ex-count').textContent = !list.length ? '' : nReal
        ? t(nReal + (nReal === 1 ? ' interview' : ' interviews'), 'عدد اللقاءات: ' + nReal)
        : t('Interviews in preparation, by specialty', 'لقاءات قيد الإعداد حسب التخصص');
      exGrid.innerHTML = list.length ? list.map(function (e) {
        if (e.upcoming) {
          return '<div class="expert-card is-sample is-upcoming' + (e.color ? ' exc-' + esc(e.color) : '') + '">' +
            '<span class="ex-photo">' + (SPEC_ICONS[e.icon] || PERSON_ICON) + '</span><span class="ex-body">' + SOON_BADGE +
            '<strong class="ex-name">' + esc(xf(e, 'name')) + '</strong>' +
            '<span class="ex-title">' + esc(xf(e, 'title')) + '</span>' +
            (xf(e, 'bio') ? '<span class="ex-bio">' + esc(xf(e, 'bio')) + '</span>' : '') +
            '<span class="ex-topic">' + esc(xf(e, 'topic')) + '</span>' +
            '<span class="ex-tags">' + expertTags(e) + '</span></span></div>';
        }
        return '<a class="expert-card' + (e.sample ? ' is-sample' : '') + '" href="expert.html?id=' + encodeURIComponent(e.id) + '">' +
          '<span class="ex-photo">' + expertPhoto(e, 96) + '</span><span class="ex-body">' +
          (e.sample ? SAMPLE_BADGE : '') +
          '<strong class="ex-name">' + esc(xf(e, 'name')) + '</strong>' +
          '<span class="ex-title">' + esc(xf(e, 'title')) + (xf(e, 'country') ? ' · ' + esc(xf(e, 'country')) : '') + '</span>' +
          '<span class="ex-topic">' + esc(xf(e, 'topic')) + '</span>' +
          '<span class="ex-tags">' + expertTags(e) + '</span></span></a>';
      }).join('') : '<p class="empty">' + t('No interviews match these filters yet.', 'لا توجد لقاءات تطابق هذا الاختيار بعد.') + '</p>';
    };
    ['ex-topic', 'ex-aud'].forEach(function (gid) {
      var g = document.getElementById(gid);
      g.addEventListener('click', function (ev) {
        var b = ev.target.closest('button'); if (!b) return;
        g.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
        exState[gid === 'ex-topic' ? 'topic' : 'aud'] = b.getAttribute('data-v');
        drawExperts();
      });
    });
    drawExperts();
  }

  var exPage = document.getElementById('expert-page');
  if (exPage) {
    var exId = new URLSearchParams(location.search).get('id');
    var ex = EXPERTS.filter(function (e) { return e.id === exId && !e.upcoming; })[0];
    if (!ex) {
      exPage.innerHTML = '<header class="page-head"><div class="wrap"><h1>' + t('We could not find this expert', 'لم نعثر على هذا الخبير') + '</h1>' +
        '<p><a href="experts.html">' + t('See all expert interviews', 'اطّلع على كل لقاءات الخبراء') + '</a></p></div></header>';
    } else {
      var name = xf(ex, 'name');
      var other = html.lang === 'ar' ? 'en' : 'ar';
      var langName = { en: t('English', 'الإنجليزية'), ar: t('Arabic', 'العربية') };
      var tk = xlist(ex, 'takeaways');
      var qa = ex.qa || [];
      var pubs = (ex.publications || []).filter(function (p) { return p && safeUrl(p.url); });
      var h = '<header class="page-head expert-head"><div class="wrap">' +
        '<nav class="crumbs small" aria-label="' + t('Breadcrumb', 'مسار التنقل') + '"><a href="experts.html">' + t('Meet the Expert', 'لقاء مع خبير') + '</a></nav>' +
        (ex.sample ? '<p class="sample-note" role="note">' + t('This is a sample page that shows the layout. It is not a real expert or a real interview.', 'هذه صفحة نموذجية لعرض التصميم، وليست لخبير حقيقي أو لقاء حقيقي.') + '</p>' : '') +
        '<div class="expert-hero"><span class="ex-photo big">' + expertPhoto(ex, 160) + '</span><div>' +
        '<p class="eyebrow">' + esc(xf(ex, 'topic')) + '</p>' +
        '<h1>' + esc(name) + '</h1>' +
        '<p class="ex-title">' + esc(xf(ex, 'title')) + (xf(ex, 'country') ? ' · ' + esc(xf(ex, 'country')) : '') + '</p>' +
        '<p class="ex-tags">' + expertTags(ex) + '</p></div></div></div></header>';
      h += '<section class="section"><div class="wrap read">';
      if (ex.video) {
        h += '<h2 class="h-small">' + t('The interview', 'اللقاء') + '</h2>' +
          '<div class="video expert-video"><button type="button" class="video-thumb video-play" data-id="' + esc(ex.video) + '" data-title="' + esc(name) + '">' + PLAY +
          '<span class="visually-hidden">' + t('Play the interview with ', 'شغّل اللقاء مع ') + esc(name) + '</span></button></div>' +
          '<p class="fine">' + t('Recorded in ', 'سُجّل باللغة ') + langName[ex.language || 'en'] + '. ' +
          t('The video loads from YouTube only when you press play.', 'لا يُحمَّل المقطع من يوتيوب إلا عند الضغط على التشغيل.') + '</p>';
      }
      if (tk.length) {
        h += '<div class="takeaways"><h2 class="h-small">' + t('Key takeaways', 'النقاط الأساسية') + '</h2><ul class="ticks">' +
          tk.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></div>';
      }
      if (qa.length) {
        h += '<h2>' + t('Questions and answers', 'أسئلة وأجوبة') + '</h2><dl class="expert-qa">' +
          qa.map(function (q) { return '<dt>' + esc(q['q_' + html.lang] || q.q_en) + '</dt><dd>' + esc(q['a_' + html.lang] || q.a_en) + '</dd>'; }).join('') + '</dl>';
      }
      var tr = ex['transcript_' + html.lang], trOther = ex['transcript_' + other];
      if (tr || trOther) {
        var trLabel = (ex.language || 'en') === html.lang ? t('Full transcript', 'النص الكامل')
          : t('English text of an interview recorded in ' + langName[ex.language], 'النص العربي للقاء سُجّل باللغة ' + langName[ex.language]);
        if (tr) h += '<details class="transcript" open><summary>' + trLabel + '</summary><div class="tr-text">' + esc(tr).replace(/\n/g, '<br>') + '</div></details>';
        if (trOther) h += '<details class="transcript" lang="' + other + '" dir="' + (other === 'ar' ? 'rtl' : 'ltr') + '"><summary>' +
          (other === 'ar' ? 'النص باللغة العربية' : 'Text in English') + '</summary><div class="tr-text">' + esc(trOther).replace(/\n/g, '<br>') + '</div></details>';
      }
      h += '<h2 class="h-small">' + t('About the expert', 'عن الخبير') + '</h2><p>' + esc(xf(ex, 'bio')) + '</p>';
      if (pubs.length || (ex.profile && safeUrl(ex.profile.url))) {
        h += '<ul class="ticks">' + pubs.map(function (p) { return '<li><a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(p.label || p.url) + '</a></li>'; }).join('') +
          (ex.profile && safeUrl(ex.profile.url) ? '<li><a href="' + esc(safeUrl(ex.profile.url)) + '" target="_blank" rel="noopener">' + esc(ex.profile.label || t('Professional profile', 'الملف المهني')) + '</a></li>' : '') + '</ul>';
      }
      h += '<aside class="record small" aria-label="' + t('Page record', 'سجل الصفحة') + '"><dl>' +
        (ex.recorded ? '<dt>' + t('Recorded', 'تاريخ التسجيل') + '</dt><dd>' + esc(fmtDate(ex.recorded, html.lang)) + '</dd>' : '') +
        (ex.reviewed ? '<dt>' + t('Last reviewed', 'آخر مراجعة') + '</dt><dd>' + esc(fmtDate(ex.reviewed, html.lang)) + '</dd>' : '') +
        '<dt>' + t('Disclosure', 'الإفصاح') + '</dt><dd>' + esc(xf(ex, 'disclosure') || t('No disclosure provided yet.', 'لم يُقدَّم إفصاح بعد.')) + '</dd></dl>' +
        '<p>' + t('Education only, not personal medical advice. The expert\'s views are their own. ', 'للتثقيف فقط، وليس استشارة طبية شخصية. الآراء الواردة تعبّر عن الخبير. ') +
        '<a href="experts.html">' + t('All expert interviews', 'كل لقاءات الخبراء') + '</a></p></aside>';
      h += '</div></section>';
      exPage.innerHTML = h;
      exPage.addEventListener('click', function (ev) {
        var b = ev.target.closest('.video-play'); if (!b) return;
        if (!ytId(b.getAttribute('data-id'))) return;
        var f = document.createElement('iframe');
        f.className = 'video-frame';
        f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(b.getAttribute('data-id')) + '?autoplay=1&rel=0';
        f.title = b.getAttribute('data-title');
        f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
        f.setAttribute('allowfullscreen', '');
        b.replaceWith(f); f.focus();
      });
      document.title = name + ' | ' + t('Meet the Expert', 'لقاء مع خبير') + ' | ' + t('Metabolic Liver Academy', 'أكاديمية الكبد والتمثيل الغذائي');
      var md = document.querySelector('meta[name="description"]');
      if (md) md.setAttribute('content', xf(ex, 'topic') + ' – ' + name);
      if (ex.sample) {
        var nr = document.createElement('meta'); nr.name = 'robots'; nr.content = 'noindex'; document.head.appendChild(nr);
      } else {
        var person = { '@type': 'Person', name: ex.name_en, alternateName: ex.name_ar, jobTitle: ex.title_en,
          sameAs: pubs.map(function (p) { return p.url; }).concat(ex.profile && safeUrl(ex.profile.url) ? [ex.profile.url] : []) };
        var ld = [person];
        if (ex.video) ld.push({ '@type': 'VideoObject', name: name + ': ' + xf(ex, 'topic'), description: xf(ex, 'topic'),
          uploadDate: ex.recorded || undefined, thumbnailUrl: 'https://i.ytimg.com/vi/' + ex.video + '/hqdefault.jpg',
          embedUrl: 'https://www.youtube-nocookie.com/embed/' + ex.video, inLanguage: ex.language || 'en',
          transcript: ex['transcript_' + (ex.language || 'en')] || undefined });
        addLd(ld);
      }
    }
  }

  /* Home page: upcoming live expert sessions (real, approved experts only) */
  document.querySelectorAll('[data-expert-sessions]').forEach(function (box) {
    var today = new Date(); today.setHours(0, 0, 0, 0);
    var list = EXPERTS.filter(function (e) { return !e.sample && !e.upcoming && e.session && parseDate(e.session) >= today; })
      .sort(function (a, b) { return parseDate(a.session) - parseDate(b.session); }).slice(0, 3);
    if (!list.length) {
      box.innerHTML = '<p class="empty">' + t('New interviews with liver, metabolic and obesity experts are being prepared. Session dates will appear here and in ',
        'نُعدّ لقاءات جديدة مع خبراء في الكبد والأيض والسمنة. ستظهر مواعيد الجلسات هنا وفي ') +
        '<a href="news.html">' + t('News', 'الأخبار') + '</a>.</p>';
      return;
    }
    box.innerHTML = '<div class="session-strip">' + list.map(function (e) {
      return '<a class="session-card" href="expert.html?id=' + encodeURIComponent(e.id) + '"><time>' + bi(fmtDate(e.session, 'en'), fmtDate(e.session, 'ar')) + '</time>' +
        '<strong>' + esc(xf(e, 'name')) + '</strong><span class="muted small">' + esc(xf(e, 'topic')) + '</span></a>';
    }).join('') + '</div>';
  });

  /* ---------- Consent gate for tools ---------- */
  document.querySelectorAll('[data-consent]').forEach(function (cb) {
    var target = document.getElementById(cb.getAttribute('data-consent'));
    function sync() { target.disabled = !cb.checked; }
    cb.addEventListener('change', sync);
    sync();
  });

  /* ---------- Risk checklist (no score, no storage) ---------- */
  var checklist = document.getElementById('risk-form');
  if (checklist) {
    checklist.addEventListener('submit', function (e) {
      e.preventDefault();
      var out = document.getElementById('risk-result');
      var names = ['weight', 'sugar', 'pressure', 'fats', 'liver'];
      var answered = names.every(function (n) { return checklist.querySelector('input[name="' + n + '"]:checked'); });
      if (!answered) {
        out.hidden = false; out.className = 'result';
        out.innerHTML = '<p class="error">' + bi('Please answer the first five questions. You can choose "I don\'t know".', 'يرجى الإجابة عن الأسئلة الخمسة الأولى، ويمكنك اختيار "لا أعرف".') + '</p>';
        out.focus();
        return;
      }
      function val(n) { return checklist.querySelector('input[name="' + n + '"]:checked').value; }
      function y(n) { return val(n) === 'yes'; }
      var yes = names.filter(y).length;
      var unknown = names.filter(function (n) { return val(n) === 'unknown'; });
      var alcohol = (checklist.querySelector('input[name="alcohol"]:checked') || {}).value === 'yes';
      /* Who should be checked, as on the Guidance page: type 2 diabetes or prediabetes, abnormal liver
         tests or fatty liver on a scan, or excess weight with at least one other metabolic risk factor. */
      var checkNow = y('sugar') || y('liver') || (y('weight') && (y('pressure') || y('fats')));
      var ask = {
        sugar: bi('"Could you check my blood sugar (for example HbA1c) for diabetes or prediabetes?"', '"هل يمكن فحص السكر في دمي (مثل السكر التراكمي HbA1c) للتأكد من السكري أو مرحلة ما قبل السكري؟"'),
        pressure: bi('"Could you check my blood pressure?"', '"هل يمكن قياس ضغط دمي؟"'),
        fats: bi('"Could you check my cholesterol and triglycerides?"', '"هل يمكن فحص الكوليسترول والدهون الثلاثية؟"'),
        liver: bi('"Could you check my liver blood tests and platelet count, so my FIB-4 score can be worked out?"', '"هل يمكن إجراء تحاليل الكبد وعدد الصفائح الدموية لحساب مؤشر FIB-4؟"')
      };
      var html2;
      if (checkNow) {
        out.className = 'result mid';
        html2 = '<h3>' + bi('You may be at higher risk of fatty liver.', 'قد تكون أكثر عرضة لمرض الكبد الدهني.') + '</h3>' +
          '<p>' + bi('Your answers match the groups that guidelines suggest should be checked. Ask your doctor about a liver check. It usually starts with a simple blood-test score called FIB-4.',
            'إجاباتك تطابق الفئات التي توصي الإرشادات بفحصها. اسأل طبيبك عن فحص الكبد، وهو يبدأ عادةً بحساب بسيط من تحليل الدم اسمه FIB-4.') + '</p>';
      } else if (yes > 0) {
        out.className = 'result';
        html2 = '<h3>' + bi('You have ' + (yes === 1 ? 'one risk factor' : yes + ' risk factors') + ' for fatty liver.', 'لديك ' + (yes === 1 ? 'عامل خطر واحد' : yes + ' من عوامل الخطر') + ' للكبد الدهني.') + '</h3>' +
          '<p>' + bi('On its own this does not mean you need a liver check now. Mention it at your next routine check-up, keep your weight, blood pressure and cholesterol checked, and ask again if anything changes.',
            'هذا وحده لا يعني أنك تحتاج إلى فحص الكبد الآن. اذكره في فحصك الروتيني القادم، وواظب على متابعة وزنك وضغط دمك والكوليسترول، واسأل مجددًا إذا تغيّر شيء.') + '</p>';
      } else if (unknown.length) {
        out.className = 'result mid';
        html2 = '<h3>' + bi('We cannot tell yet: some simple checks may be missing.', 'لا يمكننا الحكم بعد: قد تنقصك بعض الفحوص البسيطة.') + '</h3>' +
          '<p>' + bi('That is common. These are routine, inexpensive checks that your family doctor, primary care clinic or pharmacy can usually arrange.',
            'هذا أمر شائع. فهذه فحوص روتينية غير مكلفة يستطيع عادة طبيب الأسرة أو مركز الرعاية الأولية أو الصيدلية ترتيبها.') + '</p>';
      } else {
        out.className = 'result low';
        html2 = '<h3>' + bi('Your answers do not show the common risk factors.', 'إجاباتك لا تُظهر عوامل الخطر الشائعة.') + '</h3>' +
          '<p>' + bi('Keep up healthy habits. If you have symptoms or worries, talk to your doctor.', 'حافظ على عاداتك الصحية. إذا كانت لديك أعراض أو مخاوف، تحدّث مع طبيبك.') + '</p>';
      }
      if (unknown.length) {
        var qs = unknown.filter(function (n) { return ask[n]; });
        html2 += '<p><strong>' + bi('Questions to take to your next appointment:', 'أسئلة تحملها إلى موعدك القادم:') + '</strong></p><ul class="ticks">' +
          qs.map(function (n) { return '<li>' + ask[n] + '</li>'; }).join('') + '</ul>';
      }
      if (alcohol) {
        html2 += '<p>' + bi('You said you drink alcohol regularly. Tell your doctor, because alcohol and metabolic risk together can harm the liver faster.',
          'ذكرت أنك تتناول الكحول بانتظام. أخبر طبيبك، لأن اجتماع الكحول مع عوامل الخطر الأيضية قد يضرّ الكبد أسرع.') + '</p>';
      }
      html2 += '<p><a href="#next">' + bi('What can I do next?', 'ما الذي يمكنني فعله الآن؟') + '</a></p>';
      html2 += '<p class="fine">' + bi('This is an education tool, not a diagnosis. It does not replace your doctor.', 'هذه أداة تثقيفية وليست تشخيصًا، ولا تُغني عن طبيبك.') + '</p>';
      out.hidden = false;
      out.innerHTML = html2;
      out.focus();
    });
  }

  /* Read a number typed on any keyboard: accepts Arabic-Indic (٠-٩) and
     Persian (۰-۹) digits, and "," or "٫" as the decimal mark. */
  function toNum(raw) {
    var s = String(raw).trim()
      .replace(/[٠-٩]/g, function (d) { return d.charCodeAt(0) - 0x0660; })
      .replace(/[۰-۹]/g, function (d) { return d.charCodeAt(0) - 0x06F0; });
    /* "," or "٫" is a decimal mark only when 1 or 2 digits follow ("1,000" is refused) */
    if (!/^(\d+(\.\d*)?|\.\d+|\d+[,٫]\d{1,2})$/.test(s)) return NaN;
    var v = parseFloat(s.replace(/[٫,]/, '.'));
    return isFinite(v) ? v : NaN;
  }

  /* ---------- FIB-4 calculator (for clinicians) ----------
     FIB-4 = (age × AST) / (platelets × √ALT)
     Rule-out < 1.30 (use < 2.0 from age 65); rule-in >= 2.67.
     Not validated under age 35. */
  function unusualNote(names) {
    return '<strong>' + t('Very unusual value: ', 'قيمة غير معتادة جدًا: ') + esc(names.join(t(', ', '، '))) + t('. Please check it before using this result.', '. يرجى التأكد منها قبل الاعتماد على النتيجة.') + '</strong>';
  }
  var fib = document.getElementById('fib4-form');
  if (fib) {
    fib.addEventListener('submit', function (e) {
      e.preventDefault();
      var out = document.getElementById('fib4-result');
      function num(id) { return toNum(document.getElementById(id).value); }
      var age = num('f-age'), ast = num('f-ast'), alt = num('f-alt'), plt = num('f-plt');
      var bad = [];
      if (!(age >= 18 && age <= 100)) bad.push(t('age (18 to 100 years)', 'العمر (18 إلى 100 سنة)'));
      if (!(ast > 0 && ast < 5000)) bad.push('AST');
      if (!(alt > 0 && alt < 5000)) bad.push('ALT');
      if (!(plt >= 10 && plt <= 1000)) bad.push(t('platelets (10 to 1000 ×10⁹/L)', 'الصفائح (10 إلى 1000 ×10⁹/لتر)'));
      out.hidden = false;
      if (bad.length) {
        out.className = 'result';
        out.innerHTML = '<p class="error">' + t('Check these values: ', 'راجع هذه القيم: ') + esc(bad.join(t(', ', '، '))) + t('. Please enter numbers only, without commas for thousands.', '. يرجى إدخال أرقام فقط، دون فواصل للآلاف.') + '</p>';
        out.focus();
        return;
      }
      /* round first, so the number shown and the risk group always agree */
      var score = Math.round((age * ast) / (plt * Math.sqrt(alt)) * 100) / 100;
      var low = age >= 65 ? 2.0 : 1.3;
      var cls, head, body;
      if (score < low) {
        cls = 'low';
        head = t('Low risk of advanced fibrosis', 'خطر منخفض للتليف المتقدّم');
        body = t('Advanced fibrosis is unlikely. Guidelines suggest managing metabolic risk and repeating FIB-4 in 1 to 3 years.',
          'التليف المتقدّم غير مرجّح. توصي الإرشادات بعلاج عوامل الخطر الأيضية وإعادة حساب FIB-4 خلال سنة إلى ثلاث سنوات.');
      } else if (score >= 2.67) {
        cls = 'high';
        head = t('High risk of advanced fibrosis', 'خطر مرتفع للتليف المتقدّم');
        body = t('Guidelines suggest liver specialist review and confirmation with elastography.',
          'توصي الإرشادات بمراجعة أخصائي الكبد وتأكيد النتيجة بفحص قياس مرونة الكبد.');
      } else {
        cls = 'mid';
        head = t('Indeterminate', 'نتيجة غير حاسمة');
        body = t('Guidelines suggest a second-line test: transient elastography (e.g. FibroScan) or ELF.',
          'توصي الإرشادات بفحص من الخط الثاني: قياس مرونة الكبد العابر (مثل فيبروسكان) أو اختبار ELF.');
      }
      var notes = [];
      var odd = [];
      if (ast > 1000) odd.push('AST');
      if (alt > 1000) odd.push('ALT');
      if (plt > 700) odd.push(t('platelets', 'الصفائح'));
      if (odd.length) notes.push(unusualNote(odd));
      if (age < 35) notes.push(t('FIB-4 is not validated under age 35: do not rely on this result; use elastography if concerned.', 'مؤشر FIB-4 غير مُعتمد تحت سن 35: لا تعتمد على هذه النتيجة، واستخدم قياس مرونة الكبد عند القلق.'));
      if (ast > 200 || alt > 200) notes.push(t('AST or ALT is very high. Acute liver injury can make FIB-4 misleading; repeat when stable.', 'قيمة AST أو ALT مرتفعة جدًا. قد تجعل إصابة الكبد الحادة FIB-4 مضلّلًا، فأعد الحساب عند الاستقرار.'));
      if (age >= 65) notes.push(t('Age 65 or over: lower cut-off of 2.0 used.', 'العمر 65 سنة أو أكثر: استُخدم الحد الأدنى 2.0.'));
      out.className = 'result ' + cls;
      out.innerHTML = '<div class="score">' + score.toFixed(2) + '</div>' +
        '<h3>' + head + '</h3><p>' + body + '</p>' +
        notes.map(function (n) { return '<p>' + n + '</p>'; }).join('') +
        '<p class="fine">' + t('Cut-offs: below ' + low.toFixed(1) + ' low, 2.67 and above high. A summary of published guidelines, not a decision for an individual patient. Supports, but never replaces, clinical judgement. Nothing you type is stored or sent. <a href="' + ROOT + 'ref/fib4-method.html">Method and limits</a>',
          'الحدود: أقل من ' + low.toFixed(1) + ' منخفض، و2.67 فأكثر مرتفع. ملخص للإرشادات المنشورة وليس قرارًا لمريض بعينه. أداة مساعدة لا تغني أبدًا عن التقييم السريري. لا يُحفظ أو يُرسل أي شيء تكتبه. <a href="' + ROOT + 'ref/fib4-method.html">الطريقة والحدود</a>') + '</p>';
      out.focus();
    });
  }

  /* ---------- NFS calculator (for clinicians) ----------
     NFS = -1.675 + 0.037*age + 0.094*BMI + 1.13*IFG/DM + 0.99*AST/ALT - 0.013*platelets - 0.66*albumin(g/dL)
     Rule-out < -1.455 (use < 0.12 from age 65); rule-in > 0.676.
  */
  var nf = document.getElementById('nfs-form');
  if (nf) {
    nf.addEventListener('submit', function (e) {
      e.preventDefault();
      var out = document.getElementById('nfs-result');
      function num(id) { return toNum(document.getElementById(id).value); }
      var age = num('n-age'), wt = num('n-wt'), ht = num('n-ht'), ast = num('n-ast'), alt = num('n-alt'), plt = num('n-plt'), alb = num('n-alb');
      var dm = document.getElementById('n-dm').value;
      var unit = document.getElementById('n-alb-unit').value;
      var bad = [];
      if (!(age >= 18 && age <= 100)) bad.push(t('age (18 to 100 years)', 'العمر (18 إلى 100 سنة)'));
      if (!(wt >= 25 && wt <= 350)) bad.push(t('weight (kg)', 'الوزن (كغ)'));
      if (!(ht >= 120 && ht <= 230)) bad.push(t('height (cm)', 'الطول (سم)'));
      if (dm !== '0' && dm !== '1') bad.push(t('diabetes (yes or no)', 'السكري (نعم أو لا)'));
      if (!(ast > 0 && ast < 5000)) bad.push('AST');
      if (!(alt > 0 && alt < 5000)) bad.push('ALT');
      if (!(plt >= 10 && plt <= 1000)) bad.push(t('platelets (10 to 1000 ×10⁹/L)', 'الصفائح (10 إلى 1000 ×10⁹/لتر)'));
      var albDl = unit === 'gL' ? alb / 10 : alb;
      if (!(albDl >= 1 && albDl <= 7)) bad.push(t('albumin (check the unit)', 'الألبومين (راجع الوحدة)'));
      out.hidden = false;
      if (bad.length) {
        out.className = 'result';
        out.innerHTML = '<p class="error">' + t('Check these values: ', 'راجع هذه القيم: ') + esc(bad.join(t(', ', '، '))) + t('. Please enter numbers only, without commas for thousands.', '. يرجى إدخال أرقام فقط، دون فواصل للآلاف.') + '</p>';
        out.focus();
        return;
      }
      var bmi = wt / Math.pow(ht / 100, 2);
      var score = -1.675 + 0.037 * age + 0.094 * bmi + 1.13 * (+dm) + 0.99 * (ast / alt) - 0.013 * plt - 0.66 * albDl;
      var low = age >= 65 ? 0.12 : -1.455;
      var cls, head, body;
      if (score < low) {
        cls = 'low';
        head = t('Low risk of advanced fibrosis', 'خطر منخفض للتليف المتقدّم');
        body = t('Advanced fibrosis is unlikely. Guidelines suggest managing metabolic risk and repeating a fibrosis score in 1 to 3 years.',
          'التليف المتقدّم غير مرجّح. توصي الإرشادات بعلاج عوامل الخطر الأيضية وإعادة حساب مؤشر التليّف خلال سنة إلى ثلاث سنوات.');
      } else if (score > 0.676) {
        cls = 'high';
        head = t('High risk of advanced fibrosis', 'خطر مرتفع للتليف المتقدّم');
        body = t('Guidelines suggest liver specialist review and confirmation with elastography.',
          'توصي الإرشادات بمراجعة أخصائي الكبد وتأكيد النتيجة بفحص قياس مرونة الكبد.');
      } else {
        cls = 'mid';
        head = t('Indeterminate', 'نتيجة غير حاسمة');
        body = t('Guidelines suggest a second-line test: transient elastography (e.g. FibroScan) or ELF.',
          'توصي الإرشادات بفحص من الخط الثاني: قياس مرونة الكبد العابر (مثل فيبروسكان) أو اختبار ELF.');
      }
      var notes = [t('BMI used: ' + bmi.toFixed(1) + ' kg/m².', 'مؤشر كتلة الجسم المستخدم: ' + bmi.toFixed(1) + ' كغ/م².')];
      var odd = [['AST', ast, 1000], ['ALT', alt, 1000], [t('platelets', 'الصفائح'), plt, 700], [t('weight', 'الوزن'), wt, 250]]
        .filter(function (x) { return x[1] > x[2]; }).map(function (x) { return x[0]; });
      if (odd.length) notes.unshift(unusualNote(odd));
      if (age < 35) notes.push(t('NFS is not validated under age 35: do not rely on this result; use elastography if concerned.', 'مؤشر NFS غير مُعتمد تحت سن 35: لا تعتمد على هذه النتيجة، واستخدم قياس مرونة الكبد عند القلق.'));
      if (age >= 65) notes.push(t('Age 65 or over: lower cut-off of 0.12 used.', 'العمر 65 سنة أو أكثر: استُخدم الحد الأدنى 0.12.'));
      if (bmi >= 35 || dm === '1') notes.push(t('Severe obesity or diabetes raises NFS; a high score may overestimate risk. Confirm with a second-line test.', 'السمنة الشديدة أو السكري ترفع NFS، وقد تبالغ النتيجة المرتفعة في تقدير الخطر. أكّدها بفحص من الخط الثاني.'));
      out.className = 'result ' + cls;
      out.innerHTML = '<div class="score">' + score.toFixed(2) + '</div>' +
        '<h3>' + head + '</h3><p>' + body + '</p>' +
        notes.map(function (n) { return '<p>' + n + '</p>'; }).join('') +
        '<p class="fine">' + t('Cut-offs: below ' + low + ' low, above 0.676 high. A summary of published guidelines, not a decision for an individual patient. Supports, but never replaces, clinical judgement. Nothing you type is stored or sent. <a href="' + ROOT + 'ref/nfs-method.html">Method and limits</a>',
          'الحدود: أقل من ' + low + ' منخفض، وأعلى من 0.676 مرتفع. ملخص للإرشادات المنشورة وليس قرارًا لمريض بعينه. أداة مساعدة لا تغني أبدًا عن التقييم السريري. لا يُحفظ أو يُرسل أي شيء تكتبه. <a href="' + ROOT + 'ref/nfs-method.html">الطريقة والحدود</a>') + '</p>';
      out.focus();
    });
  }

  /* ---------- Module self-test and contents ----------
     Run once for the page, and again when a locked module is opened
     (unlock.js sends the 'mla:unlocked' event with the new content). */
  function initModule(root) {
  /* Module self-test (nothing stored) */
  root.querySelectorAll('.mcq').forEach(function (box) {
    var ans = +box.getAttribute('data-answer');
    box.querySelectorAll('.opt').forEach(function (b) {
      b.addEventListener('click', function () {
        box.querySelectorAll('.opt').forEach(function (x) {
          x.classList.remove('right', 'wrong');
          if (+x.getAttribute('data-i') === ans) x.classList.add('right');
        });
        if (+b.getAttribute('data-i') !== ans) b.classList.add('wrong');
        b.setAttribute('aria-pressed', 'true');
        var why = box.querySelector('.why');
        why.hidden = false;
        var mark = +b.getAttribute('data-i') === ans ? t('Correct. ', 'إجابة صحيحة. ') : t('Not quite. ', 'ليست الإجابة الصحيحة. ');
        if (!why.getAttribute('data-orig')) why.setAttribute('data-orig', why.innerHTML);
        why.innerHTML = '<strong>' + mark + '</strong>' + why.getAttribute('data-orig');
      });
    });
  });

  /* Module contents: highlight the section in view */
  var tocLinks = root.querySelectorAll('.mod-toc a');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    tocLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          tocLinks.forEach(function (a) { a.classList.remove('on'); });
          map[en.target.id].classList.add('on');
        }
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }
  }
  initModule(document);
  document.addEventListener('mla:unlocked', function (e) { initModule((e.detail && e.detail.root) || document); });

  /* ---------- Picture sliders on the hub pages ----------
     A row of pictures (div[data-slider]) that can be swiped. Every few seconds
     it moves to the next picture, but only while it is on screen, and never
     while the visitor touches or points at it, or prefers reduced motion. */
  document.querySelectorAll('[data-slider]').forEach(function (el) {
    var slides = Array.prototype.slice.call(el.children);
    if (slides.length < 2) return;
    var current = 0, paused = false, visible = false, timer = null, settle = null;
    var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    function mark(n) {
      current = n;
      slides.forEach(function (s, k) { s.classList.toggle('is-active', k === n); });
    }
    function go(n, smooth) {
      var a = slides[n].getBoundingClientRect(), b = el.getBoundingClientRect();
      el.scrollBy({ left: (a.left + a.width / 2) - (b.left + b.width / 2), behavior: smooth && !still ? 'smooth' : 'auto' });
      mark(n);
    }
    function nearest() {
      var b = el.getBoundingClientRect(), mid = b.left + b.width / 2, best = 0, gap = Infinity;
      slides.forEach(function (s, k) {
        var r = s.getBoundingClientRect(), d = Math.abs(r.left + r.width / 2 - mid);
        if (d < gap) { gap = d; best = k; }
      });
      return best;
    }
    el.addEventListener('scroll', function () {
      clearTimeout(settle);
      settle = setTimeout(function () { mark(nearest()); }, 120);
    }, { passive: true });
    ['pointerenter', 'touchstart', 'focusin'].forEach(function (t) { el.addEventListener(t, function () { paused = true; }, { passive: true }); });
    ['pointerleave', 'touchend', 'focusout'].forEach(function (t) { el.addEventListener(t, function () { paused = false; }, { passive: true }); });
    go(0, false);
    if (still) return;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(el);
    } else { visible = true; }
    timer = setInterval(function () {
      if (!paused && visible && !document.hidden) go((current + 1) % slides.length, true);
    }, 4500);
  });
})();
