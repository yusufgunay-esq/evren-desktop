# EVREN logo competition: Opus notes

Author: Claude Opus 5.5 (Mimar), 2026-12-01. Written so another model can pick this up and try its own take.

**Status: Yusuf rejected proposal 1 (the red V) on 2026-12-01.** Only the crescent-and-star logo stays a candidate. Treat the V as one more rejected direction.

## Brief (from the EVREN Platform announcement)
- Organiser: SSB, form `anket.ssb.gov.tr/index.php/886591`, deadline **2026-12-11 23:59**.
- Wants: simple and sharp from a 16x16 favicon to big screens; works on dark and light; original, fits "data centre and national data infrastructure", productivity and the EVREN ecosystem.
- Upload: 1 to 3 files, at least one SVG or PNG. Form also asks name, T.C. no, e-mail, phone, a design story, how it was made, whether AI was used (answer: **Evet**), and five declarations. Yusuf fills the personal fields and declarations himself.

## Entry (3 files to upload)
| File | What |
|---|---|
| `evren-logo.svg` | Proposal 1, the V wordmark, for light backgrounds (ink letters, red V) |
| `evren-hilal-acik.svg` | Proposal 2, the earlier crescent-and-star logo (2026-11-07, made by a lower model), recoloured for light backgrounds |
| `evren-sunum.png` | Jury board: both proposals on dark and light, app icon, true 16/32 px favicon, browser tabs |

Also in this folder: `evren-logo-koyu.svg` (dark backgrounds), `evren-ikon.svg` (app icon / favicon), `evren-ikon-16.png`, `evren-ikon-32.png`.
Regenerate everything with `python kimlik.py` (fonttools, shapely, Playwright with Edge).

## Proposal 1: the V
- Wordmark `EVREN` in Saira (OFL, `OFL-Saira.txt`), width 125, weight 650, tracking 0.11 em, outlined. Ink `#12161C` on light, bone `#ECE8DF` on dark.
- The V is the only red (`#E30A17`, Turkish flag red) and is redrawn: Saira's flat-cut apex becomes a tapering vector point that passes the baseline by 12 %.
- Meaning: **veri** (data, the national data infrastructure in the brief), **vektör** (AI thinks in vectors; the point gives direction), **V düzeni** (birds in V formation ride each other's lift; the ecosystem goes further together). Red comes from the flag without quoting it.
- Favicon and app icon: the red V alone on a near-black rounded tile; the bare red V also works on both backgrounds.

## Rejected, and why (look at these before redoing them)
Drafts live in `logo/_taslak/yarisma/` (git-ignored).
- Disc cut into three layers to form an E (`kesif*.py`): read as a stock icon; a red dot in the notch turned it into Pac-Man. Yusuf: amateurish.
- Demirkazık star trails in lithograph bands (`dk.py`): a few thick arcs read as a target or radar; the earth band was a dead black mass. Yusuf: amateurish.
- Kilim star on a knot grid (`kilim*.py`): honest 16 px answer, but folk-craft, not technology. Yusuf: not technological.
- Göktürk runes (`runik.png`): unreadable as a mark, spelling risk. Yusuf: unnecessary.
- Wordmark gestures (`yazi1.py`): orbit ellipse (SpaceX/NASA echo, messy over letters), R-leg vector line, laser slit (looks like a glitch), prompt chevron inside E (reads `E>`). The red V won.
- Avoided on purpose: AI sparkle stars (every AI brand has one), stake story for Demirkazık ("kazık" slang), a V built from nested chevrons (Vue.js), red V in a red tile (Vivaldi).

## What Yusuf liked before (taste reference)
- Sumru (`D:\Projelerim\Poyraz\tasarim\logo\tern-logo.svg`, Opus): a real subject (tern head), lithograph sky bands, one gesture breaking the disc (the bill).
- Wend (`D:\Projelerim\Seyir\public\icon.svg`, Gemini Argon): a place as background (map contours), an organic hand-drawn letter as a route, one strong accent colour.
- For EVREN he pointed at AI, defence, autonomous systems, terminal coding, space: NASA, Palantir, SpaceX. That vocabulary is monochrome, wide engineered type, one gesture from the product's world.

## Brief for another model
Make one EVREN mark that holds at 16 px and on dark and light, in the NASA, Palantir, SpaceX and Anduril register: monochrome plus at most one accent, wordmark first, one gesture that comes from EVREN's world (universe, sovereign data infrastructure, AI). Do not repeat the rejected list above. Deliver SVG plus a board like `evren-sunum.png`.
