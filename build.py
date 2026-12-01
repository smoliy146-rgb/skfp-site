#!/usr/bin/env python3
"""Генератор статичного сайту skfp.com.ua. Запуск: python3 build.py -> папка site/"""
import json, os, datetime
from urllib.parse import quote_plus
from illus import extinguisher_diagram, building_diagram, route, project_sheet, interactive_building

DOMAIN = "https://skfp.com.ua"
OUT = "site"
TODAY = datetime.date.today().isoformat()

CO = {
    "brand": "SK Fire Protection",
    "legal": "ТОВ «СК ПОЖЕЖНИЙ ЗАХИСТ»",
    "edrpou": "43825803",
    "city": "Львів",
    "street": "вул. Китайська, 14",
    "postal": "",
    "tel1": "+380676714630", "tel1_h": "+38 (067) 671-46-30",
    "tel2": "+380988332993", "tel2_h": "+38 (098) 833-29-93",
    "email": "sk@skfp.com.ua",
    "map_q": 'ТзОВ "СК Пожежний Захист", Китайська, Львів',
    "map_link": "https://maps.app.goo.gl/x5soztoyD4mXqDGv8",
    # --- форма заявки ---
    # ЗАМІНІТЬ на адресу вашої функції:
    "lead_endpoint": "https://fire-station-crm.smoliy146.workers.dev/api/submit-lead",
    # ЗАМІНІТЬ на свій Site Key з Cloudflare Turnstile.
    # 1x00000000000000000000AA — тестовий ключ Cloudflare (капча завжди проходить), лише для перевірки.
    "turnstile_sitekey": "0x4AAAAAAGbF6vn6GELtPkbi",
}

NAV = [
    ("", "Головна"),
    ("perezaryadka-vohnehasnykiv/", "Перезарядка"),
    ("montazh-ta-obsluhovuvannya/", "Монтаж і ТО"),
    ("proektuvannya/", "Проєктування"),
    ("pro-kompaniyu/", "Про нас"),
    ("kontakty/", "Контакти"),
]
SERVICES = [
    ("perezaryadka-vohnehasnykiv/", "Перезарядка та ТО вогнегасників"),
    ("proektuvannya/", "Проєктування протипожежних систем"),
    ("kalkulyator-vohnehasnykiv/", "Калькулятор вогнегасників"),
    ("montazh-pozhezhnoyi-syhnalizatsiyi/", "Монтаж пожежної сигналізації"),
    ("systemy-pozhezhogasinnya/", "Системи пожежогасіння"),
    ("obsluhovuvannya-system/", "Обслуговування протипожежних систем"),
    ("vohnezakhyst/", "Вогнезахист конструкцій"),
    ("dodatkovi-posluhy/", "Блискавкозахист, відеонагляд, обладнання"),
]

ICONS = {
 "ext": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 7h6v13a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1z"/><path d="M10 7V4h4v3"/><path d="M14 4h4l2 2"/><path d="M9 11H6"/></svg>',
 "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>',
 "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.7l5.7 5.7a8 8 0 1 1-11.3 0z"/></svg>',
 "tool": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L3 14h9l-1 8 10-12h-9z"/></svg>',
 "truck": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M9 15l2 2 4-4"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
}

def ico(n): return f'<div class="ico" aria-hidden="true">{ICONS[n]}</div>'

# ---------------- спільні блоки ----------------
def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "@id": DOMAIN + "/#org",
        "name": CO["brand"] + " — " + CO["legal"],
        "alternateName": ["ТзОВ «СК Пожежний Захист»", "СК Пожежний захист", "SK Fire Protection"],
        "hasMap": CO["map_link"],
        "legalName": CO["legal"],
        "taxID": CO["edrpou"],
        "slogan": "Живи безпечно",
        "url": DOMAIN + "/",
        "logo": DOMAIN + "/img/icon-512.png",
        "image": DOMAIN + "/img/og-image.jpg",
        "telephone": [CO["tel1"], CO["tel2"]],
        "email": CO["email"],
        "address": {"@type": "PostalAddress", "streetAddress": CO["street"],
                    "addressLocality": CO["city"], "addressRegion": "Львівська область", "addressCountry": "UA"},
        "areaServed": [{"@type": "City", "name": "Львів"}, {"@type": "AdministrativeArea", "name": "Львівська область"}, {"@type": "Country", "name": "Україна"}],
        "priceRange": "₴₴",
        "knowsAbout": ["перезарядка вогнегасників", "пожежна сигналізація", "системи пожежогасіння",
                        "вогнезахист", "блискавкозахист", "протипожежне обладнання"],
    }

def head(p, depth):
    b = "../" * depth
    url = DOMAIN + "/" + p["slug"]
    ld = [org_schema()]
    if p.get("crumbs"):
        items = [{"@type": "ListItem", "position": 1, "name": "Головна", "item": DOMAIN + "/"}]
        for i, (s, n) in enumerate(p["crumbs"], 2):
            items.append({"@type": "ListItem", "position": i, "name": n, "item": DOMAIN + "/" + s})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    ld += p.get("schema", [])
    ldjs = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    robots = '<meta name="robots" content="noindex">' if p.get("noindex") else ""
    return f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="uk_UA">
<meta property="og:site_name" content="SK Fire Protection">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/img/og-image.jpg">
<meta name="theme-color" content="#1A1C21">
<link rel="icon" href="{b}favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="{b}img/icon.svg">
<link rel="icon" type="image/png" href="{b}img/icon-32.png">
<link rel="apple-touch-icon" href="{b}img/icon-180.png">
<link rel="preload" href="{b}fonts/montserrat-800.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{b}css/style.css">
{ldjs}
</head>
<body{' class="home"' if p.get("home") else ''}>
<a class="skip" href="#main">Перейти до змісту</a>
<div class="topbar"><div class="wrap">
  <span class="tb-addr">м. {CO['city']}, {CO['street']} · Понад 10 років на ринку · Ліцензія ДСНС</span>
  <span class="tb-phones"><a class="tb-mail" href="mailto:{CO['email']}">{CO['email']}</a><a href="tel:{CO['tel1']}">{CO['tel1_h']}</a><a href="tel:{CO['tel2']}">{CO['tel2_h']}</a></span>
</div></div>
<header class="site"><div class="wrap">
  <a class="brand" href="{b}index.html" aria-label="SK Fire Protection — на головну"><img src="{b}img/logo.svg" alt="SK Fire Protection — Живи безпечно" width="329" height="100"></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav">☰ Меню</button>
  <nav class="main" id="nav" aria-label="Головне меню"><ul>
""" + "".join(
        f'    <li><a href="{b}{s or ""}"{" aria-current=\"page\"" if s == p["slug"] else ""}>{n}</a></li>\n'
        for s, n in NAV).replace(f'href="{b}"', f'href="{b}index.html"') + f"""  </ul></nav>
  <div class="hdr-split hdr-call">
   <a class="hs-order" href="{b}perezaryadka-vohnehasnykiv/#zayavka"><span class="hs-lg">Замовити<br>перезарядку</span><span class="hs-sm">Замовити</span></a>
   <a class="hs-call" href="tel:{CO['tel1']}"><span class="hs-lg">Зателефонувати</span><span class="hs-sm">Дзвінок</span></a>
  </div>
</div></header>
<main id="main">
"""

def page_hero(p, depth, h1, lead):
    b = "../" * depth
    cr = "".join(f'<li><a href="{b}{s}">{n}</a></li>' if i < len(p["crumbs"]) - 1 else f'<li aria-current="page">{n}</li>'
                 for i, (s, n) in enumerate(p["crumbs"]))
    return f"""<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Навігація"><ol><li><a href="{b}index.html">Головна</a></li>{cr}</ol></nav>
<h1>{h1}</h1>
<p>{lead}</p>
</div></section>
"""

def side(depth, current):
    b = "../" * depth
    links = "".join(f'<li><a href="{b}{s}">{n}</a></li>' for s, n in SERVICES if s != current)
    return f"""<aside class="side">
<div class="box"><h3>Потрібна консультація?</h3>
<p style="margin:0 0 8px">Зателефонуйте — порахуємо вартість і підкажемо, що потрібно саме для вашого об'єкта.</p>
<a class="tel" href="tel:{CO['tel1']}">{CO['tel1_h']}</a>
<small>Менеджер з обслуговування:</small>
<a class="tel" href="tel:{CO['tel2']}">{CO['tel2_h']}</a>
<small>Пошта:</small>
<a class="tel" style="font-size:17px" href="mailto:{CO['email']}">{CO['email']}</a>
</div>
<div class="box" style="background:#fff;border:1px solid var(--line)"><h3>Інші послуги</h3><ul class="links">{links}</ul></div>
</aside>"""

def band(depth):
    return f"""<section class="band"><div class="wrap">
<div><h2>Консультація з пожежної безпеки</h2><p>Допоможемо розібратися з будь-яким питанням — від вибору вогнегасників до проєкту й обслуговування систем. Телефонуйте, підкажемо найкраще рішення для вашого об'єкта.</p></div>
<a class="btn btn-white" href="tel:{CO['tel1']}">{CO['tel1_h']}</a>
</div></section>
"""

def lead_band(depth):
    b = "../" * depth
    return f"""<section class="band" id="zayavka"><div class="wrap band-grid">
<div class="band-text">
 <h2>Заявка на перезарядку вогнегасників</h2>
 <p>Залиште номер — ми передзвонимо, уточнимо кількість і тип вогнегасників та домовимося про зручний час.</p>
</div>
<form class="lead" novalidate data-endpoint="{CO['lead_endpoint']}" data-sitekey="{CO['turnstile_sitekey']}">
 <label class="fld"><span>Ваш номер телефону <i class="req">*</i></span>
  <input type="tel" name="phone" inputmode="tel" autocomplete="tel" placeholder="+380 67 123 45 67" required></label>
 <label class="fld"><span>Ім'я <small class="opt">(необов'язково)</small></span>
  <input type="text" name="name" autocomplete="name" maxlength="100" placeholder="Як до вас звертатися"></label>
 <fieldset class="seg"><legend>Як передати вогнегасники?</legend>
  <label><input type="radio" name="visit" value="true" required><span>З виїздом<small>заберемо й привеземо</small></span></label>
  <label><input type="radio" name="visit" value="false"><span>Без виїзду<small>привезу сам</small></span></label>
 </fieldset>
 <label class="fld"><span>Коментар <small class="opt">(необов'язково)</small></span>
  <textarea name="comment" rows="3" maxlength="1000" placeholder="Кількість і тип вогнегасників, адреса, зручний час"></textarea></label>
 <div class="hp" aria-hidden="true"><label>Website <input type="text" name="website" tabindex="-1" autocomplete="off" value=""></label></div>
 <label class="chk"><input type="checkbox" name="consent" required><span>Погоджуюсь на обробку моїх персональних даних для зворотного зв'язку</span></label>
 <div class="ts" aria-label="Перевірка, що ви не робот"></div>
 <button class="btn btn-dark" type="submit">Надіслати заявку</button>
 <p class="lead-msg" role="status" aria-live="polite"></p>
</form>
</div></section>
<script src="{b}js/lead.js" defer></script>
"""

def foot(depth, lead=False):
    b = "../" * depth
    sv = "".join(f'<li><a href="{b}{s}">{n}</a></li>' for s, n in SERVICES)
    return f"""</main>
<footer class="site"><div class="wrap">
<div class="cols">
 <div><img class="logo-f" src="{b}img/logo-white.svg" alt="SK Fire Protection" width="329" height="100" loading="lazy">
  <p>{CO['legal']} — монтаж і обслуговування протипожежних систем, перезарядка вогнегасників у Львові та області. Код ЄДРПОУ {CO['edrpou']}.</p></div>
 <div><h3>Послуги</h3><ul>{sv}</ul></div>
 <div><h3>Контакти</h3><ul>
  <li>м. {CO['city']}, {CO['street']}</li>
  <li><a href="tel:{CO['tel1']}">{CO['tel1_h']}</a></li>
  <li><a href="tel:{CO['tel2']}">{CO['tel2_h']}</a> — менеджер з обслуговування</li>
  <li><a href="mailto:{CO['email']}">{CO['email']}</a></li>
  <li><a href="{b}pro-kompaniyu/">Ліцензія ДСНС</a></li>
  <li><a href="{b}kontakty/">Як нас знайти</a></li>
 </ul></div>
</div>
<div class="copy">© {datetime.date.today().year} {CO['legal']} · SK Fire Protection · Живи безпечно</div>
</div></footer>
<div class="callbar"><a href="tel:{CO['tel1']}">📞 Зателефонувати</a>{'<a href="#zayavka">Заявка</a>' if lead else f'<a href="{b}perezaryadka-vohnehasnykiv/#prices">Ціни</a>'}</div>
<script>
(function(){{var t=document.querySelector('.nav-toggle'),n=document.getElementById('nav');
if(t)t.addEventListener('click',function(){{var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)}});}})();
</script>
</body>
</html>
"""

def faq_html(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def service_schema(name, slug, desc):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "serviceType": name, "provider": {"@id": DOMAIN + "/#org"},
            "areaServed": {"@type": "City", "name": "Львів"}, "url": DOMAIN + "/" + slug}

PAGES = []
def add(**kw): PAGES.append(kw)

# ---------------- ПРАЙС ----------------
PRICE_CO2 = [("ОУ-2 (ВВК-1,4)", 72.6), ("ОУ-3 (ВВК-2)", 84), ("ОУ-5 (ВВК-3,5)", 90),
             ("ОУ-7 (ВВК-5), ОУ-8", 122), ("ОУ-25 (ВВК-18)", 462), ("ОУ-40 (ВВК-28)", 765.6)]
PRICE_POW = [("ВП-1", 48), ("ВП-2", 57.6), ("ВП-3", 75), ("ВП-5", 92.4), ("ВП-6", 99),
             ("ВП-9", 118.8), ("ВП-50", 633.6), ("ВП-90 (ОП-100)", 897.6)]
def uah(v): return f"{v:,.2f}".replace(",", " ").replace(".", ",") + " грн"
def price_table():
    rows = '<tr class="grp"><td colspan="2">Порошкові вогнегасники (ВП / ОП)</td></tr>'
    rows += "".join(f'<tr><td>ТО вогнегасника {n}</td><td class="p">{uah(v)}</td></tr>' for n, v in PRICE_POW)
    rows += '<tr class="grp"><td colspan="2">Вуглекислотні вогнегасники (ОУ / ВВК)</td></tr>'
    rows += "".join(f'<tr><td>ТО вогнегасника {n}</td><td class="p">{uah(v)}</td></tr>' for n, v in PRICE_CO2)
    return f"""<table class="price"><thead><tr><th>Послуга</th><th class="p">Ціна за од., з ПДВ</th></tr></thead><tbody>{rows}</tbody></table>
<p class="note">Ціни вказані за одиницю з ПДВ. Остаточна вартість залежить від стану вогнегасника та потреби в заміні запчастин. Вартість доставки уточнюйте за телефоном.</p>"""

def offer_catalog():
    offers = [{"@type": "Offer", "price": f"{v:.2f}", "priceCurrency": "UAH",
               "itemOffered": {"@type": "Service", "name": f"Технічне обслуговування вогнегасника {n}"}}
              for n, v in PRICE_POW + PRICE_CO2]
    return {"@type": "OfferCatalog", "name": "Технічне обслуговування та перезарядка вогнегасників", "itemListElement": offers}

# ================= ГОЛОВНА =================
home_body = f"""
<section class="choose" aria-labelledby="h1">
 <h1 id="h1" class="choose-h1">
  <span class="l big">Пожежна</span> <span class="r big">безпека</span>
  <span class="l">у Львові та</span> <span class="r">по всій Україні</span>
 </h1>
 <p class="choose-sub"><span class="l"><b>Оберіть</b></span> <span class="r"><b>напрям</b></span></p>
 <div class="halves">
  <div class="half half-ext">
   <a class="half-link" href="perezaryadka-vohnehasnykiv/" aria-label="Перезарядка вогнегасників — ціни та умови"></a>
   <span class="half-ico" aria-hidden="true"><img src="img/extinguisher-white.svg" alt="" width="120" height="127"></span>
   <span class="half-title">Перезарядка вогнегасників</span>
   <span class="half-sub">Технічне обслуговування порошкових і вуглекислотних вогнегасників. Ціни від {uah(48)}</span>
   <span class="half-btns"><a class="half-btn half-main" href="perezaryadka-vohnehasnykiv/">Ціни та умови →</a><a class="half-btn half-btn-order" href="kalkulyator-vohnehasnykiv/">Калькулятор вогнегасників</a></span>
  </div>
  <a class="half half-sys" href="montazh-ta-obsluhovuvannya/">
   <span class="half-ico" aria-hidden="true"><img src="img/sprinkler-white.svg" alt="" width="81" height="120"></span>
   <span class="half-title">Монтаж і ТО протипожежних систем</span>
   <span class="half-sub">Проєктування СС1–СС3, пожежна сигналізація, автоматичне пожежогасіння, оповіщення, вогнезахист</span>
   <span class="half-btn">Детальніше →</span>
  </a>
 </div>
 <a class="choose-more" href="#about">Про компанію ↓</a>
</section>

<section class="s" id="about"><div class="wrap">
 <div class="s-head"><h2>Два основні напрями нашої роботи</h2><p>Від одного вогнегасника в офісі до комплексного захисту великого об'єкта — усе в одній компанії, з одним договором.</p></div>
 <div class="big2">
  <div class="card feature">{ico('ext')}<h3>Перезарядка та обслуговування вогнегасників</h3>
   <ul class="checks"><li>Технічне обслуговування і перезарядка порошкових (ВП) та вуглекислотних (ОУ/ВВК) вогнегасників</li><li>Власна майстерня у Львові</li><li>Можемо самі забрати вогнегасники й привезти назад</li><li>Прозорий прайс — ціни від {uah(48)}</li><li><a href="kalkulyator-vohnehasnykiv/">Калькулятор: скільки вогнегасників вам потрібно</a></li></ul>
   <a class="btn btn-red" href="perezaryadka-vohnehasnykiv/" style="align-self:flex-start">Ціни та умови</a></div>
  <div class="card feature">{ico('bell')}<h3>Монтаж і обслуговування протипожежних систем</h3>
   <ul class="checks"><li>Пожежна сигналізація та системи оповіщення про пожежу</li><li>Автоматичне пожежогасіння: водяне (спринклерне), пінне, газове, порошкове, аерозольне</li><li>Протидимний захист</li><li>Регулярне технічне обслуговування змонтованих систем</li></ul>
   <a class="btn btn-blue" href="montazh-ta-obsluhovuvannya/" style="align-self:flex-start">Детальніше</a></div>
 </div>
 <div class="grid g4">
  <div class="card">{ico('drop')}<h3>Пожежогасіння</h3><p>Проєктування рішень, монтаж і запуск автоматичних установок.</p><a class="more" href="systemy-pozhezhogasinnya/">Детальніше</a></div>
  <div class="card">{ico('tool')}<h3>ТО систем</h3><p>Підтримання систем у робочому стані, акти для перевірок.</p><a class="more" href="obsluhovuvannya-system/">Детальніше</a></div>
  <div class="card">{ico('shield')}<h3>Вогнезахист</h3><p>Обробка дерев'яних і металевих конструкцій.</p><a class="more" href="vohnezakhyst/">Детальніше</a></div>
  <div class="card">{ico('bolt')}<h3>Інші послуги</h3><p>Блискавкозахист, відеонагляд, продаж обладнання, консультації.</p><a class="more" href="dodatkovi-posluhy/">Детальніше</a></div>
 </div>
</div></section>

<section class="s alt"><div class="wrap split">
 <img src="img/maysternya-perezaryadky.webp" alt="Майстер SK Fire Protection перезаряджає вогнегасники у власній майстерні у Львові" width="900" height="1200" loading="lazy" style="max-height:560px;width:100%">
 <div>
  <h2>Чому нам довіряють</h2>
  <ul class="checks">
   <li><b>Понад 10 років</b> у сфері пожежної безпеки у Львові та області.</li>
   <li><b>Ліцензія ДСНС</b> на монтаж і технічне обслуговування систем протипожежного захисту, ТО вогнегасників, вогнезахист та оцінку протипожежного стану об'єктів.</li>
   <li><b>Власна майстерня</b> з перезарядки вогнегасників — без посередників.</li>
   <li><b>Логістика на нас:</b> заберемо вогнегасники з вашого об'єкта і повернемо обслуженими.</li>
   <li><b>Усі документи:</b> акти виконаних робіт, позначки про ТО — те, що перевіряє інспектор.</li>
  </ul>
  <a class="btn btn-line" href="pro-kompaniyu/">Про компанію та ліцензію</a>
 </div>
</div></section>

<section class="s alt"><div class="wrap">
 <div class="s-head"><h2>Як ми працюємо</h2></div>
 {route([("phone","Дзвінок","Розповідаєте про об'єкт або кількість вогнегасників — називаємо вартість."),
         ("truck","Виїзд або доставка","Оглядаємо об'єкт чи забираємо вогнегасники на перезарядку."),
         ("tool","Роботи","Монтуємо, обслуговуємо, перезаряджаємо згідно з чинними нормами."),
         ("doc","Документи","Повертаємо обладнання й передаємо акти для перевірок ДСНС.")])}
</div></section>
"""
add(slug="", title="Перезарядка вогнегасників і пожежна сигналізація у Львові | SK Fire Protection",
    desc="ТОВ «СК Пожежний захист»: перезарядка та ТО вогнегасників, монтаж пожежної сигналізації і систем пожежогасіння, вогнезахист у Львові та по всій Україні. Ліцензія ДСНС, понад 10 років.",
    body=home_body, raw=True, home=True, priority="1.0")

# ================= ПЕРЕЗАРЯДКА =================
faq_ext = [
 ("Як часто потрібно обслуговувати вогнегасник?",
  "Вогнегасники потребують регулярного технічного обслуговування, а після використання чи втрати тиску — перезарядки. Конкретні строки залежать від типу вогнегасника та умов його експлуатації. Зателефонуйте нам — підкажемо, коли настав час для ваших вогнегасників."),
 ("Ви можете забрати вогнегасники самі?",
  "Так. Ми можемо забрати вогнегасники з вашого об'єкта у Львові, провести обслуговування в нашій майстерні та привезти їх назад. Вартість доставки залежить від адреси та кількості — уточнюйте за телефоном."),
 ("Скільки часу займає перезарядка?",
  "Термін залежить від кількості та типу вогнегасників. Точний час назве менеджер під час дзвінка."),
 ("Чи отримаю я документи після обслуговування?",
  "Так, ми надаємо документи про виконане технічне обслуговування, які потрібні під час перевірок."),
 ("Ціни вказані з ПДВ?",
  "Так, усі ціни в прайсі вказані за одиницю з ПДВ. Працюємо з юридичними особами та ФОП за договором."),
]
ext_body = f"""
<p>Вогнегасник рятує тільки тоді, коли він справний. Ми проводимо <b>технічне обслуговування та перезарядку вогнегасників у Львові</b> у власній майстерні: порошкових (ВП, ОП) та вуглекислотних (ОУ, ВВК) — від найменших автомобільних до пересувних ВП-90 (ОП-100).</p>
<div class="callout"><b>Не знаєте, скільки вогнегасників потрібно?</b> Порахуйте за хвилину в нашому <a href="../kalkulyator-vohnehasnykiv/">калькуляторі вогнегасників</a>.</div>
<div class="callout"><b>Заберемо і привеземо.</b> Не треба везти вогнегасники самому — ми можемо забрати їх з вашого об'єкта і повернути обслуженими.</div>

<h2>Що перевіряємо під час технічного обслуговування</h2>
<figure class="fig">{extinguisher_diagram()}
<figcaption>Огляд корпусу, запірного пристрою, шланга й манометра, перевірка тиску та маси заряду, заміна ущільнювачів, пломбування та маркування з датою ТО.</figcaption></figure>

<h2>Як проходить перезарядка</h2>
{route([("search","Приймання й огляд","Перевіряємо корпус, тиск і дату ТО, видаємо акт передачі з QR-кодом."),
        ("open","Розрядка та розбирання","Знімаємо запірний пристрій, оцінюємо стан деталей."),
        ("fill","Заправка заряду","Засипаємо порошок або заправляємо CO₂ потрібної маси."),
        ("gauge","Тиск і герметичність","Закачуємо робочий тиск і перевіряємо, що немає витоків."),
        ("seal","Пломба й маркування","Ставимо нову чеку, пломбу та етикетку з датою.")])}


<div class="qr-card">
 <div class="qr-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/></svg></div>
 <div>
  <h3>Статус ваших вогнегасників — за QR-кодом</h3>
  <p>Коли ми приймаємо вогнегасники, ви отримуєте <b>акт передачі в роботу з QR-кодом</b>. Відскануйте його камерою телефона — і в будь-який момент побачите, на якому етапі ваші вогнегасники. Не потрібно телефонувати й уточнювати.</p>
  <ol class="qr-steps"><li>В роботі</li><li>Зроблено</li><li>На видачі</li></ol>
 </div>
</div>

<h2 id="prices">Ціни на перезарядку та ТО вогнегасників</h2>
{price_table()}

<p><a class="btn btn-red" href="#zayavka">Залишити заявку на перезарядку</a></p>

<h2>Для кого ця послуга</h2>
<p>Магазини та торгові центри, офіси, кафе і ресторани, склади, СТО, школи й садочки, ОСББ та житлові будинки, власники авто. Наявність справних вогнегасників перевіряють під час інспекцій ДСНС, тож регулярне обслуговування — це ще й захист від штрафів.</p>

<img src="../img/vohnehasnyk.webp" alt="Перевірка вогнегасника перед використанням" width="640" height="320" loading="lazy" style="border-radius:14px;margin:10px 0 24px">

<h2>Поширені запитання</h2>
{faq_html(faq_ext)}
"""
add(slug="perezaryadka-vohnehasnykiv/", leadform=True, title="Перезарядка вогнегасників у Львові — ціни від 48 грн | SK Fire Protection",
    desc="Перезарядка та технічне обслуговування вогнегасників ВП і ОУ (ВВК) у Львові. Власна майстерня, заберемо й привеземо вогнегасники. Ціни з ПДВ, ліцензія ДСНС.",
    h1="Перезарядка та технічне обслуговування вогнегасників у Львові",
    lead="Порошкові та вуглекислотні вогнегасники усіх розмірів. Власна майстерня, документи для перевірок і доставка: заберемо та привеземо.",
    crumbs=[("perezaryadka-vohnehasnykiv/", "Перезарядка вогнегасників")], body=ext_body,
    schema=[faq_schema(faq_ext), dict(service_schema("Перезарядка вогнегасників", "perezaryadka-vohnehasnykiv/",
            "Технічне обслуговування та перезарядка порошкових і вуглекислотних вогнегасників у Львові з доставкою."),
            hasOfferCatalog=offer_catalog())], priority="0.9")

# ================= СИГНАЛІЗАЦІЯ =================
sig_body = f"""
<p>Система пожежної сигналізації виявляє загоряння на ранній стадії — коли пожежу ще можна загасити вогнегасником, а людей встигнути евакуювати. <b>SK Fire Protection</b> виконує <b>монтаж пожежної сигналізації у Львові</b> та області, а також систем оповіщення про пожежу й управління евакуацією людей.</p>

<h2>Що ми робимо</h2>
<ul class="checks">
 <li>Обстеження об'єкта і підбір обладнання під його призначення та площу</li>
 <li>Монтаж приймально-контрольних приладів, димових і теплових сповіщувачів, ручних пожежних сповіщувачів</li>
 <li>Системи оповіщення про пожежу та управління евакуацією (звукові й світлові сигнали, табло «Вихід»)</li>
 <li>Встановлення обладнання для передачі тривожних сповіщень</li>
 <li>Пусконалагоджувальні роботи та здача системи</li>
 <li>Подальше технічне обслуговування — <a href="../obsluhovuvannya-system/">детальніше</a></li>
</ul>

<figure class="fig">{building_diagram()}
<figcaption>Схема: сповіщувачі, ручні пожежні сповіщувачі, оповіщення та ППКП у будівлі.</figcaption></figure>

<h2>Для яких об'єктів</h2>
<p>Офіси й бізнес-центри, магазини, заклади харчування, склади та виробничі приміщення, готелі, навчальні заклади, житлові будинки та паркінги. Під кожен об'єкт підбираємо рішення відповідно до чинних будівельних норм і вимог пожежної безпеки.</p>

<h2>Чому з нами простіше</h2>
<p>Ми не лише монтуємо, а й обслуговуємо системи — тож ви маєте одного підрядника на весь цикл. Ліцензія ДСНС підтверджує право на монтаж і технічне обслуговування систем пожежної сигналізації, оповіщення та управління евакуацією.</p>
"""
add(slug="montazh-pozhezhnoyi-syhnalizatsiyi/", title="Монтаж пожежної сигналізації у Львові | SK Fire Protection",
    desc="Монтаж пожежної сигналізації, систем оповіщення та управління евакуацією у Львові й області. Обстеження, монтаж, налагодження та обслуговування. Ліцензія ДСНС.",
    h1="Монтаж пожежної сигналізації у Львові",
    lead="Пожежна сигналізація, системи оповіщення та управління евакуацією — від обстеження об'єкта до здачі й обслуговування.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем"), ("montazh-pozhezhnoyi-syhnalizatsiyi/", "Монтаж пожежної сигналізації")], body=sig_body,
    schema=[service_schema("Монтаж пожежної сигналізації", "montazh-pozhezhnoyi-syhnalizatsiyi/",
            "Монтаж систем пожежної сигналізації, оповіщення про пожежу та управління евакуацією у Львові.")], priority="0.9")

# ================= ПОЖЕЖОГАСІННЯ =================
gas_body = """
<p>Автоматична установка пожежогасіння не лише сповіщає про пожежу, а й гасить її без участі людини. Ми виконуємо <b>монтаж систем автоматичного пожежогасіння у Львові</b> та підбираємо тип установки під специфіку приміщення.</p>

<h2>Типи систем, з якими працюємо</h2>
<div class="grid g2" style="margin-bottom:24px">
 <div class="card"><h3>Водяні (спринклерні, дренчерні)</h3><p>Торгові центри, склади, паркінги, готелі — об'єкти з великою площею.</p></div>
 <div class="card"><h3>Пінні</h3><p>Об'єкти з горючими рідинами: склади ПММ, виробництва.</p></div>
 <div class="card"><h3>Газові</h3><p>Серверні, архіви, електрощитові — де вода чи порошок пошкодять обладнання.</p></div>
 <div class="card"><h3>Порошкові та аерозольні</h3><p>Технічні приміщення, електроустановки, невеликі закриті простори.</p></div>
</div>

<h2>Етапи робіт</h2>
<ul class="checks">
 <li>Виїзд на об'єкт і консультація щодо вимог</li>
 <li>Підбір обладнання та комплектація</li>
 <li>Монтаж трубопроводів, зрошувачів, модулів пожежогасіння</li>
 <li>Інтеграція з пожежною сигналізацією</li>
 <li>Налагодження, випробування та здача системи</li>
 <li>Технічне обслуговування після запуску</li>
</ul>
<p>Також виконуємо монтаж і обслуговування <b>систем протидимного захисту</b>.</p>
"""
add(slug="systemy-pozhezhogasinnya/", title="Монтаж систем пожежогасіння у Львові — спринклерні, газові | SK Fire Protection",
    desc="Монтаж автоматичних систем пожежогасіння у Львові: водяні (спринклерні), пінні, газові, порошкові, аерозольні. Протидимний захист. Ліцензія ДСНС.",
    h1="Системи автоматичного пожежогасіння",
    lead="Водяні (спринклерні), пінні, газові, порошкові та аерозольні установки — монтаж, налагодження й обслуговування.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем"), ("systemy-pozhezhogasinnya/", "Системи пожежогасіння")], body=gas_body,
    schema=[service_schema("Монтаж систем автоматичного пожежогасіння", "systemy-pozhezhogasinnya/",
            "Монтаж водяних, пінних, газових, порошкових та аерозольних систем пожежогасіння у Львові.")], priority="0.8")

# ================= ОБСЛУГОВУВАННЯ =================
to_body = f"""
<p>Змонтувати систему — пів справи. Щоб вона спрацювала під час пожежі й не підвела на перевірці, потрібне регулярне <b>технічне обслуговування протипожежних систем</b>. Ми укладаємо договори на обслуговування з підприємствами Львова та області.</p>

<h2>Що обслуговуємо</h2>
<ul class="checks">
 <li>Системи пожежної сигналізації, оповіщення та управління евакуацією</li>
 <li>Установки пожежогасіння: водяні, пінні, газові, порошкові, аерозольні</li>
 <li>Системи протидимного захисту</li>
 <li>Первинні засоби пожежогасіння — <a href="../perezaryadka-vohnehasnykiv/">вогнегасники</a></li>
</ul>

<h2>Що ви отримуєте за договором</h2>
<ul class="checks">
 <li>Планові перевірки працездатності за графіком</li>
 <li>Усунення несправностей і заміна вузлів</li>
 <li>Ведення документації: журнали, акти — все, що потрібно інспектору ДСНС</li>
 <li>Окремий менеджер з обслуговування: <a href="tel:{CO['tel2']}">{CO['tel2_h']}</a></li>
</ul>
<p>Обслуговуємо також системи, змонтовані іншими підрядниками, — після огляду й оцінки їхнього стану.</p>
"""
add(slug="obsluhovuvannya-system/", title="Технічне обслуговування пожежної сигналізації та систем пожежогасіння у Львові",
    desc="Договір на технічне обслуговування протипожежних систем у Львові: пожежна сигналізація, оповіщення, пожежогасіння, протидимний захист. Документи для ДСНС.",
    h1="Технічне обслуговування протипожежних систем",
    lead="Регулярне ТО пожежної сигналізації, систем пожежогасіння та протидимного захисту за договором — з документами для перевірок.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем"), ("obsluhovuvannya-system/", "Обслуговування систем")], body=to_body,
    schema=[service_schema("Технічне обслуговування протипожежних систем", "obsluhovuvannya-system/",
            "Технічне обслуговування систем пожежної сигналізації, пожежогасіння та протидимного захисту у Львові.")], priority="0.8")

# ================= ВОГНЕЗАХИСТ =================
vz_body = """
<p>Вогнезахисна обробка підвищує вогнестійкість конструкцій і уповільнює поширення вогню. Ми виконуємо <b>вогнезахист дерев'яних і металевих конструкцій у Львові</b> та області.</p>

<h2>Види робіт</h2>
<ul class="checks">
 <li><b>Вогнезахисне просочування</b> дерев'яних конструкцій — кроквяні системи дахів, перекриття, дерев'яні споруди</li>
 <li><b>Вогнезахисне фарбування</b> металевих конструкцій</li>
 <li><b>Штукатурення, обмотування, облицювання</b> вогнезахисними матеріалами</li>
 <li><b>Вогнезахисне заповнення</b> отворів і проходок інженерних комунікацій</li>
</ul>

<h2>Де це потрібно</h2>
<p>Дахи та горища житлових і громадських будівель, металеві каркаси складів і виробничих приміщень, ангари, торгові павільйони, дерев'яні будинки й альтанки. Вимога щодо вогнезахисту часто з'являється в приписах ДСНС — ми допоможемо їх виконати.</p>
"""
add(slug="vohnezakhyst/", title="Вогнезахист дерев'яних і металевих конструкцій у Львові | SK Fire Protection",
    desc="Вогнезахисна обробка дерев'яних та металевих конструкцій у Львові: просочування, фарбування, штукатурення, облицювання. Ліцензія ДСНС.",
    h1="Вогнезахист дерев'яних і металевих конструкцій",
    lead="Просочування, фарбування, штукатурення та облицювання — підвищуємо вогнестійкість конструкцій згідно з вимогами.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем"), ("vohnezakhyst/", "Вогнезахист")], body=vz_body,
    schema=[service_schema("Вогнезахист конструкцій", "vohnezakhyst/",
            "Вогнезахисна обробка дерев'яних і металевих конструкцій у Львові.")], priority="0.7")

# ================= ДОДАТКОВІ =================
dod_body = """
<h2>Блискавкозахист</h2>
<p>Монтаж пристроїв блискавкозахисту для житлових будинків, підприємств і складів — захист будівлі та електрообладнання від ударів блискавки.</p>

<h2>Відеонагляд та охоронна сигналізація</h2>
<p>Монтаж систем відеонагляду та охоронної сигналізації. Зручно поєднати з пожежною сигналізацією в одному проєкті.</p>

<h2>Продаж протипожежного обладнання</h2>
<p>Вогнегасники, пожежні рукави, стволи, крани, підставки й кронштейни, пожежні щити та інше обладнання. Підкажемо, що і в якій кількості потрібно саме вашому приміщенню.</p>

<h2>Консультації та оцінка протипожежного стану</h2>
<p>Консультуємо з питань пожежної безпеки та виконуємо оцінку (експертизу) протипожежного стану новоутворених підприємств і об'єктів нерухомості — будівель, споруд, приміщень або їх частин.</p>
"""
add(slug="dodatkovi-posluhy/", title="Блискавкозахист, відеонагляд, протипожежне обладнання у Львові | SK Fire Protection",
    desc="Монтаж блискавкозахисту, відеонагляду й охоронної сигналізації, продаж протипожежного обладнання, консультації та оцінка протипожежного стану у Львові.",
    h1="Блискавкозахист, відеонагляд та інші послуги",
    lead="Усе для безпеки вашого об'єкта в одній компанії.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем"), ("dodatkovi-posluhy/", "Інші послуги")], body=dod_body,
    schema=[service_schema("Монтаж блискавкозахисту", "dodatkovi-posluhy/", "Монтаж пристроїв блискавкозахисту у Львові.")], priority="0.6")


# ================= КАЛЬКУЛЯТОР =================
CALC_TYPES = [("office","Офіс"),("shop","Магазин"),("warehouse","Склад"),("cafe","Кафе / ресторан"),("garage","СТО / гараж"),("home","Багатоквартирний будинок / ОСББ")]
faq_calc = [
 ("На яких нормах побудований калькулятор?",
  "На Правилах експлуатації та типових нормах належності вогнегасників, затверджених наказом МВС України від 15.01.2018 № 25 (зі змінами): вимоги до поверхів адміністративних і громадських будинків, приміщень з оргтехнікою, кухонь, складів, гаражів і житла."),
 ("Чому результат орієнтовний?",
  "Точна кількість залежить від категорії приміщення за вибухопожежною небезпекою, планування, класів можливої пожежі та інших вимог. Остаточну кількість визначає фахівець після огляду об'єкта."),
 ("Чи можна замінити порошкові вогнегасники іншими?",
  "Так, Правила дозволяють заміну одного типу іншим за умови, що загальна вогнегасна здатність для відповідного класу пожежі не зменшується. Підкажемо оптимальний варіант під ваш об'єкт."),
]
radios = "".join(f'<label><input type="radio" name="ctype" value="{v}"{" checked" if i==0 else ""}><span>{n}</span></label>' for i,(v,n) in enumerate(CALC_TYPES))
calc_body = f"""
<section class="s"><div class="wrap">
<div id="calc" class="calc">
 <form class="calc-form" novalidate>
  <fieldset class="calc-types"><legend>Тип приміщення</legend>{radios}</fieldset>
  <div class="calc-fields">
   <label data-for="office shop cafe warehouse"><span class="lbl-area">Площа одного поверху, м²</span><input name="area" type="number" min="0" step="1" inputmode="numeric" value="80"></label>
   <label data-for="office shop cafe"><span>Кількість поверхів</span><input name="floors" type="number" min="1" step="1" inputmode="numeric" value="1"></label>
   <label data-for="office"><span>З них приміщення з оргтехнікою (на поверсі), м²</span><input name="equip" type="number" min="0" step="1" inputmode="numeric" value="40"></label>
   <label data-for="shop cafe"><span>Електрощитові, комори, технічні приміщення (на поверсі), м²</span><input name="tech" type="number" min="0" step="1" inputmode="numeric" value="0"></label>
   <label data-for="cafe"><span>Робочих місць на кухні (готування з олією, жирами)</span><input name="workplaces" type="number" min="0" step="1" inputmode="numeric" value="2"></label>
   <label data-for="garage"><span>Кількість боксів</span><input name="boxes" type="number" min="1" step="1" inputmode="numeric" value="1"></label>
   <label data-for="garage"><span>Машиномісць у кожному боксі</span><input name="spaces" type="number" min="1" step="1" inputmode="numeric" value="4"></label>
   <label data-for="home"><span>Кількість під'їздів</span><input name="entrances" type="number" min="1" step="1" inputmode="numeric" value="1"></label>
   <label data-for="home"><span>Кількість поверхів</span><input name="hfloors" type="number" min="1" step="1" inputmode="numeric" value="9"></label>
  </div>
 </form>
 <div class="calc-out">
  <h2>Результат</h2>
  <div class="calc-result" aria-live="polite"></div>
  <div class="calc-cta">
   <a class="btn btn-red" href="../perezaryadka-vohnehasnykiv/#zayavka">Замовити вогнегасники або ТО</a>
   <a class="btn btn-ghost" href="tel:{CO['tel1']}">{CO['tel1_h']}</a>
  </div>
  <p class="calc-disc">Розрахунок орієнтовний, за Правилами експлуатації та типовими нормами належності вогнегасників (наказ МВС України № 25 від 15.01.2018, зі змінами). Точну кількість визначає фахівець після огляду об'єкта.</p>
 </div>
</div>
</div></section>

<section class="s alt"><div class="wrap prose">
<h2>Як рахує калькулятор</h2>
<ul class="checks">
 <li><b>Офіс, магазин, кафе.</b> На кожному поверсі — не менше двох переносних вогнегасників із зарядом від 5 кг. Якщо поверх більший за 100 м², рахуємо 1 кг вогнегасної речовини на кожні 10 м².</li>
 <li><b>Оргтехніка, електрощитові, комори.</b> Додатково — газовий (вуглекислотний) вогнегасник від 3 кг на кожні 20 м²; приміщення до 20 м² з оргтехнікою — ВВК-2.</li>
 <li><b>Кухні кафе й ресторанів.</b> По одному вогнегаснику, придатному для гасіння олій і жирів (клас F), на кожне робоче місце.</li>
 <li><b>Склади.</b> За таблицею норм для приміщень категорії В — залежно від площі.</li>
 <li><b>СТО та гаражі.</b> Бокс до 10 машиномісць — один порошковий ВП-5, далі ще один на кожні 15 машиномісць.</li>
 <li><b>Багатоквартирні будинки та ОСББ.</b> По одному порошковому ВП-5 на кожен поверховий майданчик у кожному під'їзді. Крім того, кожна квартира повинна мати власний вогнегасник — бажано ВП-3 або більший.</li>
</ul>
<h2>Поширені запитання</h2>
{faq_html(faq_calc)}
</div></section>
<script src="../js/calc.js" defer></script>
"""
add(slug="kalkulyator-vohnehasnykiv/", title="Калькулятор вогнегасників: скільки потрібно для офісу, магазину, складу | SK Fire Protection",
    desc="Онлайн-калькулятор: скільки й яких вогнегасників потрібно для офісу, магазину, складу, кафе, СТО чи багатоквартирного будинку (ОСББ) за Правилами № 25. Вартість щорічного ТО.",
    h1="Калькулятор вогнегасників",
    lead="Оберіть тип приміщення й вкажіть площу — покажемо, скільки й яких вогнегасників потрібно та скільки коштуватиме їх щорічне обслуговування.",
    crumbs=[("perezaryadka-vohnehasnykiv/", "Перезарядка вогнегасників"), ("kalkulyator-vohnehasnykiv/", "Калькулятор вогнегасників")],
    body=calc_body, raw_inner=True, schema=[faq_schema(faq_calc)], priority="0.8")

# ================= ПРОЄКТУВАННЯ =================
faq_pr = [
 ("Скільки коштує проєкт протипожежної системи?",
  "Вартість залежить від площі, класу наслідків (СС1, СС2, СС3), призначення об'єкта та видів систем. Ціну уточнюйте за телефоном — назвемо її після короткої розмови про ваш об'єкт."),
 ("Як швидко ви робите проєкт?",
  "Працюємо оперативно: проєкт для об'єкта площею до 100 м² виконуємо за 5 днів. Для більших і складніших об'єктів строк узгоджуємо індивідуально."),
 ("Чи пройде ваш проєкт експертизу?",
  "Так. Проєкти розробляє сертифікований проєктувальник, і вони можуть проходити як державну, так і незалежну (приватну) експертизу."),
 ("Яке обладнання ви закладаєте в проєкт?",
  "Працюємо з українськими та закордонними виробниками, зокрема Тірас (Україна), Polon-Alfa (Польща), Bosch та іншими. Обладнання підбираємо під ваші побажання та бюджет — від економного до преміум-рішення."),
 ("Ви також монтуєте за своїм проєктом?",
  "Так. Ми ведемо об'єкт від проєкту до монтажу, запуску та регулярного технічного обслуговування — один підрядник на весь цикл."),
]
pr_body = f"""
<p>Будь-яка система протипожежного захисту починається з проєкту. У <b>SK Fire Protection</b> проєкти розробляє <b>сертифікований проєктувальник</b>, а ми ведемо об'єкт далі: монтаж, запуск і обслуговування. Виконуємо <b>проєктування протипожежних систем у Львові та по всій Україні</b> для об'єктів усіх класів наслідків.</p>

<div class="facts">
 <div class="fact"><b>СС1 · СС2 · СС3</b><span>об'єкти всіх класів наслідків (відповідальності)</span></div>
 <div class="fact"><b>5 днів</b><span>проєкт для об'єкта площею до 100 м²</span></div>
 <div class="fact"><b>Експертиза</b><span>державна та незалежна (приватна)</span></div>
 <div class="fact"><b>Сертифікат</b><span>проєкти виконує сертифікований проєктувальник</span></div>
</div>

<figure class="fig">{project_sheet()}
<figcaption>Приклад аркуша проєкту: план поверху з розміщенням сповіщувачів, спринклерів, модулів газового пожежогасіння, оповіщувачів і ППКП.</figcaption></figure>

<p><a href="../montazh-ta-obsluhovuvannya/#schema">Подивіться інтерактивну схему</a>: які елементи входять до системи протипожежного захисту будівлі та як вони працюють разом.</p>

<h2>Які проєкти ми виконуємо</h2>
<div class="grid g2" style="margin-bottom:28px">
 <div class="card">{ico('drop')}<h3>Газове пожежогасіння</h3><p>Серверні, архіви, електрощитові, музейні фонди — там, де вода чи порошок пошкодять майно.</p></div>
 <div class="card">{ico('drop')}<h3>Водяне пожежогасіння</h3><p>Спринклерні та дренчерні системи, внутрішній протипожежний водопровід.</p></div>
 <div class="card">{ico('drop')}<h3>Пінне пожежогасіння</h3><p>Склади й виробництва з горючими рідинами, АЗС, паливні господарства.</p></div>
 <div class="card">{ico('bell')}<h3>Пожежна сигналізація</h3><p>Адресні та порогові системи, розміщення сповіщувачів, шлейфи, ППКП.</p></div>
 <div class="card">{ico('bell')}<h3>Оповіщення та евакуація</h3><p>Системи оповіщення про пожежу й управління евакуацією людей.</p></div>
 <div class="card">{ico('shield')}<h3>Відеонагляд та охорона</h3><p>Проєкти систем відеонагляду й охоронної сигналізації, у тому числі разом із пожежними.</p></div>
</div>

<h2>Що ви отримуєте</h2>
<ul class="checks">
 <li>Повний комплект проєктної документації для монтажу та здачі об'єкта</li>
 <li>Специфікації обладнання та матеріалів</li>
 <li>Сертифікати на обладнання, паспорти та інші супровідні документи</li>
 <li>Проєкт, готовий до проходження державної або незалежної експертизи</li>
 <li>Супровід під час експертизи та відповіді на зауваження</li>
</ul>

<h2>Обладнання — під ваші побажання</h2>
<p>Ми не прив'язані до одного бренду. Застосовуємо широкий вибір обладнання як українських, так і закордонних виробників і співпрацюємо, зокрема, з:</p>
<div class="brands"><span>Тірас <small>Україна</small></span><span>Polon-Alfa <small>Польща</small></span><span>Bosch <small>Німеччина</small></span><span>та інші виробники</span></div>
<p>Головне для нас — щоб система була якісною і справді працювала. А рівень рішення обираєте ви:</p>
<div class="grid g3 tiers">
 <div class="card"><h3>Економ</h3><p>Надійне сертифіковане обладнання з оптимальною ціною — система повністю відповідає нормам і працює.</p></div>
 <div class="card feature"><h3>Оптимальний</h3><p>Баланс ціни та можливостей: адресні рішення, зручне обслуговування, запас на розширення.</p></div>
 <div class="card"><h3>Преміум</h3><p>Обладнання провідних світових виробників, максимальна функціональність та інтеграція з іншими системами.</p></div>
</div>

<h2>Як ми проєктуємо</h2>
{route([("phone","Заявка","Розповідаєте про об'єкт — уточнюємо площу, призначення та задачі."),
        ("search","Обстеження","Виїжджаємо на об'єкт або працюємо за вашими планами."),
        ("pencil","Проєкт","Розробляємо проєкт і специфікації під обраний бюджет."),
        ("seal","Експертиза","Супроводжуємо державну чи незалежну експертизу."),
        ("tool","Монтаж і ТО","За бажанням — монтуємо систему та обслуговуємо її.")])}

<div class="callout"><b>Ціни на проєктування уточнюйте за телефоном:</b> <a href="tel:{CO['tel1']}">{CO['tel1_h']}</a>. Назвемо вартість і строк після короткої розмови про ваш об'єкт.</div>

<h2>Поширені запитання</h2>
{faq_html(faq_pr)}
"""
add(slug="proektuvannya/", title="Проєктування протипожежних систем СС1–СС3 у Львові | SK Fire Protection",
    desc="Проєктування пожежної сигналізації, оповіщення, газового, водяного та пінного пожежогасіння, відеонагляду. СС1, СС2, СС3. Сертифікований проєктувальник, експертиза, проєкт до 100 м² за 5 днів.",
    h1="Проєктування протипожежних систем",
    lead="Сертифікований проєктувальник, об'єкти класів наслідків СС1, СС2, СС3, проєкт для об'єкта до 100 м² — за 5 днів. Державна та незалежна експертиза.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем"), ("proektuvannya/", "Проєктування")], body=pr_body,
    schema=[faq_schema(faq_pr), service_schema("Проєктування протипожежних систем", "proektuvannya/",
            "Проєктування систем пожежної сигналізації, оповіщення, газового, водяного та пінного пожежогасіння, відеонагляду й охорони для об'єктів СС1–СС3.")], priority="0.9")

SCHEME_SECTION = f"""<section class="s alt" id="schema"><div class="wrap">
<div class="s-head"><h2>Інтерактивна схема: як працює протипожежний захист будівлі</h2>
<p>Натискайте на помаранчеві маркери — дізнаєтеся, що це за елемент, навіщо він потрібен і де його застосовують.</p></div>
<div class="scheme" data-base="../">
 <div class="scheme-fig">{interactive_building()}</div>
 <aside class="scheme-panel" aria-live="polite">
  <p class="sp-kicker">Як користуватися</p>
  <h3>Оберіть елемент на схемі</h3>
  <p>Кожен помаранчевий маркер — частина системи: сповіщувачі, пульт, оповіщення, спринклери, вогнегасники.</p>
 </aside>
</div>
</div></section>
<script src="../js/scheme.js" defer></script>
"""

# ================= ХАБ: МОНТАЖ І ТО =================
hub_body = f"""
<p>Друге ключове направлення <b>SK Fire Protection</b> — це <b>монтаж і технічне обслуговування систем протипожежного захисту</b> у Львові та області. Ми проходимо з вами весь шлях: обстеження об'єкта, підбір обладнання, монтаж, запуск і регулярне ТО з документами для перевірок ДСНС.</p>
<a class="feature-band" href="../proektuvannya/">
 <span class="fb-kicker">Проєктування</span>
 <span class="fb-title">Проєкти протипожежних систем СС1, СС2, СС3</span>
 <span class="fb-text">Сертифікований проєктувальник · об'єкт до 100 м² — за 5 днів · проходження державної та незалежної експертизи · повний комплект документів</span>
 <span class="fb-btn">Про проєктування →</span>
</a>
<p><a class="btn btn-line" href="#schema">Інтерактивна схема: як працює захист будівлі ↓</a></p>
<div class="grid g2" style="margin:26px 0">
 <div class="card">{ico('doc')}<h3>Проєктування</h3><p>Газове, водяне, пінне пожежогасіння, сигналізація, оповіщення, відеонагляд, охорона. СС1–СС3.</p><a class="more" href="../proektuvannya/">Детальніше</a></div>
 <div class="card">{ico('bell')}<h3>Пожежна сигналізація та оповіщення</h3><p>Сповіщувачі, приймально-контрольні прилади, системи оповіщення й управління евакуацією.</p><a class="more" href="../montazh-pozhezhnoyi-syhnalizatsiyi/">Детальніше</a></div>
 <div class="card">{ico('drop')}<h3>Автоматичне пожежогасіння</h3><p>Водяні (спринклерні), пінні, газові, порошкові та аерозольні установки, протидимний захист.</p><a class="more" href="../systemy-pozhezhogasinnya/">Детальніше</a></div>
 <div class="card">{ico('tool')}<h3>Технічне обслуговування систем</h3><p>Договір на ТО, планові перевірки, ремонт і документи для інспекторів.</p><a class="more" href="../obsluhovuvannya-system/">Детальніше</a></div>
 <div class="card">{ico('shield')}<h3>Вогнезахист конструкцій</h3><p>Обробка дерев'яних і металевих конструкцій: просочування, фарбування, облицювання.</p><a class="more" href="../vohnezakhyst/">Детальніше</a></div>
 <div class="card">{ico('bolt')}<h3>Блискавкозахист і відеонагляд</h3><p>Блискавкозахист, відеонагляд, охоронна сигналізація, продаж протипожежного обладнання.</p><a class="more" href="../dodatkovi-posluhy/">Детальніше</a></div>
</div>
<h2>Як ми працюємо</h2>
{route([("search","Обстеження","Виїжджаємо на об'єкт, з'ясовуємо вимоги до захисту."),
        ("pencil","Проєкт","Розробляємо проєкт і підбираємо обладнання під бюджет."),
        ("tool","Монтаж і запуск","Монтуємо, налагоджуємо, випробовуємо та здаємо систему."),
        ("bell","Регулярне ТО","Обслуговуємо за договором і ведемо документацію.")])}
<p>Окремий менеджер з обслуговування: <a href="tel:{CO['tel2']}">{CO['tel2_h']}</a></p>
"""
add(slug="montazh-ta-obsluhovuvannya/", title="Монтаж і обслуговування протипожежних систем у Львові | SK Fire Protection",
    desc="Монтаж і технічне обслуговування пожежної сигналізації, систем пожежогасіння, оповіщення та протидимного захисту у Львові. Вогнезахист. Ліцензія ДСНС.",
    h1="Монтаж і технічне обслуговування протипожежних систем",
    lead="Пожежна сигналізація, пожежогасіння, оповіщення, протидимний захист і вогнезахист — від проєкту до регулярного ТО.",
    crumbs=[("montazh-ta-obsluhovuvannya/", "Монтаж і ТО систем")], body=hub_body, post=SCHEME_SECTION,
    schema=[service_schema("Монтаж і технічне обслуговування протипожежних систем", "montazh-ta-obsluhovuvannya/",
            "Монтаж і ТО систем пожежної сигналізації, пожежогасіння та протидимного захисту у Львові.")], priority="0.9")

# ================= ПРО КОМПАНІЮ =================
about_body = f"""
<p><b>{CO['legal']}</b> (бренд <b>SK Fire Protection</b>) понад 10 років працює у сфері пожежної безпеки у Львові та Львівській області. Наш девіз — «Живи безпечно»: ми робимо так, щоб на ваших об'єктах усе спрацювало, коли це справді потрібно.</p>

<h2>Ліцензія ДСНС</h2>
<div class="lic">
 <a href="../img/licenziya-dsns.webp" target="_blank" rel="noopener"><img src="../img/licenziya-dsns.webp" alt="Лист ДСНС України про наявність ліцензії у ТОВ «СК Пожежний захист»" width="900" height="1164" loading="lazy"></a>
 <div>
  <p>Згідно з ліцензійним реєстром ДСНС України, {CO['legal']} (код ЄДРПОУ {CO['edrpou']}) має ліцензію на провадження господарської діяльності з надання послуг і виконання робіт протипожежного призначення, а саме:</p>
  <ul class="checks">
   <li>монтаж і технічне обслуговування систем пожежогасіння (водяних, пінних, газових, порошкових, аерозольних);</li>
   <li>монтаж і технічне обслуговування систем пожежної сигналізації, оповіщення про пожежу та управління евакуацією людей, устатковання для передачі тривожних сповіщень;</li>
   <li>монтаж і технічне обслуговування систем протидимного захисту;</li>
   <li>технічне обслуговування первинних засобів пожежогасіння (вогнегасників);</li>
   <li>вогнезахист (просочування, фарбування, штукатурення, обмотування, облицювання, заповнення);</li>
   <li>оцінка (експертиза) протипожежного стану новоутворених підприємств та об'єктів нерухомості.</li>
  </ul>
 </div>
</div>

<h2>Реквізити</h2>
<p>{CO['legal']}<br>Код ЄДРПОУ: {CO['edrpou']}<br>Адреса: м. {CO['city']}, {CO['street']}</p>
"""
add(slug="pro-kompaniyu/", title="Про компанію ТОВ «СК Пожежний захист» — ліцензія ДСНС | SK Fire Protection",
    desc="ТОВ «СК Пожежний захист» (SK Fire Protection) — понад 10 років у пожежній безпеці у Львові. Ліцензія ДСНС на монтаж і обслуговування протипожежних систем.",
    h1="Про компанію",
    lead="ТОВ «СК Пожежний захист» — понад 10 років пожежної безпеки у Львові. Живи безпечно.",
    crumbs=[("pro-kompaniyu/", "Про компанію")], body=about_body, priority="0.6")

# ================= КОНТАКТИ =================
q = CO["map_q"]
cont_body = f"""
<section class="s"><div class="wrap contact-grid">
 <div>
  <ul class="contact-list">
   <li><span class="lbl">Телефон</span><a href="tel:{CO['tel1']}">{CO['tel1_h']}</a></li>
   <li><span class="lbl">Менеджер з обслуговування</span><a href="tel:{CO['tel2']}">{CO['tel2_h']}</a></li>
   <li><span class="lbl">Електронна пошта</span><a href="mailto:{CO['email']}">{CO['email']}</a></li>
   <li><span class="lbl">Адреса</span><strong>м. {CO['city']}, {CO['street']}</strong><br><span style="color:var(--muted)">Ми навпроти будинку № 75 по вул. Китайській</span></li>
   <li><span class="lbl">Перезарядка вогнегасників</span>Привозьте самі або замовте доставку — заберемо й привеземо.</li>
  </ul>
  <p style="margin-top:22px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-red" href="tel:{CO['tel1']}">Зателефонувати</a>
  <a class="btn btn-line" href="{CO['map_link']}" target="_blank" rel="noopener">Маршрут у Google Картах</a></p>
 </div>
 <iframe class="map" title="SK Fire Protection на карті: Львів, вул. Китайська, 14 (вхід навпроти буд. 75)" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
  src="https://maps.google.com/maps?q={quote_plus(q)}&amp;z=17&amp;output=embed"></iframe>
</div></section>
"""
add(slug="kontakty/", title="Контакти SK Fire Protection — Львів, вул. Китайська, 14",
    desc="Контакти ТОВ «СК Пожежний захист»: м. Львів, вул. Китайська, 14 (вхід навпроти буд. 75). Тел. +38 (067) 671-46-30, +38 (098) 833-29-93, sk@skfp.com.ua.",
    h1="Контакти", lead="Телефонуйте — проконсультуємо, порахуємо вартість і домовимося про зручний час.",
    crumbs=[("kontakty/", "Контакти")], body=cont_body, raw_inner=True, priority="0.7")

# ---------------- збірка ----------------
for p in PAGES:
    depth = p["slug"].count("/")
    html = head(p, depth)
    if p.get("raw"):
        html += p["body"]
    else:
        html += page_hero(p, depth, p["h1"], p["lead"])
        if p.get("raw_inner"):
            html += p["body"]
        else:
            html += f'<section class="s"><div class="wrap layout"><article class="prose">{p["body"]}</article>{side(depth, p["slug"])}</div></section>'
            html += p.get("post", "")
    html += (lead_band(depth) if p.get("leadform") else band(depth)) + foot(depth, p.get("leadform"))
    d = os.path.join(OUT, p["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)

# 404 (кореневі шляхи, бо віддається з будь-якої глибини)
p404 = dict(slug="404.html", title="Сторінку не знайдено | SK Fire Protection", desc="Сторінку не знайдено.", noindex=True)
h = head(p404, 0).replace('href="css/', 'href="/css/').replace('src="img/', 'src="/img/').replace('href="img/', 'href="/img/').replace('href="favicon', 'href="/favicon')
h = h.replace('href="./"', 'href="/"')
for s, _ in NAV[1:]: h = h.replace(f'href="{s}"', f'href="/{s}"')
f = foot(0).replace('src="img/', 'src="/img/')
for s, _ in SERVICES + NAV[1:]: f = f.replace(f'href="{s}', f'href="/{s}')
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(h + f"""<section class="s"><div class="wrap" style="text-align:center">
<h1>Сторінку не знайдено</h1><p>Можливо, її перенесли. Перейдіть на <a href="/">головну</a> або зателефонуйте: <a href="tel:{CO['tel1']}">{CO['tel1_h']}</a>.</p></div></section>""" + f)

# sitemap + robots
urls = "".join(f"<url><loc>{DOMAIN}/{p['slug']}</loc><lastmod>{TODAY}</lastmod><priority>{p.get('priority','0.5')}</priority></url>\n" for p in PAGES)
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
print("ok", len(PAGES), "pages")
