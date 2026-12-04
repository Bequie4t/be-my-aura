/* 한국어 기본, EN 전환. data-ko / data-en 이 있는 요소의 글을 바꿉니다. 고른 언어는 기억합니다. */
(function () {
  var lang = 'ko';
  try { var s = localStorage.getItem('bma-lang'); if (s === 'ko' || s === 'en') lang = s; } catch (e) {}
  function apply(l) {
    lang = l; document.documentElement.lang = l;
    document.querySelectorAll('[data-ko]').forEach(function (el) { var v = el.dataset[l]; if (v != null) el.innerHTML = v; });
    document.querySelectorAll('[data-ko-label]').forEach(function (el) { el.setAttribute('aria-label', el.dataset[l + 'Label']); });
    document.querySelectorAll('.lang span').forEach(function (s) { s.classList.toggle('on', s.dataset.l === l); });
    try { localStorage.setItem('bma-lang', l); } catch (e) {}
    document.dispatchEvent(new CustomEvent('bma-lang', { detail: l }));
  }
  window.BMA_LANG = function () { return lang; };
  document.querySelectorAll('.lang').forEach(function (b) { b.addEventListener('click', function () { apply(lang === 'ko' ? 'en' : 'ko'); }); });
  if (lang !== 'ko') apply(lang); else document.querySelectorAll('.lang span').forEach(function (s) { s.classList.toggle('on', s.dataset.l === 'ko'); });
})();
