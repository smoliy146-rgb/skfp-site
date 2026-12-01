"""Схематичні ілюстрації SK Fire Protection (вбудовані SVG у фірмовому стилі)."""

O = "#FF5A1F"; G = "#1A1C21"; L = "#9AA0AB"; W = "#FFFFFF"

def _grid(w, h, step=24):
    return (f'<defs><pattern id="gr{w}{h}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="1" cy="1" r="1" fill="#3A3E48"/></pattern></defs>'
            f'<rect width="{w}" height="{h}" rx="18" fill="{G}"/><rect width="{w}" height="{h}" rx="18" fill="url(#gr{w}{h})"/>')

def _label(x, y, title, sub="", anchor="start"):
    t = f'<text x="{x}" y="{y}" fill="{W}" font-size="15" font-weight="700" text-anchor="{anchor}">{title}</text>'
    if sub:
        t += f'<text x="{x}" y="{y+19}" fill="{L}" font-size="12.5" text-anchor="{anchor}">{sub}</text>'
    return t

def callout(px, py, ex, ey, fx, title, sub=""):
    """Точка (px,py) → злам (ex,ey) → горизонталь до fx. Заголовок над лінією, підпис під нею."""
    anchor = "start" if fx < ex else "end"
    t = (f'<circle cx="{px}" cy="{py}" r="4" fill="{O}"/>'
         f'<polyline points="{px},{py} {ex},{ey} {fx},{ey}" fill="none" stroke="{O}" stroke-width="1.6"/>'
         f'<text x="{fx}" y="{ey-8}" fill="{W}" font-size="15" font-weight="700" text-anchor="{anchor}">{title}</text>')
    if sub:
        t += f'<text x="{fx}" y="{ey+18}" fill="{L}" font-size="12.5" text-anchor="{anchor}">{sub}</text>'
    return t

def _leader(x1, y1, x2, y2, x3):
    return (f'<circle cx="{x1}" cy="{y1}" r="4" fill="{O}"/>'
            f'<polyline points="{x1},{y1} {x2},{y2} {x3},{y2}" fill="none" stroke="{O}" stroke-width="1.6"/>')

# ---------- 1. Креслення вогнегасника з виносками ----------
def extinguisher_diagram():
    w, h = 720, 460
    ext = f'''<g fill="none" stroke="{W}" stroke-width="3" stroke-linejoin="round">
  <rect x="190" y="150" width="96" height="250" rx="34"/>
  <rect x="222" y="126" width="32" height="24"/>
  <rect x="204" y="104" width="68" height="22" rx="3"/>
  <polyline points="196,92 284,66 288,76 204,102"/>
  <path d="M272 112 C330 112 336 150 332 200 L330 300"/>
  <rect x="322" y="300" width="16" height="34" rx="3"/>
  <circle cx="186" cy="112" r="13"/>
  <rect x="180" y="400" width="116" height="10" rx="3"/>
</g>
<line x1="186" y1="112" x2="192" y2="104" stroke="{O}" stroke-width="2.5"/>
<circle cx="164" cy="104" r="7" fill="none" stroke="{O}" stroke-width="2.5"/>
<rect x="208" y="216" width="60" height="96" rx="4" fill="{O}" opacity=".95"/>
<g stroke="{G}" stroke-width="3"><line x1="218" y1="236" x2="258" y2="236"/><line x1="218" y1="252" x2="250" y2="252"/><line x1="218" y1="268" x2="254" y2="268"/></g>
<path d="M196 330 Q238 342 280 330 L280 392 Q238 402 196 392 Z" fill="{W}" opacity=".12"/>'''
    dx = 75
    labels = (
        callout(186+dx, 112, 150, 60, 30, "Манометр", "контроль тиску") +
        callout(164+dx, 104, 140, 140, 30, "Чека та пломба", "заміна після ТО") +
        callout(196+dx, 280, 150, 250, 30, "Маркування", "дата ТО") +
        callout(238+dx, 372, 150, 370, 30, "Заряд", "порошок або CO₂") +
        callout(250+dx, 86, 440, 50, 700, "Запірно-пусковий пристрій", "огляд, ущільнювачі, пломба") +
        callout(334+dx, 210, 440, 160, 700, "Шланг і розпилювач", "прохідність і цілісність") +
        callout(286+dx, 270, 440, 270, 700, "Корпус", "огляд на корозію та вм'ятини") +
        callout(338+dx, 318, 440, 370, 700, "Насадка", "чистота й надійне кріплення")
    )
    ext = f'<g transform="translate({dx} 0)">{ext}</g>'
    return (f'<svg class="illus" viewBox="0 0 {w} {h}" role="img" aria-labelledby="ex-t">'
            f'<title id="ex-t">Схема вогнегасника: що перевіряємо під час технічного обслуговування</title>'
            f'{_grid(w, h)}<g font-family="Montserrat,system-ui,sans-serif">{ext}{labels}</g></svg>')

# ---------- 2. Розріз будівлі з протипожежними системами ----------
def building_diagram():
    w, h = 900, 470
    s = []
    # будівля
    s.append(f'<g fill="none" stroke="{L}" stroke-width="2.5"><rect x="60" y="70" width="640" height="340"/>'
             f'<line x1="60" y1="240" x2="700" y2="240"/><line x1="380" y1="70" x2="380" y2="410"/></g>')
    s.append(f'<polyline points="60,70 380,30 700,70" fill="none" stroke="{L}" stroke-width="2.5"/>')
    # трубопровід спринклерів (верхній поверх ліворуч) і зрошувачі
    s.append(f'<line x1="70" y1="88" x2="370" y2="88" stroke="{O}" stroke-width="5"/>'
             f'<line x1="70" y1="88" x2="70" y2="400" stroke="{O}" stroke-width="5"/>')
    for x in (130, 210, 290):
        s.append(f'<g fill="{W}"><rect x="{x-4}" y="88" width="8" height="10"/><polygon points="{x-13},104 {x+13},104 {x+8},98 {x-8},98"/></g>'
                 f'<g stroke="#4FA3FF" stroke-width="2" stroke-dasharray="3 5" opacity=".9">'
                 f'<line x1="{x}" y1="110" x2="{x-26}" y2="170"/><line x1="{x}" y1="110" x2="{x}" y2="176"/><line x1="{x}" y1="110" x2="{x+26}" y2="170"/></g>')
    # димові сповіщувачі
    for x, y in ((470, 70), (620, 70), (160, 240), (300, 240), (560, 240)):
        s.append(f'<path d="M{x-16} {y} A16 10 0 0 0 {x+16} {y} Z" fill="{W}"/>'
                 f'<circle cx="{x}" cy="{y+6}" r="2.5" fill="{O}"/>'
                 f'<path d="M{x-22} {y+20} Q{x} {y+32} {x+22} {y+20}" fill="none" stroke="{W}" stroke-width="1.5" opacity=".45"/>')
    # кабельна лінія сигналізації
    s.append(f'<polyline points="470,82 470,100 680,100 680,320" fill="none" stroke="{W}" stroke-width="1.6" stroke-dasharray="6 5" opacity=".6"/>'
             f'<polyline points="160,252 160,262 690,262" fill="none" stroke="{W}" stroke-width="1.6" stroke-dasharray="6 5" opacity=".6"/>')
    # ППКП
    s.append(f'<rect x="640" y="320" width="50" height="66" rx="4" fill="{W}"/>'
             f'<rect x="648" y="330" width="34" height="14" rx="2" fill="{G}"/><circle cx="655" cy="356" r="3" fill="{O}"/>'
             f'<circle cx="665" cy="356" r="3" fill="#3DDC84"/><rect x="650" y="366" width="30" height="4" rx="2" fill="{L}"/>')
    # ручний сповіщувач
    s.append(f'<rect x="430" y="330" width="26" height="26" rx="3" fill="{O}"/><rect x="437" y="337" width="12" height="12" rx="2" fill="{W}"/>')
    # оповіщувач (сирена)
    s.append(f'<rect x="510" y="280" width="34" height="20" rx="3" fill="{W}"/><path d="M548 284 Q556 290 548 296 M554 280 Q566 290 554 300" fill="none" stroke="{O}" stroke-width="2"/>')
    # табло ВИХІД
    s.append(f'<rect x="300" y="270" width="60" height="22" rx="3" fill="#2BB673"/>'
             f'<text x="330" y="286" fill="{W}" font-size="11" font-weight="800" text-anchor="middle">ВИХІД</text>')
    # підписи
    s.append(callout(210, 98, 230, 46, 60, "Спринклерне пожежогасіння"))
    s.append(callout(620, 76, 720, 46, 880, "Димові сповіщувачі"))
    s.append(callout(690, 360, 720, 360, 880, "ППКП", "пульт сигналізації"))
    s.append(callout(443, 356, 420, 448, 200, "Ручний сповіщувач"))
    s.append(callout(544, 290, 720, 250, 880, "Оповіщення", "сирена й світлові табло"))
    s.append(f'<text x="80" y="232" fill="{L}" font-size="12">Склад / виробництво</text>'
             f'<text x="400" y="232" fill="{L}" font-size="12">Офіс</text>'
             f'<text x="80" y="400" fill="{L}" font-size="12">Торговий зал</text>')
    return (f'<svg class="illus" viewBox="0 0 {w} {h}" role="img" aria-labelledby="bd-t">'
            f'<title id="bd-t">Схема: протипожежні системи в будівлі — сигналізація, пожежогасіння, оповіщення</title>'
            f'{_grid(w, h)}<g font-family="Montserrat,system-ui,sans-serif">{"".join(s)}</g></svg>')

# ---------- 3. Маршрут етапів (без цифр, з лінією й стрілками) ----------
ROUTE_ICONS = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "truck": '<path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
 "tool": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M9 15l2 2 4-4"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 "open": '<path d="M12 2v6"/><path d="M5 8h14l-1 14H6z"/><path d="M9 12h6"/>',
 "fill": '<path d="M12 2.7l5.7 5.7a8 8 0 1 1-11.3 0z"/>',
 "gauge": '<circle cx="12" cy="13" r="8"/><path d="M12 13l4-4"/><path d="M12 3v2"/>',
 "seal": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
 "pencil": '<path d="M3 21h4L20 8l-4-4L3 17z"/>',
 "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
}
def route(steps):
    """steps: [(icon, title, text)]. HTML-блок: вузли, з'єднані лінією зі стрілками."""
    items = []
    for i, (ic, t, d) in enumerate(steps):
        items.append(f'<li class="rt-step"><span class="rt-node"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                     f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ROUTE_ICONS[ic]}</svg></span>'
                     f'<h3>{t}</h3><p>{d}</p></li>')
    return f'<ol class="route" style="--n:{len(steps)}">{"".join(items)}</ol>'

# ---------- 4. Аркуш проєкту (план поверху з умовними позначеннями) ----------
def project_sheet():
    w, h = 900, 520
    s = [f'<rect x="20" y="20" width="860" height="480" rx="6" fill="none" stroke="{L}" stroke-width="1.5"/>']
    # стіни плану
    s.append(f'<g fill="none" stroke="{W}" stroke-width="5">'
             f'<rect x="60" y="60" width="560" height="330"/>'
             f'<line x1="300" y1="60" x2="300" y2="250"/><line x1="60" y1="250" x2="230" y2="250"/>'
             f'<line x1="300" y1="250" x2="470" y2="250"/><line x1="470" y1="60" x2="470" y2="250"/></g>'
             f'<g stroke="{G}" stroke-width="7"><line x1="250" y1="250" x2="285" y2="250"/><line x1="485" y1="250" x2="530" y2="250"/><line x1="320" y1="390" x2="370" y2="390"/></g>')
    # кімнати
    for x, y, t in ((80, 85, "Склад"), (320, 85, "Офіс"), (490, 85, "Серверна"), (80, 275, "Торговий зал")):
        s.append(f'<text x="{x}" y="{y}" fill="{L}" font-size="12">{t}</text>')
    # димові сповіщувачі (коло з точкою)
    for x, y in ((140, 140), (230, 140), (140, 210), (230, 210), (385, 150), (160, 320), (300, 320), (440, 320), (560, 320)):
        s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{O}" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="2.5" fill="{O}"/>')
    # спринклери (хрестик у колі) у складі
    for x, y in ((110, 110), (185, 110), (260, 110), (110, 175), (185, 175), (260, 175)):
        s.append(f'<g stroke="#4FA3FF" stroke-width="2"><circle cx="{x}" cy="{y}" r="6" fill="none"/><line x1="{x-6}" y1="{y}" x2="{x+6}" y2="{y}"/><line x1="{x}" y1="{y-6}" x2="{x}" y2="{y+6}"/></g>')
    s.append(f'<polyline points="85,110 85,175 270,175" fill="none" stroke="#4FA3FF" stroke-width="1.5" opacity=".7"/>')
    # газове пожежогасіння в серверній (модулі)
    for x in (510, 560):
        s.append(f'<rect x="{x}" y="170" width="22" height="50" rx="8" fill="none" stroke="#B48CFF" stroke-width="2.5"/>')
    # ручні сповіщувачі (квадрат)
    for x, y in ((80, 370), (600, 370), (320, 235)):
        s.append(f'<rect x="{x-8}" y="{y-8}" width="16" height="16" fill="{O}"/>')
    # оповіщувачі (трикутник-гучномовець)
    for x, y in ((420, 270), (90, 300)):
        s.append(f'<polygon points="{x},{y} {x+16},{y-9} {x+16},{y+9}" fill="none" stroke="{W}" stroke-width="2"/>')
    # ППКП
    s.append(f'<rect x="580" y="275" width="26" height="34" fill="{W}"/><text x="593" y="297" fill="{G}" font-size="9" font-weight="800" text-anchor="middle">ППКП</text>')
    # шлейф
    s.append(f'<polyline points="140,140 230,140 230,210 140,210 140,240 385,240 385,150 470,240 593,240 593,275" fill="none" stroke="{O}" stroke-width="1.2" stroke-dasharray="5 4" opacity=".7"/>')
    # легенда
    lx = 655
    s.append(f'<text x="{lx}" y="78" fill="{W}" font-size="15" font-weight="800">Умовні позначення</text>')
    rows = [
        (f'<circle cx="{lx+9}" cy="Y" r="8" fill="none" stroke="{O}" stroke-width="2.5"/><circle cx="{lx+9}" cy="Y" r="2.5" fill="{O}"/>', "Димовий сповіщувач"),
        (f'<rect x="{lx+1}" y="Y8" width="16" height="16" fill="{O}"/>', "Ручний сповіщувач"),
        (f'<g stroke="#4FA3FF" stroke-width="2"><circle cx="{lx+9}" cy="Y" r="7" fill="none"/><line x1="{lx+2}" y1="Y" x2="{lx+16}" y2="Y"/></g>', "Спринклерний зрошувач"),
        (f'<rect x="{lx+3}" y="Y12" width="12" height="24" rx="5" fill="none" stroke="#B48CFF" stroke-width="2.5"/>', "Модуль газового гасіння"),
        (f'<polygon points="{lx+1},Y {lx+17},Y9 {lx+17},Y-9" fill="none" stroke="{W}" stroke-width="2"/>', "Оповіщувач"),
        (f'<rect x="{lx+2}" y="Y12" width="14" height="24" fill="{W}"/>', "ППКП"),
    ]
    for i, (sym, t) in enumerate(rows):
        y = 112 + i * 38
        sym = sym.replace("Y8", str(y - 8)).replace("Y12", str(y - 12)).replace("Y9", str(y - 9)).replace("Y-9", str(y + 9)).replace("Y", str(y))
        s.append(sym + f'<text x="{lx+30}" y="{y+5}" fill="{L}" font-size="13">{t}</text>')
    # штамп
    s.append(f'<g><rect x="560" y="420" width="320" height="80" fill="none" stroke="{L}" stroke-width="1.5"/>'
             f'<line x1="560" y1="446" x2="880" y2="446" stroke="{L}"/><line x1="760" y1="420" x2="760" y2="500" stroke="{L}"/>'
             f'<text x="572" y="438" fill="{W}" font-size="12" font-weight="800">SK FIRE PROTECTION</text>'
             f'<text x="772" y="438" fill="{O}" font-size="12" font-weight="800">СС1 · СС2 · СС3</text>'
             f'<text x="572" y="468" fill="{L}" font-size="11.5">Проєкт системи протипожежного</text>'
             f'<text x="572" y="484" fill="{L}" font-size="11.5">захисту. План поверху</text>'
             f'<text x="772" y="468" fill="{L}" font-size="11.5">Аркуш 1</text>'
             f'<text x="772" y="484" fill="{L}" font-size="11.5">Стадія: Р</text></g>')
    s.append(f'<text x="60" y="425" fill="{L}" font-size="12">Схема має ілюстративний характер</text>')
    return (f'<svg class="illus" viewBox="0 0 {w} {h}" role="img" aria-labelledby="ps-t">'
            f'<title id="ps-t">Приклад аркуша проєкту протипожежного захисту: план поверху з сповіщувачами, спринклерами, газовим пожежогасінням та ППКП</title>'
            f'{_grid(w, h)}<g font-family="Montserrat,system-ui,sans-serif">{"".join(s)}</g></svg>')

# ---------- 5. Інтерактивна схема будівлі ----------
SCHEME_ITEMS = [
    # key, назва, маркер (x, y)
    ("sprinkler", "Спринклерні зрошувачі", 250, 150),
    ("smoke",     "Димові сповіщувачі",    650, 96),
    ("cable",     "Шлейфи сигналізації",   430, 262),
    ("ppkp",      "ППКП — пульт сигналізації", 615, 352),
    ("manual",    "Ручний пожежний сповіщувач", 443, 314),
    ("siren",     "Оповіщувачі",            574, 290),
    ("exit",      "Табло «Вихід»",          330, 312),
    ("ext",       "Вогнегасники",           158, 318),
]

def interactive_building():
    w, h = 760, 440
    s = []
    def grp(k, inner):
        return f'<g class="hs-el" data-k="{k}">{inner}</g>'
    s.append(f'<g fill="none" stroke="{L}" stroke-width="2.5"><rect x="60" y="70" width="640" height="340"/>'
             f'<line x1="60" y1="240" x2="700" y2="240"/><line x1="380" y1="70" x2="380" y2="410"/></g>'
             f'<polyline points="60,70 380,30 700,70" fill="none" stroke="{L}" stroke-width="2.5"/>')
    sp = (f'<line x1="70" y1="88" x2="370" y2="88" stroke="{O}" stroke-width="5"/>'
          f'<line x1="70" y1="88" x2="70" y2="400" stroke="{O}" stroke-width="5"/>')
    for x in (130, 210, 290):
        sp += (f'<g fill="{W}"><rect x="{x-4}" y="88" width="8" height="10"/><polygon points="{x-13},104 {x+13},104 {x+8},98 {x-8},98"/></g>'
               f'<g stroke="#4FA3FF" stroke-width="2" stroke-dasharray="3 5" opacity=".9">'
               f'<line x1="{x}" y1="110" x2="{x-26}" y2="170"/><line x1="{x}" y1="110" x2="{x}" y2="176"/><line x1="{x}" y1="110" x2="{x+26}" y2="170"/></g>')
    s.append(grp("sprinkler", sp))
    sm = ""
    for x, y in ((470, 70), (620, 70), (160, 240), (300, 240), (560, 240)):
        sm += (f'<path d="M{x-16} {y} A16 10 0 0 0 {x+16} {y} Z" fill="{W}"/>'
               f'<circle cx="{x}" cy="{y+6}" r="2.5" fill="{O}"/>'
               f'<path d="M{x-22} {y+20} Q{x} {y+32} {x+22} {y+20}" fill="none" stroke="{W}" stroke-width="1.5" opacity=".45"/>')
    s.append(grp("smoke", sm))
    s.append(grp("cable", f'<polyline points="470,82 470,100 680,100 680,320" fill="none" stroke="{W}" stroke-width="1.8" stroke-dasharray="6 5" opacity=".65"/>'
                          f'<polyline points="160,252 160,262 690,262 690,320" fill="none" stroke="{W}" stroke-width="1.8" stroke-dasharray="6 5" opacity=".65"/>'))
    s.append(grp("ppkp", f'<rect x="640" y="320" width="50" height="66" rx="4" fill="{W}"/>'
                         f'<rect x="648" y="330" width="34" height="14" rx="2" fill="{G}"/><circle cx="655" cy="356" r="3" fill="{O}"/>'
                         f'<circle cx="665" cy="356" r="3" fill="#3DDC84"/><rect x="650" y="366" width="30" height="4" rx="2" fill="{L}"/>'))
    s.append(grp("manual", f'<rect x="430" y="330" width="26" height="26" rx="3" fill="{O}"/><rect x="437" y="337" width="12" height="12" rx="2" fill="{W}"/>'))
    s.append(grp("siren", f'<rect x="510" y="280" width="34" height="20" rx="3" fill="{W}"/><path d="M548 284 Q556 290 548 296 M554 280 Q566 290 554 300" fill="none" stroke="{O}" stroke-width="2"/>'))
    s.append(grp("exit", f'<rect x="300" y="270" width="60" height="22" rx="3" fill="#2BB673"/>'
                         f'<text x="330" y="286" fill="{W}" font-size="11" font-weight="800" text-anchor="middle">ВИХІД</text>'))
    s.append(grp("ext", f'<rect x="114" y="330" width="22" height="52" rx="9" fill="#E5262A"/><rect x="119" y="322" width="12" height="9" fill="{W}"/>'
                        f'<path d="M131 325 Q146 326 144 348" fill="none" stroke="{W}" stroke-width="2.5"/><rect x="118" y="348" width="14" height="14" rx="2" fill="{W}" opacity=".85"/>'))
    s.append(f'<text x="80" y="232" fill="{L}" font-size="12">Склад / виробництво</text>'
             f'<text x="400" y="232" fill="{L}" font-size="12">Офіс</text>'
             f'<text x="200" y="400" fill="{L}" font-size="12">Торговий зал</text>')
    dots = "".join(
        f'<g class="hs-dot" data-k="{k}" tabindex="0" role="button" aria-label="{n}" transform="translate({x} {y})">'
        f'<g class="hs-in"><circle class="hs-hit" r="24" fill="transparent"/><circle class="hs-pulse" r="16"/><circle class="hs-core" r="11"/>'
        f'<path class="hs-plus" d="M-5 0H5M0 -5V5" stroke-width="2.6" stroke-linecap="round"/></g></g>'
        for k, n, x, y in SCHEME_ITEMS)
    return (f'<svg class="illus scheme-svg" viewBox="0 0 {w} {h}" role="group" aria-label="Інтерактивна схема протипожежних систем у будівлі">'
            f'{_grid(w, h)}<g font-family="Montserrat,system-ui,sans-serif">{"".join(s)}{dots}</g></svg>')
