"""Figures for Lesson 15 (Particle Model). Run: python3 fig_l15.py"""
import sys, os, math, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(15))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=3, head=12):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def ball(f, x, y, r=15, c=BLUE):
    f.add('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, r, c, NAVY))

# ---------------- Figure 15.1: simple particle diagrams of a solid, a liquid and a gas
f = Fig(900, 430)
bx, by, bw, bh = [40, 340, 640], 100, 220, 220
for x in bx:
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="3"/>' % (x, by, bw, bh, NAVY))
r = 15
# solid: regular, touching (vibration marks)
for i in range(6):
    for j in range(5):
        cx = bx[0] + 35 + i * 30; cy = by + bh - 20 - j * 30
        ball(f, cx, cy, r)
for (cx, cy) in [(bx[0] + 35, by + bh - 140), (bx[0] + 125, by + bh - 80)]:
    f.add('<path d="M%.1f,%.1f q-6,-6 0,-12 M%.1f,%.1f q6,-6 0,-12" fill="none" stroke="%s" stroke-width="2.5"/>' % (cx - 20, cy + 6, cx + 20, cy + 6, RED))
# liquid: touching but irregular, at the bottom
random.seed(7)
pts = []
tries = 0
while len(pts) < 22 and tries < 50000:
    tries += 1
    cx = bx[1] + 20 + random.random() * (bw - 40); cy = by + bh - 20 - random.random() * 120
    if all((cx - a) ** 2 + (cy - b) ** 2 >= (2 * r) ** 2 for a, b in pts):
        # keep it packed: must touch something or the floor
        if not pts or cy > by + bh - 22 or any((cx - a) ** 2 + (cy - b) ** 2 < (2 * r + 6) ** 2 for a, b in pts):
            pts.append((cx, cy))
for (cx, cy) in pts:
    ball(f, cx, cy, r)
# gas: far apart, arrows showing random motion
random.seed(11)
g = []
while len(g) < 7:
    cx = bx[2] + 30 + random.random() * (bw - 60); cy = by + 30 + random.random() * (bh - 60)
    if all((cx - a) ** 2 + (cy - b) ** 2 >= 70 ** 2 for a, b in g):
        g.append((cx, cy))
for (cx, cy) in g:
    while True:
        ang = random.random() * 2 * math.pi
        ex, ey = cx + 50 * math.cos(ang), cy + 50 * math.sin(ang)
        if bx[2] + 8 < ex < bx[2] + bw - 8 and by + 8 < ey < by + bh - 8: break
    arrow(f, cx + 17 * math.cos(ang), cy + 17 * math.sin(ang), cx + 44 * math.cos(ang), cy + 44 * math.sin(ang), ORANGE, 3, 11)
    ball(f, cx, cy, r)
names = ["solid", "liquid", "gas"]
arr = ["regular pattern, touching", "irregular, touching", "irregular, far apart"]
mot = ["vibrate about fixed positions", "move past each other", "move fast, randomly"]
for k in range(3):
    cx = bx[k] + bw / 2
    f.text(cx, 50, names[k], 24, NAVY)
    f.text(cx, by + bh + 36, arr[k], 18, GREY)
    f.text(cx, by + bh + 62, mot[k], 18, RED if k == 0 else (BLUE if k == 1 else ORANGE))
f.save(os.path.join(OUT, "fig15-1-particle-diagrams.png"))

# ---------------- Figure 15.2: gas pressure from collisions with the walls
f = Fig(860, 420)
x0, y0, w, h = 60, 60, 420, 300
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.06" stroke="%s" stroke-width="5"/>' % (x0, y0, w, h, BLUE, NAVY))
random.seed(3)
g = []
while len(g) < 12:
    cx = x0 + 40 + random.random() * (w - 80); cy = y0 + 40 + random.random() * (h - 80)
    if cx > x0 + w - 150 and 130 < cy < 300: continue
    if all((cx - a) ** 2 + (cy - b) ** 2 >= 70 ** 2 for a, b in g):
        g.append((cx, cy))
for (cx, cy) in g:
    while True:
        ang = random.random() * 2 * math.pi
        ex, ey = cx + 46 * math.cos(ang), cy + 46 * math.sin(ang)
        if x0 + 8 < ex < x0 + w - 8 and y0 + 8 < ey < y0 + h - 8: break
    arrow(f, cx + 13 * math.cos(ang), cy + 13 * math.sin(ang), cx + 40 * math.cos(ang), cy + 40 * math.sin(ang), ORANGE, 3, 10)
    ball(f, cx, cy, 11)
# one particle bouncing off the right wall
wx = x0 + w
ball(f, wx - 14, 215, 11, RED)
arrow(f, wx - 110, 160, wx - 30, 205, RED, 3, 12)
arrow(f, wx - 30, 228, wx - 110, 275, RED, 3, 12)
arrow(f, wx + 4, 215, wx + 70, 215, GREEN, 5, 16)
f.text(wx + 80, 205, "force on the wall", 19, GREEN, "start")
f.text(wx + 80, 230, "at each collision", 19, GREEN, "start")
f.text(wx + 30, 300, "pressure = total force", 19, NAVY, "start")
f.text(wx + 30, 325, "÷ area of the wall", 19, NAVY, "start")
f.text(x0 + w / 2, 40, "gas particles in random motion", 19, NAVY)
f.save(os.path.join(OUT, "fig15-2-gas-pressure.png"))

# ---------------- Figure 15.3: Brownian motion - random path of a smoke particle (random walk)
f = Fig(860, 440)
rng = np.random.default_rng(5)
steps = rng.normal(0, 1, (40, 2))
path = np.cumsum(np.vstack([[0, 0], steps]), axis=0)
cx, cy = 230, 225
span = max(np.ptp(path[:, 0]), np.ptp(path[:, 1]))
sc = 270 / span
mx, my = path[:, 0].min(), path[:, 1].min()
P = [(cx - 135 + (x - mx) * sc, cy - 135 + (y - my) * sc) for x, y in path]
f.add('<circle cx="%d" cy="%d" r="190" fill="%s" fill-opacity="0.07" stroke="%s" stroke-width="4"/>' % (cx, cy, BLUE, NAVY))
f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % q for q in P), ORANGE))
for q in P:
    f.add('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (q[0], q[1], ORANGE))
f.add('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (P[0][0], P[0][1], GREEN))
f.add('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (P[-1][0], P[-1][1], RED))
f.text(450, 70, "view through the microscope", 20, NAVY, "start")
f.add('<circle cx="462" cy="130" r="9" fill="%s"/>' % GREEN); f.text(480, 137, "start", 19, GREEN, "start")
f.add('<circle cx="462" cy="170" r="9" fill="%s"/>' % RED); f.text(480, 177, "end", 19, RED, "start")
line(f, 450, 210, 490, 210, ORANGE, 3); f.text(500, 217, "path of one smoke particle", 19, ORANGE, "start")
f.text(450, 270, "jerky, zig-zag, random path:", 19, NAVY, "start")
f.text(450, 296, "the particle is hit unevenly", 19, NAVY, "start")
f.text(450, 322, "by fast-moving air molecules", 19, NAVY, "start")
f.text(450, 348, "that are too small to see", 19, NAVY, "start")
f.save(os.path.join(OUT, "fig15-3-brownian-motion.png"))
