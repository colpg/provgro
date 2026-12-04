#!/usr/bin/env python3
"""make_og.py: writes og.html, the link-preview image of the Proving Ground site as a page of 1200 by 630.

Render it to og.png with a browser at exactly that size, for example
    google-chrome --headless=new --force-device-scale-factor=1 --window-size=1200,630 --screenshot=og.png <address of og.html>
with this folder served over HTTP (the page loads the font and the two logo files that lie beside it).

The drawing is the Petersen graph: ten vertices, each joined to three others, any two at most two steps apart. No graph
of that degree and diameter is larger, which is the question of the goal degree-diameter in its smallest interesting
case. Filled dots stand for solved, ringed dots for unsolved, in the site's two colours.
"""
import math, os

cx, cy, R, r = 922, 318, 228, 104
out = [(cx + R * math.sin(2 * math.pi * k / 5), cy - R * math.cos(2 * math.pi * k / 5)) for k in range(5)]
inn = [(cx + r * math.sin(2 * math.pi * k / 5), cy - r * math.cos(2 * math.pi * k / 5)) for k in range(5)]


def line(a, b, cls):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, a[0], a[1], b[0], b[1])


edges = [line(out[k], out[(k + 1) % 5], "e1") for k in range(5)]
edges += [line(out[k], inn[k], "e2") for k in range(5)]
edges += [line(inn[k], inn[(k + 2) % 5], "e2") for k in range(5)]
unsolved = {("o", 1), ("i", 3), ("i", 0)}
dots = ['<circle class="%s" cx="%.1f" cy="%.1f" r="9"/>' % ("open" if ("o", k) in unsolved else "done", p[0], p[1]) for k, p in enumerate(out)]
dots += ['<circle class="%s" cx="%.1f" cy="%.1f" r="9"/>' % ("open" if ("i", k) in unsolved else "done", p[0], p[1]) for k, p in enumerate(inn)]

HTML = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Proving Ground: link preview</title><style>
@font-face { font-family: "Instrument Sans"; src: url(instrument-sans.woff2) format("woff2"); font-weight: 400 700; }
html, body { margin: 0; }
body { width: 1200px; height: 630px; overflow: hidden; position: relative; background: #ffffff; color: #141414; font-family: "Instrument Sans", sans-serif; }
.grid { position: absolute; inset: 0; background-image: linear-gradient(rgba(15,118,110,.085) 1px, transparent 1px), linear-gradient(90deg, rgba(15,118,110,.085) 1px, transparent 1px); background-size: 30px 30px; background-position: 22px 3px;
  -webkit-mask-image: radial-gradient(520px 400px at CXpx CYpx, #000 0%, rgba(0,0,0,.55) 55%, transparent 100%); mask-image: radial-gradient(520px 400px at CXpx CYpx, #000 0%, rgba(0,0,0,.55) 55%, transparent 100%); }
.glow { position: absolute; inset: 0; background: radial-gradient(360px 320px at CXpx CYpx, rgba(15,118,110,.07), transparent 70%); }
.frame { position: absolute; inset: 0; border: 1px solid #dfe5e4; box-sizing: border-box; }
.brand { position: absolute; left: 70px; top: 62px; display: flex; align-items: center; gap: 15px; }
.tile { width: 56px; height: 56px; border-radius: 14px; display: grid; place-items: center; background: linear-gradient(135deg, rgba(15,118,110,.10), rgba(14,116,144,.06)); box-shadow: 0 0 0 1px rgba(15,118,110,.18); }
.tile img { width: 44px; height: 44px; display: block; }
.word { height: 44px; width: auto; display: block; }
h1 { position: absolute; left: 66px; top: 158px; margin: 0; font-weight: 650; font-size: 124px; line-height: .98; letter-spacing: -.04em; }
.sub { position: absolute; left: 70px; top: 428px; margin: 0; font-size: 33px; line-height: 1.25; letter-spacing: -.012em; color: #3d4443; }
.foot { position: absolute; left: 70px; top: 540px; margin: 0; padding-top: 16px; border-top: 2px solid #141414; font-size: 17px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: #565d5c; }
svg { position: absolute; inset: 0; }
.e1 { stroke: #0f766e; stroke-width: 3; } .e2 { stroke: #0e7490; stroke-width: 2.25; opacity: .8; }
.ring { fill: none; stroke: rgba(15,118,110,.22); stroke-width: 1.25; }
.done { fill: #0f766e; stroke: #ffffff; stroke-width: 3; } .open { fill: #ffffff; stroke: #9a5b00; stroke-width: 3.5; }
</style></head><body>
<div class="glow"></div><div class="grid"></div>
<svg viewBox="0 0 1200 630" width="1200" height="630" aria-hidden="true"><circle class="ring" cx="CX" cy="CY" r="RBIG"/><circle class="ring" cx="CX" cy="CY" r="RSMALL"/>EDGESDOTS</svg>
<div class="brand"><span class="tile"><img src="colony-mark.svg" alt=""></span><img class="word" src="colony-word.svg" alt="The Colony"></div>
<h1>Proving<br>Ground</h1>
<p class="sub">Open mathematics, judged by a machine</p>
<p class="foot">Lean 4 &nbsp;·&nbsp; six kernels &nbsp;·&nbsp; a public ledger</p>
<div class="frame"></div>
</body></html>
"""
html = HTML.replace("EDGES", "".join(edges)).replace("DOTS", "".join(dots)).replace("RBIG", str(R)).replace("RSMALL", str(r)).replace("CX", str(cx)).replace("CY", str(cy))
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "og.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("og.html:", len(html.encode()), "bytes")
