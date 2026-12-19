/* STAGING / DEMO COPY - Hassan Labib Digital Services
   This file exists only in the staging copy of the site.
   1. Shows a fixed "TEST COPY" badge on every page.
   2. Blocks links that would contact a real person (WhatsApp, Messenger, phone).
   3. Replaces the production Supabase backend with an in-browser mock
      (sample data, localStorage only, no network requests). */
(function () {
  'use strict';

  var BADGE = 'TEST COPY \u2014 demo data, nothing is sent';

  function addBadge() {
    if (!document.body || document.getElementById('stageBadge')) return;
    var d = document.createElement('div');
    d.id = 'stageBadge';
    d.setAttribute('dir', 'ltr');
    d.textContent = BADGE;
    var bottom = (window.matchMedia && window.matchMedia('(max-width:900px)').matches) ? '84px' : '10px';
    d.style.cssText = 'position:fixed;left:10px;bottom:' + bottom + ';z-index:2147483000;' +
      'background:#b3261e;color:#fff;font:600 11px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;' +
      'padding:6px 10px;border-radius:999px;box-shadow:0 2px 8px rgba(0,0,0,.35);' +
      'max-width:70vw;text-align:center;cursor:pointer;transition:opacity .4s ease';
    d.title = 'Click to hide';
    d.addEventListener('click', function () { d.remove(); });
    document.body.appendChild(d);
    // step out of the way after a few seconds so it never covers the page
    setTimeout(function () { d.style.opacity = '0'; setTimeout(function () { d.remove(); }, 500); }, 7000);
  }

  function toast(msg) {
    var t = document.getElementById('stageToast');
    if (!t) {
      t = document.createElement('div');
      t.id = 'stageToast';
      t.setAttribute('dir', 'ltr');
      t.style.cssText = 'position:fixed;left:50%;bottom:64px;transform:translateX(-50%);z-index:2147483001;' +
        'background:#111;color:#fff;font:500 13px/1.5 system-ui,-apple-system,Segoe UI,sans-serif;' +
        'padding:10px 14px;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.4);max-width:90vw;text-align:center';
      document.body.appendChild(t);
    }
    t.textContent = msg;
    t.style.display = 'block';
    clearTimeout(t._h);
    t._h = setTimeout(function () { t.style.display = 'none'; }, 3200);
  }

  // Block real contact routes so a tester never messages a real customer.
  var BUSINESS_WA = '201222462332';
  // The business line is allowed (it is Hassan's own number). Placeholder and client numbers are not.
  var BLOCKED = /^(?:https?:)?\/\/(?:wa\.me|api\.whatsapp\.com|web\.whatsapp\.com|m\.me|(?:www\.)?messenger\.com)\//i;
  function blockedHref(h) {
    if (!BLOCKED.test(h) && !/^tel:/i.test(h)) return false;
    var m = h.match(/wa\.me\/(\d+)/i);
    if (m && m[1] === BUSINESS_WA) return false;
    if (/m\.me|messenger\.com/i.test(h)) return false;
    return true;
  }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a') : null;
    if (!a) return;
    var h = a.getAttribute('href') || '';
    if (blockedHref(h)) {
      e.preventDefault();
      e.stopPropagation();
      toast('Demo copy: this contact link is disabled. Nothing was sent.');
    }
  }, true);

  // ---------------------------------------------------------------
  // Mock backend (replaces the production Supabase project hl-orders)
  // ---------------------------------------------------------------
  var KEY = 'hl-stage-db-v1';

  function iso(t) { return new Date(t).toISOString(); }
  function seed() {
    var t = Date.now();
    return {
      orders: [
        { code: 'HL-9001-TEST', name: 'Sample Client A', status: 'progress', note: 'Demo order - sample data only', updated_at: iso(t - 36e5) },
        { code: 'HL-9002-TEST', name: '\u0639\u0645\u064a\u0644 \u062a\u062c\u0631\u064a\u0628\u064a \u0628', status: 'received', note: '', updated_at: iso(t - 72e5) },
        { code: 'HL-9003-TEST', name: 'Sample Client C', status: 'delivered', note: 'Delivered (demo)', updated_at: iso(t - 864e5) }
      ],
      messages: [
        { id: 1, code: 'HL-9001-TEST', sender: 'client', body: 'Hello, this is a sample message.', seen: true },
        { id: 2, code: 'HL-9001-TEST', sender: 'admin', body: 'Thanks! This reply is sample data.', seen: true },
        { id: 3, code: 'HL-9002-TEST', sender: 'client', body: '\u0631\u0633\u0627\u0644\u0629 \u062a\u062c\u0631\u064a\u0628\u064a\u0629', seen: false }
      ],
      seq: 100
    };
  }
  function load() {
    try { var d = JSON.parse(localStorage.getItem(KEY)); if (d && d.orders) return d; } catch (e) {}
    var d = seed();
    try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {}
    return d;
  }
  function save(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }

  function q(s) {
    var out = {};
    (s || '').split('&').forEach(function (kv) {
      if (!kv) return;
      var i = kv.indexOf('=');
      var k = i < 0 ? kv : kv.slice(0, i);
      var v = i < 0 ? '' : decodeURIComponent(kv.slice(i + 1));
      out[k] = v;
    });
    return out;
  }
  function eq(v) { return v && v.indexOf('eq.') === 0 ? v.slice(3) : null; }

  function clientMessages(d, code) {
    return d.messages.filter(function (m) { return m.code === code; })
      .map(function (m) { return { sender: m.sender, body: m.body }; });
  }

  function api(path, o) {
    o = o || {};
    var m = o.m || 'GET';
    var body = o.b || {};
    var i = path.indexOf('?');
    var route = i < 0 ? path : path.slice(0, i);
    var params = q(i < 0 ? '' : path.slice(i + 1));
    var d = load();
    var res;

    if (route === '/auth/v1/token') {
      return Promise.resolve({ access_token: 'stage-demo-token', refresh_token: 'stage-demo-refresh', expires_in: 3600 });
    }

    if (route === '/rest/v1/rpc/track_order') {
      var code = String(body.p_code || '').toUpperCase();
      var ord = d.orders.filter(function (x) { return x.code === code; })[0];
      if (!ord) return Promise.resolve(null);
      return Promise.resolve({
        code: ord.code, name: ord.name, status: ord.status, note: ord.note,
        messages: clientMessages(d, ord.code)
      });
    }

    if (route === '/rest/v1/rpc/set_client_name') {
      var c1 = String(body.p_code || '').toUpperCase();
      d.orders.forEach(function (x) { if (x.code === c1) { x.name = body.p_name || ''; x.updated_at = iso(Date.now()); } });
      save(d);
      return Promise.resolve(true);
    }

    if (route === '/rest/v1/rpc/send_client_message') {
      var c2 = String(body.p_code || '').toUpperCase();
      if (!d.orders.filter(function (x) { return x.code === c2; })[0]) return Promise.resolve(false);
      d.messages.push({ id: ++d.seq, code: c2, sender: 'client', body: body.p_body || '', seen: false });
      save(d);
      return Promise.resolve(true);
    }

    if (route === '/rest/v1/rpc/start_chat') {
      var al = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', u = new Uint8Array(4), s = '';
      if (window.crypto && crypto.getRandomValues) crypto.getRandomValues(u);
      else for (var k = 0; k < 4; k++) u[k] = Math.floor(Math.random() * 256);
      for (var j = 0; j < 4; j++) s += al[u[j] % al.length];
      var nc = 'HL-9' + String(Math.floor(Math.random() * 900) + 100) + '-' + s;
      d.orders.push({ code: nc, name: body.p_name || '', status: 'received', note: 'Demo chat created in the staging copy', updated_at: iso(Date.now()) });
      d.messages.push({ id: ++d.seq, code: nc, sender: 'client', body: body.p_body || '', seen: false });
      save(d);
      return Promise.resolve(nc);
    }

    if (route === '/rest/v1/orders') {
      if (m === 'POST') {
        var ex = d.orders.filter(function (x) { return x.code === body.code; })[0];
        if (!ex) d.orders.push({ code: body.code, name: '', status: 'received', note: '', updated_at: iso(Date.now()) });
        save(d);
        return Promise.resolve(null);
      }
      if (m === 'PATCH') {
        var pc = eq(params.code);
        d.orders.forEach(function (x) {
          if (x.code === pc) { ['name', 'status', 'note', 'updated_at'].forEach(function (f) { if (body[f] != null) x[f] = body[f]; }); }
        });
        save(d);
        return Promise.resolve(null);
      }
      if (m === 'DELETE') {
        var dc = eq(params.code);
        d.orders = d.orders.filter(function (x) { return x.code !== dc; });
        d.messages = d.messages.filter(function (x) { return x.code !== dc; });
        save(d);
        return Promise.resolve(null);
      }
      res = d.orders.slice();
      var fc = eq(params.code);
      if (fc) res = res.filter(function (x) { return x.code === fc; });
      res.sort(function (a, b) { return a.updated_at < b.updated_at ? 1 : -1; });
      return Promise.resolve(res);
    }

    if (route === '/rest/v1/messages') {
      if (m === 'POST') {
        d.messages.push({ id: ++d.seq, code: body.code, sender: body.sender || 'admin', body: body.body || '', seen: body.seen !== false });
        save(d);
        return Promise.resolve(null);
      }
      if (m === 'PATCH') {
        var mc = eq(params.code), ms = eq(params.sender), mf = eq(params.seen);
        d.messages.forEach(function (x) {
          if (mc && x.code !== mc) return;
          if (ms && x.sender !== ms) return;
          if (mf === 'false' && x.seen) return;
          if (body.seen != null) x.seen = body.seen;
        });
        save(d);
        return Promise.resolve(null);
      }
      res = d.messages.slice();
      var qc = eq(params.code), qs = eq(params.sender), qf = eq(params.seen);
      if (qc) res = res.filter(function (x) { return x.code === qc; });
      if (qs) res = res.filter(function (x) { return x.sender === qs; });
      if (qf === 'false') res = res.filter(function (x) { return !x.seen; });
      res.sort(function (a, b) { return a.id - b.id; });
      return Promise.resolve(res);
    }

    return Promise.reject(new Error('staging mock: unhandled path ' + route));
  }

  window.__stageApi = function (path, o) { return api(path, o); };
  window.__stageReset = function () { try { localStorage.removeItem(KEY); } catch (e) {} };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', addBadge);
  else addBadge();
})();
