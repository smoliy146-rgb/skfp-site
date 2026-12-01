/* Калькулятор вогнегасників SK Fire Protection.
   Орієнтовний розрахунок за Правилами експлуатації та типовими нормами належності вогнегасників
   (наказ МВС України від 15.01.2018 № 25, зі змінами): розд. VI п. 7–10, додатки (таблиці норм). */
(function () {
  var root = document.getElementById('calc');
  if (!root) return;

  // Ціни ТО (з ПДВ) з прайсу компанії; null — ціну уточнює менеджер
  var EXT = {
    'ВП-5':   { name: 'Порошковий ВП-5',                   to: 92.40 },
        'ОУ-5':   { name: 'Вуглекислотний ОУ-5 (ВВК-3,5)',     to: 90.00 },
    'ОУ-3':   { name: 'Вуглекислотний ОУ-3 (ВВК-2)',       to: 84.00 },
    'F':      { name: 'Водяний вогнегасник для класу F',   to: null }
  };

  var form = root.querySelector('form');
  var out = root.querySelector('.calc-result');

  function num(name, def) {
    var el = form.elements[name];
    if (!el) return def;
    var v = parseFloat(String(el.value).replace(',', '.'));
    return isFinite(v) && v >= 0 ? v : def;
  }
  function type() {
    var r = form.querySelector('input[name=ctype]:checked');
    return r ? r.value : 'office';
  }

  // VI.7: на поверсі не менше 2 переносних вогнегасників із зарядом ≥5 кг;
  // поверх >100 м² — 1 кг вогнегасної речовини на кожні 10 м² → кількість ВП-5
  function perFloorPowder(area) {
    if (area <= 0) return 0;
    if (area <= 100) return 2;
    return Math.max(2, Math.ceil(area / 10 / 5));
  }
  // VI.7–8: газовий ≥3 кг на кожні 20 м² приміщень з оргтехнікою/технічних; <20 м² — ВВК-2
  function gas(area) {
    if (area <= 0) return null;
    if (area < 20) return { k: 'ОУ-3', n: 1 };
    return { k: 'ОУ-5', n: Math.ceil(area / 20) };
  }
  // Додаток, категорія В без горючих газів і рідин (класи A, E), переносні 5 кг
  function warehouse(area) {
    if (area <= 0) return 0;
    if (area <= 50) return 2;
    if (area <= 100) return 3;
    if (area <= 300) return 4;
    if (area <= 500) return 6;
    if (area <= 1000) return 9;
    return -1; // понад 1000 м² — індивідуальний розрахунок
  }

  function compute() {
    var t = type(), items = {}, notes = [];
    function add(k, n, why) {
      if (!n) return;
      if (!items[k]) items[k] = { n: 0, why: [] };
      items[k].n += n;
      if (why && items[k].why.indexOf(why) < 0) items[k].why.push(why);
    }
    var floors = Math.max(1, Math.round(num('floors', 1)));
    var area = num('area', 0);

    if (t === 'office' || t === 'shop' || t === 'cafe') {
      add('ВП-5', perFloorPowder(area) * floors, 'на кожен поверх: не менше 2; понад 100 м² — 1 кг заряду на 10 м²');
    }
    if (t === 'office') {
      var g = gas(num('equip', 0));
      if (g) add(g.k, g.n * floors, 'приміщення з оргтехнікою');
    }
    if (t === 'shop' || t === 'cafe') {
      var g2 = gas(num('tech', 0));
      if (g2) add(g2.k, g2.n * floors, 'електрощитові, комори, технічні приміщення');
    }
    if (t === 'cafe') {
      add('F', Math.round(num('workplaces', 0)), 'кухня — по одному на робоче місце');
    }
    if (t === 'warehouse') {
      var w = warehouse(area);
      if (w < 0) notes.push('Для складу понад 1000 м² кількість розраховує фахівець — зателефонуйте нам.');
      else add('ВП-5', w, 'складське приміщення (категорія В), за таблицею норм');
    }
    if (t === 'garage') {
      var boxes = Math.max(1, Math.round(num('boxes', 1)));
      var spaces = Math.max(1, Math.round(num('spaces', 1)));
      var perBox = 1 + Math.ceil(Math.max(0, spaces - 10) / 15);
      add('ВП-5', perBox * boxes, 'до 10 машиномісць у боксі — 1 шт., далі +1 на кожні 15');
    }
    if (t === 'home') {
      var ent = Math.max(1, Math.round(num('entrances', 1)));
      var fl = Math.max(1, Math.round(num('hfloors', 9)));
      add('ВП-5', ent * fl, 'по одному на кожен поверховий майданчик у кожному під\u2019їзді');
      notes.push('<b>Для квартир:</b> кожна квартира повинна мати власний вогнегасник — бажано порошковий ВП-3 або більший. Його купують і обслуговують власники квартир.');
    }
    return { items: items, notes: notes };
  }

  function uah(v) {
    return v.toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' грн';
  }

  function render() {
    // показати поля для обраного типу
    var t = type();
    root.querySelectorAll('[data-for]').forEach(function (el) {
      el.hidden = el.getAttribute('data-for').split(' ').indexOf(t) < 0;
    });
    var label = root.querySelector('.lbl-area');
    if (label) label.textContent = t === 'warehouse' ? 'Площа складу, м²' : 'Площа одного поверху, м²';

    var r = compute(), keys = Object.keys(r.items), total = 0, sum = 0, unknown = false, rows = '';
    keys.forEach(function (k) {
      var it = r.items[k], e = EXT[k];
      total += it.n;
      if (e.to == null) unknown = true; else sum += e.to * it.n;
      rows += '<li><span class="cr-n">' + it.n + '&nbsp;×</span><span class="cr-t"><b>' + e.name +
              '</b><small>' + it.why.join('; ') + '</small></span></li>';
    });
    var html = '';
    if (!keys.length && !r.notes.length) {
      html = '<p class="cr-empty">Вкажіть дані про приміщення — результат з’явиться тут.</p>';
    } else {
      if (keys.length) {
        html += '<p class="cr-head">' + (t === 'home' ? 'Для під\u2019їздів (майно ОСББ) потрібно' : 'Потрібно приблизно') + ' <b>' + total + '</b> ' + plural(total) + ':</p><ul class="cr-list">' + rows + '</ul>';
        html += '<p class="cr-sum">Щорічне ТО: <b>' + (sum ? 'від ' + uah(sum) : 'за запитом') + '</b>' +
                (unknown && sum ? ' + вогнегасники класу F (ціну уточнюйте)' : '') + '</p>';
      }
      r.notes.forEach(function (n) { html += '<p class="cr-note">' + n + '</p>'; });
    }
    out.innerHTML = html;
  }
  function plural(n) {
    var a = n % 10, b = n % 100;
    if (a === 1 && b !== 11) return 'вогнегасник';
    if (a >= 2 && a <= 4 && (b < 10 || b >= 20)) return 'вогнегасники';
    return 'вогнегасників';
  }

  form.addEventListener('input', render);
  form.addEventListener('change', render);
  form.addEventListener('submit', function (e) { e.preventDefault(); render(); });
  render();
})();
