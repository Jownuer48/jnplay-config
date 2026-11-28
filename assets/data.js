/* Public data only: Apple's public App Store lookup and this site's config.json.
   Everything runs in the visitor's browser. No cookies, no analytics. */
var JNData = (function () {
  var APP_ID = '6818980274';
  var LOOKUP = 'https://itunes.apple.com/lookup?id=' + APP_ID + '&country=';
  var STORES = ['th','us','gb','jp','kr','sg','my','au','de','fr','ca','br','in','id','vn','ph','tw','hk','ae','it','es','nl','se','mx'];
  var NAMES = {th:'Thailand',us:'United States',gb:'United Kingdom',jp:'Japan',kr:'South Korea',sg:'Singapore',my:'Malaysia',au:'Australia',de:'Germany',fr:'France',ca:'Canada',br:'Brazil',in:'India',id:'Indonesia',vn:'Vietnam',ph:'Philippines',tw:'Taiwan',hk:'Hong Kong',ae:'UAE',it:'Italy',es:'Spain',nl:'Netherlands',se:'Sweden',mx:'Mexico'};
  var NAMES_TH = {th:'ไทย',us:'สหรัฐฯ',gb:'สหราชอาณาจักร',jp:'ญี่ปุ่น',kr:'เกาหลีใต้',sg:'สิงคโปร์',my:'มาเลเซีย',au:'ออสเตรเลีย',de:'เยอรมนี',fr:'ฝรั่งเศส',ca:'แคนาดา',br:'บราซิล',in:'อินเดีย',id:'อินโดนีเซีย',vn:'เวียดนาม',ph:'ฟิลิปปินส์',tw:'ไต้หวัน',hk:'ฮ่องกง',ae:'ยูเออี',it:'อิตาลี',es:'สเปน',nl:'เนเธอร์แลนด์',se:'สวีเดน',mx:'เม็กซิโก'};
  var limits = { browsing: 40, mirroring: 20 };

  function lang() { return document.documentElement.getAttribute('data-lang') || 'en'; }
  function $(id) { return document.getElementById(id); }
  function set(id, text) { var e = $(id); if (e) e.textContent = text; }
  function valid(n) { return typeof n === 'number' && isFinite(n) && n >= 1 && n <= 240 && Math.floor(n) === n; }

  function paintLimits() {
    [].forEach.call(document.querySelectorAll('[data-limit]'), function (el) {
      var n = limits[el.getAttribute('data-limit')];
      el.innerHTML = '<span class="en">' + n + ' min/day</span><span class="th">' + n + ' นาที/วัน</span>';
    });
    [].forEach.call(document.querySelectorAll('[data-limit-text]'), function (el) {
      var n = limits[el.getAttribute('data-limit-text')];
      el.textContent = el.parentNode.className === 'th' ? n + ' นาที' : n + ' minutes';
    });
  }
  function loadLimits() {
    return fetch('config.json', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (c) {
        if (c && valid(c.browsingMinutes)) limits.browsing = c.browsingMinutes;
        if (c && valid(c.mirroringMinutes)) limits.mirroring = c.mirroringMinutes;
      }).catch(function () {}).then(paintLimits);
  }
  function lookup(country) {
    return fetch(LOOKUP + country).then(function (r) { return r.json(); })
      .then(function (d) { return d.results && d.results[0] ? d.results[0] : null; }).catch(function () { return null; });
  }
  function fmtDate(iso) {
    try { return new Intl.DateTimeFormat(lang() === 'th' ? 'th-TH' : 'en-GB', { dateStyle: 'medium' }).format(new Date(iso)); } catch (e) { return iso; }
  }
  function stars(avg) { return '★ ' + (Math.round(avg * 10) / 10).toFixed(1); }

  function home() {
    loadLimits();
    lookup('th').then(function (a) {
      var el = $('rating'); if (!el || !a || !a.userRatingCount) return;
      el.hidden = false;
      var render = function () { el.textContent = stars(a.averageUserRating) + ' · ' + a.userRatingCount + (lang() === 'th' ? ' คะแนน' : ' ratings'); };
      render(); document.addEventListener('jn-lang', render);
    });
  }

  function dashboard() {
    loadLimits();
    lookup('th').then(function (a) {
      if (!a) { set('notes', lang() === 'th' ? 'โหลดข้อมูลจาก App Store ไม่ได้ในขณะนี้' : 'Could not load App Store data right now.'); return; }
      var paint = function () {
        set('s-rating', a.userRatingCount ? stars(a.averageUserRating) : '—');
        set('s-count', a.userRatingCount ? a.userRatingCount + (lang() === 'th' ? ' คะแนน' : ' ratings') : (lang() === 'th' ? 'ยังไม่มีคะแนน' : 'No ratings yet'));
        set('s-version', a.version || '—');
        set('s-updated', (lang() === 'th' ? 'อัปเดต ' : 'Updated ') + fmtDate(a.currentVersionReleaseDate));
        set('s-price', a.price === 0 ? (lang() === 'th' ? 'ฟรี' : 'Free') : a.formattedPrice || '—');
        set('s-size', a.fileSizeBytes ? Math.round(a.fileSizeBytes / 1048576) + ' MB' : '—');
        set('s-ios', 'iOS ' + a.minimumOsVersion + '+');
        set('f-genre', a.primaryGenreName || '—');
        set('f-age', a.contentAdvisoryRating || '—');
        set('f-langs', (a.languageCodesISO2A || []).join(', ') || '—');
        set('f-released', fmtDate(a.releaseDate));
        set('notes', a.releaseNotes || '—');
        set('asof', (lang() === 'th' ? 'ข้อมูลโหลดจาก App Store เมื่อ ' : 'Loaded from the App Store at ') + new Date().toLocaleString(lang() === 'th' ? 'th-TH' : 'en-GB'));
      };
      paint(); document.addEventListener('jn-lang', paint);
    });
    availability();
  }

  function availability() {
    var KEY = 'jn-avail-v1', box = $('avail'), sum = $('avail-sum'), result = {};
    try {
      var c = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (c && Date.now() - c.t < 6 * 3600 * 1000) { result = c.d; return draw(); }
    } catch (e) {}
    var i = 0;
    function worker() {
      if (i >= STORES.length) return Promise.resolve();
      var cc = STORES[i++];
      return lookup(cc).then(function (a) { result[cc] = !!a; draw(); }).then(worker);
    }
    Promise.all([worker(), worker(), worker(), worker()]).then(function () {
      try { localStorage.setItem(KEY, JSON.stringify({ t: Date.now(), d: result })); } catch (e) {}
    });
    document.addEventListener('jn-lang', draw);
    function draw() {
      if (!box) return;
      var th = lang() === 'th', ok = 0, total = 0;
      box.innerHTML = '';
      STORES.forEach(function (cc) {
        if (!(cc in result)) return;
        total++; if (result[cc]) ok++;
        var s = document.createElement('span');
        s.className = 'chip' + (result[cc] ? ' ok' : '');
        s.textContent = (result[cc] ? '✓ ' : '× ') + (th ? NAMES_TH[cc] : NAMES[cc]);
        box.appendChild(s);
      });
      if (sum && total) sum.textContent = th ? 'พบแอปใน ' + ok + ' จาก ' + total + ' ประเทศที่ตรวจ' : 'Available in ' + ok + ' of ' + total + ' storefronts checked';
    }
    draw();
  }

  return { home: home, dashboard: dashboard, limitsOnly: loadLimits };
})();
