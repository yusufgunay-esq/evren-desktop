# EVREN Desktop's own crescent-and-star logo (logo/evren-isaret.svg, logo/evren-kelime.svg) prepared for the
# competition: unchanged shapes, a light-background colourway (ink crescent and letters) and a jury board in the
# same layout as the Imlec proposal. Regenerates every file in this folder:  python logo/yarisma/hilal/hilal.py
import pathlib, re, shutil
HERE = pathlib.Path(__file__).resolve().parent
LOGO = HERE.parent.parent
FONTS = HERE.parent / "imlec"
NIGHT, BONE, INK, PAPER, RED = "#07080B", "#E3E7EB", "#0E1014", "#F3F2EE", "#E30A17"

CRESCENT = "M19.88 11.57A9 9 0 1 1 12.43 4.12A7.65 7.65 0 1 0 19.88 11.57Z"
STAR = "M15.4 8.6L16.52 6.4L14.77 4.66L17.21 5.04L18.33 2.84L18.72 5.28L21.16 5.67L18.96 6.79L19.34 9.23L17.6 7.48Z"
WORD = re.search(r'<path d="(M38[^"]+)"', (LOGO / "evren-kelime.svg").read_text(encoding="utf-8")).group(1)

def mark_svg(fill, px=512):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 2 21 21" width="{px}" height="{px}"><title>EVREN</title>'
            f'<path d="{CRESCENT}" fill="{fill}"/><path d="{STAR}" fill="{RED}"/></svg>')

def lockup_svg(fill, scale=8):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 2 84 20" width="{84 * scale}" height="{20 * scale}"><title>EVREN</title>'
            f'<path d="{CRESCENT}" fill="{fill}"/><path d="{STAR}" fill="{RED}"/><path d="{WORD}" fill="{fill}"/></svg>')

def icon_svg(px=512):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{px}" height="{px}"><title>EVREN</title>'
            f'<rect width="24" height="24" rx="5.4" fill="{NIGHT}"/>'
            f'<g transform="translate(12 12.4) scale(.86) translate(-12.2 -12.4)"><path d="{CRESCENT}" fill="{BONE}"/><path d="{STAR}" fill="{RED}"/></g></svg>')

FILES = {
    "evren-hilal-acik.svg": lambda: lockup_svg(INK),
    "evren-hilal-koyu.svg": lambda: lockup_svg(BONE),
    "evren-hilal-ikon.svg": lambda: icon_svg(512),
}

def sized(svg, px):
    return re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{px}" height="{px}"', svg, count=1)

def board_html():
    ic = icon_svg(512)
    sizes = "".join(f'<figure><div>{sized(ic, px)}</div><figcaption>{px} px</figcaption></figure>' for px in (180, 96, 64, 32, 16))
    zoom = "".join(f'<figure><img src="evren-hilal-ikon-{px}.png" width="{px * 6}" style="image-rendering:pixelated">'
                   f'<figcaption>{px} px, 6 kat büyütme</figcaption></figure>' for px in (16, 32))
    swatch = "".join(f'<div style="background:{bg};color:{fg}{extra}">{name} {bg}</div>' for name, bg, fg, extra in (
        ("GECE", NIGHT, BONE, ""), ("AY IŞIĞI", BONE, INK, ";outline:1px solid #ddd"), ("MÜREKKEP", INK, BONE, ""), ("AL", RED, "#fff", "")))
    f = lambda n: (FONTS / n).as_uri()
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>
@font-face{{font-family:S;src:url({f("ibm-plex-sans-latin-400-normal.woff2")});font-weight:400}}
@font-face{{font-family:S;src:url({f("ibm-plex-sans-latin-ext-400-normal.woff2")});font-weight:400;unicode-range:U+0100-024F}}
@font-face{{font-family:S;src:url({f("ibm-plex-sans-latin-600-normal.woff2")});font-weight:600}}
@font-face{{font-family:S;src:url({f("ibm-plex-sans-latin-ext-600-normal.woff2")});font-weight:600;unicode-range:U+0100-024F}}
body{{margin:0;width:2000px;font-family:S;color:{INK};background:{PAPER}}}
.hero{{display:grid;grid-template-columns:1fr 1fr;height:620px}}
.hero>div{{display:flex;align-items:center;justify-content:center}}
.dk{{background:{NIGHT};color:{BONE}}}
.cap{{font-size:15px;letter-spacing:.2em;text-transform:uppercase;font-weight:600;opacity:.55}}
.band{{display:grid;grid-template-columns:1.15fr .85fr}}
.band>div{{padding:80px 90px;display:flex;flex-direction:column;justify-content:center;gap:30px}}
h1{{font-size:46px;font-weight:600;margin:0}}
p{{font-size:23px;line-height:1.55;margin:0;max-width:820px}}
.row{{display:flex;gap:56px;align-items:flex-end}}
figure{{margin:0;display:flex;flex-direction:column;align-items:center;gap:14px}}
figcaption{{font-size:14px;letter-spacing:.1em;opacity:.65}}
.sw{{display:flex;gap:18px}} .sw div{{width:150px;height:110px;border-radius:10px;display:flex;align-items:flex-end;padding:12px;box-sizing:border-box;font-size:13px;letter-spacing:.08em;font-weight:600}}
.pair{{display:flex;gap:60px;align-items:center}}
</style></head><body>
<section class="hero"><div class="dk"><img src="evren-hilal-koyu.svg" width="760"></div><div><img src="evren-hilal-acik.svg" width="760"></div></section>
<section class="band"><div>
<span class="cap">EVREN · Logo önerisi · Hilal</span>
<h1>Bayrağımızın hilali ve yıldızı, en sade hâliyle.</h1>
<p>Hilal ve yıldız tek bakışta tanınır; EVREN'in yerli ve milli bir yapay zekâ platformu olduğunu söze gerek bırakmadan anlatır. Yıldız hilalin açık ucunda, göğe doğru durur: platformun ürettiği değer çekirdekte kalmaz, dışarı taşar.</p>
<p>İşaret iki düz şekilden oluşur, gölge ya da geçiş yoktur. Koyu zeminde ay ışığı, açık zeminde mürekkep rengi; yıldız her zaman al.</p>
<div class="sw">{swatch}</div>
<span class="cap">Amblem ve yazı vektör, metinsiz SVG · sunum yazısı IBM Plex (SIL OFL)</span>
</div><div style="align-items:center;border-left:1px solid #E2E0DA"><div class="pair">{mark_svg(INK, 220)}{sized(ic, 220)}</div><span class="cap" style="align-self:center">Tek işaret · uygulama ikonu</span></div></section>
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
            pg.screenshot(path=str(HERE / f"evren-hilal-ikon-{px}.png"), omit_background=True); pg.close()
        (HERE / "_board.html").write_text(board_html(), encoding="utf-8")
        pg = b.new_page(viewport={"width": 2000, "height": 1000})
        pg.goto((HERE / "_board.html").as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(HERE / "evren-hilal-sunum.png"), full_page=True); b.close()
    (HERE / "_board.html").unlink()

if __name__ == "__main__":
    for name, make in FILES.items():
        (HERE / name).write_text(make(), encoding="utf-8"); print("wrote", name)
    render(); print("wrote icon PNGs and evren-hilal-sunum.png")
