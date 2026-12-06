"""Figures for Lesson 45 (The d.c. motor). Run: python3 fig_l45.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(45))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def wire_end(f, x, y, out, r=14):
    f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, r, NAVY))
    if out: f.add('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (x, y, NAVY))
    else:
        d = r * 0.55
        C.L(f, x - d, y - d, x + d, y + d, NAVY, 2.5); C.L(f, x + d, y - d, x - d, y + d, NAVY, 2.5)

# ---------------- Figure 45.1: simple d.c. motor
f = Fig(940, 500)
f.add('<path d="M60,110 L200,110 L200,140 L170,140 L170,330 L200,330 L200,360 L60,360 z" fill="%s"/>' % RED)
f.add('<path d="M640,110 L500,110 L500,140 L530,140 L530,330 L500,330 L500,360 L640,360 z" fill="%s"/>' % BLUE)
f.text(110, 255, "N", 30, "#FFFFFF", halo=False); f.text(590, 255, "S", 30, "#FFFFFF", halo=False)
for y in (170, 210, 250, 290):
    C.L(f, 175, y, 525, y, GREY, 1.5, "6,6"); C.ahead(f, 500, y, 0, GREY, 9)
f.add('<path d="M260,150 L440,180 L440,300 L260,330 z" fill="none" stroke="%s" stroke-width="6"/>' % ORANGE)
C.L(f, 340, 320, 340, 380, ORANGE, 4); C.L(f, 360, 297, 360, 380, ORANGE, 4)
# split ring: two half cylinders with gaps
f.add('<path d="M310,385 L346,385 L346,425 L310,425 z" fill="#B7791F" stroke="%s" stroke-width="2"/>' % NAVY)
f.add('<path d="M354,385 L390,385 L390,425 L354,425 z" fill="#B7791F" stroke="%s" stroke-width="2"/>' % NAVY)
f.add('<rect x="270" y="397" width="38" height="16" fill="#4A5568"/><rect x="392" y="397" width="38" height="16" fill="#4A5568"/>')
C.wire(f, [(270, 405), (230, 405), (230, 470), (330, 470)], NAVY); C.wire(f, [(430, 405), (470, 405), (470, 470), (370, 470)], NAVY)
C.cell(f, 350, 470)
lab(f, 680, 180, "magnets: steady field", NAVY, "start")
lab(f, 680, 290, "coil (armature):", NAVY, "start"); lab(f, 680, 312, "many turns", NAVY, "start")
lab(f, 680, 410, "split-ring commutator:", NAVY, "start"); lab(f, 680, 432, "turns with the coil", NAVY, "start")
lab(f, 120, 410, "carbon brushes", NAVY, "middle")
C.L(f, 676, 404, 395, 404, GREY, 1.5); C.L(f, 676, 300, 445, 260, GREY, 1.5)
f.add('<path d="M380,120 A60,20 0 1 1 320,120" fill="none" stroke="%s" stroke-width="3"/>' % GREEN)
C.ahead(f, 318, 121, math.radians(170), GREEN, 12)
lab(f, 350, 85, "coil turns", GREEN)
f.save(os.path.join(OUT, "fig45-1-dc-motor.png"))

# ---------------- Figure 45.2: end view - forces on the coil sides at three positions
f = Fig(940, 400)
titles = ["(a) coil horizontal: largest turning effect", "(b) coil vertical: no turning effect;", "(c) past vertical: current reversed,"]
subs = ["", "the commutator reverses the current", "so it keeps turning the same way"]
for k, ang in enumerate((0, 90, 135)):
    cx, cy = 160 + k * 310, 200
    for y in (120, 160, 200, 240, 280):
        C.L(f, cx - 130, y, cx + 130, y, "#CBD5E0", 1.5, "5,5")
    C.ahead(f, cx + 130, 120, 0, GREY, 9)
    a = math.radians(ang)
    L = 80
    xl, yl = cx - L * math.cos(a), cy + L * math.sin(a)
    xr, yr = cx + L * math.cos(a), cy - L * math.sin(a)
    C.L(f, xl, yl, xr, yr, ORANGE, 4, "6,4")
    f.add('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (cx, cy, NAVY))
    # left side (lower-left) current into page, right side out of page (field left to right) -> left down, right up
    if k == 2:
        # after the commutator has reversed the current: upper-left side into the page (force down), lower-right out (force up)
        wire_end(f, xl, yl, True); wire_end(f, xr, yr, False)
        C.L(f, xl, yl - 16, xl, yl - 70, RED, 4); C.ahead(f, xl, yl - 76, -math.pi / 2, RED, 13)
        C.L(f, xr, yr + 16, xr, yr + 70, RED, 4); C.ahead(f, xr, yr + 76, math.pi / 2, RED, 13)
    else:
        wire_end(f, xl, yl, False); wire_end(f, xr, yr, True)
    if ang == 0:
        C.L(f, xl, yl + 16, xl, yl + 70, RED, 4); C.ahead(f, xl, yl + 76, math.pi / 2, RED, 13)
        C.L(f, xr, yr - 16, xr, yr - 70, RED, 4); C.ahead(f, xr, yr - 76, -math.pi / 2, RED, 13)
    elif ang == 90:
        C.L(f, xl, yl + 16, xl, yl + 60, RED, 4); C.ahead(f, xl, yl + 66, math.pi / 2, RED, 13)
        C.L(f, xr, yr - 16, xr, yr - 60, RED, 4); C.ahead(f, xr, yr - 66, -math.pi / 2, RED, 13)
    f.add('<path d="M%d,%d A50,50 0 0 0 %d,%d" fill="none" stroke="%s" stroke-width="3"/>' % (cx + 40, cy + 62, cx + 62, cy - 40, GREEN))
    C.ahead(f, cx + 62, cy - 40, -math.pi / 2.4, GREEN, 11)
    lab(f, cx, 30, titles[k], NAVY, size=14); lab(f, cx, 50, subs[k], NAVY, size=14)
lab(f, 470, 385, "Field from left to right. Left side: current into the page, force down; right side: out of the page, force up: anticlockwise.", GREY, size=13)
f.save(os.path.join(OUT, "fig45-2-forces-on-coil.png"))

# ---------------- Figure 45.3: turning effect against angle, with and without a commutator
f = Fig(900, 420)
ax = Axes(f, (90, 60, 720, 280), (0, 720), (-1.3, 1.3))
ax.grid([90, 180, 270, 360, 450, 540, 630, 720], [-1, 0, 1])
ax.axes([], [-1, 1], "angle / °", "turning effect", origin=False, yfmt=lambda t: {1: "max", -1: "−max"}[t])
for t in [180, 360, 540, 720]:
    ax.label(t, -1.3, "%d" % t, dy=24, color="#4A5568", size=15, bold=False)
ax.func(lambda d: math.cos(math.radians(d)), GREY, 3, dash="8,6")
ax.func(lambda d: abs(math.cos(math.radians(d))), GREEN, 4)
f.text(450, 400, "green: with a split-ring commutator (always the same direction); grey dashed: without (reverses each half turn)", 14, NAVY)
f.save(os.path.join(OUT, "fig45-3-turning-effect.png"))
print("saved")
