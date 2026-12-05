"""Figures for Lesson 4 (Density). Run: python3 fig_l04.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(4))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def poly(f, pts, fill, op=1.0, stroke=NAVY, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>'
          % (" ".join("%.1f,%.1f" % p for p in pts), fill, op, stroke, w))

# ---------------- Figure 4.1: a rectangular block 5 cm x 5 cm x 4 cm
f = Fig(760, 450)
s = 50.0                 # px per cm
L, D, H = 5, 5, 4        # length, depth, height in cm
ox, oy = 210, 390
dx, dy = D * s * 0.5 * math.cos(math.radians(35)) * 1.1, -D * s * 0.5 * math.sin(math.radians(35)) * 1.1
A = (ox, oy); B = (ox + L * s, oy); C = (B[0], oy - H * s); Dp = (ox, oy - H * s)
poly(f, [A, B, C, Dp], GREY, 0.55)
poly(f, [B, (B[0] + dx, B[1] + dy), (C[0] + dx, C[1] + dy), C], GREY, 0.35)
poly(f, [Dp, C, (C[0] + dx, C[1] + dy), (Dp[0] + dx, Dp[1] + dy)], GREY, 0.2)
f.text((A[0] + B[0]) / 2, oy + 36, "5 cm", 24, ORANGE)
f.text(ox - 16, oy - H * s / 2 + 8, "4 cm", 24, ORANGE, "end")
f.text(B[0] + dx / 2 + 16, B[1] + dy / 2 + 8, "5 cm", 24, ORANGE, "start")
f.text(ox + L * s / 2, oy - H * s / 2 + 8, "mass 300 g", 24, NAVY)
f.text(600, 60, "V = 5 × 5 × 4 = 100 cm³", 24, BLUE)
f.save(os.path.join(OUT, "fig4-1-rectangular-block.png"))

# ---------------- Figure 4.2: volume of an irregular solid by displacement
f = Fig(820, 560)
def cylinder(x0, level, stone):
    top, bot, w = 60, 440, 140
    y_of = lambda v: bot - 20 - v / 80.0 * (bot - 20 - top - 30)
    yl = y_of(level)
    f.add('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s" fill-opacity="0.22"/>' % (x0, yl, w, bot - yl, BLUE))
    line(f, x0, yl, x0 + w, yl, BLUE, 3)
    line(f, x0, top, x0, bot, NAVY, 4); line(f, x0 + w, top, x0 + w, bot, NAVY, 4); line(f, x0, bot, x0 + w, bot, NAVY, 4)
    for v in range(0, 81, 10):
        y = y_of(v)
        line(f, x0, y, x0 + (40 if v % 20 == 0 else 22), y, NAVY, 2)
        if v % 20 == 0:
            f.text(x0 - 10, y + 7, "%d" % v, 19, NAVY, "end")
    if stone:
        f.add('<path d="M%d,%d q-30,-10 -24,-38 q14,-26 46,-14 q26,16 10,40 q-14,20 -32,12 z" fill="%s"/>' % (x0 + 62, bot - 6, GREY))
    f.text(x0 + w / 2, bot + 40, "%d cm³" % level, 24, BLUE)
    return y_of
cylinder(150, 30, False)
y_of = cylinder(520, 50, True)
f.text(220, 34, "before", 22, NAVY); f.text(590, 34, "after: stone added", 22, NAVY)
f.add('<path d="M%d,%d l-12,-6 l0,12 z" fill="%s"/>' % (470, 250, ORANGE))
line(f, 320, 250, 460, 250, ORANGE, 4)
f.text(410, 535, "volume of stone = 50 − 30 = 20 cm³", 22, ORANGE)
f.save(os.path.join(OUT, "fig4-2-displacement-method.png"))

# ---------------- Figure 4.3: liquids that do not mix form layers in order of density
f = Fig(820, 540)
x0, x1, top, bot = 260, 520, 60, 480
layers = [("oil 0.92 g/cm³", 0.92, ORANGE, 0.30), ("water 1.00 g/cm³", 1.00, BLUE, 0.28), ("mercury 13.6 g/cm³", 13.6, GREY, 0.55)]
ys = [140, 280, 400, bot]
for k, (lab, rho, col, op) in enumerate(layers):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="%s"/>' % (x0, ys[k], x1 - x0, ys[k + 1] - ys[k], col, op))
    f.text(x1 + 20, (ys[k] + ys[k + 1]) / 2 + 8, lab, 21, col if col != GREY else NAVY, "start")
line(f, x0, top, x0, bot, NAVY, 4); line(f, x1, top, x1, bot, NAVY, 4); line(f, x0, bot, x1, bot, NAVY, 4)
# objects
f.add('<rect x="300" y="118" width="60" height="34" fill="#A0522D"/>'); f.text(240, 140, "wood 0.70", 19, "#A0522D", "end")
f.add('<circle cx="440" cy="282" r="16" fill="%s"/>' % GREEN); f.text(240, 272, "plastic 0.95", 19, GREEN, "end")
f.add('<circle cx="330" cy="400" r="18" fill="%s"/>' % NAVY); f.text(240, 396, "steel 7.9", 19, NAVY, "end")
f.text(410, 36, "least dense on top, most dense at the bottom", 21, NAVY)
f.text(410, 520, "each object floats on the first liquid denser than itself", 19, GREY)
f.save(os.path.join(OUT, "fig4-3-floating-layers.png"))
