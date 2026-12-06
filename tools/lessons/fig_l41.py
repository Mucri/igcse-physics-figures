"""Figures for Lesson 41 (Electromagnetic induction). Run: python3 fig_l41.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(41))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def magnet_h(f, x, y, w=110, h=36, left="N"):
    cN, cS = (RED, BLUE) if left == "N" else (BLUE, RED)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (x - w / 2, y - h / 2, w / 2, h, cN))
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (x, y - h / 2, w / 2, h, cS))
    f.text(x - w / 4, y + 7, left, 20, "#FFFFFF", halo=False)
    f.text(x + w / 4, y + 7, "S" if left == "N" else "N", 20, "#FFFFFF", halo=False)

def coil_h(f, x0, y, n=7, r=34, step=16):
    for k in range(n):
        f.add('<ellipse cx="%.1f" cy="%.1f" rx="7" ry="%d" fill="none" stroke="%s" stroke-width="3.5"/>' % (x0 + k * step, y, r, ORANGE))

def meter(f, x, y, defl):
    f.add('<rect x="%d" y="%d" width="80" height="60" rx="8" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x - 40, y - 30, NAVY))
    f.add('<path d="M%d,%d A30,30 0 0 1 %d,%d" fill="none" stroke="%s" stroke-width="2"/>' % (x - 28, y + 10, x + 28, y + 10, GREY))
    C.L(f, x, y + 18, x, y - 12, GREY, 1.5)
    a = math.radians(-90 + defl)
    C.L(f, x, y + 18, x + 30 * math.cos(a), y + 18 + 30 * math.sin(a), RED, 3)

# ---------------- Figure 41.1: magnet and coil with a centre-zero meter
f = Fig(960, 330)
cases = [("(a) N pole pushed in", 40, "meter deflects one way"), ("(b) magnet held still", 0, "no reading"), ("(c) N pole pulled out", -40, "meter deflects the other way")]
for k, (title, d, note) in enumerate(cases):
    ox = 20 + k * 315
    lab(f, ox + 140, 30, title, NAVY, size=17)
    coil_h(f, ox + 150, 140)
    C.wire(f, [(ox + 150, 174), (ox + 150, 245), (ox + 160, 245)], NAVY, 2.5)
    C.wire(f, [(ox + 246, 174), (ox + 246, 245), (ox + 240, 245)], NAVY, 2.5)
    meter(f, ox + 200, 245, d)
    magnet_h(f, ox + 70 if d != -40 else ox + 50, 140, 110, 36, "S")
    if d > 0:
        C.L(f, ox + 30, 105, ox + 110, 105, GREEN, 3); C.ahead(f, ox + 114, 105, 0, GREEN)
    elif d < 0:
        C.L(f, ox + 90, 105, ox + 10, 105, GREEN, 3); C.ahead(f, ox + 6, 105, math.pi, GREEN)
    lab(f, ox + 150, 315, note, RED if d else GREY, size=15)
f.save(os.path.join(OUT, "fig41-1-induction-experiment.png"))

# ---------------- Figure 41.2: relative directions (right-hand rule as three arrows) + dot/cross
f = Fig(900, 420)
ox, oy = 320, 270
C.L(f, ox, oy, ox + 170, oy, GREEN, 5); C.ahead(f, ox + 176, oy, 0, GREEN, 18)
C.L(f, ox, oy, ox, oy - 160, BLUE, 5); C.ahead(f, ox, oy - 166, -math.pi / 2, BLUE, 18)
C.L(f, ox, oy, ox - 100, oy + 90, RED, 5); C.ahead(f, ox - 104, oy + 94, math.atan2(90, -100), RED, 18)
lab(f, ox + 180, oy - 14, "thuMb: Motion", GREEN, "start", 17)
lab(f, ox + 10, oy - 176, "First finger: Field (N to S)", BLUE, "start", 17)
lab(f, 40, oy + 125, "seCond finger: induced Current", RED, "start", 17)
lab(f, 260, 36, "Fleming's right-hand rule (dynamo rule)", NAVY, size=18)
# conventions
cx = 700
f.add('<circle cx="%d" cy="140" r="28" fill="#FFFFFF" stroke="%s" stroke-width="3"/><circle cx="%d" cy="140" r="6" fill="%s"/>' % (cx, NAVY, cx, NAVY))
lab(f, cx, 200, "current out of the page", NAVY, size=15)
f.add('<circle cx="%d" cy="280" r="28" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (cx, NAVY))
C.L(f, cx - 14, 266, cx + 14, 294, NAVY, 3); C.L(f, cx + 14, 266, cx - 14, 294, NAVY, 3)
lab(f, cx, 340, "current into the page", NAVY, size=15)
lab(f, cx, 60, "Drawing conventions", NAVY, size=17)
f.save(os.path.join(OUT, "fig41-3-right-hand-rule.png"))

# ---------------- Figure 41.3: Lenz's law - induced pole opposes the motion
f = Fig(900, 330)
for k, (title, pushing) in enumerate((("(a) N pole moving in: coil end becomes N, repels", True), ("(b) N pole moving out: coil end becomes S, attracts", False))):
    ox = 20 + k * 450
    lab(f, ox + 205, 40, title, NAVY, size=15)
    magnet_h(f, ox + 90, 160, 120, 40, "S")   # S on left, N facing the coil
    coil_h(f, ox + 220, 160, 7, 40, 18)
    lab(f, ox + 205, 228, "N" if pushing else "S", RED if pushing else BLUE, size=26)
    if pushing:
        C.L(f, ox + 40, 110, ox + 140, 110, GREEN, 3); C.ahead(f, ox + 144, 110, 0, GREEN)
        lab(f, ox + 90, 95, "magnet moved in", GREEN, size=14)
    else:
        C.L(f, ox + 140, 110, ox + 40, 110, GREEN, 3); C.ahead(f, ox + 36, 110, math.pi, GREEN)
        lab(f, ox + 90, 95, "magnet pulled out", GREEN, size=14)
    lab(f, ox + 205, 290, "the induced e.m.f. opposes the change", GREY, size=14)
f.save(os.path.join(OUT, "fig41-2-lenz.png"))
print("saved")
