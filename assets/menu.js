/* BE MY AURA — 상단 바 + 전체 화면 메뉴 + 스크롤 등장 + 작업 분류 (2026-12-05) */
(function () {
  var root = document.documentElement, bar = document.getElementById('bmBar'), menu = document.getElementById('bmMenu');
  if (bar && menu) {
    var btn = bar.querySelector('.bm-menu-btn'), links = menu.querySelectorAll('.bm-big a'), lastFocus = null;
    var setOpen = function (open) {
      root.classList.toggle('bm-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      menu.setAttribute('aria-hidden', open ? 'false' : 'true');
      if (open) { lastFocus = document.activeElement; menu.removeAttribute('inert'); setTimeout(function () { (menu.querySelector('[aria-current="page"]') || links[0]).focus({ preventScroll: true }); }, 60); }
      else { menu.setAttribute('inert', ''); if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); }
    };
    menu.setAttribute('inert', '');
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
