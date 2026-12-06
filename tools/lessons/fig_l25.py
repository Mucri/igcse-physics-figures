"""Figures for Lesson 25 (Reflection of Light). Run: python3 fig_l25.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from figkit import line, head, arrow, darrow, polyline, arc
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(25))

def mirror(f, x0, y0, x1, y1, hatch_side=1):
    """Plane mirror from (x0,y0) to (x1,y1) with hatching on the back (hatch_side = +1 or -1 along the left normal)."""
    line(f, x0, y0, x1, y1, NAVY, 5)
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy * hatch_side, ux * hatch_side
    k = 0
    while k * 18 < L:
        px, py = x0 + ux * k * 18, y0 + uy * k * 18
        line(f, px, py, px + nx * 14 + ux * 10, py + ny * 14 + uy * 10, NAVY, 2)
        k += 1

# ---------------- Figure 25.1: law of reflection
f = Fig(820, 470)
P = (410, 380)
mirror(f, 110, 380, 710, 380, 1)
line(f, P[0], P[1], P[0], 70, GREY, 2, "8,6")
f.text(P[0], 56, "normal", 17, GREY)
i = math.radians(40)
A = (P[0] - 300 * math.sin(i), P[1] - 300 * math.cos(i))
B = (P[0] + 300 * math.sin(i), P[1] - 300 * math.cos(i))
line(f, A[0], A[1], P[0], P[1], RED, 3.5); head(f, (A[0] + P[0]) / 2, (A[1] + P[1]) / 2, math.atan2(P[1] - A[1], P[0] - A[0]), RED, 18)
line(f, P[0], P[1], B[0], B[1], RED, 3.5); head(f, (B[0] + P[0]) / 2, (B[1] + P[1]) / 2, math.atan2(B[1] - P[1], B[0] - P[0]), RED, 18)
arc(f, P[0], P[1], 90, -math.pi / 2 - i, -math.pi / 2, ORANGE, 3)
arc(f, P[0], P[1], 90, -math.pi / 2, -math.pi / 2 + i, GREEN, 3)
f.text(P[0] - 36, P[1] - 104, "i", 22, ORANGE, italic=True)
f.text(P[0] + 36, P[1] - 104, "r", 22, GREEN, italic=True)
f.text(A[0] - 6, A[1] - 12, "incident ray", 18, RED, "middle")
f.text(B[0] + 6, B[1] - 12, "reflected ray", 18, RED, "middle")
f.text(410, 440, "plane mirror", 18, NAVY)
f.text(720, 330, "i = r", 24, NAVY, "end")
f.save(os.path.join(OUT, "fig25-1-law-of-reflection.png"))

# ---------------- Figure 25.2: image formed by a plane mirror (construction)
f = Fig(860, 520)
mx = 470
mirror(f, mx, 60, mx, 430, -1)       # vertical mirror, hatching behind (to the right)
O = (230, 250); I = (2 * mx - O[0], O[1])
f.add('<circle cx="%d" cy="%d" r="9" fill="%s"/>' % (O[0], O[1], ORANGE))
f.add('<circle cx="%d" cy="%d" r="9" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (I[0], I[1], ORANGE))
f.text(O[0] - 14, O[1] + 6, "object O", 18, ORANGE, "end")
f.text(I[0] + 16, I[1] + 6, "image I", 18, ORANGE, "start")
E = (120, 470)   # eye position region for reflected rays
for yh, col in ((130, RED), (190, BLUE)):
    Q = (mx, yh)
    line(f, O[0], O[1], Q[0], Q[1], col, 3); head(f, (O[0] + Q[0]) / 2, (O[1] + Q[1]) / 2, math.atan2(Q[1] - O[1], Q[0] - O[0]), col, 15)
    # reflected direction: mirror image of the direction from I to Q continued
    dx, dy = Q[0] - I[0], Q[1] - I[1]; L = math.hypot(dx, dy)
    R = (Q[0] + dx / L * 230, Q[1] + dy / L * 230)
    line(f, Q[0], Q[1], R[0], R[1], col, 3); head(f, Q[0] + dx / L * 130, Q[1] + dy / L * 130, math.atan2(dy, dx), col, 15)
    line(f, Q[0], Q[1], I[0], I[1], col, 2.5, "8,6")
# distances
darrow(f, O[0], 470, mx, 470, NAVY, 2.5); darrow(f, mx, 470, I[0], 470, NAVY, 2.5)
f.text((O[0] + mx) / 2, 500, "d", 20, NAVY, italic=True); f.text((I[0] + mx) / 2, 500, "d", 20, NAVY, italic=True)
line(f, O[0], O[1], I[0], I[1], GREY, 1.5, "3,6")
f.text(mx, 40, "plane mirror", 18, NAVY)
f.text(705, 140, "virtual rays", 17, GREY)
f.text(705, 162, "(dashed)", 17, GREY)
f.save(os.path.join(OUT, "fig25-2-plane-mirror-image.png"))

# ---------------- Figure 25.3: periscope with two mirrors at 45 degrees
f = Fig(720, 560)
x0, x1 = 300, 420
f.add('<rect x="%d" y="60" width="%d" height="440" fill="#EDF2F7" stroke="%s" stroke-width="3"/>' % (x0, x1 - x0, NAVY))
f.add('<rect x="%d" y="62" width="6" height="80" fill="#FFFFFF"/>' % (x0 - 3))       # top opening (left)
f.add('<rect x="%d" y="418" width="6" height="80" fill="#FFFFFF"/>' % (x1 - 3))      # bottom opening (right)
cx = (x0 + x1) / 2
mirror(f, x0 + 6, 46 + 20, x1 - 6, 46 + 20 + (x1 - x0 - 12), -1)
mirror(f, x0 + 6, 400, x1 - 6, 400 + (x1 - x0 - 12), 1)
y_top = 46 + 20 + (x1 - x0 - 12) / 2
y_bot = 400 + (x1 - x0 - 12) / 2
arrow(f, 80, y_top, cx - 2, y_top, RED, 3.5, 16)
line(f, cx, y_top, cx, y_bot, RED, 3.5); head(f, cx, (y_top + y_bot) / 2, math.pi / 2, RED, 16)
arrow(f, cx, y_bot, 600, y_bot, RED, 3.5, 16)
f.text(80, y_top - 16, "light from object", 17, RED, "start")
f.text(610, y_bot + 6, "eye", 18, NAVY, "start")
f.text(x1 + 18, y_top + 6, "mirror at 45°", 17, NAVY, "start")
f.text(x0 - 18, y_bot + 6, "mirror at 45°", 17, NAVY, "end")
f.text(360, 540, "Each mirror turns the light through 90°", 18, NAVY)
f.save(os.path.join(OUT, "fig25-3-periscope.png"))
