"""Figures for Lesson 26 (Refraction of Light). Run: python3 fig_l26.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from figkit import line, head, arrow, polyline, arc
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(26))
GLASS = "#BEE3F8"
n = 1.5

def ray(f, P, Q, c=RED, w=3.5, mid=True):
    line(f, P[0], P[1], Q[0], Q[1], c, w)
    if mid:
        head(f, (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2, math.atan2(Q[1] - P[1], Q[0] - P[0]), c, 16)

# ---------------- Figure 26.1: ray through a rectangular glass block
f = Fig(860, 600)
bx0, bx1, by0, by1 = 200, 660, 190, 390
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="3"/>' % (bx0, by0, bx1 - bx0, by1 - by0, GLASS, NAVY))
i = math.radians(50); r = math.asin(math.sin(i) / n)
P = (330, by0)
A = (P[0] - 170 * math.tan(i) * 0.84, by0 - 170 * 0.84)
Q = (P[0] + (by1 - by0) * math.tan(r), by1)
B = (Q[0] + 110 * math.tan(i), by1 + 110)
ray(f, A, P); ray(f, P, Q); ray(f, Q, B)
# continuation of the incident direction (dotted) to show the sideways shift
line(f, P[0], P[1], P[0] + 330 * math.tan(i) * 0.6, P[1] + 330 * 0.6, GREY, 1.5, "4,6")
for X, Y in (P, Q):
    line(f, X, Y - 120, X, Y + 120, GREY, 2, "8,6")
arc(f, P[0], P[1], 70, -math.pi / 2 - i, -math.pi / 2, ORANGE, 3)
arc(f, P[0], P[1], 70, math.pi / 2 - r, math.pi / 2, GREEN, 3)
f.text(P[0] - 32, P[1] - 80, "i", 22, ORANGE, italic=True)
f.text(P[0] + 18, P[1] + 98, "r", 22, GREEN, italic=True)
f.text(P[0] - 6, 50, "normal", 16, GREY, "middle")
f.text(170, 110, "air", 18, NAVY, "end")
f.text(bx1 - 16, by0 + 34, "glass block", 18, NAVY, "end")
f.text(A[0] - 6, A[1] - 12, "incident ray", 17, RED, "start")
f.text(B[0] + 10, B[1] + 6, "emergent ray", 17, RED, "start")
f.text(560, 470, "", 17, NAVY)
f.text(430, 575, "Into glass: slows, bends towards the normal. Out of glass: speeds up, bends away.", 16, NAVY)
f.save(os.path.join(OUT, "fig26-1-glass-block.png"))

# ---------------- Figure 26.2: semicircular block, i < c, i = c, i > c
f = Fig(960, 400)
c = math.asin(1 / n)
def panel(ox, ang, title):
    R = 120; cx, cy = ox + 150, 200
    # semicircular block, flat face on top (diameter along y = cy), curved face below
    pts = ["%.1f,%.1f" % (cx + R * math.cos(t), cy + R * math.sin(t)) for t in [k * math.pi / 60 for k in range(61)]]
    f.add('<polygon points="%s" fill="%s" stroke="%s" stroke-width="3"/>' % (" ".join(pts), GLASS, NAVY))
    line(f, cx, cy - 110, cx, cy + R + 20, GREY, 1.8, "7,5")
    # ray enters along a radius (no bending) from below-left, strikes centre with angle ang to the normal
    S = (cx - (R + 50) * math.sin(ang), cy + (R + 50) * math.cos(ang))
    ray(f, S, (cx, cy))
    if ang < c - 1e-6:
        e = math.asin(n * math.sin(ang))
        ray(f, (cx, cy), (cx + 115 * math.sin(e), cy - 115 * math.cos(e)))
        ray(f, (cx, cy), (cx + (R - 10) * math.sin(ang), cy + (R - 10) * math.cos(ang)), RED, 1.6, True)
        f.text(cx + 80, cy - 116, "refracted", 15, RED, "middle")
        f.text(cx + 60, cy + R + 36, "weak reflection", 15, RED, "middle")
    elif abs(ang - c) < 1e-6:
        ray(f, (cx, cy), (cx + 140, cy), RED, 3.5)
        ray(f, (cx, cy), (cx + (R - 10) * math.sin(ang), cy + (R - 10) * math.cos(ang)), RED, 2.2, True)
        f.text(cx + 75, cy - 12, "along the surface", 15, RED)
    else:
        ray(f, (cx, cy), (cx + (R + 40) * math.sin(ang), cy + (R + 40) * math.cos(ang)), RED, 3.5)
        f.text(cx + 105, cy + R + 36, "all reflected", 15, RED, "middle")
    arc(f, cx, cy, 46, math.pi / 2, math.pi / 2 + ang, ORANGE, 3)
    f.text(ox + 150, 40, title, 18, NAVY)
panel(0, math.radians(30), "(a) i less than c")
panel(320, c, "(b) i = c (about 42°)")
panel(640, math.radians(55), "(c) i greater than c: TIR")
f.text(480, 385, "The ray enters the curved face along a radius, so it bends only at the flat glass-air face.", 14, NAVY)
f.save(os.path.join(OUT, "fig26-2-critical-angle.png"))

# ---------------- Figure 26.3: optical fibre
f = Fig(900, 330)
y0, y1 = 110, 230
f.add('<rect x="40" y="%d" width="820" height="%d" rx="20" fill="#E2E8F0" stroke="%s" stroke-width="2"/>' % (y0 - 30, y1 - y0 + 60, NAVY))
f.add('<rect x="40" y="%d" width="820" height="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (y0, y1 - y0, GLASS, NAVY))
ang = math.radians(68)    # angle of incidence at the core-cladding boundary
dx = (y1 - y0) * math.tan(math.pi / 2 - ang) * 0 + (y1 - y0) / math.tan(math.pi / 2 - ang)
pts = [(40, (y0 + y1) / 2)]
x, y, down = 40 + dx / 2, y1, True
pts.append((x, y))
while x + dx < 860:
    x += dx; y = y0 if down else y1; down = not down; pts.append((x, y))
xe = 860; ye = pts[-1][1] + (xe - pts[-1][0]) / dx * ((y1 if pts[-1][1] == y0 else y0) - pts[-1][1])
pts.append((xe, ye))
polyline(f, pts, RED, 3.5)
for k in range(len(pts) - 1):
    a, b = pts[k], pts[k + 1]
    head(f, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, math.atan2(b[1] - a[1], b[0] - a[0]), RED, 14)
f.text(450, 60, "cladding (lower refractive index)", 17, NAVY)
f.text(450, 290, "cladding", 17, NAVY)
f.text(120, (y0 + y1) / 2 - 30, "core", 17, NAVY, "middle")
f.text(450, 320, "At every reflection the angle of incidence is greater than the critical angle.", 16, RED)
f.save(os.path.join(OUT, "fig26-3-optical-fibre.png"))
print("c =", math.degrees(c))
