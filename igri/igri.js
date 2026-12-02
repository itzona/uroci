/* Игри – нов вид: слага класа на банера и маха емоджитата от заглавията, разделите и бутоните
   (и от тези, които играта рисува по-късно). Логиката на игрите не се променя. */
(function () {
  var RE = /(?:[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{231A}-\u{23FF}](?:️|‍[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}]️?)*️?)[  ]?/gu;
  var KEEP = /^[✔✘✓✗▶➜⬇⛶]/;
  var SEL = 'h1,h2,h3,h4,summary,nav button,.tabs button,button.go,button.b,button.big,button.sec,.card>b:first-child,.rules b';
  var SKIP = '.opts,.fc,.vc,.ctl,.seg,#eject,svg,pre,code,textarea,[data-keep-emoji]';
  function strip(root) {
    var els = root.querySelectorAll ? root.querySelectorAll(SEL) : [];
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (el.closest(SKIP)) continue;
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), t, all = [];
      while ((t = w.nextNode())) all.push(t);
      var nv = [], txt = '';
      for (var k = 0; k < all.length; k++) {
        nv[k] = all[k].nodeValue.replace(RE, function (m) { return KEEP.test(m) ? m : ''; });
        txt += nv[k];
      }
      if (!txt.trim()) continue; // бутон само с иконка – остава
      for (k = 0; k < all.length; k++) if (nv[k] !== all[k].nodeValue) all[k].nodeValue = nv[k];
    }
  }
  function banner() {
    var b = document.body, q = function (s) { return document.querySelector(s); };
    var h = b.classList.contains('ig-kosmos') ? [q('.wrap>h1'), q('.wrap>.sub')]
          : b.classList.contains('ig-impostor') ? [q('.container>h1')]
          : b.classList.contains('ig-usb') ? [q('header.band')]
          : b.classList.contains('ig-agent') ? [q('main>header')]
          : [q('.w>header')];
    h.forEach(function (e) { if (e) e.classList.add('ig-banner'); });
    // етикет с класа: „Изчезналото USB“ е за 11. клас, останалите игри – за 12. клас
    var t = h[0], hd = t && (t.matches('h1') ? t : t.querySelector('h1'));
    if (hd && !document.querySelector('.ig-klas')) {
      var s = document.createElement('span');
      s.className = 'ig-klas';
      s.textContent = (b.classList.contains('ig-usb') ? '11' : '12') + ' клас · Игра';
      if (b.classList.contains('ig-usb')) { var st = t.querySelector('.stamp'); (st || hd).insertAdjacentElement(st ? 'afterend' : 'beforebegin', s); }
      else hd.insertBefore(s, hd.firstChild);
    }
  }
  var pend = false;
  function run() { banner(); strip(document); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  function go() {
    run();
    new MutationObserver(function () {
      if (pend) return; pend = true;
      requestAnimationFrame(function () { pend = false; strip(document); });
    }).observe(document.body, { childList: true, subtree: true });
  }
})();
