"""Figures for Lesson 47 (The atom). Run: python3 fig_l47.py
Alpha-particle paths are integrated numerically for a repulsive inverse-square force from a fixed nucleus."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(47))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 47.1: model of an atom (not to scale)
f = Fig(900, 440)
cx, cy = 300, 220
for r in (70, 130):
    f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#CBD5E0" stroke-width="2" stroke-dasharray="6,5"/>' % (cx, cy, r))
pts = [(-9, -8, 1), (8, -9, 0), (-10, 9, 0), (9, 8, 1), (0, 0, 1), (0, -16, 0), (16, 2, 0)]
for dx, dy, p in pts:
    f.add('<circle cx="%d" cy="%d" r="10" fill="%s" stroke="#FFFFFF" stroke-width="1.5"/>' % (cx + dx, cy + dy, RED if p else GREY))
for r, n in ((70, 2), (130, 1)):
    for k in range(n):
        a = 2 * math.pi * k / n + 0.6
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        f.add('<circle cx="%.1f" cy="%.1f" r="8" fill="%s"/>' % (ex, ey, BLUE))
        f.text(ex, ey + 5, "−", 14, "#FFFFFF", halo=False)
lab(f, 600, 120, "nucleus: protons (red, +)", NAVY, "start"); lab(f, 600, 142, "and neutrons (grey, no charge)", NAVY, "start")
C.L(f, 596, 128, cx + 22, cy - 6, GREY, 1.5)
lab(f, 600, 290, "electrons (blue, −)", BLUE, "start"); lab(f, 600, 312, "in orbit around the nucleus", NAVY, "start")
C.L(f, 596, 296, cx + 130 * math.cos(0.6) + 10, cy + 130 * math.sin(0.6), GREY, 1.5)
lab(f, cx, 425, "lithium-7 (3 protons, 4 neutrons, 3 electrons), not to scale", GREY, size=15)
f.save(os.path.join(OUT, "fig47-1-atom-model.png"))

# ---------------- Figure 47.2: alpha-scattering apparatus (plan view)
f = Fig(900, 440)
cx, cy = 450, 230
f.add('<circle cx="%d" cy="%d" r="170" fill="#F7FAFC" stroke="%s" stroke-width="3" stroke-dasharray="8,6"/>' % (cx, cy, GREY))
lab(f, cx, 40, "vacuum chamber", GREY, size=15)
f.add('<rect x="110" y="205" width="70" height="50" fill="#4A5568"/>')
lab(f, 145, 290, "alpha source", NAVY, size=15); lab(f, 145, 310, "in lead block", NAVY, size=15)
C.L(f, 182, 230, cx - 8, 230, RED, 3); C.ahead(f, cx - 40, 230, 0, RED, 12)
f.add('<rect x="%d" y="150" width="6" height="160" fill="#D69E2E"/>' % (cx - 3))
lab(f, cx + 12, 140, "thin gold foil", "#B7791F", "start", 15)
# microscope + fluorescent screen on a rotating arm
for ang in (25, -60):
    a = math.radians(ang)
    sx, sy = cx + 170 * math.cos(a), cy - 170 * math.sin(a)
    C.L(f, cx + 8 * math.cos(a), cy - 8 * math.sin(a), sx - 14 * math.cos(a), sy + 14 * math.sin(a), RED, 2, "6,5")
    f.add('<g transform="translate(%.1f,%.1f) rotate(%.1f)"><rect x="-6" y="-26" width="12" height="52" fill="%s"/><rect x="6" y="-12" width="60" height="24" fill="%s"/></g>' % (sx, sy, -ang, GREEN, NAVY))
lab(f, 700, 110, "fluorescent screen and", NAVY, "start", 15); lab(f, 700, 130, "microscope: count flashes", NAVY, "start", 15)
lab(f, 700, 150, "at each angle", NAVY, "start", 15)
f.save(os.path.join(OUT, "fig47-2-scattering-apparatus.png"))

# ---------------- Figure 47.3: computed alpha paths near a gold nucleus
f = Fig(900, 460)
cx, cy = 560, 230
k = 120.0      # strength of the repulsion (px^3/step^2 scale)
def path(b):
    x, y = -520.0, b; vx, vy = 6.0, 0.0
    pts = []; dt = 0.25
    for i in range(20000):
        r2 = x * x + y * y; r = math.sqrt(r2)
        ax, ay = k * x / r2 / r, k * y / r2 / r
        vx += ax * dt; vy += ay * dt; x += vx * dt; y += vy * dt
        if i % 6 == 0: pts.append((cx + x, cy - y))
        if x < -540 or x > 330 or abs(y) > 230: break
    return pts
f.add('<defs><clipPath id="ap"><rect x="0" y="0" width="900" height="415"/></clipPath></defs><g clip-path="url(#ap)">')
for b in (160, 110, 60, 30, 12, 5, 1.0, -5, -12, -30, -60, -110, -160):
    pts = path(b)
    col = RED if abs(b) < 3 else (ORANGE if abs(b) < 20 else GREY)
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (" ".join("%.1f,%.1f" % p for p in pts), col))
    q = pts[-1]; q0 = pts[-3]
    C.ahead(f, q[0], q[1], math.atan2(q[1] - q0[1], q[0] - q0[0]), col, 10)
f.add('</g>')
f.add('<circle cx="%d" cy="%d" r="9" fill="%s"/>' % (cx, cy, RED))
f.text(cx, cy + 5, "+", 14, "#FFFFFF", halo=False)
lab(f, cx + 14, cy + 30, "nucleus", RED, "start", 15)
lab(f, 450, 445, "Most pass far from the nucleus and go straight on; a few come close and are deflected; very few bounce back.", NAVY, size=14)
f.save(os.path.join(OUT, "fig47-3-alpha-paths.png"))
print("saved")
