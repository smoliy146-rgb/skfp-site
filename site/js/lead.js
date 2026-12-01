/* Форма заявки SK Fire Protection.
   POST {endpoint} JSON: {phone, visit, consent, turnstileToken, website}
   Відповідь: 200 {"ok":true} | 400 помилка в даних | 429 забагато спроб */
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

  function say(text, kind) {
    msg.textContent = text;
    msg.className = 'lead-msg' + (kind ? ' ' + kind : '');
  }

  // +380XXXXXXXXX із будь-якого звичного запису: 067…, 38067…, +38 (067) …
  function normalizePhone(raw) {
    var d = String(raw || '').replace(/\D/g, '');
    if (d.length === 10 && d.charAt(0) === '0') d = '38' + d;
    else if (d.length === 9) d = '380' + d;
    else if (d.length === 11 && d.indexOf('80') === 0) d = '3' + d;
    return /^380\d{9}$/.test(d) ? '+' + d : null;
  }

  // Turnstile вантажимо лише коли форма з'являється на екрані (сайт лишається швидким)
  window.skfpTurnstileReady = function () {
    if (!window.turnstile || widgetId !== null) return;
    widgetId = window.turnstile.render(tsBox, {
      sitekey: siteKey,
      language: 'uk',
      theme: 'light',
      size: 'flexible'
    });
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

  // гарне форматування номера після введення
  var phoneInput = form.elements.phone;
  phoneInput.addEventListener('blur', function () {
    var p = normalizePhone(phoneInput.value);
    if (p) phoneInput.value = p.replace(/^\+380(\d{2})(\d{3})(\d{2})(\d{2})$/, '+380 $1 $2 $3 $4');
  });

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (busy) return;

    var phone = normalizePhone(phoneInput.value);
    var visitEl = form.querySelector('input[name=visit]:checked');
    var consent = form.elements.consent.checked;
    var token = (window.turnstile && widgetId !== null) ? window.turnstile.getResponse(widgetId) : '';

    form.querySelectorAll('.invalid').forEach(function (el) { el.classList.remove('invalid'); });
    if (!phone) { phoneInput.closest('.fld').classList.add('invalid'); phoneInput.focus(); say('Вкажіть номер у форматі +380XXXXXXXXX.', 'err'); return; }
    if (!visitEl) { form.querySelector('.seg').classList.add('invalid'); say('Оберіть: з виїздом чи без виїзду.', 'err'); return; }
    if (!consent) { form.querySelector('.chk').classList.add('invalid'); say('Потрібна згода на обробку персональних даних.', 'err'); return; }
    if (!token) { loadTurnstile(); say('Зачекайте, поки завершиться перевірка «я не робот», і натисніть ще раз.', 'err'); return; }

    busy = true; btn.disabled = true; btn.textContent = 'Надсилаємо…'; say('');

    fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        phone: phone,
        visit: visitEl.value === 'true',
        consent: true,
        turnstileToken: token,
        website: form.elements.website.value
      })
    }).then(function (r) {
      if (r.ok) {
        form.reset();
        say('Дякуємо! Заявку отримано — ми зателефонуємо найближчим часом.', 'ok');
        form.classList.add('sent');
      } else if (r.status === 429) {
        say('Забагато спроб. Спробуйте трохи пізніше або зателефонуйте нам.', 'err');
      } else if (r.status === 400) {
        say('Перевірте номер телефону та пройдіть перевірку ще раз.', 'err');
      } else {
        say('Не вдалося надіслати заявку. Будь ласка, зателефонуйте нам.', 'err');
      }
    }).catch(function () {
      say('Немає зв’язку з сервером. Будь ласка, зателефонуйте нам.', 'err');
    }).then(function () {
      busy = false; btn.disabled = false; btn.textContent = 'Надіслати заявку';
      if (window.turnstile && widgetId !== null) window.turnstile.reset(widgetId);
    });
  });
})();
