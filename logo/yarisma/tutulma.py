# EVREN identity, "Tutulma" (eclipse): the flag's crescent and star seen as a total solar eclipse.
# The Sun's last sliver of light becomes the crescent, Venus shines beside it as the star, and the
# corona is drawn in stepped lithograph bands. Regenerates every file in this folder:
#   python logo/yarisma/tutulma.py
import math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "opcon"))
from yazi import text  # font outlines -> shapely geometry

FONT = HERE / "Archivo[wdth,wght].ttf"
SKY = ["#0B0D10", "#181B21", "#292D35", "#40454F"]   # night sky -> brightest corona band
MOON, SUN, RED = "#050608", "#F2F0EA", "#E30A17"
NIGHT, PAPER, INK = "#0B0D10", "#F4F2ED", "#111318"

# geometry in units of the emblem disc radius (disc = 1), centre at origin, before rotation
ROT = -32          # degrees; the crescent opens to the upper right like the original EVREN mark
R_SUN = 0.54       # sun disc
R_MOON = R_SUN * 0.86
OFF = R_SUN * 0.20 # moon centre sits this far toward the star
STAR_R = 0.19      # star circumradius
STAR_X = 0.90      # star centre, from emblem centre along the crescent axis
BANDS = [0.64, 0.74, 0.83]   # corona band radii, inner -> outer (kept inside the disc: no clipped edges)
SHIFT = 0.10       # outermost band centre is pulled this far toward the bright side

def f(v): return f"{v:.3f}".rstrip("0").rstrip(".")

def star_path(cx, cy, R, ratio=0.381966):
    pts = []
    for i in range(10):
        a = math.radians(180 + i * 36)            # first point aims back at the crescent
        rr = R if i % 2 == 0 else R * ratio
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"

def crescent_path(sx, R, mx, r, cy=0.0):
    d = mx - sx
    x = (R * R - r * r + d * d) / (2 * d)
    h = math.sqrt(R * R - x * x)
    p1, p2 = (sx + x, cy - h), (sx + x, cy + h)
    return (f"M{f(p1[0])} {f(p1[1])}A{f(R)} {f(R)} 0 1 0 {f(p2[0])} {f(p2[1])}"
            f"A{f(r)} {f(r)} 0 1 1 {f(p1[0])} {f(p1[1])}Z")

SUN_X = -OFF * 0.5
MOON_X = SUN_X + OFF

def mark_body(corona=True, sky=None, clip="disc", star=True, sun=SUN, moon=MOON, red=RED):
    """SVG fragment in emblem units (disc radius 1). clip: 'disc' or an id of a clipPath."""
    sky = sky or SKY
    g = [f'<g transform="rotate({ROT})">']
    if corona:
        g.append(f'<g clip-path="url(#{clip})">')
        g.append(f'<rect x="-2" y="-2" width="4" height="4" fill="{sky[0]}"/>')
        n = len(BANDS)
        for i in range(n - 1, -1, -1):                       # outer first
            t = (BANDS[i] - BANDS[0]) / (BANDS[-1] - BANDS[0])
            cx = SUN_X - SHIFT * (0.25 + 0.75 * t)
            g.append(f'<circle cx="{f(cx)}" cy="0" r="{f(BANDS[i])}" fill="{sky[n - i]}"/>')
        g.append('</g>')
    g.append(f'<circle cx="{f(MOON_X)}" cy="0" r="{f(R_MOON)}" fill="{moon}"/>')
    g.append(f'<path d="{crescent_path(SUN_X, R_SUN, MOON_X, R_MOON)}" fill="{sun}"/>')
    if star:
        g.append(f'<path d="{star_path(STAR_X, 0, STAR_R)}" fill="{red}"/>')
    g.append('</g>')
    return "".join(g)

def emblem_svg(n=1024):
    k = n / 2 / 1.06           # leave room for the star breaking the rim
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">'
            f'<title>EVREN</title><defs><clipPath id="disc"><circle r="1"/></clipPath></defs>'
            f'<g transform="translate({n/2} {n/2 + n*0.02}) scale({f(k)})">'
            f'<circle r="1" fill="{SKY[0]}"/>{mark_body()}</g></svg>')

def icon_svg(n=512, small=False):
    """App icon: the corona fills a rounded tile. small=True drops the corona for 16/32 px."""
    rx = n * 0.225
    if small:
        # below 48 px: no corona, a fuller crescent (moon 0.80, offset 0.26) and a bigger star fill the tile
        R, r, off, sr, d = n * 0.32, n * 0.32 * 0.80, n * 0.32 * 0.26, n * 0.145, n * 0.46
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">'
                f'<rect width="{n}" height="{n}" rx="{f(rx)}" fill="{NIGHT}"/>'
                f'<g transform="translate({f(n*0.43)} {f(n*0.575)}) rotate({ROT})">'
                f'<path d="{crescent_path(0, R, off, r)}" fill="{SUN}"/>'
                f'<path d="{star_path(d, 0, sr)}" fill="{RED}"/></g></svg>')
    k = n / 2 / 1.13
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">'
            f'<defs><clipPath id="tile"><rect x="{f(-n/2/k)}" y="{f(-n/2/k)}" width="{f(n/k)}" height="{f(n/k)}" rx="{f(rx/k)}"/></clipPath></defs>'
            f'<rect width="{n}" height="{n}" rx="{f(rx)}" fill="{SKY[0]}"/>'
            f'<g transform="translate({n/2} {n/2}) scale({f(k)})">{mark_body(clip="tile")}</g></svg>')

def mono_svg(n=1024, ink=INK):
    """One colour: ink disc with the crescent knocked out; the star overprints the rim with a gap."""
    k = n / 2 / 1.06
    gap = 0.02
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">'
            f'<title>EVREN</title><defs><mask id="m" maskUnits="userSpaceOnUse" x="-2" y="-2" width="4" height="4">'
            f'<rect x="-2" y="-2" width="4" height="4" fill="#fff"/>'
            f'<g transform="rotate({ROT})"><path d="{crescent_path(SUN_X, R_SUN, MOON_X, R_MOON)}" fill="#000"/>'
            f'<path d="{star_path(STAR_X, 0, STAR_R + gap)}" fill="#000" stroke="#000" stroke-width="{gap}" stroke-linejoin="round"/></g></mask></defs>'
            f'<g transform="translate({n/2} {n/2 + n*0.02}) scale({f(k)})">'
            f'<circle r="1" fill="{ink}" mask="url(#m)"/>'
            f'<g transform="rotate({ROT})"><path d="{star_path(STAR_X, 0, STAR_R)}" fill="{ink}"/></g></g></svg>')

def wordmark_geom(cap=100):
    g, (x0, y0, x1, y1) = text(str(FONT), "EVREN", cap=cap, track_em=0.30, var={"wdth": 125, "wght": 480})
    return g, (x0, y0, x1, y1)

def geom_path(g, dx=0.0, dy=0.0):
    polys = getattr(g, "geoms", [g])
    out = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            c = list(ring.coords)
            out.append("M" + "L".join(f"{f(x+dx)} {f(y+dy)}" for x, y in c[:-1]) + "Z")
    return "".join(out)

def wordmark_svg(fill):
    g, (x0, y0, x1, y1) = wordmark_geom(100)
    w, h = x1 - x0, y1 - y0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" width="{f(w*4)}" height="{f(h*4)}">'
            f'<title>EVREN</title><path d="{geom_path(g, -x0, -y0)}" fill="{fill}" fill-rule="evenodd"/></svg>')

def lockup_svg(word_fill, H=400):
    """Emblem + wordmark side by side. H is the emblem height."""
    cap = H * 0.30
    g, (x0, y0, x1, y1) = wordmark_geom(cap)
    k = H / 2 / 1.06
    gap = H * 0.30
    W = H + gap + (x1 - x0)
    cy = H / 2 + H * 0.02
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {H}" width="{f(W)}" height="{H}">'
            f'<title>EVREN</title><defs><clipPath id="disc"><circle r="1"/></clipPath></defs>'
            f'<g transform="translate({f(H/2)} {f(cy)}) scale({f(k)})"><circle r="1" fill="{SKY[0]}"/>{mark_body()}</g>'
            f'<path d="{geom_path(g, H + gap - x0, cy - cap/2 - y0)}" fill="{word_fill}" fill-rule="evenodd"/></svg>')

FILES = {
    "evren-amblem.svg": lambda: emblem_svg(),
    "evren-ikon.svg": lambda: icon_svg(512),
    "evren-ikon-kucuk.svg": lambda: icon_svg(64, small=True),
    "evren-tek-renk.svg": lambda: mono_svg(),
    "evren-yatay-koyu.svg": lambda: lockup_svg(SUN),
    "evren-yatay-acik.svg": lambda: lockup_svg(INK),
}

def sized(svg, px):
    return re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{px}" height="{px}"', svg, count=1)

def board_html():
    em, ic, sm, mono = emblem_svg(), icon_svg(512), icon_svg(64, small=True), mono_svg()
    dark, light = lockup_svg(SUN), lockup_svg(INK)
    def img(name, w, extra=""):
        return f'<img src="{name}" width="{w}" style="{extra}">'
    sizes = "".join(
        f'<figure><div class="sz">{sized(ic if px >= 48 else sm, px)}</div><figcaption>{px} px</figcaption></figure>'
        for px in (180, 96, 64, 32, 16))
    zoom = "".join(
        f'<figure><img src="evren-ikon-{px}.png" width="{px*6}" style="image-rendering:pixelated"><figcaption>{px} px, 6 kat büyütme</figcaption></figure>'
        for px in (16, 32))
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url("Archivo[wdth,wght].ttf");font-stretch:62% 125%;font-weight:100 900}}
body{{margin:0;width:2000px;font-family:A;font-stretch:112%;color:{INK};background:{PAPER}}}
.hero{{display:grid;grid-template-columns:1fr 1fr;height:1000px}}
.hero>div{{display:flex;align-items:center;justify-content:center}}
.dk{{background:{NIGHT};color:{SUN}}}
.cap{{font-size:15px;letter-spacing:.22em;text-transform:uppercase;font-weight:500;opacity:.6}}
.band{{display:grid;grid-template-columns:1fr 1fr;}}
.band>div{{padding:80px 90px;display:flex;flex-direction:column;justify-content:center;gap:34px}}
h1{{font-size:44px;font-weight:600;letter-spacing:.02em;margin:0}}
p{{font-size:22px;line-height:1.55;font-stretch:100%;font-weight:400;margin:0;max-width:760px}}
.row{{display:flex;gap:56px;align-items:flex-end}}
figure{{margin:0;display:flex;flex-direction:column;align-items:center;gap:14px}}
figcaption{{font-size:14px;letter-spacing:.12em;opacity:.65}}
.sw{{display:flex;gap:18px}} .sw div{{width:150px;height:110px;border-radius:10px;display:flex;align-items:flex-end;padding:12px;box-sizing:border-box;font-size:13px;letter-spacing:.08em}}
</style></head><body>
<section class="hero"><div class="dk">{img("evren-amblem.svg", 720)}</div><div>{img("evren-amblem.svg", 720)}</div></section>
<section class="band"><div class="dk">{img("evren-yatay-koyu.svg", 760)}</div><div>{img("evren-yatay-acik.svg", 760)}</div></section>
<section class="band"><div>
<span class="cap">EVREN · Logo önerisi · Tutulma</span>
<h1>Bayrağımızın hilali ve yıldızı, evrenin en nadir anında.</h1>
<p>Tam güneş tutulmasında Güneş'in son ışığı ince bir hilal çizer, yanında Zühre yıldızı parlar. Siyah disk ulusal veri çekirdeğini, katman katman açılan korona onun üstüne kurulan yapay zekâ ekosistemini anlatır. Kırmızı yıldız diskin sınırını aşar: üretilen değer çekirdekte kalmaz, dışarı taşar.</p>
<div class="sw"><div style="background:{NIGHT};color:{SUN}">GECE {NIGHT}</div><div style="background:{SKY[-1]};color:{SUN}">KORONA {SKY[-1]}</div><div style="background:{SUN};color:{INK};outline:1px solid #ddd">IŞIK {SUN}</div><div style="background:{RED};color:#fff">AL {RED}</div></div>
<span class="cap">Yazı: Archivo Expanded (SIL OFL) · amblem ve yazı vektör, metinsiz SVG</span>
</div><div style="align-items:center">{img("evren-tek-renk.svg", 520)}<span class="cap">Tek renk baskı</span></div></section>
<section class="band dk" style="display:block;padding:80px 90px"><div style="padding:0;gap:50px">
<span class="cap">Uygulama ikonu · büyükten 16 piksele</span>
<div class="row">{sizes}<span style="width:60px"></span>{zoom}</div></div></section>
</body></html>"""

def render_pngs_and_board():
    from playwright.sync_api import sync_playwright
    ic, sm = icon_svg(512), icon_svg(64, small=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        for px, svg in ((16, sm), (32, sm), (512, ic)):
            pg = b.new_page(viewport={"width": px, "height": px})
            pg.set_content(f'<html><body style="margin:0;background:transparent">{sized(svg, px)}</body></html>')
            pg.screenshot(path=str(HERE / f"evren-ikon-{px}.png"), omit_background=True)
            pg.close()
        (HERE / "_board.html").write_text(board_html(), encoding="utf-8")
        pg = b.new_page(viewport={"width": 2000, "height": 1000})
        pg.goto((HERE / "_board.html").as_uri())
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(HERE / "evren-sunum.png"), full_page=True)
        b.close()
    (HERE / "_board.html").unlink()

if __name__ == "__main__":
    for name, make in FILES.items():
        (HERE / name).write_text(make(), encoding="utf-8")
        print("wrote", name)
    render_pngs_and_board()
    print("wrote evren-ikon-16/32/512.png, evren-sunum.png")
