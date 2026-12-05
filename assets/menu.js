/* BE MY AURA — 상단 바 + 전체 화면 메뉴 + 스크롤 등장 + 작업 분류 (2026-12-05) */
(function () {
  /* 로딩 화면: 실제로 불러온 만큼 숫자가 오르고, 다 되면 위로 걷힙니다 */
  (function () {
    var html = document.documentElement, L = document.getElementById('bmLoader');
    if (!L || !html.classList.contains('bm-loading')) return;
    var num = document.getElementById('bmLdNum'), line = document.getElementById('bmLdLine'), spec = document.getElementById('bmLdSpec');
    var names = (L.dataset.names || '').split('|').filter(Boolean);
    var t0 = window.__bmT0 || Date.now(), shown = 0, target = 0, loaded = document.readyState === 'complete', ext = null, done = false, MIN = 1100, MAX = 3200, lastP = -1;
    window.addEventListener('load', function () { loaded = true; });
    window.addEventListener('bma:progress', function (e) { ext = e.detail; });
    var wantsFrames = !!document.getElementById('loadBar');
    var tick = function () {
      var el = Date.now() - t0;
      var soft = Math.min(.86, el / 1100);
      target = loaded ? (wantsFrames && ext !== null && ext < 1 && el < MAX ? Math.max(soft, .5 + ext * .5) : 1) : soft;
      if (wantsFrames && ext === null && loaded && el < 1600) target = Math.max(soft, .9);
      if (el >= MAX) target = 1;
      shown += (target - shown) * .16; if (target === 1 && shown > .995) shown = 1;
      var p = Math.round(shown * 100);
      if (p !== lastP) {
        lastP = p; num.textContent = ('00' + p).slice(-3); line.style.clipPath = 'inset(' + (100 - p) + '% 0 0 0)';
        if (names.length) spec.textContent = names[Math.min(names.length - 1, Math.floor(shown * names.length))];
      }
      if (shown === 1 && el >= MIN) return finish();
      requestAnimationFrame(tick);
    };
    var finish = function () {
      if (done) return; done = true;
      try { sessionStorage.setItem('bma-seen', '1'); } catch (e) {}
      L.classList.add('is-done');
      setTimeout(function () { L.classList.add('is-leaving'); html.classList.remove('bm-loading'); }, 620);
      setTimeout(function () { L.remove(); }, 1700);
    };
    requestAnimationFrame(tick);
  })();

  var root = document.documentElement, bar = document.getElementById('bmBar'), menu = document.getElementById('bmMenu');
  if (bar && menu) {
    var btn = bar.querySelector('.bm-menu-btn'), links = menu.querySelectorAll('.bm-list a'), lastFocus = null;
    var setOpen = function (open) {
      root.classList.toggle('bm-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      menu.setAttribute('aria-hidden', open ? 'false' : 'true');
      if (open && !menu.dataset.loaded) { menu.dataset.loaded = '1'; menu.querySelectorAll('img[data-src]').forEach(function (im) { im.src = im.dataset.src; }); }
      if (open) { lastFocus = document.activeElement; menu.removeAttribute('inert'); setTimeout(function () { (menu.querySelector('[aria-current="page"]') || links[0]).focus({ preventScroll: true }); }, 60); }
      else { menu.setAttribute('inert', ''); if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); }
    };
    menu.setAttribute('inert', '');
    /* 목차에 손을 올리면 벽감 사진이 바뀝니다 */
    var nImgs = menu.querySelectorAll('.bm-niche img'), nCap = menu.querySelector('.bm-niche figcaption');
    links.forEach(function (a) {
      var show = function () {
        nImgs.forEach(function (im) { var on = im.dataset.k === a.dataset.k; im.classList.toggle('on', on); if (on && nCap) nCap.textContent = im.dataset.cap; });
      };
      a.addEventListener('mouseenter', show); a.addEventListener('focus', show);
    });
    btn.addEventListener('click', function () { setOpen(!root.classList.contains('bm-open')); });
    document.addEventListener('keydown', function (e) {
      if (!root.classList.contains('bm-open')) return;
      if (e.key === 'Escape') setOpen(false);
      if (e.key === 'Tab') {
        var f = [btn].concat([].slice.call(menu.querySelectorAll('a, button')));
        var i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    });

    /* 스크롤: 아래로 내리면 숨기고, 올리면 다시 보여 줍니다. 어두운 구역 위에서는 글자색을 바꿉니다 */
    var lastY = window.scrollY, ticking = false, darks = document.querySelectorAll('[data-dark]');
    var onScroll = function () {
      var y = window.scrollY;
      bar.classList.toggle('is-solid', y > 40);
      if (!root.classList.contains('bm-open')) bar.classList.toggle('is-hidden', y > 160 && y > lastY + 2);
      if (y < lastY - 2) bar.classList.remove('is-hidden');
      var dark = false;
      darks.forEach(function (d) { var r = d.getBoundingClientRect(); if (r.top < 40 && r.bottom > 40) dark = true; });
      bar.classList.toggle('on-dark', dark);
      lastY = y; ticking = false;
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
    onScroll();
  }

  /* 스크롤 등장 */
  var ins = document.querySelectorAll('.px-in');
  if ('IntersectionObserver' in window && ins.length) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    ins.forEach(function (el) { io.observe(el); });
  } else ins.forEach(function (el) { el.classList.add('on'); });

  /* 움직이는 표지는 손을 올렸을 때만 재생합니다 (평소엔 정지 컷) */
  if (window.matchMedia && matchMedia('(hover: hover)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('img[data-anim]').forEach(function (im) {
      var still = im.getAttribute('src'), host = im.closest('a') || im;
      host.addEventListener('pointerenter', function () { im.src = im.dataset.anim; });
      host.addEventListener('pointerleave', function () { im.src = still; });
    });
  }

  /* 작업 분류 (work.html) */
  var fbtns = document.querySelectorAll('.px-filter button[data-f]');
  if (fbtns.length) {
    var tiles = document.querySelectorAll('.px-tile[data-k]');
    var apply = function (k) {
      fbtns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.f === k ? 'true' : 'false'); });
      tiles.forEach(function (t) { t.hidden = !(k === 'all' || t.dataset.k === k); });
    };
    fbtns.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.f); }); });
  }
})();
