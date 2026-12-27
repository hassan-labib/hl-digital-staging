/* Referral admin: payouts, deals and referrers. Same Supabase project and the
   same admin session as /admin/ (localStorage 'hl-adm'). */
(function () {
  'use strict';
  var SB = 'https://kvlrbnmquhufyeqswflz.supabase.co';
  var KEY = 'sb_publishable_y7lwQT0dVgXr_h2LGcKhAQ_DuuJavvo';
  var ADMIN_EMAIL = 'hassanahmedh45321@gmail.com';
  var $ = function (id) { return document.getElementById(id); };
  var ses = null;
  try { ses = JSON.parse(localStorage.getItem('hl-adm') || 'null'); } catch (e) { ses = null; }
  var data = null;

  function api(path, opt) {
    opt = opt || {};
    var h = { apikey: KEY, 'Content-Type': 'application/json' };
    if (opt.token) h.Authorization = 'Bearer ' + opt.token;
    return fetch(SB + path, { method: opt.method || 'GET', headers: h, body: opt.body ? JSON.stringify(opt.body) : undefined })
      .then(function (r) {
        return r.text().then(function (t) {
          var d = null;
          try { d = t ? JSON.parse(t) : null; } catch (e) {}
          if (!r.ok) { var e2 = new Error((d && d.message) || ('HTTP ' + r.status)); e2.status = r.status; throw e2; }
          return d;
        });
      });
  }
  function saveSes(j) {
    ses = { at: j.access_token, rt: j.refresh_token, exp: Date.now() + (j.expires_in - 60) * 1000 };
    try { localStorage.setItem('hl-adm', JSON.stringify(ses)); } catch (e) {}
  }
  function token() {
    if (!ses) return Promise.reject(new Error('no session'));
    if (Date.now() < ses.exp) return Promise.resolve(ses.at);
    return api('/auth/v1/token?grant_type=refresh_token', { method: 'POST', body: { refresh_token: ses.rt } })
      .then(function (j) { saveSes(j); return ses.at; })
      .catch(function () { ses = null; try { localStorage.removeItem('hl-adm'); } catch (e) {} throw new Error('expired'); });
  }
  function authed(path, opt) {
    opt = opt || {};
    return token().then(function (t) { opt.token = t; return api(path, opt); });
  }
  function rpc(fn, body) { return authed('/rest/v1/rpc/' + fn, { method: 'POST', body: body || {} }); }

  function money(n) { return Number(n || 0).toLocaleString('ar-EG', { maximumFractionDigits: 0 }); }
  function when(iso) {
    if (!iso) return '';
    var d = new Date(iso);
    return d.toLocaleString('ar-EG', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
  }
  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
  }
  function pill(status) {
    var map = { pending: ['ra-pill--wait', 'قيد التحويل'], paid: ['ra-pill--ok', 'اتحوّل'], rejected: ['ra-pill--no', 'مرفوض'] };
    var m = map[status] || ['', status];
    return el('span', 'ra-pill ' + m[0], m[1]);
  }

  function showLogin(err) {
    $('app').hidden = true; $('loginBox').hidden = false;
    $('loginMsg').textContent = err || '';
    $('loginMsg').className = 'ra-msg ra-err';
  }

  function load() {
    return rpc('admin_referral_overview').then(function (d) {
      data = d || {};
      $('loginBox').hidden = true; $('app').hidden = false;
      draw();
    }).catch(function (x) {
      if (x.status === 401 || x.status === 400) { ses = null; try { localStorage.removeItem('hl-adm'); } catch (e) {} showLogin('محتاج تدخل تاني.'); }
      else { showLogin('مشكلة في الاتصال: ' + x.message); }
    });
  }

  function draw() {
    var refs = data.referrers || [], deals = data.deals || [], wds = data.withdrawals || [], orders = data.orders || [];
    var byCode = {};
    deals.forEach(function (d) { byCode[d.code] = d; });
    var pending = wds.filter(function (w) { return w.status === 'pending'; });
    var totalDue = pending.reduce(function (s, w) { return s + Number(w.amount || 0); }, 0);
    $('summary').textContent = refs.length + ' مُحيل · ' + deals.length + ' صفقة مسجّلة · ' +
      pending.length + ' طلب تحويل مستني (' + money(totalDue) + ' جنيه)';

    /* withdrawals */
    var t = $('wdTable'); t.innerHTML = '';
    t.appendChild(row(['الاسم', 'الموبايل', 'المبلغ', 'الاستلام', 'الوقت', 'الحالة', '']));
    if (!wds.length) { var tr = el('tr'); var td = el('td', 'ra-muted', 'مفيش طلبات تحويل.'); td.colSpan = 7; tr.appendChild(td); t.appendChild(tr); }
    wds.forEach(function (w) {
      var tr = el('tr');
      tr.appendChild(el('td', null, w.name || w.username));
      tr.appendChild(el('td', null, w.phone || ''));
      var td2 = el('td'); td2.innerHTML = '<b>' + money(w.amount) + '</b>'; tr.appendChild(td2);
      tr.appendChild(el('td', null, (w.method === 'instapay' ? 'إنستاباي' : 'فودافون كاش') + ' — ' + (w.payout_no || '')));
      tr.appendChild(el('td', 'ra-muted', when(w.created_at)));
      var td6 = el('td'); td6.appendChild(pill(w.status)); tr.appendChild(td6);
      var td7 = el('td'); var box = el('div', 'ra-btns');
      if (w.status === 'pending') {
        var b1 = el('button', 'btn btn--gold btn--sm', 'اتحوّل');
        b1.type = 'button';
        b1.onclick = function () { b1.disabled = true; setWithdraw(w.id, 'paid').then(load).catch(function () { b1.disabled = false; }); };
        var b2 = el('button', 'btn btn--ghost btn--sm', 'رفض');
        b2.type = 'button';
        b2.onclick = function () { if (!confirm('ترفض طلب التحويل؟')) return; b2.disabled = true; setWithdraw(w.id, 'rejected').then(load).catch(function () { b2.disabled = false; }); };
        box.appendChild(b1); box.appendChild(b2);
      } else if (w.status === 'paid') {
        var b3 = el('button', 'btn btn--ghost btn--sm', 'رجّع لقيد التحويل');
        b3.type = 'button';
        b3.onclick = function () { setWithdraw(w.id, 'pending').then(load); };
        box.appendChild(b3);
      }
      td7.appendChild(box); tr.appendChild(td7);
      t.appendChild(tr);
    });

    /* orders + deals */
    var o = $('ordTable'); o.innerHTML = '';
    o.appendChild(row(['كود الطلب', 'العميل', 'الحالة', 'المُحيل', 'قيمة الشغل', 'العميل دفع', 'المكافأة', 'فوقه (٢٪)', '']));
    if (!orders.length) { var tr2 = el('tr'); var td3 = el('td', 'ra-muted', 'مفيش طلبات.'); td3.colSpan = 9; tr2.appendChild(td3); o.appendChild(tr2); }
    orders.forEach(function (ord) {
      var d = byCode[ord.code] || null;
      var tr = el('tr');
      var c = el('td'); c.innerHTML = '<span dir="ltr">' + ord.code + '</span>'; tr.appendChild(c);
      tr.appendChild(el('td', null, ord.name || '—'));
      tr.appendChild(el('td', 'ra-muted', ord.status || ''));
      var tdRef = el('td'); var sel = el('select');
      sel.appendChild(new Option('— مفيش —', ''));
      refs.forEach(function (r) { sel.appendChild(new Option(r.name + ' (' + r.username + ')', r.username)); });
      sel.value = d ? d.username : '';
      tdRef.appendChild(sel); tr.appendChild(tdRef);
      var tdVal = el('td'); var inp = document.createElement('input');
      inp.type = 'number'; inp.min = '0'; inp.step = '50'; inp.value = d && Number(d.value) ? String(Number(d.value)) : '';
      inp.placeholder = '0'; tdVal.appendChild(inp); tr.appendChild(tdVal);
      var tdPaid = el('td'); var chk = document.createElement('input');
      chk.type = 'checkbox'; chk.checked = !!(d && d.paid); tdPaid.appendChild(chk); tr.appendChild(tdPaid);
      var tdRw = el('td'); tdRw.innerHTML = d && d.paid ? '<b>' + money(d.reward) + '</b>' : '<span class="ra-muted">—</span>';
      if (d && d.flag === 'self') tdRw.innerHTML += '<br><span class="ra-pill ra-pill--no">نفس الجهاز</span>';
      tr.appendChild(tdRw);
      var tdUp = el('td');
      tdUp.innerHTML = d && d.upline ? ('<span dir="ltr">' + d.upline + '</span><br>' + (d.paid ? '<b>' + money(d.upline_reward) + '</b>' : '<span class="ra-muted">—</span>')) : '<span class="ra-muted">—</span>';
      tr.appendChild(tdUp);
      var tdSave = el('td'); var sv = el('button', 'btn btn--ghost btn--sm', 'حفظ'); sv.type = 'button';
      sv.onclick = function () {
        sv.disabled = true;
        setDeal(ord.code, sel.value, inp.value, chk.checked).then(function () { return load(); }).catch(function () { sv.disabled = false; });
      };
      tdSave.appendChild(sv); tr.appendChild(tdSave);
      o.appendChild(tr);
    });

    /* tickets */
    var tk = $('ticketTable');
    if (tk) {
      tk.innerHTML = '';
      tk.appendChild(row(['المُحيل', 'الموبايل', 'الموضوع', 'الرسالة', 'الرصيد', 'الحالة', 'الرد']));
      var tks = data.tickets || [];
      if (!tks.length) { var trk = el('tr'); var tdk = el('td', 'ra-muted', 'مفيش تذاكر.'); tdk.colSpan = 7; trk.appendChild(tdk); tk.appendChild(trk); }
      tks.forEach(function (k) {
        var tr = el('tr');
        tr.appendChild(el('td', null, k.name || k.username));
        tr.appendChild(el('td', null, k.phone || ''));
        tr.appendChild(el('td', null, k.subject));
        var bd = el('td', 'ra-muted', k.body); bd.style.maxWidth = '280px'; tr.appendChild(bd);
        tr.appendChild(el('td', null, money(k.available)));
        var st = el('td'); st.appendChild(pill(k.status === 'answered' ? 'paid' : 'pending')); 
        st.firstChild.textContent = k.status === 'answered' ? 'اترد عليها' : 'مفتوحة';
        tr.appendChild(st);
        var rp = el('td'); var inp2 = document.createElement('input');
        inp2.type = 'text'; inp2.value = k.reply || ''; inp2.placeholder = 'اكتب الرد';
        inp2.style.width = '220px'; inp2.style.padding = '7px 9px'; inp2.style.borderRadius = '8px';
        inp2.style.border = '1px solid var(--line-2)'; inp2.style.background = 'rgba(255,255,255,.03)';
        inp2.style.color = 'var(--ink)'; inp2.style.font = 'inherit';
        var sb = el('button', 'btn btn--gold btn--sm', 'رد'); sb.type = 'button';
        sb.style.marginInlineStart = '6px';
        sb.onclick = function () {
          sb.disabled = true;
          rpc('admin_reply_ticket', { p_id: k.id, p_reply: inp2.value }).then(load).catch(function () { sb.disabled = false; });
        };
        rp.appendChild(inp2); rp.appendChild(sb); tr.appendChild(rp);
        tk.appendChild(tr);
      });
    }

    /* referrers */
    var r = $('refTable'); r.innerHTML = '';
    r.appendChild(row(['الاسم', 'اللينك', 'الموبايل', 'الاستلام', 'جابه', 'زوار', 'صفقات', 'محسوب', 'فريقه', 'متاح', '']));
    if (!refs.length) { var tr3 = el('tr'); var td4 = el('td', 'ra-muted', 'مفيش مُحيلين لسه.'); td4.colSpan = 11; tr3.appendChild(td4); r.appendChild(tr3); }
    refs.forEach(function (x) {
      var tr = el('tr');
      tr.appendChild(el('td', null, x.name + (x.active ? '' : ' (موقوف)')));
      var td = el('td'); td.innerHTML = '<span dir="ltr">/r/' + x.username + '</span>'; tr.appendChild(td);
      tr.appendChild(el('td', null, x.phone));
      tr.appendChild(el('td', 'ra-muted', (x.method === 'instapay' ? 'إنستاباي' : 'فودافون كاش') + ' — ' + x.payout_no));
      tr.appendChild(el('td', 'ra-muted', x.referred_by || '—'));
      tr.appendChild(el('td', null, money(x.visitors)));
      var dc = el('td'); dc.innerHTML = money(x.deals) + (Number(x.flagged) ? ' <span class="ra-pill ra-pill--no">+' + x.flagged + ' موقوف</span>' : ''); tr.appendChild(dc);
      var cr = el('td'); cr.innerHTML = money(x.credited) + (Number(x.team_credited) ? ' <span class="ra-muted">+' + money(x.team_credited) + ' فريق</span>' : ''); tr.appendChild(cr);
      tr.appendChild(el('td', null, money(x.team)));
      var av = el('td'); av.innerHTML = '<b>' + money(x.available) + '</b>'; tr.appendChild(av);
      var tb = el('td'); var b = el('button', 'btn btn--ghost btn--sm', x.active ? 'إيقاف' : 'تشغيل');
      b.type = 'button';
      b.onclick = function () {
        if (x.active && !confirm('توقف حساب ' + x.name + '؟')) return;
        setReferrer(x.username, !x.active).then(load);
      };
      tb.appendChild(b); tr.appendChild(tb);
      r.appendChild(tr);
    });
  }

  function row(cells) {
    var tr = el('tr');
    cells.forEach(function (c) { tr.appendChild(el('th', null, c)); });
    return tr;
  }
  function setWithdraw(id, status) {
    return rpc('admin_set_withdraw', { p_id: id, p_status: status });
  }
  function setDeal(code, username, value, paid) {
    return rpc('admin_set_deal', { p_code: code, p_username: username, p_value: value ? Number(value) : 0, p_paid: !!paid });
  }
  function setReferrer(username, active) {
    return rpc('admin_set_referrer', { p_username: username, p_active: !!active });
  }

  /* login */
  $('loginForm').addEventListener('submit', function (e) {
    e.preventDefault();
    var btn = this.querySelector('button');
    btn.disabled = true;
    api('/auth/v1/token?grant_type=password', { method: 'POST', body: { email: $('a-email').value.trim(), password: $('a-pass').value } })
      .then(function (j) { saveSes(j); btn.disabled = false; $('a-pass').value = ''; return load(); })
      .catch(function (x) { btn.disabled = false; showLogin(x.status === 400 ? 'الإيميل أو كلمة السر غلط.' : 'مشكلة في الاتصال.'); });
  });
  $('btnRefresh').onclick = function () { load(); };
  $('btnOut').onclick = function () {
    ses = null; try { localStorage.removeItem('hl-adm'); } catch (e) {}
    showLogin('خرجت.');
  };

  if (ses) load(); else showLogin('');
})();
