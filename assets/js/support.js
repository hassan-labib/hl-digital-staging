/* Order tracking, client chat and admin panel for Hassan Labib Digital Services.
   Talks to the studio's Supabase project through its public API (anon key + RPC only).
   Loaded on /support/ and /ar/support/ only. */
(function () {
  'use strict';
  var SB = 'https://kvlrbnmquhufyeqswflz.supabase.co';
  var KEY = 'sb_publishable_y7lwQT0dVgXr_h2LGcKhAQ_DuuJavvo';
  var ADMIN_EMAIL = 'hassanahmedh45321@gmail.com';
  var isAr = (document.documentElement.lang || 'en').toLowerCase().indexOf('ar') === 0;
  var SELF = (document.currentScript && document.currentScript.src) || '';
  var ROOT = SELF.replace(/assets\/js\/support\.js.*$/, '');
  function lsRead(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function devId() {
    var salt = lsRead('hl-dev');
    if (!salt) {
      var u = new Uint8Array(8);
      if (window.crypto && crypto.getRandomValues) crypto.getRandomValues(u);
      salt = Array.prototype.map.call(u, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
      try { localStorage.setItem('hl-dev', salt); } catch (e) {}
    }
    var s2 = [salt, navigator.userAgent, navigator.language, screen.width + 'x' + screen.height,
              screen.colorDepth, new Date().getTimezoneOffset(), navigator.hardwareConcurrency || 0].join('|');
    var h = 5381;
    for (var i = 0; i < s2.length; i++) { h = ((h << 5) + h + s2.charCodeAt(i)) | 0; }
    return 'd' + (h >>> 0).toString(36);
  }
  function refCode() {
    var q = '';
    try { q = (new URLSearchParams(location.search).get('ref') || '').toLowerCase(); } catch (e) {}
    var v = q || lsRead('hl-ref');
    return /^[a-z0-9][a-z0-9_-]{2,19}$/.test(v) ? v : '';
  }
  var L = isAr ? 'ar' : 'en';

  var T = {
    en: {
      title: 'Track your order',
      intro: 'Write the order code we sent you. You see the status, the note from the studio and the conversation.',
      code: 'Order code',
      track: 'Track',
      loading: 'Looking it up…',
      notFound: 'No order with this code. Check the code, or message us on WhatsApp.',
      netErr: 'Connection problem. Try again.',
      steps: ['Received', 'In progress', 'Delivered'],
      note: 'Note from the studio',
      thread: 'Conversation',
      yourName: 'Your name',
      yourMsg: 'Write your message',
      send: 'Send',
      needName: 'Write your name first.',
      sent: 'Sent.',
      newTitle: 'New customer? Start a chat',
      newIntro: 'No order code yet? Write your name and your question. We reply here.',
      start: 'Start the chat',
      started: 'Chat started. Your code: ',
      keepCode: 'Keep this code to come back and see the reply.',
      admin: 'Admin', refs: 'Referrals', refFrom: 'Came from', refNone: 'No referrer on this order', refPaid: 'credited',
      email: 'Email', pw: 'Password', signIn: 'Sign in', signOut: 'Sign out',
      newOrder: 'New order', refresh: 'Refresh', back: 'Back', close: 'Close',
      status: 'Status', adminNote: 'Note shown to the client',
      noteHint: 'Notes here are visible to the client. No personal data.',
      save: 'Save', saved: 'Saved', reply: 'Reply to the client', del: 'Delete order',
      delConfirm: 'Delete this order and its messages?',
      noOrders: 'No orders yet.', badLogin: 'Wrong email or password.',
      copy: 'Copy code', copied: 'Copied', name: 'Name',
      lastUpdate: 'Last update', askWa: 'Ask about this order on WhatsApp', keepLink: 'Bookmark this page to come back to this order.'
    },
    ar: {
      title: 'تابع طلبك',
      intro: 'اكتب كود الطلب اللي بعتناه لك. هتشوف الحالة والملاحظة من الاستوديو والمحادثة.',
      code: 'كود الطلب',
      track: 'تابع',
      loading: 'بندوّر…',
      notFound: 'مفيش طلب بالكود ده. راجع الكود أو كلمنا على واتساب.',
      netErr: 'في مشكلة في الاتصال. جرب تاني.',
      steps: ['تم الاستلام', 'جاري التنفيذ', 'تم التسليم'],
      note: 'ملاحظة من الاستوديو',
      thread: 'المحادثة',
      yourName: 'اسمك',
      yourMsg: 'اكتب رسالتك',
      send: 'إرسال',
      needName: 'اكتب اسمك الأول.',
      sent: 'اتبعتت.',
      newTitle: 'عميل جديد؟ ابدأ محادثة',
      newIntro: 'لسه معاكش كود طلب؟ اكتب اسمك وسؤالك وهنرد عليك هنا.',
      start: 'ابدأ المحادثة',
      started: 'بدأت المحادثة. كودك: ',
      keepCode: 'احتفظ بالكود ده عشان ترجع تشوف الرد.',
      admin: 'الإدارة', refs: 'الإحالات', refFrom: 'جاي من', refNone: 'مفيش مُحيل على الطلب ده', refPaid: 'محسوب',
      email: 'الإيميل', pw: 'كلمة السر', signIn: 'دخول', signOut: 'خروج',
      newOrder: 'طلب جديد', refresh: 'تحديث', back: 'رجوع', close: 'إغلاق',
      status: 'الحالة', adminNote: 'ملاحظة بتظهر للعميل',
      noteHint: 'الملاحظات هنا بتظهر للعميل. بدون بيانات شخصية.',
      save: 'حفظ', saved: 'اتحفظ', reply: 'رد على العميل', del: 'مسح الطلب',
      delConfirm: 'تمسح الطلب ده ورسايله؟',
      noOrders: 'مفيش طلبات لسه.', badLogin: 'الإيميل أو كلمة السر غلط.',
      copy: 'نسخ الكود', copied: 'اتنسخ', name: 'الاسم',
      lastUpdate: 'آخر تحديث', askWa: 'اسأل عن الطلب ده على واتساب', keepLink: 'احفظ الصفحة دي عشان ترجع للطلب.'
    }
  }[L];

  var STEPS = ['received', 'progress', 'delivered'];

  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
  }
  function api(path, opt) {
    opt = opt || {};
    var h = { apikey: KEY, 'Content-Type': 'application/json' };
    if (opt.token) h.Authorization = 'Bearer ' + opt.token;
    if (opt.prefer) h.Prefer = opt.prefer;
    return fetch(SB + path, {
      method: opt.method || 'GET',
      headers: h,
      body: opt.body ? JSON.stringify(opt.body) : undefined
    }).then(function (r) {
      return r.text().then(function (t) {
        if (!r.ok) { var e = new Error(r.status); e.status = r.status; throw e; }
        return t ? JSON.parse(t) : null;
      });
    });
  }
  function store(k, v) { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} }
  function read(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }

  /* ---------- client side ---------- */
  var root = document.getElementById('hl-support');
  var curCode = '', curName = '', poll = null;

  function bubbles(box, msgs, name) {
    box.innerHTML = '';
    if (!msgs || !msgs.length) { box.appendChild(el('p', 'hl-empty', T.thread + ' —')); return; }
    msgs.forEach(function (m) {
      var d = el('div', 'hl-b ' + (m.sender === 'admin' ? 'hl-b--admin' : 'hl-b--client'));
      d.appendChild(el('span', 'hl-who', m.sender === 'admin' ? 'Hassan Labib Digital' : (name || '')));
      d.appendChild(el('span', 'hl-body', m.body));
      if (m.at) {
        var t = new Date(m.at);
        if (!isNaN(t.getTime())) {
          d.appendChild(el('span', 'hl-time', t.toLocaleString(isAr ? 'ar-EG' : 'en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' })));
        }
      }
      box.appendChild(d);
    });
    box.scrollTop = box.scrollHeight;
  }

  function show(d) {
    var res = document.getElementById('hl-res');
    res.hidden = false;
    var idx = d ? STEPS.indexOf(d.status) + 1 : 0;
    var steps = res.querySelectorAll('.hl-step');
    for (var i = 0; i < steps.length; i++) steps[i].setAttribute('data-on', i < idx ? '1' : '0');
    document.getElementById('hl-state').textContent = d ? T.steps[Math.max(0, idx - 1)] : T.notFound;
    var meta = document.getElementById('hl-meta');
    if (meta) {
      var msgs = (d && d.messages) ? d.messages : [];
      var last = null;
      for (var k = msgs.length - 1; k >= 0; k--) { if (msgs[k].at) { last = msgs[k].at; break; } }
      if (last) {
        var dt = new Date(last);
        meta.textContent = isNaN(dt.getTime()) ? '' : T.lastUpdate + ': ' +
          dt.toLocaleString(isAr ? 'ar-EG' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' });
        meta.hidden = false;
      } else { meta.hidden = true; }
    }
    var act = document.getElementById('hl-actions');
    if (act) act.hidden = !d;
    var waLink = document.getElementById('hl-wa');
    if (waLink && d && curCode) {
      waLink.href = 'https://wa.me/201222462332?text=' + encodeURIComponent(
        (isAr ? 'أهلاً، بستفسر عن الطلب ' : 'Hello, I would like an update on order ') + curCode);
    }
    var nt = document.getElementById('hl-note');
    nt.textContent = d && d.note ? d.note : '';
    nt.hidden = !(d && d.note);
    ['hl-thread-wrap', 'hl-send-wrap', 'hl-name-wrap'].forEach(function (id) {
      document.getElementById(id).hidden = !d;
    });
    if (d) {
      curName = d.name || '';
      bubbles(document.getElementById('hl-thread'), d.messages || [], curName);
      document.getElementById('hl-name-wrap').hidden = !!curName;
      document.getElementById('hl-name').value = curName || read('hl-name');
    }
  }

  function load() {
    if (!curCode) return Promise.resolve();
    return api('/rest/v1/rpc/track_order', { method: 'POST', body: { p_code: curCode } })
      .then(show)
      .catch(function () { show(null); document.getElementById('hl-state').textContent = T.netErr; });
  }

  function startPoll() {
    if (poll) clearInterval(poll);
    poll = setInterval(function () {
      if (document.hidden || !curCode) return;
      api('/rest/v1/rpc/track_order', { method: 'POST', body: { p_code: curCode } })
        .then(function (d) {
          var box = document.getElementById('hl-thread');
          var n = (d && d.messages) ? d.messages.length : 0;
          if (d && n !== box.children.length) show(d);
        }).catch(function () {});
    }, 10000);
  }

  function buildClient() {
    if (!root) return;
    root.innerHTML = '';
    var card = el('div', 'hl-card');
    card.appendChild(el('h2', 'hl-h2', T.title));
    card.appendChild(el('p', 'hl-p', T.intro));

    var f = el('form', 'hl-form');
    var lab = el('label', 'hl-lab', T.code);
    var inp = el('input', 'hl-input');
    inp.id = 'hl-code';
    inp.autocomplete = 'off';
    inp.dir = 'ltr';
    inp.placeholder = 'HL-0000-XXXX';
    lab.appendChild(inp);
    f.appendChild(lab);
    var btn = el('button', 'btn btn--gold hl-btn', T.track);
    btn.type = 'submit';
    f.appendChild(btn);
    card.appendChild(f);

    var res = el('div', 'hl-res');
    res.id = 'hl-res';
    res.hidden = true;
    var stepsWrap = el('div', 'hl-steps');
    STEPS.forEach(function (s, i) {
      var st = el('div', 'hl-step');
      st.setAttribute('data-on', '0');
      st.appendChild(el('b', null, String(i + 1)));
      st.appendChild(el('span', null, T.steps[i]));
      stepsWrap.appendChild(st);
    });
    res.appendChild(stepsWrap);
    var state = el('p', 'hl-state');
    state.id = 'hl-state';
    res.appendChild(state);
    var meta = el('p', 'hl-meta');
    meta.id = 'hl-meta';
    meta.hidden = true;
    res.appendChild(meta);
    var act = el('div', 'hl-actions');
    act.id = 'hl-actions';
    act.hidden = true;
    var copyBtn = el('button', 'btn btn--sm hl-ghost', T.copy);
    copyBtn.type = 'button';
    copyBtn.onclick = function () {
      try { navigator.clipboard.writeText(curCode); copyBtn.textContent = T.copied; } catch (e) {}
    };
    var waBtn = el('a', 'btn btn--sm hl-ghost', T.askWa);
    waBtn.id = 'hl-wa';
    waBtn.href = 'https://wa.me/201222462332';
    waBtn.rel = 'noopener';
    act.appendChild(copyBtn);
    act.appendChild(waBtn);
    res.appendChild(act);
    var note = el('p', 'hl-note');
    note.id = 'hl-note';
    note.hidden = true;
    res.appendChild(note);

    var tw = el('div', 'hl-thread-wrap');
    tw.id = 'hl-thread-wrap';
    tw.appendChild(el('h3', 'hl-h3', T.thread));
    var thread = el('div', 'hl-thread');
    thread.id = 'hl-thread';
    tw.appendChild(thread);
    res.appendChild(tw);

    var nw = el('label', 'hl-lab');
    nw.id = 'hl-name-wrap';
    nw.textContent = T.yourName;
    var nameIn = el('input', 'hl-input');
    nameIn.id = 'hl-name';
    nameIn.maxLength = 60;
    nw.appendChild(nameIn);
    res.appendChild(nw);

    var sw = el('form', 'hl-form hl-send');
    sw.id = 'hl-send-wrap';
    var msg = el('textarea', 'hl-input');
    msg.id = 'hl-msg';
    msg.rows = 3;
    msg.maxLength = 1000;
    msg.placeholder = T.yourMsg;
    sw.appendChild(msg);
    var snd = el('button', 'btn btn--gold hl-btn', T.send);
    snd.type = 'submit';
    sw.appendChild(snd);
    var ok = el('span', 'hl-ok');
    ok.id = 'hl-ok';
    sw.appendChild(ok);
    res.appendChild(sw);
    card.appendChild(res);

    var ncard = el('div', 'hl-card');
    ncard.appendChild(el('h2', 'hl-h2', T.newTitle));
    ncard.appendChild(el('p', 'hl-p', T.newIntro));
    var nf = el('form', 'hl-form');
    var nl = el('label', 'hl-lab', T.yourName);
    var ni = el('input', 'hl-input');
    ni.id = 'hl-new-name';
    ni.maxLength = 60;
    ni.value = read('hl-name');
    nl.appendChild(ni);
    nf.appendChild(nl);
    var ml = el('label', 'hl-lab', T.yourMsg);
    var mi = el('textarea', 'hl-input');
    mi.id = 'hl-new-msg';
    mi.rows = 3;
    mi.maxLength = 1000;
    ml.appendChild(mi);
    nf.appendChild(ml);
    var nb = el('button', 'btn btn--gold hl-btn', T.start);
    nb.type = 'submit';
    nf.appendChild(nb);
    ncard.appendChild(nf);
    var nh = el('p', 'hl-hint');
    nh.id = 'hl-new-hint';
    nh.textContent = T.keepCode;
    ncard.appendChild(nh);

    root.appendChild(card);
    root.appendChild(ncard);

    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var c = inp.value.trim().toUpperCase();
      if (!c) return;
      curCode = c;
      if (history.replaceState) { try { history.replaceState(null, '', location.pathname + '?code=' + encodeURIComponent(c)); } catch (e) {} }
      state.textContent = T.loading;
      res.hidden = false;
      load();
      startPoll();
    });

    sw.addEventListener('submit', function (e) {
      e.preventDefault();
      var body = msg.value.trim();
      if (!body || !curCode) return;
      var nm = curName || nameIn.value.trim();
      if (!nm) { ok.textContent = T.needName; nameIn.focus(); return; }
      var first = curName ? Promise.resolve(true)
        : api('/rest/v1/rpc/set_client_name', { method: 'POST', body: { p_code: curCode, p_name: nm } })
            .then(function () { store('hl-name', nm); return true; });
      first.then(function () {
        return api('/rest/v1/rpc/send_client_message', { method: 'POST', body: { p_code: curCode, p_body: body } });
      }).then(function (good) {
        if (good) { msg.value = ''; ok.textContent = T.sent; load(); }
        else ok.textContent = T.netErr;
      }).catch(function () { ok.textContent = T.netErr; });
    });

    nf.addEventListener('submit', function (e) {
      e.preventDefault();
      var nm = ni.value.trim(), body = mi.value.trim();
      if (!nm) { nh.textContent = T.needName; ni.focus(); return; }
      if (!body) { mi.focus(); return; }
      api('/rest/v1/rpc/start_chat_ref', { method: 'POST', body: { p_name: nm, p_body: body, p_ref: refCode(), p_device: devId() } })
        .catch(function () { return api('/rest/v1/rpc/start_chat', { method: 'POST', body: { p_name: nm, p_body: body } }); })
        .then(function (code) {
          if (!code) { nh.textContent = T.netErr; return; }
          store('hl-name', nm);
          store('hl-chat', code);
          curCode = code;
          inp.value = code;
          mi.value = '';
          nh.textContent = T.started + code + ' — ' + T.keepCode;
          load();
          startPoll();
          res.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }).catch(function () { nh.textContent = T.netErr; });
    });

    var fromUrl = '';
    try {
      var qp = new URLSearchParams(location.search);
      fromUrl = (qp.get('code') || '').trim().toUpperCase();
      if (!fromUrl && location.hash && /^#HL-/i.test(location.hash)) fromUrl = location.hash.slice(1).toUpperCase();
    } catch (e) {}
    var saved = fromUrl || read('hl-chat');
    if (saved) {
      curCode = saved; inp.value = saved;
      res.hidden = false;
      load(); startPoll();
    }
  }

  /* ---------- admin ---------- */
  var ses = null;
  try { ses = JSON.parse(read('hl-adm') || 'null'); } catch (e) { ses = null; }
  var adm = null, view = 'list', openCode = '';

  function saveSes(j) {
    ses = { at: j.access_token, rt: j.refresh_token, exp: Date.now() + (j.expires_in - 60) * 1000 };
    store('hl-adm', JSON.stringify(ses));
  }
  function token() {
    if (!ses) return Promise.reject(new Error('no session'));
    if (Date.now() < ses.exp) return Promise.resolve(ses.at);
    return api('/auth/v1/token?grant_type=refresh_token', { method: 'POST', body: { refresh_token: ses.rt } })
      .then(function (j) { saveSes(j); return ses.at; })
      .catch(function () { ses = null; store('hl-adm', null); throw new Error('expired'); });
  }
  function authed(path, opt) {
    opt = opt || {};
    return token().then(function (t) { opt.token = t; return api(path, opt); });
  }

  function overlay() {
    if (!adm) {
      adm = el('div', 'hl-adm');
      adm.setAttribute('dir', isAr ? 'rtl' : 'ltr');
      document.body.appendChild(adm);
    }
    return adm;
  }
  function closeAdm() { if (adm) { adm.remove(); adm = null; } }
  function draw() {
    if (!ses) return loginView();
    if (view === 'one') return orderView();
    return listView();
  }
  function head(title, back) {
    var h = el('div', 'hl-adm-head');
    h.appendChild(el('b', null, title));
    var r = el('div', 'hl-adm-actions');
    if (back) {
      var b = el('button', 'btn btn--sm hl-ghost', T.back);
      b.type = 'button';
      b.onclick = function () { view = 'list'; draw(); };
      r.appendChild(b);
    }
    var x = el('button', 'btn btn--sm hl-ghost', T.close);
    x.type = 'button';
    x.onclick = closeAdm;
    r.appendChild(x);
    h.appendChild(r);
    return h;
  }
  function loginView(err) {
    var a = overlay();
    a.innerHTML = '';
    var box = el('div', 'hl-adm-box');
    box.appendChild(head(T.admin));
    var f = el('form', 'hl-form');
    var l1 = el('label', 'hl-lab', T.email);
    var e = el('input', 'hl-input');
    e.type = 'email';
    e.value = ADMIN_EMAIL;
    e.dir = 'ltr';
    e.autocomplete = 'username';
    l1.appendChild(e);
    f.appendChild(l1);
    var l2 = el('label', 'hl-lab', T.pw);
    var p = el('input', 'hl-input');
    p.type = 'password';
    p.autocomplete = 'current-password';
    p.dir = 'ltr';
    l2.appendChild(p);
    f.appendChild(l2);
    if (err) f.appendChild(el('p', 'hl-err', err));
    var b = el('button', 'btn btn--gold hl-btn', T.signIn);
    b.type = 'submit';
    f.appendChild(b);
    f.onsubmit = function (ev) {
      ev.preventDefault();
      b.disabled = true;
      api('/auth/v1/token?grant_type=password', { method: 'POST', body: { email: e.value.trim(), password: p.value } })
        .then(function (j) { saveSes(j); view = 'list'; draw(); })
        .catch(function (x) { b.disabled = false; loginView(x.status === 400 ? T.badLogin : T.netErr); });
    };
    box.appendChild(f);
    a.appendChild(box);
    setTimeout(function () { p.focus(); }, 50);
  }
  function listView() {
    var a = overlay();
    a.innerHTML = '';
    var box = el('div', 'hl-adm-box');
    box.appendChild(head(T.admin));
    var bar = el('div', 'hl-adm-actions');
    var nb = el('button', 'btn btn--gold btn--sm', T.newOrder);
    var rb = el('button', 'btn btn--sm hl-ghost', T.refresh);
    var lo = el('button', 'btn btn--sm hl-ghost', T.signOut);
    nb.type = rb.type = lo.type = 'button';
    [nb, rb, lo].forEach(function (n) { bar.appendChild(n); });
    var rfl = el('a', 'btn btn--sm hl-ghost', T.refs);
    rfl.href = ROOT + 'admin/referrals/';
    bar.appendChild(rfl);
    box.appendChild(bar);
    var list = el('div', 'hl-adm-list');
    box.appendChild(list);
    a.appendChild(box);

    lo.onclick = function () { ses = null; store('hl-adm', null); draw(); };
    rb.onclick = listView;
    nb.onclick = function () {
      var alpha = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', u = new Uint8Array(8);
      crypto.getRandomValues(u);
      var c = 'HL-';
      for (var i = 0; i < 4; i++) c += u[i] % 10;
      c += '-';
      for (var j = 4; j < 8; j++) c += alpha[u[j] % alpha.length];
      authed('/rest/v1/orders', { method: 'POST', body: { code: c }, prefer: 'return=minimal' })
        .then(function () { openCode = c; view = 'one'; draw(); })
        .catch(function () { loginView(T.netErr); });
    };
    Promise.all([
      authed('/rest/v1/orders?select=code,name,status,note,updated_at&order=updated_at.desc'),
      authed('/rest/v1/messages?select=code&sender=eq.client&seen=eq.false')
    ]).then(function (r) {
      var unread = {};
      r[1].forEach(function (m) { unread[m.code] = (unread[m.code] || 0) + 1; });
      list.innerHTML = '';
      if (!r[0].length) list.appendChild(el('p', 'hl-p', T.noOrders));
      r[0].forEach(function (o) {
        var it = el('button', 'hl-adm-item');
        it.type = 'button';
        var b = el('b', null, o.code + (o.name ? ' — ' + o.name : ''));
        b.dir = 'ltr';
        it.appendChild(b);
        it.appendChild(el('small', null, T.steps[Math.max(0, STEPS.indexOf(o.status))] + (o.note ? ' — ' + o.note : '')));
        if (unread[o.code]) it.appendChild(el('span', 'hl-dot', unread[o.code] + ' ' + T.newOrder));
        it.onclick = function () { openCode = o.code; view = 'one'; draw(); };
        list.appendChild(it);
      });
    }).catch(function (x) {
      if (x.status === 401) { ses = null; loginView(); } else list.appendChild(el('p', 'hl-err', T.netErr));
    });
  }
  function orderView() {
    var a = overlay();
    a.innerHTML = '';
    var box = el('div', 'hl-adm-box');
    box.appendChild(head(openCode, true));
    var body = el('div');
    box.appendChild(body);
    a.appendChild(box);
    Promise.all([
      authed('/rest/v1/orders?select=code,name,status,note&code=eq.' + encodeURIComponent(openCode)),
      authed('/rest/v1/messages?select=id,sender,body,seen&code=eq.' + encodeURIComponent(openCode) + '&order=id.asc')
    ]).then(function (r) {
      var o = r[0][0];
      if (!o) { view = 'list'; return draw(); }
      var cp = el('button', 'btn btn--sm hl-ghost', T.copy);
      cp.type = 'button';
      cp.onclick = function () { try { navigator.clipboard.writeText(openCode); cp.textContent = T.copied; } catch (e) {} };
      body.appendChild(cp);

      var refLine = el('p', 'hl-hint');
      body.appendChild(refLine);
      authed('/rest/v1/referral_deals?select=username,value,paid,reward,flag&code=eq.' + encodeURIComponent(openCode))
        .then(function (rr) {
          var d = rr && rr[0];
          if (!d) { refLine.textContent = T.refNone; return; }
          var s2 = T.refFrom + ': ' + d.username;
          if (Number(d.value)) s2 += ' — ' + Number(d.value) + ' EGP';
          if (d.paid) s2 += ' — ' + T.refPaid + ' ' + Number(d.reward) + ' EGP';
          if (d.flag === 'self') s2 += ' ⚠ same device';
          refLine.textContent = s2;
        }).catch(function () { refLine.textContent = T.refNone; });

      var nl = el('label', 'hl-lab', T.name);
      var ni = el('input', 'hl-input');
      ni.value = o.name || '';
      ni.maxLength = 60;
      nl.appendChild(ni);
      body.appendChild(nl);

      var sl = el('label', 'hl-lab', T.status);
      var sel = el('select', 'hl-input');
      T.steps.forEach(function (t, i) {
        var op = el('option', null, t);
        op.value = STEPS[i];
        sel.appendChild(op);
      });
      sel.value = o.status;
      sl.appendChild(sel);
      body.appendChild(sl);

      var ntl = el('label', 'hl-lab', T.adminNote);
      var nt = el('input', 'hl-input');
      nt.value = o.note || '';
      nt.maxLength = 200;
      ntl.appendChild(nt);
      body.appendChild(ntl);
      body.appendChild(el('p', 'hl-hint', T.noteHint));

      var row = el('div', 'hl-adm-actions');
      var sv = el('button', 'btn btn--gold btn--sm', T.save);
      sv.type = 'button';
      var ok = el('span', 'hl-ok');
      row.appendChild(sv);
      row.appendChild(ok);
      body.appendChild(row);
      sv.onclick = function () {
        authed('/rest/v1/orders?code=eq.' + encodeURIComponent(openCode), {
          method: 'PATCH',
          body: { name: ni.value.trim(), status: sel.value, note: nt.value.trim(), updated_at: new Date().toISOString() },
          prefer: 'return=minimal'
        }).then(function () { ok.textContent = T.saved; }).catch(function () { ok.textContent = T.netErr; });
      };

      var th = el('div', 'hl-thread');
      bubbles(th, r[1], o.name || '');
      body.appendChild(th);

      var f = el('form', 'hl-form hl-send');
      var ta = el('textarea', 'hl-input');
      ta.rows = 2;
      ta.maxLength = 1000;
      ta.placeholder = T.reply;
      f.appendChild(ta);
      var sb = el('button', 'btn btn--gold btn--sm', T.send);
      sb.type = 'submit';
      f.appendChild(sb);
      body.appendChild(f);
      f.onsubmit = function (ev) {
        ev.preventDefault();
        var v = ta.value.trim();
        if (!v) return;
        authed('/rest/v1/messages', {
          method: 'POST',
          body: { code: openCode, sender: 'admin', body: v, seen: true },
          prefer: 'return=minimal'
        }).then(function () { orderView(); }).catch(function () { ok.textContent = T.netErr; });
      };

      var dl = el('button', 'btn btn--sm hl-danger', T.del);
      dl.type = 'button';
      dl.onclick = function () {
        if (!confirm(T.delConfirm)) return;
        authed('/rest/v1/orders?code=eq.' + encodeURIComponent(openCode), { method: 'DELETE', prefer: 'return=minimal' })
          .then(function () { view = 'list'; draw(); });
      };
      body.appendChild(dl);

      authed('/rest/v1/messages?code=eq.' + encodeURIComponent(openCode) + '&sender=eq.client&seen=eq.false', {
        method: 'PATCH', body: { seen: true }, prefer: 'return=minimal'
      }).catch(function () {});
    }).catch(function (x) {
      if (x.status === 401) { ses = null; loginView(); } else body.appendChild(el('p', 'hl-err', T.netErr));
    });
  }

  function bindAdminTrigger() {
    var brand = document.querySelector('.brand'), n = 0, t0 = 0;
    if (brand) {
      brand.addEventListener('click', function () {
        var now = Date.now();
        if (now - t0 > 4000) n = 0;
        t0 = now; n++;
        if (n >= 5) { n = 0; t0 = 0; view = 'list'; draw(); }
      });
    }
    if (location.hash === '#hl-admin') { view = 'list'; draw(); }
    window.addEventListener('hashchange', function () {
      if (location.hash === '#hl-admin') { view = 'list'; draw(); }
    });
  }

  function init() {
    buildClient();
    bindAdminTrigger();
    if (document.body.getAttribute('data-admin') === '1') { view = 'list'; draw(); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
