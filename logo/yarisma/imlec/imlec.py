# EVREN identity, "Imlec" (cursor): an own-drawn engineered wordmark followed by the block cursor that
# blinks at the end of text while a language model writes. The cursor is 4:9, the face of the monolith
# in "2001: A Space Odyssey". The app icon is E + cursor on a 16-unit pixel grid, crisp at 16 px.
# Regenerates every file in this folder:  python logo/yarisma/imlec/imlec.py
import math, pathlib, re
from shapely.geometry import box, LineString, Polygon, Point
from shapely.ops import unary_union
HERE = pathlib.Path(__file__).resolve().parent

NIGHT, BONE, INK, PAPER, ION = "#07080B", "#EDEBE6", "#0E1014", "#F3F2EE", "#2F7BFF"
H, W, T, GAP, R_BOWL = 100.0, 104.0, 17.0, 36.0, 26.0   # cap height, letter width, stroke, tracking, R bowl corner
CURSOR_W = H * 4 / 9                                    # monolith face 4:9
CURSOR_GAP = GAP * 1.15   # the cursor sits where the next letter would

def f(v): return f"{v:.2f}".rstrip("0").rstrip(".")
def seg(p, q, t): return LineString([p, q]).buffer(t / 2, cap_style=2, join_style=2)

def rounded(x0, y0, x1, y1, r):
    """Rectangle whose two right-hand corners are rounded with radius r."""
    if r <= 0: return box(x0, y0, x1, y1)
    return unary_union([box(x0, y0, x1 - r, y1), box(x1 - r, y0 + r, x1, y1 - r),
                        Point(x1 - r, y0 + r).buffer(r, 64), Point(x1 - r, y1 - r).buffer(r, 64)])

def letters():
    clip = lambda g, w: g.intersection(box(0, 0, w, H))
    E = unary_union([box(0, 0, T, H), box(0, 0, W * .94, T), box(0, (H - T) / 2, W * .80, (H + T) / 2), box(0, H - T, W * .94, H)])
    k = T / 2 / math.cos(math.atan((W / 2) / H))
    V = Polygon([(0, 0), (2 * k, 0), (W / 2, H - k * H / (W / 2)), (W - 2 * k, 0), (W, 0),
                 (W / 2 + k * .9, H), (W / 2 - k * .9, H)]).buffer(0)
    bh = H * .58
    bowl = rounded(0, 0, W, bh, R_BOWL).difference(rounded(T, T, W - T, bh - T, R_BOWL - T))
    R = unary_union([box(0, 0, T, H), bowl, clip(seg((W * .40, bh - T * .4), (W * .98, H + 4), T * 1.06), W)])
    N = unary_union([box(0, 0, T, H), box(W - T, 0, W, H), clip(seg((T * .5, -2), (W - T * .5, H + 2), T * 1.12), W)])
    return {"E": (E, W * .94), "V": (V, W), "R": (R, W), "N": (N, W)}

def geom_path(g, dx=0.0, dy=0.0):
    out = []
    for p in getattr(g, "geoms", [g]):
        for ring in [p.exterior, *p.interiors]:
            out.append("M" + "L".join(f"{f(x + dx)} {f(y + dy)}" for x, y in list(ring.coords)[:-1]) + "Z")
    return "".join(out)

def wordmark_body(fill, accent=ION, dx=0.0, dy=0.0):
    L = letters(); x = 0.0; parts = []
    for ch in "EVREN":
        g, w = L[ch]; parts.append(geom_path(g, x + dx, dy)); x += w + GAP
    x = x - GAP + CURSOR_GAP
    body = (f'<path d="{"".join(parts)}" fill="{fill}" fill-rule="evenodd"/>'
            f'<rect x="{f(x + dx)}" y="{f(dy)}" width="{f(CURSOR_W)}" height="{f(H)}" fill="{accent}"/>')
    return body, x + CURSOR_W

def wordmark_svg(fill, scale=4):
    body, w = wordmark_body(fill)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(H)}" width="{f(w * scale)}" height="{f(H * scale)}">'
            f'<title>EVREN</title>{body}</svg>')

# app icon on a 16-unit grid: E in columns 2-8, cursor in columns 10-13, rows 3-12
ICON_E = [(2, 3, 7, 2), (2, 3, 2, 10), (2, 7, 6, 2), (2, 11, 7, 2)]
def icon_svg(px=512, fill=BONE, bg=NIGHT, accent=ION):
    rects = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>' for x, y, w, h in ICON_E)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="{px}" height="{px}">'
            f'<title>EVREN</title><rect width="16" height="16" rx="3.6" fill="{bg}"/>'
            f'<g shape-rendering="crispEdges">{rects}<rect x="10" y="3" width="4" height="10" fill="{accent}"/></g></svg>')

FILES = {
    "evren-imlec-acik.svg": lambda: wordmark_svg(INK),
    "evren-imlec-koyu.svg": lambda: wordmark_svg(BONE),
    "evren-imlec-ikon.svg": lambda: icon_svg(512),
}

def sized(svg, px):
    return re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{px}" height="{px}"', svg, count=1)

BOARD_CSS = """
@font-face{font-family:S;src:url(ibm-plex-sans-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:S;src:url(ibm-plex-sans-latin-ext-400-normal.woff2);font-weight:400;unicode-range:U+0100-024F}
@font-face{font-family:S;src:url(ibm-plex-sans-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:S;src:url(ibm-plex-sans-latin-ext-600-normal.woff2);font-weight:600;unicode-range:U+0100-024F}
@font-face{font-family:M;src:url(ibm-plex-mono-latin-400-normal.woff2)}
@font-face{font-family:M;src:url(ibm-plex-mono-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}
body{margin:0;width:2000px;font-family:S;color:INK;background:PAPER}
.hero{display:grid;grid-template-columns:1fr 1fr;height:620px}
.hero>div{display:flex;align-items:center;justify-content:center}
.dk{background:NIGHT;color:BONE}
.cap{font-size:15px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;opacity:.55}
.term{background:NIGHT;color:#B9BCC4;font-family:M;font-size:27px;line-height:1.7;padding:70px 90px;border-top:1px solid #1A1D24}
.term b{color:BONE;font-weight:400} .term i{color:#5D626E;font-style:normal}
.cur{display:inline-block;width:.6em;height:1.15em;vertical-align:-.2em;background:ION}
.band{display:grid;grid-template-columns:1.15fr .85fr}
.band>div{padding:80px 90px;display:flex;flex-direction:column;justify-content:center;gap:30px}
h1{font-size:46px;font-weight:600;margin:0}
p{font-size:23px;line-height:1.55;margin:0;max-width:820px}
.row{display:flex;gap:56px;align-items:flex-end}
figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:14px}
figcaption{font-size:14px;letter-spacing:.1em;opacity:.65}
.sw{display:flex;gap:18px} .sw div{width:150px;height:110px;border-radius:10px;display:flex;align-items:flex-end;padding:12px;box-sizing:border-box;font-size:13px;letter-spacing:.08em;font-weight:600}
.pair{display:flex;flex-direction:column;gap:40px;align-items:center}
"""

def board_html():
    ic = icon_svg(512)
    css = BOARD_CSS
    for k, v in (("NIGHT", NIGHT), ("BONE", BONE), ("PAPER", PAPER), ("INK", INK), ("ION", ION)):
        css = css.replace(k, v)
    sizes = "".join(f'<figure><div>{sized(ic, px)}</div><figcaption>{px} px</figcaption></figure>' for px in (180, 96, 64, 32, 16))
    zoom = "".join(f'<figure><img src="evren-imlec-ikon-{px}.png" width="{px * 6}" style="image-rendering:pixelated">'
                   f'<figcaption>{px} px, 6 kat büyütme</figcaption></figure>' for px in (16, 32))
    swatch = "".join(f'<div style="background:{bg};color:{fg}{extra}">{name} {bg}</div>' for name, bg, fg, extra in (
        ("GECE", NIGHT, BONE, ""), ("KEMİK", BONE, INK, ";outline:1px solid #ddd"), ("MÜREKKEP", INK, BONE, ""), ("İYON", ION, "#fff", "")))
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>
<section class="hero"><div class="dk"><img src="evren-imlec-koyu.svg" width="760"></div><div><img src="evren-imlec-acik.svg" width="760"></div></section>
<section class="term"><i>evren@yerel:~$</i> <b>evren sor "Bu haftanın bakım raporlarını iki maddede özetle"</b><br>
1. İki bakım kaydında aynı parça arızası tekrarlanıyor.<br>2. Yedek parça stoğu kritik seviyenin altında<span class="cur"></span></section>
<section class="band"><div>
<span class="cap">EVREN · Logo önerisi · İmleç</span>
<h1>Düşünce yazıya dönüşürken.</h1>
<p>Yapay zekâ cevap yazarken metnin ucunda bir imleç yanıp söner. EVREN'in işareti o andır: model kendi sunucumuzda, yerelde düşünür ve yazar. İmlecin oranı 4:9, "2001: Uzay Yolu Macerası"ndaki monolitin oranıdır; insanlığın bir sonraki sıçramasının simgesi.</p>
<p>Harfler hiçbir fonttan alınmadı: sabit kalınlıkta, geniş, mühendislik çizimi. Uygulama ikonu 16 piksellik ızgaraya çizildi; her piksel yerinde, favicon'da bulanıklık yok.</p>
<div class="sw">{swatch}</div>
<span class="cap">Logo yazısı özgün çizim, vektör, metinsiz SVG · sunum yazısı IBM Plex (SIL OFL)</span>
</div><div style="align-items:center;border-left:1px solid #E2E0DA"><div class="pair">{sized(ic, 300)}<span class="cap">Uygulama ikonu</span></div></div></section>
<section class="band dk" style="display:block;padding:80px 90px"><div style="padding:0;gap:50px">
<span class="cap">Uygulama ikonu · büyükten 16 piksele</span>
<div class="row">{sizes}<span style="width:60px"></span>{zoom}</div></div></section>
</body></html>"""

def render():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        for px in (16, 32, 512):
            pg = b.new_page(viewport={"width": px, "height": px})
            pg.set_content(f'<html><body style="margin:0;background:transparent">{icon_svg(px)}</body></html>')
            pg.screenshot(path=str(HERE / f"evren-imlec-ikon-{px}.png"), omit_background=True); pg.close()
        (HERE / "_board.html").write_text(board_html(), encoding="utf-8")
        pg = b.new_page(viewport={"width": 2000, "height": 1000})
        pg.goto((HERE / "_board.html").as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(HERE / "evren-imlec-sunum.png"), full_page=True); b.close()
    (HERE / "_board.html").unlink()

if __name__ == "__main__":
    for name, make in FILES.items():
        (HERE / name).write_text(make(), encoding="utf-8"); print("wrote", name)
    render(); print("wrote icon PNGs and evren-imlec-sunum.png")
