"""Генерує новий логотип SK Fire Protection у SVG (текст переведено в криві)."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

GRAPH = "#1A1C21"
ORANGE = "#FF5A1F"
F = {w: TTFont(f"fonts/Montserrat-{w}.ttf") for w in (600, 800, 900)}

def text_path(txt, w, size, x, y, track=0.0):
    """Повертає (svg path d, ширина) для тексту, базова лінія y."""
    f = F[w]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; hmtx = f["hmtx"]; d = []; cx = 0.0
    kern = {}
    for i, ch in enumerate(txt):
        g = cmap.get(ord(ch))
        if g is None: continue
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x + cx, y))
        gs[g].draw(tp)
        d.append(pen.getCommands())
        cx += hmtx[g][0] * s + (track * size if i < len(txt) - 1 else 0)
    return " ".join(d), cx

def width(txt, w, size, track=0.0):
    return text_path(txt, w, size, 0, 0, track)[1]

import math
GVB = "178 166 504 744"   # область малювання спринклера (координати еталонного малюнка)

def glyph_body(fg="#fff", bulb=None, uid="s"):
    """Спринклер один в один за еталоном: віяловий дефлектор, рама-арка, колба, гайка, різьба."""
    bulb = bulb or ORANGE
    L_ARM = "M330 272 L360 272 L360 330 Q290 362 282 432 L282 652 L322 657 L322 738 L238 702 L238 432 Q240 330 330 272 Z"
    R_ARM = "M530 272 L500 272 L500 330 Q570 362 578 432 L578 652 L538 657 L538 738 L622 702 L622 432 Q620 330 530 272 Z"
    def thread(dy):
        return (f'<polygon points="305,{775+dy} 555,{757+dy} 567,{768+dy} 555,{780+dy} '
                f'305,{798+dy} 297,{786+dy}"/>')
    return f'''<defs>
  <mask id="{uid}d" maskUnits="userSpaceOnUse" x="150" y="150" width="560" height="140">
    <polygon points="245,180 615,180 672,222 672,252 188,252 188,222" fill="#fff"/>
    <polygon points="298,176 312,176 281,252 244,252" fill="#000"/>
    <polygon points="380,176 393,176 387,252 356,252" fill="#000"/>
    <polygon points="480,176 467,176 473,252 504,252" fill="#000"/>
    <polygon points="562,176 548,176 579,252 616,252" fill="#000"/>
  </mask>
  <mask id="{uid}b" maskUnits="userSpaceOnUse" x="360" y="340" width="140" height="310">
    <path d="M380 404 A49 49 0 0 1 478 404 L478 604 L452 633 L406 633 L380 604 Z" fill="#fff"/>
    <path d="M398 404 A31 31 0 0 1 460 404 L460 600 L442 615 L416 615 L398 600 Z" fill="#000"/>
    <path d="M415 430 L478 430 L478 640 L430 640 L430 615 Q415 610 415 596 Z" fill="#fff"/>
  </mask>
</defs>
<rect x="180" y="170" width="500" height="90" fill="{fg}" mask="url(#{uid}d)"/>
<g fill="{fg}">
  <path d="{L_ARM}"/><path d="{R_ARM}"/>
  <rect x="385" y="272" width="90" height="63"/>
  <polygon points="360,653 500,653 518,671 518,720 500,738 360,738 342,720 342,671"/>
  {thread(0)}{thread(50)}{thread(98)}
</g>
<rect x="370" y="345" width="120" height="300" fill="{bulb}" mask="url(#{uid}b)"/>'''

def glyph(fg="#fff", bulb=None, uid="s"):
    return glyph_body(fg, bulb, uid)

def glyph_svg(fg="#fff", bulb=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{GVB}">{glyph_body(fg, bulb)}</svg>'

def ext_glyph(fg="#fff", accent=None):
    """Вогнегасник у стилі значка-спринклера: строгі білі форми + один акцент. Область 0..100 x 0..106."""
    accent = accent or ORANGE
    return f'''<g>
  <g fill="{fg}">
    <polygon points="33,19.5 63,9 65,14 35,24.5"/>
    <rect x="37" y="21" width="24" height="9" rx="1.5"/>
    <rect x="43.5" y="30" width="11" height="7"/>
    <rect x="31" y="99" width="36" height="5" rx="1.5"/>
    <rect x="74" y="66" width="8" height="13" rx="1.5"/>
  </g>
  <rect x="33" y="38" width="32" height="59" rx="11" fill="none" stroke="{fg}" stroke-width="6"/>
  <rect x="40" y="56" width="18" height="24" rx="2" fill="{accent}"/>
  <path d="M61 26 C79 26 80 38 78 50 L78 66" fill="none" stroke="{fg}" stroke-width="5" stroke-linecap="square"/>
  <circle cx="30" cy="27" r="4.2" fill="none" stroke="{accent}" stroke-width="3"/>
</g>'''

def icon(x, y, s, badge=None, fg="#fff", radius=12, pad=True, bulb=None):
    """Значок: спринклер на графітовій плашці. s — розмір."""
    badge = GRAPH if badge is None else badge
    k = s / 100
    plate = f'<rect width="100" height="100" rx="{radius}" fill="{badge}"/>' if badge != "none" else ""
    h = 84 if pad else 100
    w = h * 504 / 744
    inner = f'<svg x="{(100-w)/2:.2f}" y="{(100-h)/2:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{GVB}">{glyph_body(fg, bulb)}</svg>'
    return f'<g transform="translate({x} {y}) scale({k})">{plate}{inner}</g>'

def wordmark(x, top, h, ink, accent, slogan=False):
    """SK FIRE / PROTECTION, вирівняні по ширині. h — висота блоку без слогану."""
    s1 = h * 0.62                    # кегль SK FIRE
    cap = 0.70                       # висота великих літер / кегль (Montserrat ~0.70)
    d1, w1 = text_path("SK FIRE", 900, s1, x, top + s1 * cap, track=0.0)
    # PROTECTION підбираємо по ширині
    s2 = h * 0.24
    base = width("PROTECTION", 600, s2)
    track = (w1 - base) / (9 * s2)
    y2 = top + s1 * cap + h * 0.10 + s2 * cap
    d2, w2 = text_path("PROTECTION", 600, s2, x, y2, track=track)
    out = f'<path d="{d1}" fill="{ink}"/><path d="{d2}" fill="{accent}"/>'
    bottom = y2
    if slogan:
        s3 = h * 0.21
        y3 = y2 + h * 0.20 + s3 * cap
        d3, w3 = text_path("Живи безпечно", 600, s3, x, y3)
        out += f'<path d="{d3}" fill="{ink}" opacity=".7"/>'
        bottom = y3 + s3 * 0.2
    return out, w1, bottom

def logo(ink, accent, badge, fg, slogan=False):
    H = 100
    ic = icon(0, 0, H, badge, fg)
    wm, w1, bottom = wordmark(H + 22, 10, 80, ink, accent, slogan)
    W = H + 22 + w1 + 2
    total_h = max(H, bottom + 6)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {total_h:.1f}" width="{W:.0f}" height="{total_h:.0f}" role="img" aria-label="SK Fire Protection"><title>SK Fire Protection</title>{ic}{wm}</svg>'

def write(name, svg):
    open(name, "w").write(svg)

if __name__ == "__main__":
    import os
    os.makedirs("site/img", exist_ok=True); os.makedirs("logo", exist_ok=True)
    # для сайту
    write("site/img/logo.svg", logo(GRAPH, ORANGE, GRAPH, "#fff"))
    write("site/img/logo-white.svg", logo("#fff", ORANGE, "none", "#fff"))
    write("site/img/icon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{icon(0,0,100)}</svg>')
    write("site/img/extinguisher-white.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 106">{ext_glyph("#fff", GRAPH)}</svg>')
    write("site/img/sprinkler-white.svg", glyph_svg("#fff"))
    # пакет логотипів
    write("logo/logo-kolorovyy.svg", logo(GRAPH, ORANGE, GRAPH, "#fff"))
    write("logo/logo-kolorovyy-zi-sloganom.svg", logo(GRAPH, ORANGE, GRAPH, "#fff", slogan=True))
    write("logo/logo-dlya-temnoho-tla.svg", logo("#fff", ORANGE, "none", "#fff"))
    write("logo/logo-dlya-temnoho-tla-zi-sloganom.svg", logo("#fff", ORANGE, "none", "#fff", slogan=True))
    write("logo/znachok-hrafit-na-svitle-tlo.svg", glyph_svg(GRAPH))
    write("logo/znachok-bilyy-na-temne-tlo.svg", glyph_svg("#fff"))
    write("logo/znachok.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{icon(0,0,100)}</svg>')
    print("ok")
