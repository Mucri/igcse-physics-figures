"""Figures for Lesson 42 (The a.c. generator). Run: python3 fig_l42.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(42))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 42.1: simple a.c. generator
f = Fig(940, 500)
# pole pieces
f.add('<path d="M60,110 L200,110 L200,140 L170,140 L170,330 L200,330 L200,360 L60,360 z" fill="%s"/>' % RED)
f.add('<path d="M640,110 L500,110 L500,140 L530,140 L530,330 L500,330 L500,360 L640,360 z" fill="%s"/>' % BLUE)
f.text(110, 255, "N", 30, "#FFFFFF", halo=False); f.text(590, 255, "S", 30, "#FFFFFF", halo=False)
for y in (170, 210, 250, 290):
    C.L(f, 175, y, 525, y, GREY, 1.5, "6,6"); C.ahead(f, 500, y, 0, GREY, 9)
# coil (rectangle in perspective)
f.add('<path d="M260,150 L440,180 L440,300 L260,330 z" fill="none" stroke="%s" stroke-width="6"/>' % ORANGE)
# axle and slip rings
C.L(f, 350, 330, 350, 380, ORANGE, 5)
C.L(f, 330, 315, 330, 395, ORANGE, 4)
f.add('<ellipse cx="350" cy="400" rx="40" ry="10" fill="#E2E8F0" stroke="%s" stroke-width="3"/>' % NAVY)
f.add('<ellipse cx="350" cy="430" rx="40" ry="10" fill="#E2E8F0" stroke="%s" stroke-width="3"/>' % NAVY)
# brushes
f.add('<rect x="250" y="392" width="40" height="16" fill="#4A5568"/><rect x="410" y="422" width="40" height="16" fill="#4A5568"/>')
C.wire(f, [(250, 400), (210, 400), (210, 470), (330, 470)], NAVY)
C.wire(f, [(450, 430), (490, 430), (490, 470), (370, 470)], NAVY)
C.lamp(f, 350, 470)
# rotation arrow
f.add('<path d="M380,120 A60,20 0 1 1 320,120" fill="none" stroke="%s" stroke-width="3"/>' % GREEN)
C.ahead(f, 318, 121, math.radians(170), GREEN, 12)
lab(f, 350, 85, "coil rotated", GREEN)
lab(f, 680, 180, "magnets: steady field", NAVY, "start")
lab(f, 680, 290, "coil: many turns,", NAVY, "start"); lab(f, 680, 312, "rotates in the field", NAVY, "start")
lab(f, 680, 410, "slip rings: turn with", NAVY, "start"); lab(f, 680, 432, "the coil", NAVY, "start")
lab(f, 120, 410, "carbon brushes:", NAVY, "middle"); lab(f, 120, 432, "press on the rings", NAVY, "middle")
C.L(f, 676, 404, 395, 404, GREY, 1.5); C.L(f, 676, 295, 445, 260, GREY, 1.5)
f.save(os.path.join(OUT, "fig42-1-ac-generator.png"))

# ---------------- Figure 42.2: coil positions and the e.m.f.-time graph
f = Fig(940, 520)
T = 0.040; E0 = 12
ax = Axes(f, (90, 220, 780, 240), (0, 0.0425), (-15, 15))
ax.grid([0.01, 0.02, 0.03, 0.04], [-12, -6, 0, 6, 12])
ax.axes([], [-12, -6, 6, 12], "t / s", "e.m.f. / V", origin=False)
for t in [0.01, 0.02, 0.03, 0.04]:
    ax.label(t, -15, "%g" % t, dy=24, color="#4A5568", size=15, bold=False)
ax.func(lambda t: E0 * math.sin(2 * math.pi * t / T), ORANGE, 4, xr=(0, 0.04))
pos = [("A", 0.0, 0), ("B", 0.01, 90), ("C", 0.02, 180), ("D", 0.03, 270), ("A", 0.04, 360)]
for name, t, ang in pos:
    x = ax.X(t)
    ax.dot(t, E0 * math.sin(2 * math.pi * t / T), RED, 6)
    # end view of coil: field left to right; coil plane angle = ang from vertical
    cx, cy = x, 120
    f.add('<circle cx="%.1f" cy="%d" r="44" fill="none" stroke="#E2E8F0" stroke-width="2"/>' % (cx, cy))
    a = math.radians(ang)
    dx, dy = 38 * math.sin(a), -38 * math.cos(a)
    C.L(f, cx - dx, cy - dy, cx + dx, cy + dy, ORANGE, 6)
    lab(f, cx, 60, name, NAVY, size=18)
C.L(f, 20, 25, 90, 25, GREY, 2); C.ahead(f, 94, 25, 0, GREY, 10); lab(f, 100, 31, "magnetic field direction (end view of coil)", GREY, "start", 14)
lab(f, 470, 505, "A and C: coil sides move along the field, e.m.f. zero; B and D: sides cut the field fastest, e.m.f. maximum", NAVY, size=14)
f.save(os.path.join(OUT, "fig42-2-coil-positions.png"))

# ---------------- Figure 42.3: faster rotation
f = Fig(900, 420)
ax = Axes(f, (90, 50, 720, 290), (0, 0.04), (-26, 26))
ax.grid([0.01, 0.02, 0.03, 0.04], [-24, -12, 0, 12, 24])
ax.axes([], [-24, -12, 12, 24], "t / s", "e.m.f. / V", origin=False)
for t in [0.01, 0.02, 0.03, 0.04]:
    ax.label(t, -26, "%g" % t, dy=24, color="#4A5568", size=15, bold=False)
ax.func(lambda t: 12 * math.sin(2 * math.pi * t / 0.040), ORANGE, 4)
ax.func(lambda t: 24 * math.sin(2 * math.pi * t / 0.020), BLUE, 3.5, dash="10,6")
f.text(450, 400, "orange: 25 turns per second; blue dashed: twice as fast, peak doubles and period halves", 15, NAVY)
f.save(os.path.join(OUT, "fig42-3-faster-rotation.png"))
print("saved")
