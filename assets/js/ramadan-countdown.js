/* Islamic World Pro — Ramadan 1448 (2027) countdown. © 2026 UsamaBuilds. All rights reserved.
   Fills every [data-ramadan-countdown] element. Dates follow the Umm al-Qura calendar
   (Ramadan expected Monday 8 February 2027, Eid al-Fitr about 9 March 2027) and depend on
   the sighting of the moon in each country. */
(function () {
  'use strict';
  var START = new Date(2027, 1, 8);   // 1 Ramadan 1448, local midnight (first fast that morning)
  var TARAWEEH = new Date(2027, 1, 7, 18, 0); // first Taraweeh is the evening before (approximate)
  var EID = new Date(2027, 2, 9);     // 1 Shawwal 1448 (expected)
  var css = '.rc-box{margin:18px 0;padding:22px 18px;border-radius:24px;background:linear-gradient(160deg,#0b3d2a,#14583f);color:#f6f3ec;text-align:center;box-shadow:0 24px 50px -30px rgba(11,61,42,.7)}' +
    '.rc-box .rc-k{margin:0;color:#d8b873;letter-spacing:.12em;font-size:.78rem;text-transform:uppercase;font-weight:700}' +
    '.rc-box .rc-t{margin:6px 0 0;font-size:1.25rem;font-weight:700;color:#fff}' +
    '.rc-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;max-width:420px;margin:14px auto 6px}' +
    '.rc-grid div{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:10px 4px}' +
    '.rc-grid b{display:block;font-size:1.7rem;line-height:1.1;color:#fff;font-variant-numeric:tabular-nums}' +
    '.rc-grid span{font-size:.75rem;opacity:.85}' +
    '.rc-note{margin:8px 0 0;font-size:.82rem;opacity:.8}.rc-box .rc-note{color:#f6f3ec!important}' +
    '.rc-act{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:12px}' +
    '.rc-act a,.rc-act button{display:inline-flex;align-items:center;min-height:40px;padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.1);color:#fff;font:inherit;font-size:.88rem;font-weight:600;cursor:pointer;text-decoration:none}' +
    '.rc-act a:hover,.rc-act button:hover{background:rgba(255,255,255,.2)}' +
    '.rc-box .rc-act a,.rc-box .rc-act a:visited{color:#fff!important;text-decoration:none!important;border-bottom:1px solid rgba(255,255,255,.3)!important;background-image:none!important}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function ics() {
    var body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Islamic World Pro//Ramadan 2027//EN',
      'BEGIN:VEVENT', 'UID:ramadan-1448@islamicworldpro.com', 'DTSTAMP:20261227T000000Z',
      'DTSTART;VALUE=DATE:20270208', 'DTEND;VALUE=DATE:20270209',
      'SUMMARY:Ramadan 1448 expected to begin (subject to moon sighting)',
      'DESCRIPTION:First fast expected Monday 8 February 2027; first Taraweeh the night before. Check your local moon-sighting announcement. https://islamicworldpro.com/ramadan',
      'BEGIN:VALARM', 'TRIGGER:-P1D', 'ACTION:DISPLAY', 'DESCRIPTION:Ramadan starts tomorrow (expected)', 'END:VALARM',
      'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    return 'data:text/calendar;charset=utf-8,' + encodeURIComponent(body);
  }
  function render(el) {
    var now = new Date(), html;
    if (now < START) {
      var ms = START - now, d = Math.floor(ms / 864e5), h = Math.floor(ms % 864e5 / 36e5), m = Math.floor(ms % 36e5 / 6e4), s = Math.floor(ms % 6e4 / 1e3);
      html = '<p class="rc-k">Countdown to Ramadan 1448</p><p class="rc-t">Expected Monday 8 February 2027</p>' +
        '<div class="rc-grid" role="timer" aria-live="off"><div><b>' + d + '</b><span>days</span></div><div><b>' + pad(h) + '</b><span>hours</span></div><div><b>' + pad(m) + '</b><span>min</span></div><div><b>' + pad(s) + '</b><span>sec</span></div></div>' +
        '<p class="rc-note">' + (now < TARAWEEH ? 'First Taraweeh the night before (7 February). ' : '') + 'Umm al-Qura calendar; the start depends on the moon sighting in your country.</p>';
    } else if (now < EID) {
      var day = Math.floor((now - START) / 864e5) + 1;
      html = '<p class="rc-k">Ramadan Mubarak</p><p class="rc-t">Today is about Ramadan ' + day + ' (1448)</p>' +
        '<p class="rc-note">' + (day >= 20 ? 'The last ten nights are here — seek Laylatul Qadr. ' : '') + 'Eid al-Fitr is expected around 9 March 2027, subject to moon sighting.</p>';
    } else {
      html = '<p class="rc-k">Eid Mubarak</p><p class="rc-t">Ramadan 1448 has ended</p><p class="rc-note">Keep the habits going with the six fasts of Shawwal.</p>';
    }
    var acts = el.getAttribute('data-actions') !== 'off';
    if (acts && now < START) {
      html += '<div class="rc-act"><a href="' + ics() + '" download="ramadan-2027.ics">Add to calendar</a>' +
        '<button type="button" data-rc-share>Share</button>' +
        (el.getAttribute('data-link') ? '<a href="' + el.getAttribute('data-link') + '">' + (el.getAttribute('data-link-text') || 'Ramadan guide') + '</a>' : '') + '</div>';
    }
    el.innerHTML = html;
  }
  function init() {
    var els = document.querySelectorAll('[data-ramadan-countdown]');
    if (!els.length) return;
    els.forEach(function (el) { el.classList.add('rc-box'); render(el); });
    setInterval(function () {
      els.forEach(function (el) {
        var g = el.querySelector('.rc-grid');
        if (!g) return;
        var ms = START - new Date(); if (ms <= 0) { render(el); return; }
        var b = g.querySelectorAll('b');
        b[0].textContent = Math.floor(ms / 864e5); b[1].textContent = pad(Math.floor(ms % 864e5 / 36e5));
        b[2].textContent = pad(Math.floor(ms % 36e5 / 6e4)); b[3].textContent = pad(Math.floor(ms % 6e4 / 1e3));
      });
    }, 1000);
    document.addEventListener('click', function (e) {
      if (!e.target.closest || !e.target.closest('[data-rc-share]')) return;
      var days = Math.ceil((START - new Date()) / 864e5);
      var text = days + ' days to Ramadan 2027 (expected 8 February, subject to moon sighting). Prepare with the Ramadan guide:';
      var url = 'https://islamicworldpro.com/ramadan';
      if (navigator.share) { navigator.share({ title: 'Ramadan 2027 countdown', text: text, url: url }).catch(function () {}); }
      else if (window.IWP && IWP.copy) { IWP.copy(text + ' ' + url, function () { IWP.toast && IWP.toast('Copied'); }); }
      else { window.open('https://wa.me/?text=' + encodeURIComponent(text + ' ' + url), '_blank', 'noopener'); }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
