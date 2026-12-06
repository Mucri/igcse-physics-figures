"""Figures for Lesson 35 (Resistance). Run: python3 fig_l35.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(35))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def meter(f, x, y, ch):
    f.add('<circle cx="%d" cy="%d" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, NAVY))
    f.text(x, y + 7, ch, 20, NAVY, halo=False)

def dot(f, x, y):
    f.add('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (x, y, NAVY))

# ---------------- Figure 35.1: circuit to measure resistance
f = Fig(860, 460)
x0, y0, x1, y1 = 150, 120, 690, 330
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="3"/>' % (x0, y0, x1 - x0, y1 - y0, NAVY))
# battery of two cells at top
f.add('<rect x="270" y="95" width="80" height="50" fill="#FFFFFF"/>')
for xx in (280, 320):
    line(f, xx, y0 - 22, xx, y0 + 22, NAVY, 3); line(f, xx + 12, y0 - 11, xx + 12, y0 + 11, NAVY, 7)
f.text(310, 80, "battery", 15, NAVY)
# variable resistor at top right
f.add('<rect x="470" y="%d" width="80" height="26" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (y0 - 13, NAVY))
line(f, 460, y0 + 26, 560, y0 - 26, NAVY, 2.5)
f.add('<path d="M560,%d l-14,2 l8,10 z" fill="%s"/>' % (y0 - 26, NAVY))
f.text(510, 80, "variable resistor", 15, NAVY)
# ammeter on the right side
f.add('<rect x="%d" y="200" width="10" height="50" fill="#FFFFFF"/>' % (x1 - 5))
meter(f, x1, 225, "A")
# resistor (test wire) at bottom
f.add('<rect x="360" y="%d" width="120" height="30" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (y1 - 15, NAVY))
f.text(420, y1 + 50, "resistor or test wire, R", 15, NAVY)
# voltmeter across resistor
f.add('<polyline points="320,%d 320,410 400,410" fill="none" stroke="%s" stroke-width="3"/>' % (y1, NAVY))
f.add('<polyline points="440,410 520,410 520,%d" fill="none" stroke="%s" stroke-width="3"/>' % (y1, NAVY))
meter(f, 420, 410, "V"); dot(f, 320, y1); dot(f, 520, y1)
f.text(x1 - 30, 222, "ammeter:", 15, NAVY, "end")
f.text(x1 - 30, 242, "current I", 15, NAVY, "end")
f.text(560, 420, "voltmeter: p.d. V", 15, NAVY, "start")
f.text(430, 30, "R = V / I", 22, RED)
f.save(os.path.join(OUT, "fig35-1-measuring-resistance.png"))

# ---------------- Figure 35.2: I-V graphs
f = Fig(960, 400)
def panel(ox, title, fn, color, note):
    ax = Axes(f, (ox + 20, 60, 240, 240), (-1, 1), (-1, 1))
    ax.axes([], [], "V", "I", origin=False)
    ax.func(fn, color, 4, n=801)
    f.text(ox + 150, 345, title, 17, NAVY)
    f.text(ox + 150, 370, note, 14, GREY)
panel(10, "(a) Resistor (constant R)", lambda v: 0.85 * v, BLUE, "straight line through the origin")
panel(330, "(b) Filament lamp", lambda v: math.copysign(0.9 * abs(v) ** 0.55, v), ORANGE, "gradient decreases: R increases")
panel(650, "(c) Diode", lambda v: 0.02 * (math.exp(v / 0.13) - 1) if v > 0 else -0.004 * (1 - math.exp(v / 0.13)), GREEN, "current in one direction only")
f.save(os.path.join(OUT, "fig35-2-iv-graphs.png"))

# ---------------- Figure 35.3: resistance against length and against cross-sectional area
f = Fig(960, 430)
L = np.array([0.20, 0.40, 0.60, 0.80, 1.00])
R = 4.0 * L      # 4.0 ohm per metre
ax = Axes(f, (80, 60, 300, 270), (0, 1.1), (0, 5))
ax.grid([0.2, 0.4, 0.6, 0.8, 1.0], [1, 2, 3, 4, 5])
ax.axes([0.2, 0.4, 0.6, 0.8, 1.0], [1, 2, 3, 4, 5], "length / m", "R / Ω", origin=False)
ax.func(lambda x: 4.0 * x, BLUE, 3, xr=(0, 1.05))
for l, r in zip(L, R):
    ax.dot(l, r, RED, 6)
f.text(240, 400, "(a) R ∝ length (same wire)", 17, NAVY)
A = np.array([0.1, 0.2, 0.3, 0.4, 0.5])   # mm^2
RA = 0.8 / A
ax2 = Axes(f, (530, 60, 270, 270), (0, 0.55), (0, 9))
ax2.grid([0.1, 0.2, 0.3, 0.4, 0.5], [2, 4, 6, 8])
ax2.axes([0.1, 0.2, 0.3, 0.4, 0.5], [2, 4, 6, 8], "area / mm²", "R / Ω", origin=False)
ax2.func(lambda a: 0.8 / a, BLUE, 3, xr=(0.09, 0.55))
for a, r in zip(A, RA):
    ax2.dot(a, r, RED, 6)
f.text(680, 400, "(b) R ∝ 1/area (same length)", 17, NAVY)
f.save(os.path.join(OUT, "fig35-3-length-and-area.png"))
print("saved", RA)
