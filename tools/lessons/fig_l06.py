"""Figures for Lesson 6 (Turning Effect of Forces). Run: python3 fig_l06.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(6))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def dim(f, x1, x2, y, text, c=GREY):
    line(f, x1, y, x2, y, c, 2)
    for x in (x1, x2):
        line(f, x, y - 9, x, y + 9, c, 2)
    f.text((x1 + x2) / 2, y + 28, text, 20, c)

# ---------------- Figure 6.1: a spanner turning a nut
f = Fig(780, 380)
nx, ny = 150, 190
f.add('<polygon points="%s" fill="%s" stroke="%s" stroke-width="3"/>' % (
    " ".join("%.1f,%.1f" % (nx + 34 * math.cos(math.radians(30 + 60 * k)), ny + 34 * math.sin(math.radians(30 + 60 * k))) for k in range(6)), GREY, NAVY))
f.add('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (nx, ny, NAVY))
f.add('<rect x="%d" y="%d" width="%d" height="30" rx="12" fill="%s" fill-opacity="0.85"/>' % (nx + 30, ny - 15, 480, BLUE))
arrow(f, 600, ny - 150, 600, ny - 18, RED, 6, 22)
f.text(615, ny - 110, "force F", 22, RED, "start")
dim(f, nx, 600, ny + 70, "perpendicular distance d from the pivot")
f.text(nx, ny + 64, "pivot", 20, NAVY)
f.text(390, 40, "moment = F × d (clockwise here)", 22, NAVY)
f.save(os.path.join(OUT, "fig6-1-spanner-moment.png"))

# ---------------- Figure 6.2: a balanced beam, one force each side
f = Fig(820, 400)
px, by = 410, 200
s = 400                                   # px per metre
f.add('<rect x="100" y="%d" width="680" height="14" fill="%s"/>' % (by, "#A0522D"))
f.add('<path d="M%d,%d l-34,70 l68,0 z" fill="%s"/>' % (px, by + 14, NAVY))
xl, xr = px - 0.5 * s, px + 0.8 * s
for x, wN, col, lab in ((xl, 8, GREEN, "8 N"), (xr, 5, RED, "5 N")):
    f.add('<rect x="%.1f" y="%d" width="60" height="50" fill="%s" fill-opacity="0.85"/>' % (x - 30, by - 50, col))
    arrow(f, x, by - 25, x, by + 90, col, 4, 16)
    f.text(x + (-44 if x < px else 44), by - 60, lab, 22, col)
arrow(f, px, by + 160, px, by + 18, ORANGE, 5, 18)
f.text(px + 16, by + 150, "13 N from the pivot", 20, ORANGE, "start")
dim(f, xl, px, by - 100, "0.50 m", GREY); dim(f, px, xr, by - 100, "0.80 m", GREY)
f.text(410, 36, "8 × 0.50 = 5 × 0.80 = 4.0 N m: balanced", 22, NAVY)
f.save(os.path.join(OUT, "fig6-2-balanced-beam.png"))

# ---------------- Figure 6.3: metre rule experiment with more than one force each side
f = Fig(820, 420)
x0, x1, by = 60, 760, 170
sc = (x1 - x0) / 100.0                     # px per cm
f.add('<rect x="%d" y="%d" width="%d" height="20" fill="#FFF4E6" stroke="%s" stroke-width="2"/>' % (x0, by, x1 - x0, ORANGE))
for c in range(0, 101, 5):
    line(f, x0 + c * sc, by, x0 + c * sc, by + (12 if c % 10 == 0 else 7), NAVY, 1.5)
for c in (0, 50, 100):
    f.text(x0 + c * sc, by - 10, "%d cm" % c, 17, GREY)
px = x0 + 50 * sc
f.add('<path d="M%.1f,%d l-24,52 l48,0 z" fill="%s"/>' % (px, by + 20, NAVY))
f.text(px, by + 98, "pivot at 50 cm", 18, NAVY)
for c, wN, col in ((20, "2.0 N", GREEN), (35, "1.0 N", BLUE), (75, "3.0 N", RED)):
    x = x0 + c * sc
    line(f, x, by + 20, x, by + 140, GREY, 2)
    f.add('<rect x="%.1f" y="%d" width="34" height="40" fill="%s" fill-opacity="0.85"/>' % (x - 17, by + 140, col))
    f.text(x, by + 210, wN, 20, col)
    f.text(x, by + 236, "at %d cm" % c, 17, GREY)
f.text(410, 40, "anticlockwise: 2.0 × 0.30 + 1.0 × 0.15 = 0.75 N m", 20, NAVY)
f.text(410, 70, "clockwise: 3.0 × 0.25 = 0.75 N m", 20, NAVY)
f.save(os.path.join(OUT, "fig6-3-metre-rule-moments.png"))
