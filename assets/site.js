(function () {
  var html = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem('jn-lang'); } catch (e) {}
  var guess = (navigator.language || 'en').toLowerCase().indexOf('th') === 0 ? 'th' : 'en';
  function setLang(l) {
    html.setAttribute('data-lang', l); html.setAttribute('lang', l);
    try { localStorage.setItem('jn-lang', l); } catch (e) {}
    document.dispatchEvent(new CustomEvent('jn-lang', { detail: l }));
  }
  setLang(saved === 'th' || saved === 'en' ? saved : guess);
  var b = document.getElementById('lang');
  if (b) b.addEventListener('click', function () { setLang(html.getAttribute('data-lang') === 'th' ? 'en' : 'th'); });
})();
