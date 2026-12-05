"""Figures for Lesson 5 (Effects of Forces). Run: python3 fig_l05.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(5))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 5.1: two forces along a line and their resultant
f = Fig(820, 360)
cx, cy = 410, 120
f.add('<circle cx="%d" cy="%d" r="40" fill="%s" fill-opacity="0.85"/>' % (cx, cy, GREY))
arrow(f, cx - 40, cy, cx - 40 - 5 * 50, cy, BLUE, 6, 22)
arrow(f, cx + 40, cy, cx + 40 + 3 * 50, cy, RED, 6, 22)
f.text(cx - 40 - 125, cy - 22, "5 N", 26, BLUE)
f.text(cx + 40 + 75, cy - 22, "3 N", 26, RED)
f.text(cx, 260, "resultant = 5 N − 3 N = 2 N to the left", 24, NAVY)
arrow(f, cx + 50, 310, cx + 50 - 2 * 50, 310, GREEN, 6, 22)
f.text(cx + 70, 318, "2 N", 24, GREEN, "start")
f.save(os.path.join(OUT, "fig5-3-resultant-along-a-line.png"))

# ---------------- Figure 5.2: apparatus for a load-extension experiment
f = Fig(760, 560)
# clamp stand
f.add('<rect x="80" y="500" width="260" height="22" fill="%s"/>' % NAVY)
line(f, 120, 500, 120, 60, NAVY, 8)
line(f, 120, 80, 330, 80, NAVY, 7)
# spring
top, n, w = 84, 14, 26
pts = [(330, top)]
for k in range(n):
    pts.append((330 + (w if k % 2 == 0 else -w), top + 20 + 14 * k))
pts.append((330, top + 20 + 14 * n))
f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>' % (" ".join("%.1f,%.1f" % p for p in pts), BLUE))
ybot = top + 20 + 14 * n
# pointer and masses
line(f, 330, ybot, 330, ybot + 20, BLUE, 3)
line(f, 330, ybot + 10, 440, ybot + 10, RED, 3)
for k in range(3):
    f.add('<rect x="300" y="%d" width="60" height="22" fill="%s" stroke="#ffffff" stroke-width="2"/>' % (ybot + 20 + 22 * k, GREY))
# metre rule
f.add('<rect x="440" y="70" width="36" height="420" fill="#FFF4E6" stroke="%s" stroke-width="2"/>' % ORANGE)
for k in range(0, 41):
    yy = 80 + k * 10
    line(f, 440, yy, 440 + (18 if k % 5 == 0 else 9), yy, NAVY, 1.5)
f.text(500, 240, "pointer", 20, RED, "start")
f.text(500, 266, "read against", 20, RED, "start")
f.text(500, 292, "the metre rule", 20, RED, "start")
f.text(330, ybot + 112, "slotted masses", 20, GREY)
f.text(330, ybot + 136, "(the load)", 20, GREY)
f.text(260, 150, "spring", 20, BLUE, "end")
f.text(380, 40, "extension = stretched length − original length", 21, NAVY)
f.save(os.path.join(OUT, "fig5-1-spring-apparatus.png"))

# ---------------- Figure 5.3: extension-load graph with the limit of proportionality
k = 0.5   # N/cm  -> extension = F / k
f = Fig(820, 540)
ax = Axes(f, (100, 70, 620, 370), (0, 9), (0, 26))
ax.grid(range(0, 10), range(0, 27, 2))
ax.axes(xticks=range(0, 10, 1), yticks=range(0, 27, 4), xlabel="load / N", ylabel="extension / cm", size=16)
Fl = 6.0
ax.func(lambda F: F / k, BLUE, 4, xr=(0, Fl))
ax.func(lambda F: Fl / k + (F - Fl) / k + 1.6 * (F - Fl) ** 2, BLUE, 4, xr=(Fl, 7.8))
for F in range(0, 7):
    ax.dot(F, F / k, NAVY, 5)
ax.dot(Fl, Fl / k, RED, 8)
ax.label(Fl, Fl / k, "limit of proportionality", dx=-14, dy=-8, size=18, color=RED, anchor="end")
ax.line(4, 0, 4, 8, ORANGE, 2, "6,5"); ax.line(0, 8, 4, 8, ORANGE, 2, "6,5")
ax.label(4, 8, "4 N gives 8 cm", dx=14, dy=26, size=18, color=ORANGE, anchor="start")
ax.label(6.3, 4.0, "straight line through the origin:", size=17, color=BLUE, anchor="start")
ax.label(6.3, 2.4, "extension ∝ load", size=17, color=BLUE, anchor="start")
f.save(os.path.join(OUT, "fig5-2-extension-load-graph.png"))

# ---------------- Figure 5.4: circular motion - force towards the centre, perpendicular to the velocity
f = Fig(760, 520)
cx, cy, R = 330, 270, 180
f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="10,8"/>' % (cx, cy, R, GREY))
f.add('<circle cx="%d" cy="%d" r="6" fill="%s"/>' % (cx, cy, NAVY))
f.text(cx, cy + 30, "centre", 19, NAVY)
for ang in (-35, 200):
    a = math.radians(ang)
    px, py = cx + R * math.cos(a), cy + R * math.sin(a)
    f.add('<circle cx="%.1f" cy="%.1f" r="18" fill="%s"/>' % (px, py, ORANGE))
    arrow(f, px, py, px - 120 * math.sin(a), py + 120 * math.cos(a), GREEN, 5, 18)   # velocity (tangent)
    arrow(f, px, py, px + 0.55 * (cx - px), py + 0.55 * (cy - py), RED, 5, 18)              # force to centre
a = math.radians(-35); px, py = cx + R * math.cos(a), cy + R * math.sin(a)
f.text(px - 120 * math.sin(a) + 16, py + 120 * math.cos(a) + 8, "velocity", 21, GREEN, "start")
f.text(px - 70, py + 60, "force", 21, RED, "end")
f.text(380, 500, "the force is at right angles to the motion, towards the centre", 20, NAVY)
f.save(os.path.join(OUT, "fig5-4-circular-motion.png"))
