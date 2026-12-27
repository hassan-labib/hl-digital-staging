/* Referral program helpers: Supabase calls, device id, referral capture.
   Shared by /r/, /ref/ and /ref/terms/. */
(function () {
  'use strict';
  var SB = 'https://kvlrbnmquhufyeqswflz.supabase.co';
  var KEY = 'sb_publishable_y7lwQT0dVgXr_h2LGcKhAQ_DuuJavvo';
  var SELF = (document.currentScript && document.currentScript.src) || '';
  var ROOT = SELF.replace(/assets\/js\/referral\.js.*$/, '');
  var WA = '201222462332';

  function api(fn, body) {
    return fetch(SB + '/rest/v1/rpc/' + fn, {
      method: 'POST',
      headers: { apikey: KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify(body || {})
    }).then(function (r) {
      return r.text().then(function (t) {
        var d = null;
        try { d = t ? JSON.parse(t) : null; } catch (e) { d = null; }
        if (!r.ok) { var err = new Error((d && d.message) || ('HTTP ' + r.status)); err.status = r.status; throw err; }
        return d;
      });
    });
  }

  function ls(k, v) {
    try {
      if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v);
    } catch (e) {}
  }
  function lr(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }

  function cookie(name, value, days) {
    try {
      if (value === null) { document.cookie = name + '=; Max-Age=0; path=/'; return; }
      document.cookie = name + '=' + encodeURIComponent(value) + '; Max-Age=' + (days * 86400) + '; path=/; SameSite=Lax';
    } catch (e) {}
  }
  function cookieGet(name) {
    try {
      var m = document.cookie.match(new RegExp('(?:^|; )' + name + '=([^;]*)'));
      return m ? decodeURIComponent(m[1]) : '';
    } catch (e) { return ''; }
  }

  /* Stable per-browser id: a random salt kept in this browser plus the machine's
     obvious traits. Same browser = same id, which is what the self-referral check
     needs; the phone number is the real one-account-per-person guard. */
  function device() {
    var salt = lr('hl-dev');
    if (!salt) {
      var u = new Uint8Array(8);
      if (window.crypto && crypto.getRandomValues) crypto.getRandomValues(u);
      salt = Array.prototype.map.call(u, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
      ls('hl-dev', salt);
    }
    var s = [salt, navigator.userAgent, navigator.language, screen.width + 'x' + screen.height,
             screen.colorDepth, new Date().getTimezoneOffset(), navigator.hardwareConcurrency || 0].join('|');
    var h = 5381;
    for (var i = 0; i < s.length; i++) { h = ((h << 5) + h + s.charCodeAt(i)) | 0; }
    return 'd' + (h >>> 0).toString(36);
  }

  function getRef() {
    var q = '';
    try { q = (new URLSearchParams(location.search).get('ref') || '').trim().toLowerCase(); } catch (e) {}
    if (q && /^[a-z0-9][a-z0-9_-]{2,19}$/.test(q)) { setRef(q); return q; }
    return (lr('hl-ref') || cookieGet('hl_ref') || '').toLowerCase();
  }
  function setRef(u) {
    u = (u || '').toLowerCase();
    if (!/^[a-z0-9][a-z0-9_-]{2,19}$/.test(u)) return;
    ls('hl-ref', u);
    cookie('hl_ref', u, 60);
  }

  function waLink(text) {
    return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text || '');
  }

  window.HLRef = {
    api: api, device: device, root: ROOT, getRef: getRef, setRef: setRef,
    wa: waLink, store: ls, read: lr
  };
})();
