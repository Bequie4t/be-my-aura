/* BE MY AURA — 상단 바 + 전체 화면 메뉴 (2026-12-05) */
(function () {
  var root = document.documentElement, bar = document.getElementById('bmBar'), menu = document.getElementById('bmMenu');
  if (!bar || !menu) return;
  var btn = bar.querySelector('.bm-menu-btn'), peek = menu.querySelector('.bm-peek');
  var links = menu.querySelectorAll('ol a'), lastFocus = null;

  function setOpen(open) {
    root.classList.toggle('bm-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (open) { lastFocus = document.activeElement; menu.removeAttribute('inert'); setTimeout(function () { (menu.querySelector('[aria-current="page"]') || links[0]).focus({ preventScroll: true }); }, 60); }
    else { menu.setAttribute('inert', ''); if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); }
  }
  menu.setAttribute('inert', '');
  btn.addEventListener('click', function () { setOpen(!root.classList.contains('bm-open')); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && root.classList.contains('bm-open')) setOpen(false);
    if (e.key === 'Tab' && root.classList.contains('bm-open')) {
      var f = [btn].concat([].slice.call(menu.querySelectorAll('a, button')));
      var i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
    }
  });
  links.forEach(function (a) {
    a.addEventListener('click', function () { if (a.getAttribute('href').charAt(0) === '#') setOpen(false); });
    var show = function () {
      if (!peek) return;
      var k = a.dataset.peek;
      peek.querySelectorAll('img').forEach(function (im) { im.classList.toggle('on', im.dataset.k === k); });
      peek.dataset.cap = a.dataset.cap || '';
    };
    a.addEventListener('mouseenter', show); a.addEventListener('focus', show);
  });

  /* 스크롤: 조금 내리면 바탕을 깔고, 아래로 내릴 땐 숨기고, 올리면 다시 보여 줍니다 */
  var lastY = window.scrollY, ticking = false;
  function onScroll() {
    var y = window.scrollY;
    bar.classList.toggle('is-solid', y > 40);
    if (!root.classList.contains('bm-open')) bar.classList.toggle('is-hidden', y > 160 && y > lastY + 2);
    if (y < lastY - 2) bar.classList.remove('is-hidden');
    lastY = y; ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
})();
