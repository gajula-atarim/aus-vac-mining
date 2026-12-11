(function () {
  'use strict';

  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  function ready(fn) {
    if (document.readyState !== 'loading') { fn(); }
    else { document.addEventListener('DOMContentLoaded', fn); }
  }

  function scrollFx() {
    var bar = document.getElementById('av-progress');
    var media = document.querySelector('#av-hero .av-hero-media');
    if (!bar && !media) { return; }
    var onScroll = function () {
      var y = window.scrollY;
      var max = document.documentElement.scrollHeight - innerHeight;
      if (bar) { bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')'; }
      if (media && !reduce && y < innerHeight * 1.2) {
        media.style.transform = 'translateY(' + (y * 0.3) + 'px) scale(' + (1 + y / 6000) + ')';
      }
    };
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  function heroVideo() {
    var v = document.querySelector('#av-hero .av-hero-media video');
    if (!v) { return; }
    v.muted = true;
    v.defaultMuted = true;
    var go = function () { v.classList.add('av-ready'); };
    v.addEventListener('playing', go, { once: true });
    if (v.readyState >= 3 && !v.paused) { go(); }
    setTimeout(go, 6000);
    var p = v.play();
    if (p && p.catch) { p.catch(function () {}); }
  }

  function reveal() {
    var all = [].slice.call(document.querySelectorAll('.av-reveal, .av-reveal-img'));
    if (!all.length) { return; }

    var showAll = function () {
      all.forEach(function (el) { el.classList.add('av-in'); });
    };

    if (reduce || !('IntersectionObserver' in window)) { showAll(); return; }

    document.documentElement.classList.add('av-js');

    var hero = document.getElementById('av-hero');
    var watched = [];
    all.forEach(function (el) {
      if (hero && hero.contains(el)) { el.classList.add('av-in'); return; }
      watched.push(el);
    });

    var fire = function (el) {
      if (el.classList.contains('av-in')) { return; }
      var sibs = el.parentElement ? [].filter.call(el.parentElement.children, function (c) {
        return c.classList && (c.classList.contains('av-reveal') || c.classList.contains('av-reveal-img'));
      }) : [];
      var d = Math.max(0, sibs.indexOf(el)) * 90;
      el.style.setProperty('--av-d', d + 'ms');
      el.classList.add('av-in');
    };

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) { return; }
        io.unobserve(en.target);
        fire(en.target);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

    watched.forEach(function (el) { io.observe(el); });

    /* anything already on screen reveals immediately */
    var sweep = function () {
      watched.forEach(function (el) {
        if (el.classList.contains('av-in')) { return; }
        var r = el.getBoundingClientRect();
        if (r.top < innerHeight && r.bottom > 0) { fire(el); }
      });
    };
    sweep();
    addEventListener('scroll', sweep, { passive: true });
    addEventListener('resize', sweep, { passive: true });

    /* last resort: never leave anything stranded */
    setTimeout(function () {
      watched.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < innerHeight * 2) { fire(el); }
      });
    }, 2500);
  }

  function revealOld() {
    var all = [].slice.call(document.querySelectorAll('.av-reveal, .av-reveal-img'));
    var hero = document.getElementById('av-hero');
    var els = all.filter(function (el) { return !(hero && hero.contains(el)); });
    if (reduce || !('IntersectionObserver' in window)) {
      all.forEach(function (el) { el.classList.add('av-in'); el.style.opacity = '1'; });
      return;
    }
    if (hero) {
      all.filter(function (el) { return hero.contains(el); })
         .forEach(function (el) { el.classList.add('av-in'); });
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) { return; }
        var el = en.target;
        io.unobserve(el);
        var sibs = el.parentElement ? [].filter.call(el.parentElement.children, function (c) {
          return c.classList && (c.classList.contains('av-reveal') || c.classList.contains('av-reveal-img'));
        }) : [];
        var d = Math.max(0, sibs.indexOf(el)) * 90;
        el.style.setProperty('--av-d', d + 'ms');
        el.classList.add('av-in');
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (el) { io.observe(el); });
  }

  function storyToggle() {
    var btn = document.querySelector('.av-story-toggle');
    var body = document.querySelector('.av-story-body');
    if (!btn || !body) { return; }
    btn.addEventListener('click', function () {
      var open = !body.hasAttribute('hidden');
      if (open) { body.setAttribute('hidden', ''); } else { body.removeAttribute('hidden'); }
      var lab = btn.querySelector('.av-story-label');
      var ico = btn.querySelector('i');
      if (lab) { lab.textContent = open ? 'READ THE FULL STORY' : 'SHOW LESS'; }
      if (ico) { ico.textContent = open ? '+' : '−'; }
      btn.setAttribute('aria-expanded', String(!open));
    });
  }

  function avStageBox(root) {
    /* the plates are object-fit:contain, so the visible artwork is centred and
       may be narrower than the stage. Work out where it actually sits. */
    var W = root.clientWidth || 1;
    var H = root.clientHeight || 1;
    var ratio = 1100 / 618;
    var imgW = Math.min(W, H * ratio);
    return { W: W, H: H, imgW: imgW, left: (W - imgW) / 2, scale: imgW / 1100 };
  }

  function buildParticles() {
    var root = document.getElementById('av-loader');
    if (!root || root.querySelector('[data-p]')) { return; }
    var box = avStageBox(root);
    var pct = function (p) { return (((box.left + (p / 100) * box.imgW) / box.W) * 100).toFixed(2) + '%'; };

    var cols = ['#5A3E2B', '#6E4C33', '#4A3222', '#7A5A3E', '#3E2A1C'];
    var sizes = [3, 10, 9, 8, 7, 6, 5, 4];
    var frag = document.createDocumentFragment();
    var n;
    for (n = 0; n < 65; n++) {
      var s = document.createElement('span');
      s.setAttribute('data-p', '');
      var size = Math.max(2, Math.round(sizes[n % 8] * box.scale));
      /* the tray sits roughly 58%-78% across the artwork */
      s.style.left = pct(58 + ((n * 4.1) % 20));
      s.style.width = size + 'px';
      s.style.height = size + 'px';
      s.style.background = cols[n % 5];
      frag.appendChild(s);
    }
    for (n = 0; n < 8; n++) {
      var d = document.createElement('span');
      d.setAttribute('data-d', '');
      var ds = Math.round([46, 64, 82][n % 3] * box.scale);
      d.style.left = pct(54 + n * 3.4);
      d.style.width = ds + 'px';
      d.style.height = ds + 'px';
      frag.appendChild(d);
    }
    root.appendChild(frag);
  }

  function buildParticlesOld() {
    var root = document.getElementById('av-loader');
    if (!root || root.querySelector('[data-p]')) { return; }
    var cols = ['#5A3E2B', '#6E4C33', '#4A3222', '#7A5A3E', '#3E2A1C'];
    var sizes = [3, 10, 9, 8, 7, 6, 5, 4];
    var frag = document.createDocumentFragment();
    var n;
    for (n = 0; n < 65; n++) {
      var s = document.createElement('span');
      s.setAttribute('data-p', '');
      var size = sizes[n % 8];
      s.style.left = (63 + ((n * 4.8) % 13)).toFixed(1) + '%';
      s.style.width = size + 'px';
      s.style.height = size + 'px';
      s.style.background = cols[n % 5];
      frag.appendChild(s);
    }
    for (n = 0; n < 8; n++) {
      var d = document.createElement('span');
      d.setAttribute('data-d', '');
      var ds = [46, 64, 82][n % 3];
      d.style.left = (58 + n * 2.6).toFixed(1) + '%';
      d.style.width = ds + 'px';
      d.style.height = ds + 'px';
      frag.appendChild(d);
    }
    root.appendChild(frag);
  }

  function loader() {
    var root = document.getElementById('av-loader');
    if (!root) { return; }
    var ex = root.querySelector('[data-ex]');
    var tr = root.querySelector('[data-tr]');
    if (!ex || !tr || !ex.animate || reduce) { return; }

    /* stage both plates off-canvas before anything is visible */
    root.classList.add('av-anim');

    var ps = [].slice.call(root.querySelectorAll('[data-p]'));
    var ds = [].slice.call(root.querySelectorAll('[data-d]'));
    var T = 11000;
    var loop = { duration: T, iterations: Infinity };
    var glide = 'cubic-bezier(.22,.61,.36,1)';
    var leave = 'cubic-bezier(.55,.06,.68,.19)';

    var run = function () {
      root.classList.add('av-running');

      /* excavator: in from the far LEFT, digs on the spot, leaves to the right */
      ex.animate([
        { transform: 'translateX(-118%) rotate(0deg)',  opacity: 0, offset: 0 },
        { transform: 'translateX(-118%) rotate(0deg)',  opacity: 1, offset: 0.02, easing: glide },
        { transform: 'translateX(-4%) rotate(1.2deg)',  opacity: 1, offset: 0.12 },
        { transform: 'translateX(0%) rotate(1.5deg)',   opacity: 1, offset: 0.17 },
        { transform: 'translateX(0%) rotate(-1.8deg)',  opacity: 1, offset: 0.26 },
        { transform: 'translateX(0%) rotate(0.6deg)',   opacity: 1, offset: 0.35 },
        { transform: 'translateX(0%) rotate(-1.8deg)',  opacity: 1, offset: 0.42 },
        { transform: 'translateX(0%) rotate(0.6deg)',   opacity: 1, offset: 0.49 },
        { transform: 'translateX(0%) rotate(-1.8deg)',  opacity: 1, offset: 0.56 },
        { transform: 'translateX(0%) rotate(1.5deg)',   opacity: 1, offset: 0.64 },
        { transform: 'translateX(0%) rotate(1.5deg)',   opacity: 1, offset: 0.72, easing: leave },
        { transform: 'translateX(-6%) rotate(0.8deg)',  opacity: 1, offset: 0.76 },
        { transform: 'translateX(-118%) rotate(0deg)',   opacity: 1, offset: 0.90 },
        { transform: 'translateX(-118%) rotate(0deg)',   opacity: 0, offset: 0.94 },
        { transform: 'translateX(-118%) rotate(0deg)',  opacity: 0, offset: 1 }
      ], loop);

      /* truck: in from the far RIGHT, settles beside the crane, loads, leaves right */
      tr.animate([
        { transform: 'translateX(88%) translateY(0px)',   opacity: 0, offset: 0 },
        { transform: 'translateX(88%) translateY(0px)',   opacity: 1, offset: 0.03, easing: glide },
        { transform: 'translateX(6%) translateY(0px)',    opacity: 1, offset: 0.14 },
        { transform: 'translateX(-1%) translateY(-1px)',  opacity: 1, offset: 0.17 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.20 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.27 },
        { transform: 'translateX(0%) translateY(2px)',    opacity: 1, offset: 0.29 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.32 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.40 },
        { transform: 'translateX(0%) translateY(2.5px)',  opacity: 1, offset: 0.43 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.46 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.53 },
        { transform: 'translateX(0%) translateY(2px)',    opacity: 1, offset: 0.56 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.59 },
        { transform: 'translateX(0%) translateY(0px)',    opacity: 1, offset: 0.72, easing: leave },
        { transform: 'translateX(26%) translateY(1px)',   opacity: 1, offset: 0.80 },
        { transform: 'translateX(96%) translateY(0px)',   opacity: 1, offset: 0.90 },
        { transform: 'translateX(96%) translateY(0px)',   opacity: 0, offset: 0.94 },
        { transform: 'translateX(88%) translateY(0px)',   opacity: 0, offset: 1 }
      ], loop);

      /* spoil falling into the tray, timed to the three dig strokes */
      var waves = [0.28, 0.44, 0.57];
      ps.forEach(function (p, n) {
        var w = waves[n % 3];
        var jitter = ((n * 37) % 100) / 100;
        var s = w + jitter * 0.05;
        var e = s + 0.04 + (n % 3) * 0.005;
        var dx = ((n * 13) % 11 - 5) * 2.2;
        var sc = avStageBox(root).scale;
        var dy = (44 + (n % 6) * 7) * sc;
        dx = dx * sc;
        p.animate([
          { transform: 'translate(0,0) rotate(0deg)', opacity: 0, offset: 0 },
          { transform: 'translate(0,0) rotate(0deg)', opacity: 0, offset: Math.min(s, 0.9) },
          { transform: 'translate(0,0) rotate(0deg)', opacity: 1, offset: Math.min(s + 0.004, 0.91) },
          { transform: 'translate(' + dx + 'px,' + dy + 'px) rotate(' + (n * 47 % 180) + 'deg)', opacity: 1, offset: Math.min(e, 0.95) },
          { transform: 'translate(' + dx + 'px,' + (dy + 4) + 'px) rotate(' + (n * 47 % 180) + 'deg)', opacity: 0, offset: Math.min(e + 0.012, 0.97) },
          { transform: 'translate(' + dx + 'px,' + (dy + 4) + 'px) rotate(' + (n * 47 % 180) + 'deg)', opacity: 0, offset: 1 }
        ], { duration: T, iterations: Infinity, easing: 'ease-in' });
      });

      ds.forEach(function (d, n) {
        var w = waves[n % 3] + 0.03 + (n % 2) * 0.012;
        d.animate([
          { transform: 'scale(0.3)', opacity: 0, offset: 0 },
          { transform: 'scale(0.3)', opacity: 0, offset: Math.min(w, 0.9) },
          { transform: 'scale(1)', opacity: 0.9, offset: Math.min(w + 0.03, 0.93) },
          { transform: 'scale(1.8) translateY(-14px)', opacity: 0, offset: Math.min(w + 0.1, 0.97) },
          { transform: 'scale(1.8) translateY(-14px)', opacity: 0, offset: 1 }
        ], { duration: T, iterations: Infinity, easing: 'ease-out' });
      });
    };

    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        var hit = false;
        es.forEach(function (e) { if (e.isIntersecting) { hit = true; } });
        if (hit) { io.disconnect(); run(); }
      }, { threshold: 0.3 });
      io.observe(root);
    } else { run(); }
  }

  function loaderOld() {
    var root = document.getElementById('av-loader');
    if (!root) { return; }
    var ex = root.querySelector('[data-ex]');
    var tr = root.querySelector('[data-tr]');
    if (!ex || !ex.animate || !tr || reduce) { return; }
    var ps = [].slice.call(root.querySelectorAll('[data-p]'));
    var ds = [].slice.call(root.querySelectorAll('[data-d]'));
    var T = 9000;

    var run = function () {
      tr.animate([
        { transform: 'translateX(70%)', opacity: 0, offset: 0 },
        { transform: 'translateX(4%)', opacity: 1, offset: 0.1 },
        { transform: 'translateX(-1%) translateY(-1px)', offset: 0.13 },
        { transform: 'translateX(0)', offset: 0.16 },
        { transform: 'translateY(0)', offset: 0.26 },
        { transform: 'translateY(2px)', offset: 0.28 },
        { transform: 'translateY(0)', offset: 0.31 },
        { transform: 'translateY(0)', offset: 0.38 },
        { transform: 'translateY(2.5px)', offset: 0.4 },
        { transform: 'translateY(0)', offset: 0.43 },
        { transform: 'translateY(0)', offset: 0.5 },
        { transform: 'translateY(2px)', offset: 0.52 },
        { transform: 'translateY(0)', offset: 0.55 },
        { transform: 'translateX(0)', opacity: 1, offset: 0.64 },
        { transform: 'translateX(-1.5%) translateY(-1px)', offset: 0.67 },
        { transform: 'translateX(25%) translateY(1px)', offset: 0.76 },
        { transform: 'translateX(45%) translateY(-1px)', offset: 0.82 },
        { transform: 'translateX(75%)', opacity: 0, offset: 0.9 },
        { transform: 'translateX(75%)', opacity: 0, offset: 1 }
      ], { duration: T, iterations: Infinity, easing: 'linear' });

      ex.animate([
        { transform: 'rotate(1.5deg)', offset: 0 },
        { transform: 'rotate(1.5deg)', offset: 0.16 },
        { transform: 'rotate(-1.8deg)', offset: 0.24 },
        { transform: 'rotate(0.6deg)', offset: 0.34 },
        { transform: 'rotate(-1.8deg)', offset: 0.4 },
        { transform: 'rotate(0.6deg)', offset: 0.48 },
        { transform: 'rotate(-1.8deg)', offset: 0.54 },
        { transform: 'rotate(1.5deg)', offset: 0.64 },
        { transform: 'rotate(1.5deg)', offset: 1 }
      ], { duration: T, iterations: Infinity, easing: 'ease-in-out' });

      var waves = [0.24, 0.38, 0.52];
      ps.forEach(function (p, n) {
        var w = waves[n % 3];
        var jitter = ((n * 37) % 100) / 100;
        var s = w + jitter * 0.06;
        var e = s + 0.045 + (n % 3) * 0.006;
        var dx = ((n * 13) % 11 - 5) * 2.2;
        var sc = avStageBox(root).scale;
        var dy = (44 + (n % 6) * 7) * sc;
        dx = dx * sc;
        p.animate([
          { transform: 'translate(0,0) rotate(0deg)', opacity: 0, offset: 0 },
          { transform: 'translate(0,0) rotate(0deg)', opacity: 0, offset: Math.min(s, 0.9) },
          { transform: 'translate(0,0) rotate(0deg)', opacity: 1, offset: Math.min(s + 0.004, 0.91) },
          { transform: 'translate(' + dx + 'px,' + dy + 'px) rotate(' + (n * 47 % 180) + 'deg)', opacity: 1, offset: Math.min(e, 0.97) },
          { transform: 'translate(' + dx + 'px,' + (dy + 4) + 'px)', opacity: 0, offset: Math.min(e + 0.012, 0.99) },
          { opacity: 0, offset: 1 }
        ], { duration: T, iterations: Infinity, easing: 'ease-in' });
      });

      ds.forEach(function (d, n) {
        var w = waves[n % 3] + 0.03 + (n % 2) * 0.012;
        d.animate([
          { transform: 'scale(0.3)', opacity: 0, offset: 0 },
          { transform: 'scale(0.3)', opacity: 0, offset: Math.min(w, 0.9) },
          { transform: 'scale(1)', opacity: 0.9, offset: Math.min(w + 0.03, 0.95) },
          { transform: 'scale(1.8) translateY(-14px)', opacity: 0, offset: Math.min(w + 0.1, 0.99) },
          { opacity: 0, offset: 1 }
        ], { duration: T, iterations: Infinity, easing: 'ease-out' });
      });
    };

    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        var hit = false;
        es.forEach(function (e) { if (e.isIntersecting) { hit = true; } });
        if (hit) { io.disconnect(); run(); }
      }, { threshold: 0.3 });
      io.observe(root);
    } else { run(); }
  }

  function badge() {
    var el = document.getElementById('av-badge');
    if (!el || !el.animate || reduce) { return; }
    var dirt = el.querySelector('.av-badge-dirt');
    el.classList.add('av-badge');
    var dozer = el.querySelector('.av-badge-dozer');
    var pile = el.querySelector('.av-badge-pile');
    if (!dirt || !dozer || !pile) { return; }
    var busy = false;

    var play = function () {
      if (busy) { return; }
      busy = true;
      el.classList.add('av-sweeping');
      var W = el.offsetWidth;
      var D = 2600;
      var ease = 'cubic-bezier(.45,.05,.4,1)';
      dirt.animate([
        { clipPath: 'inset(0 0 0 0)' },
        { clipPath: 'inset(0 0 0 0)', offset: 0.08 },
        { clipPath: 'inset(0 0 0 100%)', offset: 0.9 },
        { clipPath: 'inset(0 0 0 100%)' }
      ], { duration: D, easing: ease, fill: 'forwards' });
      dozer.animate([
        { transform: 'translateX(-110px)', opacity: 0 },
        { transform: 'translateX(-70px)', opacity: 1, offset: 0.08 },
        { transform: 'translateX(' + (W * 0.3 - 70) + 'px) translateY(-2px) rotate(-1.5deg)', offset: 0.35 },
        { transform: 'translateX(' + (W * 0.6 - 70) + 'px) translateY(0) rotate(1deg)', offset: 0.6 },
        { transform: 'translateX(' + (W - 70) + 'px) translateY(-1px)', opacity: 1, offset: 0.9 },
        { transform: 'translateX(' + (W + 30) + 'px)', opacity: 0 }
      ], { duration: D, easing: ease, fill: 'forwards' });
      pile.animate([
        { transform: 'translateX(0) scale(0.4)', opacity: 0 },
        { transform: 'translateX(0) scale(0.5)', opacity: 1, offset: 0.08 },
        { transform: 'translateX(' + (W * 0.6 + 10) + 'px) scale(1)', opacity: 1, offset: 0.6 },
        { transform: 'translateX(' + (W + 14) + 'px) scale(1.25)', opacity: 1, offset: 0.9 },
        { transform: 'translateX(' + (W + 40) + 'px) scale(1.3)', opacity: 0 }
      ], { duration: D, easing: ease, fill: 'forwards' }).onfinish = function () { busy = false; el.classList.remove('av-sweeping'); };
    };

    el.addEventListener('mouseenter', function () {
      if (busy) { return; }
      dirt.getAnimations().forEach(function (a) { a.cancel(); });
      play();
    });
    setTimeout(play, 700);
  }

  function avTagCards() {
    var re = /^av-(step|app|fact|stat|shot|service)-\d+$/;
    [].forEach.call(document.querySelectorAll('[id^="av-"]'), function (el) {
      /* skip cards that already have an Elementor Entrance Animation (Home native build) */
      if (re.test(el.id) && !/"_?animation"/.test(el.getAttribute('data-settings') || '')) { el.classList.add('av-reveal'); }
    });
  }

  ready(function () {
    avTagCards();
    scrollFx();
    heroVideo();
    buildParticles();
    loader();
    reveal();
    storyToggle();
    badge();
  });
})();
