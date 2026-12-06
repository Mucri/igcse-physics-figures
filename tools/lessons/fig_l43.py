"""Figures for Lesson 43 (Magnetic effect of a current). Run: python3 fig_l43.py
Solenoid field lines traced numerically from 2D line currents (dots on top, crosses below)."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(43))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def dot_wire(f, x, y, out=True, r=16):
    f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, r, NAVY))
    if out: f.add('<circle cx="%.1f" cy="%.1f" r="4.5" fill="%s"/>' % (x, y, NAVY))
    else:
        d = r * 0.55
        C.L(f, x - d, y - d, x + d, y + d, NAVY, 2.5); C.L(f, x + d, y - d, x - d, y + d, NAVY, 2.5)

# ---------------- Figure 43.1: field around a straight wire
f = Fig(940, 420)
for k, (out, title) in enumerate(((True, "(a) current out of the page: anticlockwise"), (False, "(b) current into the page: clockwise"))):
    cx, cy = 230 + k * 470, 220
    for i, r in enumerate((40, 75, 120, 175)):
        f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2.5"/>' % (cx, cy, r, BLUE))
        # arrow at the top of each circle: anticlockwise (screen) means moving left at the top
        ang = math.pi if out else 0.0
        C.ahead(f, cx + (-6 if out else 6), cy - r, ang, BLUE, 11)
    dot_wire(f, cx, cy, out)
    lab(f, cx, 30, title, NAVY, size=16)
lab(f, 470, 410, "Circles get further apart with distance: the field is weaker further from the wire.", GREY, size=15)
f.save(os.path.join(OUT, "fig43-1-straight-wire.png"))

# ---------------- Figure 43.2: solenoid field (outside: pole model as for a bar magnet; inside: uniform)
f = Fig(940, 470)
cxp, cyp = 470, 235
a, L, n = 55, 300, 10
poles = [(cxp + L / 2 - 10, cyp, 1.0), (cxp - L / 2 + 10, cyp, -1.0)]   # N at the right end
def B(p):
    bx = by = 0.0
    for (x, y, q) in poles:
        dx, dy = p[0] - x, p[1] - y; r3 = (dx * dx + dy * dy) ** 1.5 + 1e-9
        bx += q * dx / r3; by += q * dy / r3
    return bx, by
def trace(st, sign=1):
    pts = [st]; p = st
    for i in range(9000):
        bx, by = B(p); m = math.hypot(bx, by)
        p = (p[0] + sign * 2 * bx / m, p[1] + sign * 2 * by / m); pts.append(p)
        if not (-2500 < p[0] < 3500 and -2500 < p[1] < 3000): break
        if math.hypot(p[0] - poles[1][0], p[1] - poles[1][1]) < 8: break
    return pts
f.add('<defs><clipPath id="sol"><rect x="0" y="0" width="940" height="430"/></clipPath></defs><g clip-path="url(#sol)">')
for t in np.linspace(-math.pi / 1.6, math.pi / 1.6, 11):
    st = (poles[0][0] + 10 * math.cos(t), cyp + 10 * math.sin(t))
    pts = [q for q in trace(st) if not (cxp - L / 2 - 4 < q[0] < cxp + L / 2 + 4 and abs(q[1] - cyp) < a + 4)]
    runs, cur = [], []
    for q in pts:
        if cur and math.hypot(q[0] - cur[-1][0], q[1] - cur[-1][1]) > 5: runs.append(cur); cur = []
        cur.append(q)
    if cur: runs.append(cur)
    for r in runs:
        if len(r) < 4: continue
        f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2"/>' % (" ".join("%.1f,%.1f" % q for q in r), BLUE))
        k = min(len(r) // 2, 160)
        C.ahead(f, r[k][0], r[k][1], math.atan2(r[k + 1][1] - r[k - 1][1], r[k + 1][0] - r[k - 1][0]), BLUE, 10)
f.add('</g>')
for y in (-36, -18, 0, 18, 36):
    C.L(f, cxp - L / 2 - 10, cyp + y, cxp + L / 2 + 10, cyp + y, BLUE, 2.2)
    C.ahead(f, cxp + 10, cyp + y, 0, BLUE, 10)
for x in np.linspace(cxp - L / 2, cxp + L / 2, n):
    dot_wire(f, x, cyp - a, True, 10); dot_wire(f, x, cyp + a, False, 10)
lab(f, cxp + L / 2 + 40, cyp - 70, "N", RED, size=26); lab(f, cxp - L / 2 - 40, cyp - 70, "S", BLUE, size=26)
lab(f, 470, 455, "Inside: strong, uniform field (lines close and parallel). Outside: like a bar magnet.", NAVY, size=15)
f.save(os.path.join(OUT, "fig43-2-solenoid.png"))

# ---------------- Figure 43.3: (a) relay (b) loudspeaker
f = Fig(940, 480)
lab(f, 230, 30, "(a) Relay", NAVY, size=18)
# coil on core
f.add('<rect x="80" y="170" width="40" height="150" fill="%s"/>' % GREY)
for k in range(9):
    f.add('<ellipse cx="100" cy="%d" rx="30" ry="6" fill="none" stroke="%s" stroke-width="3"/>' % (182 + k * 16, ORANGE))
C.wire(f, [(70, 186), (30, 186), (30, 420), (60, 420)]); C.wire(f, [(70, 312), (50, 312)])
C.cell(f, 90, 420); C.wire(f, [(120, 420), (160, 420), (160, 312), (130, 312)])
lab(f, 95, 455, "input circuit (small current)", NAVY, size=14)
# pivoted iron armature
f.add('<rect x="70" y="140" width="210" height="16" fill="#4A5568" transform="rotate(-6 80 148)"/>')
f.add('<circle cx="80" cy="148" r="7" fill="%s"/>' % NAVY)
lab(f, 170, 105, "iron armature (pivoted)", NAVY, size=14)
# contacts
f.add('<rect x="268" y="150" width="14" height="10" fill="#B7791F"/><rect x="268" y="176" width="14" height="10" fill="#B7791F"/>')
C.wire(f, [(282, 155), (380, 155), (380, 120)]); C.wire(f, [(282, 181), (380, 181), (380, 260)])
C.lamp(f, 380, 300, 90); C.wire(f, [(380, 330), (380, 380), (330, 380)]); C.battery(f, 290, 380)
C.wire(f, [(250, 380), (230, 380), (230, 120), (380, 120)])
lab(f, 300, 455, "output circuit (large current)", NAVY, size=14)
lab(f, 300, 205, "contacts", NAVY, size=14)
# (b) loudspeaker
ox = 520
lab(f, ox + 200, 30, "(b) Loudspeaker", NAVY, size=18)
f.add('<path d="M%d,120 L%d,360 L%d,300 L%d,180 z" fill="#EDF2F7" stroke="%s" stroke-width="3"/>' % (ox + 330, ox + 330, ox + 180, ox + 180, NAVY))
f.add('<rect x="%d" y="190" width="110" height="100" fill="%s"/>' % (ox + 40, RED))
f.add('<rect x="%d" y="220" width="60" height="40" fill="%s"/>' % (ox + 150, BLUE))
f.text(ox + 95, 248, "magnet", 15, "#FFFFFF", halo=False)
for k in range(5):
    f.add('<ellipse cx="%d" cy="240" rx="6" ry="30" fill="none" stroke="%s" stroke-width="3"/>' % (ox + 162 + k * 9, ORANGE))
lab(f, ox + 270, 100, "paper cone", NAVY, size=14)
lab(f, ox + 180, 360, "coil attached to the cone", ORANGE, size=14)
C.L(f, ox + 360, 240, ox + 400, 240, GREEN, 3); C.ahead(f, ox + 404, 240, 0, GREEN); C.ahead(f, ox + 356, 240, math.pi, GREEN)
lab(f, ox + 300, 420, "a.c. in the coil: the cone is pushed", NAVY, size=14)
lab(f, ox + 300, 440, "in and out, making sound waves", NAVY, size=14)
f.save(os.path.join(OUT, "fig43-3-relay-loudspeaker.png"))
print("saved")
