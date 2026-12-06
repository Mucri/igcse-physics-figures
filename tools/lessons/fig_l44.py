"""Figures for Lesson 44 (Force on a current-carrying conductor). Run: python3 fig_l44.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(44))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def wire_end(f, x, y, out, r=18):
    f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, r, NAVY))
    if out: f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, NAVY))
    else:
        d = r * 0.55
        C.L(f, x - d, y - d, x + d, y + d, NAVY, 3); C.L(f, x + d, y - d, x - d, y + d, NAVY, 3)

# ---------------- Figure 44.1: wire between poles: force direction and the effect of reversing
f = Fig(940, 400)
for k, (into, title) in enumerate(((True, "(a) current into the page: force down"), (False, "(b) current reversed: force up"))):
    ox = 30 + k * 470
    f.add('<rect x="%d" y="100" width="90" height="180" fill="%s"/>' % (ox, RED))
    f.add('<rect x="%d" y="100" width="90" height="180" fill="%s"/>' % (ox + 320, BLUE))
    f.text(ox + 45, 200, "N", 30, "#FFFFFF", halo=False); f.text(ox + 365, 200, "S", 30, "#FFFFFF", halo=False)
    for y in (130, 170, 210, 250):
        C.L(f, ox + 95, y, ox + 315, y, GREY, 1.5, "6,5"); C.ahead(f, ox + 300, y, 0, GREY, 9)
    cx, cy = ox + 205, 190
    wire_end(f, cx, cy, not into)
    if into:
        C.L(f, cx, cy + 22, cx, cy + 110, RED, 5); C.ahead(f, cx, cy + 118, math.pi / 2, RED, 18)
        lab(f, cx + 16, cy + 110, "F", RED, "start", 20)
    else:
        C.L(f, cx, cy - 22, cx, cy - 110, RED, 5); C.ahead(f, cx, cy - 118, -math.pi / 2, RED, 18)
        lab(f, cx + 16, cy - 100, "F", RED, "start", 20)
    lab(f, ox + 205, 40, title, NAVY, size=16)
lab(f, 470, 385, "Reversing the current, or reversing the field, reverses the force.", GREY, size=15)
f.save(os.path.join(OUT, "fig44-1-force-on-wire.png"))

# ---------------- Figure 44.2: Fleming's left-hand rule as three arrows
f = Fig(900, 420)
ox, oy = 360, 270
C.L(f, ox, oy, ox, oy - 170, RED, 5); C.ahead(f, ox, oy - 176, -math.pi / 2, RED, 18)          # thumb: force (up)
C.L(f, ox, oy, ox + 180, oy, BLUE, 5); C.ahead(f, ox + 186, oy, 0, BLUE, 18)                  # first: field (right)
C.L(f, ox, oy, ox - 110, oy + 95, ORANGE, 5); C.ahead(f, ox - 114, oy + 99, math.atan2(95, -110), ORANGE, 18)   # second: current (into the page, drawn obliquely)
lab(f, ox + 14, oy - 186, "thuMb: force (Motion)", RED, "start", 17)
lab(f, ox + 196, oy + 6, "First finger: Field (N to S)", BLUE, "start", 17)
lab(f, 60, oy + 130, "seCond finger: Current (+ to −)", ORANGE, "start", 17)
lab(f, 450, 36, "Fleming's left-hand rule (motor rule)", NAVY, size=18)
f.save(os.path.join(OUT, "fig44-2-left-hand-rule.png"))

# ---------------- Figure 44.3: beams of charged particles in a magnetic field into the page
f = Fig(900, 460)
x0, x1, y0, y1 = 250, 760, 60, 400
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#F7FAFC" stroke="#CBD5E0" stroke-width="2"/>' % (x0, y0, x1 - x0, y1 - y0))
for xx in range(x0 + 30, x1, 60):
    for yy in range(y0 + 30, y1, 60):
        C.L(f, xx - 7, yy - 7, xx + 7, yy + 7, GREY, 2); C.L(f, xx + 7, yy - 7, xx - 7, yy + 7, GREY, 2)
lab(f, (x0 + x1) / 2, y1 + 30, "magnetic field into the page (×)", GREY, size=15)
cy = 230; R = 260
for sign, col, name in ((1, RED, "positive particles: force up"), (-1, BLUE, "negative particles: force down")):
    C.L(f, 60, cy + sign * -6, x0, cy + sign * -6, col, 4)
    th = np.linspace(0, 1.05, 80)
    xs = x0 + R * np.sin(th); ys = cy + sign * -6 - sign * R * (1 - np.cos(th))
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="4"/>' % (" ".join("%.1f,%.1f" % (a, b) for a, b in zip(xs, ys)), col))
    C.ahead(f, xs[-1], ys[-1], math.atan2(ys[-1] - ys[-3], xs[-1] - xs[-3]), col, 14)
    lab(f, xs[-1] + 10, ys[-1] + (-10 if sign > 0 else 24), name, col, "start" if xs[-1] < 700 else "end", 15)
C.ahead(f, 150, cy - 6, 0, NAVY, 12); C.ahead(f, 150, cy + 6, 0, NAVY, 12)
lab(f, 130, cy - 30, "beams enter", NAVY, size=15); lab(f, 130, cy + 40, "moving right", NAVY, size=15)
f.save(os.path.join(OUT, "fig44-3-charged-beams.png"))
print("saved")
