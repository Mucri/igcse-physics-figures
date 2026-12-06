"""Figures for Lesson 23 (Consequences of Thermal Energy Transfer). Run: python3 fig_l23.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(23))
SILVER = "#A0AEC0"

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=14):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, size=16):
    line(f, x1, y1, x2, y2, c, w)
    head(f, x2, y2, math.atan2(y2 - y1, x2 - x1), c, size)

def label_line(f, x, y, tx, ty, s, anchor):
    line(f, x, y, tx + (8 if anchor == "start" else -8), ty - 6, GREY, 1.8)
    f.text(tx + (12 if anchor == "start" else -12), ty, s, 17, NAVY, anchor)

# ---------------- Figure 23.1: vacuum flask cross-section
f = Fig(1000, 640)
cx = 500
f.add('<rect x="%d" y="120" width="260" height="450" rx="24" fill="#EDF2F7" stroke="%s" stroke-width="3"/>' % (cx - 130, NAVY))
ox0, ox1, oy0, oy1 = cx - 100, cx + 100, 150, 530
ix0, ix1, iy1 = cx - 76, cx + 76, 506
def U(x0, x1, y0, y1, r):
    return "M%d,%d L%d,%d Q%d,%d %d,%d Q%d,%d %d,%d L%d,%d" % (x0, y0, x0, y1 - r, x0, y1, (x0 + x1) / 2, y1, x1, y1, x1, y1 - r, x1, y0)
f.add('<path d="%s z" fill="#FFFFFF" stroke="%s" stroke-width="6"/>' % (U(ox0, ox1, oy0, oy1, 40), SILVER))
f.add('<path d="%s z" fill="%s" fill-opacity="0.45" stroke="%s" stroke-width="6"/>' % (U(ix0, ix1, oy0, iy1, 34), ORANGE, SILVER))
f.add('<rect x="%d" y="%d" width="%d" height="8" fill="%s"/>' % (ox0 - 3, oy0 - 4, ox1 - ox0 + 6, SILVER))
f.add('<path d="M%d,90 L%d,90 L%d,200 L%d,200 z" fill="#C6A27E" stroke="%s" stroke-width="2.5"/>' % (cx - 96, cx + 96, cx + 70, cx - 70, NAVY))
f.text(cx, 330, "hot or", 18, NAVY, halo=False)
f.text(cx, 354, "cold liquid", 18, NAVY, halo=False)
f.add('<rect x="%d" y="%d" width="40" height="34" fill="#C6A27E" stroke="%s" stroke-width="2"/>' % (cx - 20, oy1 + 2, NAVY))
label_line(f, cx - 60, 130, 330, 80, "plastic stopper", "end")
label_line(f, ox0 + 12, 280, 330, 250, "vacuum", "end")
label_line(f, ix0 - 3, 420, 330, 400, "silvered glass surfaces", "end")
label_line(f, cx - 130, 500, 330, 520, "protective case", "end")
label_line(f, ix1 + 3, 250, 670, 210, "double-walled", "start")
f.text(682, 234, "glass container", 17, NAVY, "start")
label_line(f, cx + 20, oy1 + 18, 670, 580, "insulating support", "start")
f.text(cx, 620, "Vacuum flask (cross-section)", 20, NAVY)
f.save(os.path.join(OUT, "fig23-1-vacuum-flask.png"))

# ---------------- Figure 23.2: typical energy losses from a house (bar chart from percentages)
f = Fig(860, 470)
data = [("walls", 35), ("roof", 25), ("draughts", 15), ("floor", 15), ("windows", 10)]
ax = Axes(f, (110, 70, 660, 300), (0, 5), (0, 40))
ax.grid([], range(0, 41, 10))
ax.axes([], range(0, 41, 10), "", "energy lost / %", origin=False)
for k, (n, v) in enumerate(data):
    X0, X1 = ax.X(k + 0.18), ax.X(k + 0.82)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="1.5"/>' % (X0, ax.Y(v), X1 - X0, ax.Y(0) - ax.Y(v), ORANGE, NAVY))
    f.text(ax.X(k + 0.5), ax.Y(v) - 10, "%d%%" % v, 18, NAVY)
    f.text(ax.X(k + 0.5), ax.Y(0) + 26, n, 18, NAVY)
f.text(440, 450, "Typical energy losses from a house without insulation", 18, NAVY)
f.save(os.path.join(OUT, "fig23-2-house-losses.png"))

# ---------------- Figure 23.3: car engine cooling system
f = Fig(900, 500)
# engine block
f.add('<rect x="90" y="160" width="230" height="200" rx="12" fill="%s" fill-opacity="0.35" stroke="%s" stroke-width="3"/>' % (RED, NAVY))
f.text(205, 250, "hot engine", 20, NAVY, halo=False)
f.text(205, 276, "(burning fuel)", 16, NAVY, halo=False, bold=False)
# radiator with fins
rx0, rx1, ry0, ry1 = 560, 680, 120, 400
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#EDF2F7" stroke="%s" stroke-width="3"/>' % (rx0, ry0, rx1 - rx0, ry1 - ry0, NAVY))
for k in range(1, 18):
    y = ry0 + k * (ry1 - ry0) / 18
    line(f, rx0, y, rx1, y, SILVER, 3)
f.text(620, 100, "radiator", 18, NAVY)
f.text(620, 428, "thin pipes and metal fins", 17, NAVY)
# pipes: hot water out of engine top to radiator top, cool water from radiator bottom back to engine bottom
f.add('<polyline points="320,190 440,190 440,140 560,140" fill="none" stroke="%s" stroke-width="10"/>' % RED)
f.add('<polyline points="560,380 440,380 440,330 320,330" fill="none" stroke="%s" stroke-width="10"/>' % BLUE)
head(f, 520, 140, 0, RED, 22); head(f, 360, 330, math.pi, BLUE, 22)
f.text(440, 120, "hot water", 17, RED)
f.text(440, 410, "cooler water", 17, BLUE)
f.add('<circle cx="440" cy="355" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY)
f.text(470, 362, "pump", 16, NAVY, "start")
# air flow through radiator
for y in (170, 260, 350):
    arrow(f, 760, y, 700, y, GREEN, 4, 16)
for y in (215, 305):
    arrow(f, 540, y, 470, y, GREY, 3, 14)
f.text(790, 230, "cool air", 17, GREEN, "start")
f.text(790, 254, "(and fan)", 17, GREEN, "start")
f.text(470, 262, "warm air", 16, GREY, "end")
f.text(450, 470, "Energy: engine → water (conduction) → fins → air flowing past", 17, NAVY)
f.save(os.path.join(OUT, "fig23-3-car-cooling.png"))
print("saved")
