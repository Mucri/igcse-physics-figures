"""Figures for Lesson 3 (Mass and Weight). Run: python3 fig_l03.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(3))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 3.1: weight of a 60 kg person on different bodies (W = mg)
m = 60
bodies = [("Moon", 1.6, GREY), ("Mars", 3.7, RED), ("Earth", 9.8, BLUE), ("Jupiter", 25.0, ORANGE)]
f = Fig(820, 520)
ax = Axes(f, (120, 60, 620, 360), (0, 4), (0, 1600))
ax.grid([], range(0, 1601, 200))
ax.axes(yticks=range(0, 1601, 400), xlabel="", ylabel="weight / N", size=16)
for k, (name, g, col) in enumerate(bodies):
    x = 0.5 + k
    W = m * g
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.85"/>'
          % (ax.X(x - 0.3), ax.Y(W), ax.X(x + 0.3) - ax.X(x - 0.3), ax.Y(0) - ax.Y(W), col))
    ax.label(x, W, "%g N" % W, dy=-12, size=19, color=col)
    ax.label(x, 0, name, dy=28, size=19)
    ax.label(x, 0, "g = %g N/kg" % g, dy=52, size=16, color=GREY, bold=False)
f.text(430, 40, "mass 60 kg everywhere", 20, NAVY)
f.save(os.path.join(OUT, "fig3-1-weight-on-planets.png"))

# ---------------- Figure 3.2: a beam balance comparing an unknown mass with standard masses
f = Fig(760, 420)
px, py = 380, 120
line(f, px, py, px, 360, NAVY, 6)                      # stand
f.add('<path d="M%d,%d l-80,30 l160,0 z" fill="%s"/>' % (px, 360, NAVY))
f.add('<path d="M%d,%d l-14,24 l28,0 z" fill="%s"/>' % (px, py - 2, ORANGE))   # pivot
line(f, 130, py, 630, py, NAVY, 7)                     # beam (level)
for x in (150, 610):
    line(f, x, py, x - 50, 250, GREY, 2); line(f, x, py, x + 50, 250, GREY, 2)
    f.add('<path d="M%d,250 q50,30 100,0 z" fill="#ffffff" stroke="%s" stroke-width="3"/>' % (x - 50, NAVY))
# unknown object (left), standard masses (right)
f.add('<rect x="122" y="214" width="56" height="36" rx="6" fill="%s" fill-opacity="0.8"/>' % ORANGE)
f.text(150, 200, "object", 20, ORANGE)
for k, (w, h) in enumerate([(30, 30), (24, 22), (18, 14)]):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (568 + k * 30, 250 - h, w, h, GREY))
f.text(610, 200, "standard masses", 20, GREY)
f.text(px, 70, "beam level: masses (and weights) are equal", 21, NAVY)
f.text(px, 410, "pivot at the centre of the beam", 18, GREY)
f.save(os.path.join(OUT, "fig3-2-beam-balance.png"))

# ---------------- Figure 3.3: the Earth's gravitational field (field lines point to the centre)
f = Fig(760, 560)
cx, cy, R = 380, 290, 120
f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (cx, cy, R, BLUE, BLUE))
f.text(cx, cy + 8, "Earth", 26, BLUE)
for k in range(12):
    a = 2 * math.pi * k / 12 + 0.26
    arrow(f, cx + 250 * math.cos(a), cy + 250 * math.sin(a), cx + (R + 12) * math.cos(a), cy + (R + 12) * math.sin(a), GREEN, 3, 16)
# a mass in the field and its weight
am = 2 * math.pi * 10 / 12 + 0.26
mx, my = cx + 232 * math.cos(am), cy + 232 * math.sin(am)
f.add('<circle cx="%.1f" cy="%.1f" r="16" fill="%s"/>' % (mx, my, ORANGE))
arrow(f, mx, my, cx + 168 * math.cos(am), cy + 168 * math.sin(am), ORANGE, 5, 18)
f.text(mx + 26, my - 14, "mass m", 20, ORANGE, "start")
f.text(mx + 26, my + 12, "weight W = mg", 20, ORANGE, "start")
f.text(cx, 30, "field lines show the direction of the force on a mass", 20, GREEN)
f.save(os.path.join(OUT, "fig3-3-gravitational-field.png"))
