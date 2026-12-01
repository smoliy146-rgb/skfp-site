/* Форма заявки на перезарядку вогнегасників — SK Fire Protection.
   POST {data-endpoint} JSON:
   { phone, visit, name?, comment?, consent: true, turnstileToken, website: "" }
   Відповіді: 200 {ok:true} | 400 {error:"phone"} | 400 {error:"captcha"} | 429 | інше */
(function () {
  var form = document.querySelector('form.lead');
  if (!form) return;

  var endpoint = form.getAttribute('data-endpoint');
  var siteKey = form.getAttribute('data-sitekey');
  var msg = form.querySelector('.lead-msg');
  var btn = form.querySelector('button[type=submit]');
  var tsBox = form.querySelector('.ts');
  var widgetId = null;
  var busy = false;

  var TEXT = {
    ok: 'Дякуємо, ми зв’яжемося з вами.',
    phone: 'Перевірте номер телефону.',
    captcha: 'Перевірка «я не робот» не пройшла. Підтвердіть її ще раз і натисніть «Надіслати заявку».',
    tooMany: 'Забагато спроб, спробуйте пізніше.',
    fail: 'Не вдалося надіслати, зателефонуйте нам.',
    needPhone: 'Вкажіть номер телефону.',
    needVisit: 'Оберіть: з виїздом чи без виїзду.',
    needConsent: 'Потрібна згода на обробку персональних даних.',
    needCaptcha: 'Зачекайте, поки завершиться перевірка «я не робот», і натисніть ще раз.'
  };

  function say(text, kind) {
    msg.textContent = text;
    msg.className = 'lead-msg' + (kind ? ' ' + kind : '');
  }
  function mark(el) { if (el) el.classList.add('invalid'); }
  function clearMarks() { form.querySelectorAll('.invalid').forEach(function (el) { el.classList.remove('invalid'); }); }
  function resetCaptcha() { if (window.turnstile && widgetId !== null) window.turnstile.reset(widgetId); }

  // +380XXXXXXXXX із будь-якого звичного запису: 067…, 38067…, +38 (067) …
  function normalizePhone(raw) {
    var d = String(raw || '').replace(/\D/g, '');
    if (d.length === 10 && d.charAt(0) === '0') d = '38' + d;
    else if (d.length === 9) d = '380' + d;
    else if (d.length === 11 && d.indexOf('80') === 0) d = '3' + d;
    return /^380\d{9}$/.test(d) ? '+' + d : null;
  }

  // Turnstile вантажимо, коли форма наближається до екрана
  window.skfpTurnstileReady = function () {
    if (!window.turnstile || widgetId !== null) return;
    widgetId = window.turnstile.render(tsBox, { sitekey: siteKey, language: 'uk', theme: 'light', size: 'flexible' });
  };
  var loaded = false;
  function loadTurnstile() {
    if (loaded) return;
    loaded = true;
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?onload=skfpTurnstileReady&render=explicit';
    s.async = true; s.defer = true;
    document.head.appendChild(s);
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) { loadTurnstile(); io.disconnect(); }
    }, { rootMargin: '400px' });
    io.observe(form);
  } else {
    loadTurnstile();
  }
  form.addEventListener('focusin', loadTurnstile);
  // якщо відкрили сторінку одразу на формі (#zayavka)
  if (location.hash === '#zayavka') loadTurnstile();

  var phoneInput = form.elements.phone;
  phoneInput.addEventListener('blur', function () {
    var p = normalizePhone(phoneInput.value);
    if (p) phoneInput.value = p.replace(/^\+380(\d{2})(\d{3})(\d{2})(\d{2})$/, '+380 $1 $2 $3 $4');
  });

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (busy) return;
    clearMarks();

    var phone = normalizePhone(phoneInput.value);
    var visitEl = form.querySelector('input[name=visit]:checked');
    var consent = form.elements.consent.checked;
    var token = (window.turnstile && widgetId !== null) ? window.turnstile.getResponse(widgetId) : '';
    var name = (form.elements.name.value || '').trim();
    var comment = (form.elements.comment.value || '').trim();

    if (!phoneInput.value.trim()) { mark(phoneInput.closest('.fld')); phoneInput.focus(); say(TEXT.needPhone, 'err'); return; }
    if (!phone) { mark(phoneInput.closest('.fld')); phoneInput.focus(); say(TEXT.phone, 'err'); return; }
    if (!visitEl) { mark(form.querySelector('.seg')); say(TEXT.needVisit, 'err'); return; }
    if (!consent) { mark(form.querySelector('.chk')); say(TEXT.needConsent, 'err'); return; }
    if (!token) { loadTurnstile(); say(TEXT.needCaptcha, 'err'); return; }

    var payload = {
      phone: phone,
      visit: visitEl.value === 'true',
      consent: true,
      turnstileToken: token,
      website: form.elements.website.value
    };
    if (name) payload.name = name;
    if (comment) payload.comment = comment;

    busy = true; btn.disabled = true; btn.textContent = 'Надсилаємо…'; say('');

    fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(function (r) {
      return r.text().then(function (t) {
        var j = {};
        try { j = JSON.parse(t); } catch (e) { /* відповідь не JSON */ }
        return { status: r.status, data: j || {} };
      });
    }).then(function (res) {
      var err = String((res.data && (res.data.error || res.data.code)) || '').toLowerCase();
      if (res.status === 200 && res.data.ok !== false) {
        form.reset();
        form.classList.add('sent');
        say(TEXT.ok, 'ok');
      } else if (res.status === 400 && err.indexOf('phone') >= 0) {
        mark(phoneInput.closest('.fld')); phoneInput.focus();
        say(TEXT.phone, 'err');
      } else if (res.status === 400 && (err.indexOf('captcha') >= 0 || err.indexOf('turnstile') >= 0)) {
        say(TEXT.captcha, 'err');
      } else if (res.status === 429) {
        say(TEXT.tooMany, 'err');
      } else {
        say(TEXT.fail, 'err');
      }
    }).catch(function () {
      say(TEXT.fail, 'err');
    }).then(function () {
      busy = false; btn.disabled = false; btn.textContent = 'Надіслати заявку';
      resetCaptcha(); // токен Turnstile одноразовий — після кожної спроби новий
    });
  });
})();
