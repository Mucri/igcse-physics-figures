"""Figures for Lesson 13 (Pressure). Run: python3 fig_l13.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(13))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 13.1: the same brick (weight 60 N) on its large face and on its end
f = Fig(840, 430)
g = 340
line(f, 30, g, 810, g, NAVY, 3)
# (a) lying flat: 0.20 m x 0.10 m face down, 0.06 m tall -> drawn 200 x 60
f.add('<rect x="110" y="%d" width="200" height="60" fill="%s" fill-opacity="0.75" stroke="%s" stroke-width="2"/>' % (g - 60, RED, NAVY))
arrow(f, 210, g - 60, 210, g - 150, NAVY, 0.1, 0.1)
arrow(f, 210, g - 150, 210, g - 64, NAVY, 5, 18)
f.text(224, g - 120, "60 N", 19, NAVY, "start")
for x in range(120, 311, 30):
    arrow(f, x, g + 6, x, g + 34, BLUE, 2.5, 10)
f.text(210, g + 62, "area 0.020 m²: p = 3000 Pa", 19, BLUE)
f.text(210, 40, "(a) lying flat", 21, NAVY); f.text(210, 68, "large area, small pressure", 18, GREEN)
# (b) standing on end: 0.10 m x 0.06 m face down, 0.20 m tall -> drawn 60 x 200
f.add('<rect x="580" y="%d" width="60" height="200" fill="%s" fill-opacity="0.75" stroke="%s" stroke-width="2"/>' % (g - 200, RED, NAVY))
arrow(f, 610, g - 240, 610, g - 204, NAVY, 5, 18)
f.text(624, g - 220, "60 N", 19, NAVY, "start")
for x in (585, 600, 615, 630):
    arrow(f, x, g + 6, x, g + 50, BLUE, 3.5, 12)
f.text(610, g + 78, "area 0.0060 m²: p = 10 000 Pa", 19, BLUE)
f.text(610, 40, "(b) standing on end", 21, NAVY); f.text(610, 68, "small area, large pressure", 18, RED)
f.save(os.path.join(OUT, "fig13-1-brick-pressure.png"))

# ---------------- Figure 13.2: water jets from holes in a bottle (deeper hole, faster jet)
f = Fig(820, 480)
bx, top, bot, bw = 140, 70, 400, 150
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.25" stroke="none"/>' % (bx, top + 20, bw, bot - top - 20, BLUE))
f.add('<path d="M%d,%d L%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="4"/>' % (bx, top, bx, bot, bx + bw, bot, bx + bw, top, NAVY))
line(f, bx, top + 20, bx + bw, top + 20, BLUE, 2.5)
f.text(bx + bw / 2, top + 10, "water surface", 17, BLUE)
g = 9.8
for depth_px, col in ((90, GREEN), (180, ORANGE), (270, RED)):
    y0 = top + 20 + depth_px
    h = depth_px / 100.0                    # depth in arbitrary units
    v = math.sqrt(2 * g * h)                 # speed grows with depth
    xs = np.linspace(0, 1.0, 60)              # every jet drawn for the same time
    pts = []
    for t in xs:
        x = bx + bw + 60 * v * t
        y = y0 + 0.5 * g * 22 * t * t
        pts.append("%.1f,%.1f" % (x, y))
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (" ".join(pts), BLUE))
    f.add('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (bx + bw, y0, col))
    line(f, bx - 20, top + 20, bx - 20, y0, col, 2.5)
    line(f, bx - 28, y0, bx - 12, y0, col, 2.5)
f.text(bx - 30, top + 20 + 90 - 30, "shallow", 17, GREEN, "end")
f.text(bx - 30, top + 20 + 270 - 10, "deep", 17, RED, "end")
f.text(600, 60, "the deepest hole has the fastest,", 19, NAVY)
f.text(600, 86, "longest jet: pressure increases with depth", 19, NAVY)
f.text(600, 112, "(each jet drawn for the same time after leaving)", 16, GREY)
f.save(os.path.join(OUT, "fig13-2-bottle-jets.png"))

# ---------------- Figure 13.3: pressure due to the liquid against depth for water and oil (Delta p = rho g Delta h)
f = Fig(860, 500)
ax = Axes(f, (120, 70, 600, 340), (0, 10), (0, 100))
ax.grid(range(0, 11, 2), range(0, 101, 20))
ax.axes(xticks=range(0, 11, 2), yticks=range(0, 101, 20), xlabel="depth / m", ylabel="pressure due to liquid / kPa", size=16)
ax.func(lambda h: 1000 * 9.8 * h / 1000, BLUE, 4)
ax.func(lambda h: 800 * 9.8 * h / 1000, ORANGE, 4)
ax.label(9.8, 1000 * 9.8 * 9.8 / 1000, "water, ρ = 1000 kg/m³", dx=-6, dy=-14, size=18, color=BLUE, anchor="end")
ax.label(9.8, 52, "oil, ρ = 800 kg/m³", dx=-6, dy=0, size=18, color=ORANGE, anchor="end")
ax.dot(5, 49, BLUE); ax.line(5, 0, 5, 49, GREY, 2, "6,5"); ax.line(0, 49, 5, 49, GREY, 2, "6,5")
f.text(430, 488, "straight lines through the origin: Δp ∝ Δh; the denser liquid gives the steeper line", 16, NAVY)
f.save(os.path.join(OUT, "fig13-3-pressure-depth-graph.png"))
