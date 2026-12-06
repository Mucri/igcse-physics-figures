"""Figures for Lesson 33 (Electric Current). Run: python3 fig_l33.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(33))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=13):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def cell(f, x, y):  # horizontal wire, cell with long (+) plate on the left
    f.add('<rect x="%d" y="%d" width="22" height="50" fill="#FFFFFF"/>' % (x - 6, y - 25))
    line(f, x, y - 22, x, y + 22, NAVY, 3); line(f, x + 12, y - 11, x + 12, y + 11, NAVY, 7)

def lamp(f, x, y):
    f.add('<circle cx="%d" cy="%d" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, NAVY))
    line(f, x - 13, y - 13, x + 13, y + 13, NAVY, 2.5); line(f, x + 13, y - 13, x - 13, y + 13, NAVY, 2.5)

def meter(f, x, y, ch):
    f.add('<circle cx="%d" cy="%d" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, NAVY))
    f.text(x, y + 7, ch, 20, NAVY, halo=False)

# ---------------- Figure 33.1: (a) ammeter in series (b) analogue scale (c) digital ammeter
f = Fig(960, 460)
f.text(170, 40, "(a) Ammeter in series", 18, NAVY)
f.add('<rect x="40" y="110" width="260" height="190" fill="none" stroke="%s" stroke-width="3"/>' % NAVY)
cell(f, 160, 110); lamp(f, 300, 205); meter(f, 170, 300, "A")
f.text(160, 76, "cell", 15, NAVY)
f.text(330, 210, "lamp", 15, NAVY, "start")
f.text(170, 345, "ammeter", 15, NAVY)
f.text(170, 390, "the same current flows", 15, GREY)
f.text(170, 410, "through the ammeter and the lamp", 15, GREY)
# (b) analogue dial 0-1 A
cx, cy, R = 520, 270, 130
f.text(cx, 40, "(b) Analogue ammeter", 18, NAVY)
f.add('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="3"/>' % (cx - R, cy, R, R, cx + R, cy, NAVY))
for k in range(0, 51):
    a = math.pi - k / 50 * math.pi
    r0 = R - (16 if k % 10 == 0 else (11 if k % 5 == 0 else 7))
    line(f, cx + r0 * math.cos(a), cy - r0 * math.sin(a), cx + R * math.cos(a), cy - R * math.sin(a), NAVY, 2 if k % 5 else 2.5)
    if k % 10 == 0:
        f.text(cx + (R - 34) * math.cos(a), cy - (R - 34) * math.sin(a) + 6, "%.1f" % (k / 50), 15, NAVY)
val = 0.64
a = math.pi - val * math.pi
line(f, cx, cy, cx + (R - 4) * math.cos(a), cy - (R - 4) * math.sin(a), RED, 3)
f.add('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (cx, cy, NAVY))
f.text(cx, cy + 34, "A (range 0–1 A)", 16, NAVY)
f.text(cx, cy + 60, "reading: 0.64 A", 16, RED)
f.text(cx, cy + 84, "read with your eye directly above the needle", 14, GREY)
# (c) digital ammeter
ox = 740
f.text(ox + 100, 40, "(c) Digital ammeter", 18, NAVY)
f.add('<rect x="%d" y="110" width="200" height="200" rx="14" fill="#2D3748"/>' % ox)
f.add('<rect x="%d" y="130" width="170" height="64" rx="6" fill="#C6F6D5"/>' % (ox + 15))
f.text(ox + 100, 177, "0.64", 34, NAVY, halo=False)
f.text(ox + 100, 232, "range: 2 A  /  200 mA", 14, "#FFFFFF", halo=False)
f.add('<circle cx="%d" cy="275" r="11" fill="%s"/><circle cx="%d" cy="275" r="11" fill="%s"/>' % (ox + 60, RED, ox + 140, NAVY))
f.text(ox + 100, 345, "use the lowest range that", 15, GREY)
f.text(ox + 100, 365, "is bigger than the current", 15, GREY)
f.save(os.path.join(OUT, "fig33-1-ammeters.png"))

# ---------------- Figure 33.2: conventional current and electron flow
f = Fig(760, 440)
x0, y0, x1, y1 = 120, 110, 640, 330
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="3"/>' % (x0, y0, x1 - x0, y1 - y0, NAVY))
cell(f, 380, y0); lamp(f, 380, y1)
f.text(368, y0 - 36, "+", 22, RED); f.text(400, y0 - 36, "−", 22, BLUE)
# conventional current: clockwise? + on left -> current leaves + terminal to the left, goes down left side, right along bottom, up right side
for (xa, ya, xb, yb) in [(x0, 170, x0, 270), (500, y1, 600, y1), (x1, 270, x1, 170), (300, y0, 200, y0)]:
    line(f, xa - (14 if xa == xb and xa == x0 else (-14 if xa == xb else 0)), ya + (0 if xa == xb else 14 if ya == y1 else -14),
         xb - (14 if xa == xb and xa == x0 else (-14 if xa == xb else 0)), yb + (0 if xa == xb else 14 if ya == y1 else -14), RED, 3)
    a = math.atan2(yb - ya, xb - xa)
    head(f, xb - (14 if xa == xb and xa == x0 else (-14 if xa == xb else 0)), yb + (0 if xa == xb else 14 if ya == y1 else -14), a, RED, 13)
for (xa, ya, xb, yb) in [(x0, 270, x0, 170), (600, y1, 500, y1), (x1, 170, x1, 270), (200, y0, 300, y0)]:
    off = 16
    dx = off if xa == xb and xa == x0 else (-off if xa == xb else 0)
    dy = 0 if xa == xb else (-off if ya == y1 else off)
    line(f, xa + dx, ya + dy, xb + dx, yb + dy, BLUE, 3, "8,5")
    head(f, xb + dx, yb + dy, math.atan2(yb - ya, xb - xa), BLUE, 13)
f.text(380, 400, "red: conventional current, + to −", 17, RED)
f.text(380, 425, "blue dashed: electron flow, − to +", 17, BLUE)
f.save(os.path.join(OUT, "fig33-2-conventional-current.png"))

# ---------------- Figure 33.3: voltage-time graphs for d.c. and a.c.
f = Fig(940, 420)
ax = Axes(f, (80, 70, 340, 260), (0, 0.04), (-14, 14))
ax.grid([0.01, 0.02, 0.03, 0.04], [-10, -5, 0, 5, 10])
ax.axes([], [-10, -5, 5, 10], "t / s", "V / V", origin=False)
for t in [0.01, 0.02, 0.03, 0.04]: ax.label(t, -14, "%g" % t, dy=24, color="#4A5568", size=16, bold=False)
ax.func(lambda t: 9.0, BLUE, 4)
f.text(250, 390, "(a) d.c.: constant, one direction", 17, NAVY)
ax2 = Axes(f, (540, 70, 340, 260), (0, 0.04), (-14, 14))
ax2.grid([0.01, 0.02, 0.03, 0.04], [-10, -5, 0, 5, 10])
ax2.axes([], [-10, -5, 5, 10], "t / s", "V / V", origin=False)
for t in [0.01, 0.02, 0.03, 0.04]: ax2.label(t, -14, "%g" % t, dy=24, color="#4A5568", size=16, bold=False)
ax2.func(lambda t: 12 * math.sin(2 * math.pi * 50 * t), ORANGE, 4)
f.text(710, 390, "(b) a.c.: keeps reversing (50 Hz)", 17, NAVY)
f.save(os.path.join(OUT, "fig33-3-dc-and-ac.png"))
print("saved")
