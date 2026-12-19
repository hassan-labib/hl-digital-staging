(function () {
  'use strict';
  var t = document.querySelector('.nav-toggle');
  var menu = document.getElementById('mobileMenu');
  if (t && menu) {
    t.addEventListener('click', function () {
      var open = menu.getAttribute('data-open') === 'true';
      menu.setAttribute('data-open', open ? 'false' : 'true');
      t.setAttribute('aria-expanded', open ? 'false' : 'true');
    });
    menu.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { menu.setAttribute('data-open', 'false'); t.setAttribute('aria-expanded', 'false'); }
    });
  }
})();

/* PWA: cache shell for offline and install */
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('/sw.js').catch(function () {});
  });
}
