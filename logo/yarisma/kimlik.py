# EVREN logo competition entry (SSB, deadline 2026-12-11). Run: python kimlik.py  (needs fonttools, shapely, playwright+Edge)
# Writes: evren-logo.svg (light bg), evren-logo-koyu.svg (dark bg), evren-ikon.svg (app icon / favicon),
#         evren-hilal-acik.svg (the earlier crescent-star logo, recoloured for light backgrounds), evren-sunum.png (jury board).
# Wordmark letters: Saira by The Saira Project Authors (Omnibus-Type), SIL Open Font License 1.1 (OFL-Saira.txt),
# width 125 / weight 650, tracking 0.11 em, outlined; the V is redrawn as a tapering vector point that passes the baseline by 12 %.
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "opcon"))
from yazi import glyph_geom
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity

INK, BONE, RED, NIGHT, PAPER = "#12161C", "#ECE8DF", "#E30A17", "#0B0D10", "#F4F2ED"
CAP, TRACK, TIP = 200, 0.11, 1.12
FONT = os.path.join(HERE, "Saira[wdth,wght].ttf")

def path(g, nd=1):
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    out = []
    for p in polys:
        for r in [p.exterior, *p.interiors]:
            c = list(r.coords)[:-1]
            out.append("M" + " L".join(f"{x:.{nd}f} {y:.{nd}f}" for x, y in c) + "Z")
    return " ".join(out)

def letters():
    f = instancer.instantiateVariableFont(TTFont(FONT), dict(wdth=125, wght=650))
    upm = f['head'].unitsPerEm; k = CAP / f['OS/2'].sCapHeight; x = 0; out = []
    for ch in "EVREN":
        g, adv = glyph_geom(f, ch)
        out.append(affinity.translate(affinity.scale(g, k, -k, origin=(0, 0)), x, CAP)); x += adv * k + TRACK * upm * k
    return out

def vector_v(v):
    # Saira V ring: outer-top-left, inner-top-left, inner apex (2 pts), inner-top-right, outer-top-right, outer bottom (2 pts).
    pts = list(v.exterior.coords)[:-1]
    top = sorted([p for p in pts if p[1] < 1], key=lambda p: p[0])          # 4 points on the cap line
    apex = [p for p in pts if 1 < p[1] < CAP - 1]                           # inner apex
    ax = sum(p[0] for p in apex) / len(apex); ay = sum(p[1] for p in apex) / len(apex)
    return Polygon([top[0], top[1], (ax, ay), top[2], top[3], (ax, CAP * TIP)])

E1, V0, R, E2, N = letters()
V = vector_v(V0)
REST = unary_union([E1, R, E2, N])

def wordmark_svg(ink, title="EVREN"):
    a, b, c, d = unary_union([REST, V]).bounds
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.1f} {b:.1f} {c-a:.1f} {d-b:.1f}"><title>{title}</title>'
            f'<path fill="{ink}" d="{path(REST)}"/><path id="v" fill="{RED}" d="{path(V)}"/></svg>\n')

def icon_svg(tile=NIGHT, scale=0.70, n=512):
    a, b, c, d = V.bounds; cx, cy = (a + c) / 2, (b + d) / 2; k = n * scale / max(c - a, d - b)
    g = affinity.translate(affinity.scale(V, k, k, origin=(cx, cy)), n / 2 - cx, n / 2 - cy)
    bg = f'<rect width="{n}" height="{n}" rx="{n*0.22:.0f}" fill="{tile}"/>' if tile else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}"><title>EVREN</title>{bg}<path fill="{RED}" d="{path(g)}"/></svg>\n'

def hilal_light():
    s = open(os.path.join(HERE, "..", "evren-kelime.svg"), encoding="utf-8").read()
    return s.replace("#e3e7eb", INK)

def write(name, s):
    open(os.path.join(HERE, name), "w", encoding="utf-8").write(s)

def board_html(ikon16, ikon32):
    # ikon16/32: data URIs of true-size rasterised icons, shown 1:1 and enlarged with pixelated scaling
    def emb(svg, h, extra=""):
        return svg.replace("<svg ", f'<svg style="height:{h}px;display:block{extra}" ', 1)
    w_d, w_l = wordmark_svg(BONE), wordmark_svg(INK)
    ic = icon_svg(); icl = icon_svg(tile=None)
    hl_d = open(os.path.join(HERE, "..", "evren-kelime.svg"), encoding="utf-8").read()
    hl_l = hilal_light()
    tab = lambda bg, fg, sep, fav: (f'<div style="background:{bg};border-radius:10px;padding:10px 12px;width:330px">'
          f'<div style="display:flex;align-items:center;gap:10px;background:{sep};border-radius:8px;padding:8px 12px;color:{fg};font:14px Segoe UI">'
          f'{fav}<span>EVREN Platformu</span><span style="margin-left:auto;opacity:.5">×</span></div></div>')
    fav = f'<img src="{ikon16}" width="16" height="16" style="display:block">'
    favl = f'<img src="{ikon16}" width="16" height="16" style="display:block">'
    return f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
body{{margin:0;background:#15181D;font:15px "Segoe UI";color:#8A919B;width:2000px}}
.lab{{letter-spacing:.22em;font-size:13px;text-transform:uppercase;color:#7D848E}}
.band{{display:flex;align-items:center;justify-content:center;height:520px}}
.row{{display:flex;gap:28px;align-items:center}}
.cell{{display:flex;flex-direction:column;align-items:center;gap:10px}}
.cell span{{font-size:12px;color:#6B727C}}
</style></head><body>
<div style="padding:56px 80px 28px" class="lab">EVREN · logo önerisi 1 · V</div>
<div class="band" style="background:{NIGHT}">{emb(w_d, 190)}</div>
<div class="band" style="background:{PAPER};height:420px">{emb(w_l, 150)}</div>
<div style="display:flex;justify-content:center;gap:180px;align-items:center;padding:64px 80px">
  <div class="row">
    <div class="cell">{emb(ic, 256)}<span>uygulama ikonu</span></div>
    <div class="cell">{emb(ic, 64)}<span>64</span></div>
    <div class="cell"><img src="{ikon32}" width="32" height="32"><span>32</span></div>
    <div class="cell"><img src="{ikon16}" width="16" height="16"><span>16</span></div>
    <div class="cell"><img src="{ikon16}" width="128" height="128" style="image-rendering:pixelated"><span>16 px, 8 kat büyütülmüş</span></div>
  </div>
  <div style="display:flex;flex-direction:column;gap:18px">
    {tab("#202329", "#E6E8EB", "#2E323A", fav)}
    {tab("#DFE1E5", "#1F2328", "#FFFFFF", favl)}
    <div class="row" style="gap:22px;justify-content:center">
      <div style="background:{NIGHT};padding:14px;border-radius:8px">{emb(icl, 32)}</div>
      <div style="background:{PAPER};padding:14px;border-radius:8px">{emb(icl, 32)}</div>
      <div style="background:{NIGHT};padding:14px;border-radius:8px">{emb(w_d, 18)}</div>
      <div style="background:{PAPER};padding:14px;border-radius:8px">{emb(w_l, 18)}</div>
    </div>
  </div>
</div>
<div style="padding:0 80px 64px;color:#AEB4BC;font-size:22px;letter-spacing:.06em">V &nbsp;·&nbsp; <span style="color:{BONE}">veri</span> &nbsp;·&nbsp; <span style="color:{BONE}">vektör</span> &nbsp;·&nbsp; <span style="color:{BONE}">V düzeni</span></div>
<div style="height:1px;background:#262A31;margin:0 80px"></div>
<div style="padding:56px 80px 28px" class="lab">EVREN · logo önerisi 2 · hilal ve yıldız</div>
<div style="display:flex;height:360px">
  <div style="flex:1;background:{NIGHT};display:flex;align-items:center;justify-content:center">{emb(hl_d, 120)}</div>
  <div style="flex:1;background:{PAPER};display:flex;align-items:center;justify-content:center">{emb(hl_l, 120)}</div>
</div>
<div style="height:56px"></div>
</body></html>'''

def render_board():
    import base64
    from playwright.sync_api import sync_playwright
    ic = icon_svg()
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        uris = {}
        for n in (16, 32):
            pg = b.new_page(viewport={"width": n, "height": n}, device_scale_factor=1)
            sized = ic.replace("<svg ", '<svg width="%d" height="%d" style="display:block" ' % (n, n), 1)
            pg.set_content('<html><body style="margin:0;background:transparent">' + sized + '</body></html>')
            png = pg.screenshot(omit_background=True); pg.close()
            open(os.path.join(HERE, f"evren-ikon-{n}.png"), "wb").write(png)
            uris[n] = "data:image/png;base64," + base64.b64encode(png).decode()
        html = board_html(uris[16], uris[32])
        write("_sunum.html", html)
        pg = b.new_page(viewport={"width": 2000, "height": 1000}, device_scale_factor=1)
        pg.set_content(html); pg.screenshot(path=os.path.join(HERE, "evren-sunum.png"), full_page=True)
        b.close()
    os.remove(os.path.join(HERE, "_sunum.html"))

if __name__ == "__main__":
    write("evren-logo.svg", wordmark_svg(INK))
    write("evren-logo-koyu.svg", wordmark_svg(BONE))
    write("evren-ikon.svg", icon_svg())
    write("evren-hilal-acik.svg", hilal_light())
    render_board()
    print("ok")
