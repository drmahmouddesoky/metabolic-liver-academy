/* Whole-site search. The index (data/search-index*.js) is made by build.py.
   Everything happens in the visitor's browser; nothing is sent anywhere. */
(function () {
  var input = document.getElementById('search-input');
  if (!input) return;
  var AR = document.documentElement.lang === 'ar';
  var list = document.getElementById('search-results');
  var count = document.getElementById('search-count');

  /* ignore capitals, Arabic vowel marks and the different forms of alef, yaa and taa */
  function norm(s) {
    return String(s).toLowerCase()
      .replace(/[ً-ٰٟـ]/g, '')
      .replace(/[أإآ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه');
  }

  var pages = ((window.MLA_SEARCH || {})[AR ? 'ar' : 'en'] || []).map(function (p) {
    return { u: p.u, t: p.t, x: p.x, nt: norm(p.t), nh: norm(p.h), nx: norm(p.x) };
  });

  function run() {
    var words = norm(input.value).split(/\s+/).filter(function (w) { return w.length > 1; });
    list.textContent = '';
    if (!words.length) { count.textContent = ''; return; }
    var found = [];
    pages.forEach(function (p) {
      var score = 0;
      for (var i = 0; i < words.length; i++) {
        var w = words[i];
        var s = (p.nt.indexOf(w) > -1 ? 10 : 0) + (p.nh.indexOf(w) > -1 ? 4 : 0) + (p.nx.indexOf(w) > -1 ? 1 : 0);
        if (!s) return;  /* every word must be on the page */
        score += s;
      }
      found.push({ p: p, score: score });
    });
    found.sort(function (a, b) { return b.score - a.score; });
    count.textContent = found.length
      ? (AR ? 'عدد النتائج: ' + found.length : found.length + (found.length === 1 ? ' result' : ' results'))
      : (AR ? 'لا توجد نتائج. جرّب كلمة أخرى.' : 'No results. Try another word.');
    found.slice(0, 30).forEach(function (f) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = f.p.u;
      a.textContent = f.p.t;
      var small = document.createElement('p');
      small.className = 'muted small';
      var at = Math.max(0, f.p.nx.indexOf(words[0]) - 50);
      small.textContent = (at ? '… ' : '') + f.p.x.slice(at, at + 160) + ' …';
      li.appendChild(a);
      li.appendChild(small);
      list.appendChild(li);
    });
  }

  input.addEventListener('input', run);
  document.getElementById('search-form').addEventListener('submit', function (e) { e.preventDefault(); run(); });
})();
