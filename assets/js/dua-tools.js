/* Islamic World Pro — tools on single dua pages: save, copy, WhatsApp, share,
   tap counter and a daily reading streak. © 2026 UsamaBuilds. All rights reserved.
   Saved duas share the 'dsaved' list with /duas, so they show up there too. */
(function () {
  'use strict';
  var IWP = window.IWP;
  if (!IWP || !IWP.store) return;

  function ymd(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  var today = ymd(new Date());
  var yday = ymd(new Date(Date.now() - 864e5));
  var txt = function (el) { return el ? el.textContent.replace(/\s+/g, ' ').trim() : ''; };

  var css = '.dt-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:14px 0 4px;padding-top:12px;border-top:1px solid rgba(11,61,42,.12)}' +
    '.dt-bar button,.dt-bar a{display:inline-flex;align-items:center;gap:6px;min-height:38px;padding:7px 13px;border-radius:999px;border:1px solid rgba(11,61,42,.22);background:transparent;color:inherit;font:inherit;font-size:.9rem;cursor:pointer;text-decoration:none;line-height:1}' +
    '.dt-bar a,.dt-bar a span{text-decoration:none!important;border-bottom:0!important;background-image:none}' +
    '.dt-bar button:hover,.dt-bar a:hover{border-color:#0b3d2a}' +
    '.dt-bar .on{background:#0b3d2a;color:#fff;border-color:#0b3d2a}' +
    '.dt-bar .dt-wa{border-color:#25D366}' +
    '.dt-bar svg{width:17px;height:17px;flex:none}' +
    '.dt-count{margin-left:auto;font-weight:600}' +
    '.dt-count b{display:inline-block;min-width:1.6em;text-align:center;font-size:1.05rem}' +
    '.dt-note{width:100%;font-size:.85rem;opacity:.8;margin:2px 0 0}' +
    '@media (max-width:560px){.dt-count{margin-left:0;width:100%;justify-content:center}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var I = {
    heart: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/></svg>',
    copy: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M9 9h11v11H9zM5 15H4V4h11v1"/></svg>',
    share: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 3v12M7 8l5-5 5 5M5 13v7h14v-7"/></svg>',
    wa: '<svg viewBox="0 0 24 24" fill="#25D366"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>'
  };

  function hosts() {
    var out = [];
    document.querySelectorAll('.qd-card').forEach(function (c) {
      var play = c.querySelector('[data-refs]');
      var refs = play ? play.getAttribute('data-refs') : '';
      var key = refs ? 'q' + refs.split(',')[0].replace(':', '-') : 'p' + location.pathname;
      var lit = c.querySelector('em'), en = null, ur = c.querySelector('[lang="ur"]');
      c.querySelectorAll('p').forEach(function (p) { if (!en && /^English:/.test(txt(p))) en = p; });
      out.push({
        el: c, key: key,
        title: txt(document.querySelector('h1')).split(/ [–—-] /)[0],
        ar: txt(c.querySelector('[lang="ar"]')).replace(/﴿[^﴾]*﴾/g, '').trim(),
        lit: txt(lit), en: txt(en).replace(/^English:\s*/, ''), ur: txt(ur)
      });
    });
    document.querySelectorAll('[data-dua-tools]').forEach(function (c) {
      var d = c.dataset;
      out.push({ el: c, key: d.key, title: d.title, ar: d.ar || '', lit: d.lit || '', en: d.en || '', ur: d.ur || '' });
    });
    /* topic pages (dua for debt, rain, …): an h3 followed by the Arabic, transliteration, English and reference */
    if (!out.length) {
      var n = 0;
      document.querySelectorAll('main h2, main h3, section h2, section h3').forEach(function (h3) {
        var first = h3.nextElementSibling;
        if (!first || first.tagName !== 'P' || first.getAttribute('lang') !== 'ar') return;
        var last = first, en = null, lit = null, ur = null, el = first;
        while (el && !/^H[1-3]$/.test(el.tagName) && el.tagName === 'P') {
          last = el;
          if (!lit && el.querySelector('em') && !el.getAttribute('lang')) lit = el;
          if (!en && !el.getAttribute('lang') && (/^English:/.test(txt(el)) || /^[“"]/.test(txt(el)))) en = el;
          if (!ur && el.getAttribute('lang') === 'ur') ur = el;
          el = el.nextElementSibling;
        }
        if (h3.dataset.dtDone) return; h3.dataset.dtDone = 1;
        var box = document.createElement('div');
        last.parentNode.insertBefore(box, last.nextSibling);
        n++;
        out.push({
          el: box, key: 'p' + location.pathname.replace(/\.html$/, '') + '#' + n,
          title: txt(h3).replace(/^\d+\.\s*/, ''),
          ar: txt(first), lit: txt(lit), en: txt(en).replace(/^English:\s*/, ''), ur: txt(ur)
        });
      });
    }
    return out;
  }

  function streakOf(days) {
    var set = {}; days.forEach(function (d) { set[d] = 1; });
    var n = 0, t = new Date();
    if (!set[today]) { if (!set[yday]) return 0; t = new Date(Date.now() - 864e5); }
    while (set[ymd(t)]) { n++; t = new Date(t.getTime() - 864e5); }
    return n;
  }

  hosts().forEach(function (h) {
    var url = location.origin + location.pathname;
    var body = [h.title, '', h.ar, h.lit, '', h.en, h.ur].filter(function (x, i) { return x || i === 1 || i === 4; }).join('\n').replace(/\n{3,}/g, '\n\n').trim();
    var rk = 'dread:' + h.key;
    var r = IWP.store.get(rk, { date: today, today: 0, days: [], total: 0 });
    if (r.date !== today) { r.date = today; r.today = 0; }
    var isSaved = function () { return IWP.store.get('dsaved', []).some(function (x) { return x.k === h.key; }); };

    var bar = document.createElement('div');
    bar.className = 'dt-bar';
    bar.innerHTML =
      '<button type="button" data-t="save" aria-pressed="false">' + I.heart + '<span>Save</span></button>' +
      '<button type="button" data-t="copy">' + I.copy + '<span>Copy</span></button>' +
      '<a class="dt-wa" data-t="wa" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent(body + '\n\n' + url) + '">' + I.wa + '<span>WhatsApp</span></a>' +
      '<button type="button" data-t="share">' + I.share + '<span>Share</span></button>' +
      '<button type="button" class="dt-count" data-t="count" aria-label="Tap after each recitation">Tap to count: <b>0</b></button>' +
      '<p class="dt-note" aria-live="polite"></p>';
    h.el.appendChild(bar);

    var saveBtn = bar.querySelector('[data-t="save"]');
    var countB = bar.querySelector('.dt-count b');
    var note = bar.querySelector('.dt-note');
    function paint() {
      var on = isSaved();
      saveBtn.classList.toggle('on', on);
      saveBtn.setAttribute('aria-pressed', on);
      saveBtn.querySelector('span').textContent = on ? 'Saved' : 'Save';
      countB.textContent = r.today;
      var s = streakOf(r.days || []);
      var parts = [];
      if (r.today) parts.push('Read ' + r.today + (r.today === 1 ? ' time' : ' times') + ' today');
      if (s > 1) parts.push(s + '-day streak — come back tomorrow to keep it');
      else if ((r.days || []).length && !r.today) parts.push('Read it today to continue your habit');
      if (r.total > r.today) parts.push(r.total + ' in total');
      note.textContent = parts.join(' · ') || 'Tap the counter each time you read it — your daily count and streak are saved on this device.';
    }
    paint();

    bar.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-t]');
      if (!b) return;
      var t = b.getAttribute('data-t');
      if (t === 'copy') IWP.copy(body + '\n\n' + url, 'Dua copied');
      else if (t === 'share') IWP.share(h.title, body, url);
      else if (t === 'save') {
        var s = IWP.store.get('dsaved', []), i = s.findIndex(function (x) { return x.k === h.key; });
        if (i >= 0) { s.splice(i, 1); IWP.toast('Removed from saved duas'); }
        else { s.unshift({ k: h.key, url: location.pathname, title: h.title, ar: h.ar.slice(0, 120) }); IWP.toast('Saved — see your saved duas on the Duas page'); }
        IWP.store.set('dsaved', s.slice(0, 300));
        paint();
      } else if (t === 'count') {
        r.today++; r.total = (r.total || 0) + 1;
        r.days = r.days || [];
        if (r.days.indexOf(today) < 0) { r.days.push(today); r.days = r.days.slice(-120); }
        IWP.store.set(rk, r);
        if (navigator.vibrate) navigator.vibrate(12);
        paint();
      }
    });
  });
})();
