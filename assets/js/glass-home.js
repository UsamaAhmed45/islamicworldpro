/* Islamic World Pro — homepage glass interactions (Dec 2026)
   - hero demo video: loads after the page is idle, plays only while visible
   - feature video studio: tabs, progress bars, auto-advance, sound toggle
   - screenshot rail: arrow buttons */
(function () {
  'use strict';
  var d = document, w = window;
  var reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var saveData = navigator.connection && navigator.connection.saveData;

  function whenVisible(el, onIn, onOut) {
    if (!('IntersectionObserver' in w)) { onIn(); return; }
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { e.isIntersecting ? onIn() : (onOut && onOut()); });
    }, { threshold: 0.25 }).observe(el);
  }
  function safePlay(v) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }

  /* ---------- Hero demo video ---------- */
  var hv = d.getElementById('gxHeroVideo');
  if (hv && !reduce && !saveData) {
    var start = function () {
      if (!hv.src) { hv.src = hv.getAttribute('data-src'); }
      whenVisible(hv, function () { safePlay(hv); }, function () { hv.pause(); });
    };
    if ('requestIdleCallback' in w) w.addEventListener('load', function () { requestIdleCallback(start, { timeout: 2500 }); });
    else w.addEventListener('load', function () { setTimeout(start, 800); });
  }

  /* ---------- Feature video studio ---------- */
  var sv = d.getElementById('gxStudioVideo');
  var tabsWrap = d.getElementById('gxTabs');
  if (sv && tabsWrap) {
    var tabs = [].slice.call(tabsWrap.querySelectorAll('.gx-tab'));
    var title = d.getElementById('gxVidTitle'), desc = d.getElementById('gxVidDesc');
    var mute = d.getElementById('gxMute');
    var idx = 0, inView = false, userSound = false;

    var setMuteUi = function () {
      mute.setAttribute('aria-pressed', sv.muted ? 'false' : 'true');
      mute.querySelector('span').textContent = sv.muted ? 'Tap for sound' : 'Sound on';
      mute.querySelector('svg').innerHTML = sv.muted
        ? '<path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M23 9l-6 6M17 9l6 6"/>'
        : '<path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/>';
    };
    var select = function (i, play) {
      idx = (i + tabs.length) % tabs.length;
      tabs.forEach(function (t, k) {
        t.setAttribute('aria-selected', k === idx ? 'true' : 'false');
        t.querySelector('.gx-bar i').style.width = '0';
      });
      var t = tabs[idx];
      sv.poster = t.dataset.poster;
      sv.src = t.dataset.video;
      sv.loop = false;
      sv.controls = !!t.dataset.sound;
      sv.title = 'Islamic World Pro — ' + t.dataset.title;
      title.textContent = t.dataset.title;
      desc.innerHTML = t.dataset.desc;
      if (play) safePlay(sv);
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        select(i, true);
        if (w.innerWidth < 1020) t.scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'center' });
      });
    });
    sv.addEventListener('timeupdate', function () {
      if (!sv.duration) return;
      tabs[idx].querySelector('.gx-bar i').style.width = (sv.currentTime / sv.duration * 100).toFixed(1) + '%';
    });
    sv.addEventListener('ended', function () {
      if (tabs[idx].dataset.sound) return;          // don't auto-skip the long walkthrough
      if (idx < tabs.length - 2) select(idx + 1, inView);
      else select(0, inView);
    });
    mute.addEventListener('click', function () {
      sv.muted = !sv.muted; userSound = !sv.muted; setMuteUi();
      if (sv.paused) safePlay(sv);
    });
    sv.addEventListener('click', function () { sv.paused ? safePlay(sv) : sv.pause(); });

    whenVisible(sv, function () {
      inView = true;
      if (!sv.src) select(0, false);
      if (!reduce) safePlay(sv);
    }, function () { inView = false; sv.pause(); });
    setMuteUi();
  }

  /* ---------- Screenshot rail ---------- */
  var rail = d.getElementById('gxRail');
  if (rail) {
    d.querySelectorAll('[data-rail]').forEach(function (b) {
      b.addEventListener('click', function () {
        rail.scrollBy({ left: +b.dataset.rail * Math.max(260, rail.clientWidth * 0.8), behavior: 'smooth' });
      });
    });
  }
})();

/* ---------- Hero v2: slideshow, reel, live next-prayer chip, tilt ---------- */
(function () {
  'use strict';
  var d = document, w = window;
  var reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Real-screen slideshow inside the phone
  var slides = d.querySelectorAll('#gxSlides img'), si = 0;
  if (slides.length > 1 && !reduce) {
    setInterval(function () {
      if (d.hidden) return;
      slides[si].classList.remove('on'); si = (si + 1) % slides.length; slides[si].classList.add('on');
    }, 3200);
  }

  // Promo reel in the arch: loads after the page is idle, fades in over its poster
  var reel = d.getElementById('gxReel'), snd = d.getElementById('gxReelSound');
  var saveData = navigator.connection && navigator.connection.saveData;
  if (reel) {
    var loaded = false;
    var load = function () { if (!loaded) { reel.src = reel.dataset.src; loaded = true; } };
    var play = function () { load(); var p = reel.play(); if (p && p.catch) p.catch(function () {}); };
    reel.addEventListener('playing', function () { reel.classList.add('is-on'); });
    var icon = function () {
      snd.querySelector('svg').innerHTML = reel.muted
        ? '<path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M23 9l-6 6M17 9l6 6"/>'
        : '<path d="M11 5 6 9H2v6h4l5 4V5z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/>';
      snd.querySelector('span').textContent = reel.muted ? 'Tap for sound' : 'Sound on';
      snd.setAttribute('aria-label', reel.muted ? 'Play with sound' : 'Mute video');
    };
    if (!reduce && !saveData) {
      w.addEventListener('load', function () {
        var go = function () {
          if ('IntersectionObserver' in w) new IntersectionObserver(function (es) {
            es.forEach(function (e) { e.isIntersecting ? play() : reel.pause(); });
          }, { threshold: .3 }).observe(reel);
          else play();
        };
        ('requestIdleCallback' in w) ? requestIdleCallback(go, { timeout: 2500 }) : setTimeout(go, 800);
      });
    }
    if (snd) snd.addEventListener('click', function () {
      var wasMuted = reel.muted;
      reel.muted = !reel.muted;
      if (wasMuted && !reel.classList.contains('is-on')) reel.currentTime = 0;
      play(); icon();
    });
  }

  // Live next-prayer chip mirrors the prayer widget below the hero
  var nm = d.getElementById('gxNextName'), ni = d.getElementById('gxNextIn');
  if (nm && ni) {
    var tick = function () {
      var a = d.getElementById('hpName'), b = d.getElementById('hpCount');
      if (a && a.textContent.trim() && a.textContent.trim() !== '—') nm.textContent = a.textContent.trim();
      if (b && /\d/.test(b.textContent)) ni.textContent = 'in ' + b.textContent.trim();
    };
    tick(); setInterval(tick, 1000);
  }

})();

/* ---------- Gift envelope: load the 3D scene only when it is near the screen ---------- */
(function () {
  'use strict';
  var d = document, w = window;
  var env = d.querySelector('[data-wax-envelope]');
  if (env) {
    var loaded = false;
    var load = function () {
      if (loaded) return; loaded = true;
      var s = d.createElement('script'); s.src = '/assets/js/wax-envelope.js?v=20261205b'; s.defer = true; d.body.appendChild(s);
    };
    if ('IntersectionObserver' in w) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { load(); io.disconnect(); } }, { rootMargin: '400px 0px' });
      io.observe(env);
    } else load();
    // Keyboard: Enter/Space acts like a tap
    env.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      e.preventDefault();
      var o = { bubbles: true, pointerId: 99, pointerType: 'mouse', button: 0, clientX: 1, clientY: 1 };
      env.dispatchEvent(new PointerEvent('pointerdown', o)); env.dispatchEvent(new PointerEvent('pointerup', o));
    });
  }
  var sh = d.getElementById('gxShare');
  if (sh) sh.addEventListener('click', function () {
    var data = { title: 'Islamic World Pro', text: "Qur'an, prayer times, Qibla, Hadith, Azkar and Hifz Mode — free with no ads.", url: 'https://islamicworldpro.com/' };
    if (navigator.share) { navigator.share(data).catch(function () {}); return; }
    var lab = sh.querySelector('span');
    (navigator.clipboard ? navigator.clipboard.writeText(data.url) : Promise.reject()).then(function () {
      lab.textContent = 'Link copied ✓'; setTimeout(function () { lab.textContent = 'Share or copy link'; }, 1800);
    }).catch(function () {});
  });
})();
