/* Join us form: checks the answers, then prepares an email to the Academy.
   Nothing is sent to a server; the visitor sends the email. */
(function () {
  'use strict';
  var form = document.getElementById('join-form');
  if (!form) return;
  var ar = document.documentElement.lang === 'ar';
  function t(en, a) { return ar ? a : en; }
  function el(id) { return document.getElementById(id); }
  function v(id) { return el(id).value.trim(); }
  function picked(name) {
    return Array.prototype.map.call(form.querySelectorAll('input[name="' + name + '"]:checked'), function (i) { return i.value; }).join(', ');
  }
  var TO = 'info@metabolicliveracademy.org';
  var msg = el('join-msg'), ready = el('join-ready'), text = el('join-text');
  function say(s, bad) { msg.textContent = s; msg.classList.toggle('error', !!bad); }

  // An answer changed after the email was prepared: the old text is out of date.
  form.addEventListener('input', function () {
    if (!ready.hidden) { ready.hidden = true; say(''); }
  });

  // "Choose this role" on a role card ticks that role in the form.
  Array.prototype.forEach.call(document.querySelectorAll('[data-role]'), function (a) {
    a.addEventListener('click', function () {
      var box = form.querySelector('input[name="roles"][value="' + a.getAttribute('data-role') + '"]');
      if (box && !box.checked) { box.checked = true; box.dispatchEvent(new Event('input', { bubbles: true })); }
    });
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var checks = [
      [v('jn-name'), t('full name', 'الاسم الكامل'), el('jn-name')],
      [v('jn-place'), t('country and city', 'الدولة والمدينة'), el('jn-place')],
      [picked('level'), t('your current role', 'صفتك الحالية'), form.querySelector('[name=level]')],
      [picked('roles'), t('at least one role', 'دور واحد على الأقل'), form.querySelector('[name=roles]')],
      [picked('hours'), t('hours each month', 'الساعات شهريًا'), form.querySelector('[name=hours]')],
      [picked('source'), t('how you heard about us', 'كيف عرفت عنّا'), form.querySelector('[name=source]')],
      [el('jn-consent').checked, t('your agreement', 'موافقتك'), el('jn-consent')]
    ];
    var missing = checks.filter(function (c) { return !c[0]; });
    if (missing.length) {
      ready.hidden = true;
      say(t('Please add: ', 'يُرجى إضافة: ') + missing.map(function (c) { return c[1]; }).join(t(', ', '، ')), true);
      missing[0][2].focus();
      return;
    }
    var more = v('jn-source-more');
    var body = [
      '>> PLEASE ATTACH YOUR CV (PDF) BEFORE YOU PRESS SEND <<',
      '',
      'ABOUT ME',
      'Name: ' + v('jn-name'),
      'Country and city: ' + v('jn-place'),
      'Current role: ' + picked('level'),
      '',
      'HOW I WOULD LIKE TO HELP',
      'Roles: ' + picked('roles'),
      'Hours each month: ' + picked('hours'),
      'Field of interest: ' + (v('jn-field') || '-'),
      'Skills: ' + (v('jn-skills') || '-'),
      'LinkedIn: ' + (v('jn-cv') || '-'),
      '',
      'HOW I HEARD ABOUT THE ACADEMY',
      picked('source') + (more ? ' (' + more + ')' : ''),
      '',
      'I agree that the Academy may keep these details and my CV only to contact me about volunteer work and to know how volunteers find it: Yes'
    ].join('\n');
    text.value = body;
    el('join-send').href = 'mailto:' + TO + '?subject=' + encodeURIComponent('Research volunteer application: ' + v('jn-name')) +
      '&body=' + encodeURIComponent(body.replace(/\n/g, '\r\n'));
    ready.hidden = false;
    say(t('Your application is ready but not sent yet. Open it in your email, attach your CV (PDF) and press Send.',
          'طلبك جاهز لكنه لم يُرسل بعد. افتحه في بريدك وأرفق سيرتك الذاتية (PDF) ثم اضغط إرسال.'));
    el('join-send').focus();
  });

  el('join-copy').addEventListener('click', function () {
    function ok() { say(t('Copied. Paste it into an email, attach your CV, and send it to ', 'تم النسخ. الصقه في رسالة وأرفق سيرتك الذاتية وأرسلها إلى ') + TO); }
    function byHand() { text.focus(); text.select(); say(t('Press and hold the text to copy it.', 'اضغط مطولًا على النص لنسخه.')); }
    if (navigator.clipboard) navigator.clipboard.writeText(text.value).then(ok, byHand); else byHand();
  });
})();
