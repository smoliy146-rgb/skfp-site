/* Інтерактивна схема будівлі SK Fire Protection */
(function () {
  var box = document.querySelector('.scheme');
  if (!box) return;
  var base = box.getAttribute('data-base') || '';
  var D = {
    sprinkler: {
      t: 'Спринклерні зрошувачі',
      d: 'Автоматично відкриваються від високої температури й подають воду саме над осередком пожежі. Працюють без участі людини, навіть уночі чи у вихідні.',
      w: 'Склади, торгові центри, паркінги, готелі',
      l: [['systemy-pozhezhogasinnya/', 'Системи пожежогасіння'], ['proektuvannya/', 'Проєктування']]
    },
    smoke: {
      t: 'Димові сповіщувачі',
      d: 'Фіксують дим на ранній стадії — ще до появи відкритого вогню — і передають сигнал на пульт пожежної сигналізації.',
      w: 'Офіси, магазини, склади, житлові будинки',
      l: [['montazh-pozhezhnoyi-syhnalizatsiyi/', 'Пожежна сигналізація']]
    },
    cable: {
      t: 'Шлейфи сигналізації',
      d: 'Кабельні лінії, що з’єднують сповіщувачі, оповіщувачі та ручні кнопки з пультом. Прокладаємо акуратно й відповідно до вимог проєкту.',
      w: 'Усі об’єкти з пожежною сигналізацією',
      l: [['montazh-pozhezhnoyi-syhnalizatsiyi/', 'Монтаж сигналізації']]
    },
    ppkp: {
      t: 'ППКП — пульт пожежної сигналізації',
      d: '«Мозок» системи: приймає сигнали від сповіщувачів, вмикає оповіщення, передає тривогу та керує автоматикою — пожежогасінням, димовидаленням, ліфтами.',
      w: 'Будь-який об\u2019єкт із пожежною сигналізацією — зазвичай біля входу або в приміщенні охорони',
      l: [['montazh-pozhezhnoyi-syhnalizatsiyi/', 'Пожежна сигналізація'], ['obsluhovuvannya-system/', 'Обслуговування систем']]
    },
    manual: {
      t: 'Ручний пожежний сповіщувач',
      d: 'Кнопка, якою людина, що першою помітила пожежу, вручну подає сигнал тривоги. Встановлюється на шляхах евакуації та біля виходів.',
      w: 'Коридори, сходові клітки, виходи',
      l: [['montazh-pozhezhnoyi-syhnalizatsiyi/', 'Пожежна сигналізація']]
    },
    siren: {
      t: 'Оповіщувачі',
      d: 'Звукові, світлові та мовні сигнали, що попереджають людей про пожежу й допомагають швидко та без паніки евакуюватися.',
      w: 'Усі громадські будівлі, підприємства, ТЦ',
      l: [['montazh-pozhezhnoyi-syhnalizatsiyi/', 'Системи оповіщення']]
    },
    exit: {
      t: 'Табло «Вихід»',
      d: 'Світлові покажчики, що позначають шляхи евакуації та аварійні виходи. Вмикаються разом із системою оповіщення.',
      w: 'Шляхи евакуації, виходи, сходи',
      l: [['montazh-pozhezhnoyi-syhnalizatsiyi/', 'Оповіщення та евакуація']]
    },
    ext: {
      t: 'Вогнегасники',
      d: 'Перший засіб гасіння, яким людина може загасити загоряння до приїзду рятувальників. Потребують регулярного технічного обслуговування та перезарядки.',
      w: 'Кожен поверх, кожне приміщення',
      l: [['perezaryadka-vohnehasnykiv/', 'Перезарядка та ТО'], ['kalkulyator-vohnehasnykiv/', 'Калькулятор вогнегасників']]
    }
  };
  var panel = box.querySelector('.scheme-panel');
  var dots = box.querySelectorAll('.hs-dot');
  var els = box.querySelectorAll('.hs-el');

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function select(k) {
    var it = D[k];
    if (!it) return;
    dots.forEach(function (d) { d.classList.toggle('on', d.getAttribute('data-k') === k); d.setAttribute('aria-pressed', d.getAttribute('data-k') === k); });
    els.forEach(function (e) { e.classList.toggle('on', e.getAttribute('data-k') === k); });
    box.classList.add('has-sel');
    panel.innerHTML =
      '<p class="sp-kicker">Елемент системи</p>' +
      '<h3>' + esc(it.t) + '</h3>' +
      '<p>' + esc(it.d) + '</p>' +
      '<p class="sp-where"><b>Де застосовують:</b> ' + esc(it.w) + '</p>' +
      '<div class="sp-links">' + it.l.map(function (l) { return '<a href="' + base + l[0] + '">' + esc(l[1]) + ' →</a>'; }).join('') + '</div>';
  }

  function bind(el) {
    el.addEventListener('click', function () { select(el.getAttribute('data-k')); });
  }
  dots.forEach(function (d) {
    bind(d);
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); select(d.getAttribute('data-k')); }
    });
  });
  els.forEach(bind);
})();
