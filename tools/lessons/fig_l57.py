"""Figures for Lesson 57 (Stars). Run: python3 fig_l57.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(57))
SUN = "#F6AD55"

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 57.1: the Milky Way seen from above (schematic spiral) and edge-on
f = Fig(900, 470)
rng = np.random.default_rng(57)
cx, cy = 280, 230
f.add('<rect x="0" y="0" width="560" height="470" fill="#1A202C"/>')
for arm in range(4):
    for t in np.linspace(0.3, 3.2, 260):
        r = 26 * math.exp(0.42 * t) * 1.6
        a = t + arm * math.pi / 2
        x = cx + r * math.cos(a) + rng.normal(0, 7); y = cy + r * math.sin(a) + rng.normal(0, 7)
        f.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#E2E8F0" opacity="%.2f"/>' % (x, y, rng.uniform(0.8, 1.8), rng.uniform(0.4, 0.95)))
for _ in range(300):
    r = abs(rng.normal(0, 28)); a = rng.uniform(0, 2 * math.pi)
    f.add('<circle cx="%.1f" cy="%.1f" r="1.6" fill="#FEFCBF" opacity="0.9"/>' % (cx + r * math.cos(a), cy + r * math.sin(a)))
# the Sun about 26 000 ly from the centre: radius of disc 50 000 ly ~ 205 px
rs = 205 * 26 / 50
sx, sy = cx + rs * math.cos(2.1), cy + rs * math.sin(2.1)
f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="none" stroke="%s" stroke-width="3"/>' % (sx, sy, SUN))
C.L(f, sx - 8, sy + 4, 140, 360, SUN, 2.5)
f.text(110, 384, "the Sun is here", 16, SUN, "middle", halo=False)
C.L(f, cx - 205, 440, cx + 205, 440, "#A0AEC0", 2); C.ahead(f, cx + 205, 440, 0, "#A0AEC0", 9); C.ahead(f, cx - 205, 440, math.pi, "#A0AEC0", 9)
f.text(cx, 432, "about 100 000 light-years", 15, "#E2E8F0", halo=False)
f.text(cx, 30, "the Milky Way from above (artist's sketch)", 16, "#E2E8F0", halo=False)
lab(f, 730, 150, "The Milky Way is our galaxy:", NAVY, size=16)
lab(f, 730, 176, "many billions of stars", NAVY, size=16)
lab(f, 730, 202, "(perhaps 100-400 billion).", NAVY, size=16)
lab(f, 730, 260, "Every star we see at night", NAVY, size=16)
lab(f, 730, 286, "is in the Milky Way, and is", NAVY, size=16)
lab(f, 730, 312, "much further away than", NAVY, size=16)
lab(f, 730, 338, "the Sun.", NAVY, size=16)
f.save(os.path.join(OUT, "fig57-1-milky-way.png"))

# ---------------- Figure 57.2: forces in a stable star
f = Fig(900, 380)
cx, cy = 300, 190
f.add('<circle cx="%d" cy="%d" r="140" fill="%s"/>' % (cx, cy, SUN))
f.add('<circle cx="%d" cy="%d" r="45" fill="#DD6B20"/>' % (cx, cy))
for a in range(0, 360, 45):
    t = math.radians(a)
    ox, oy = cx + 140 * math.cos(t), cy + 140 * math.sin(t)
    C.L(f, cx + 175 * math.cos(t), cy + 175 * math.sin(t), cx + 150 * math.cos(t), cy + 150 * math.sin(t), NAVY, 3)
    C.ahead(f, cx + 144 * math.cos(t), cy + 144 * math.sin(t), t + math.pi, NAVY, 10)
    C.L(f, cx + 60 * math.cos(t + 0.39), cy + 60 * math.sin(t + 0.39), cx + 112 * math.cos(t + 0.39), cy + 112 * math.sin(t + 0.39), RED, 3)
    C.ahead(f, cx + 118 * math.cos(t + 0.39), cy + 118 * math.sin(t + 0.39), t + 0.39, RED, 10)
lab(f, 520, 130, "inward: gravitational attraction", NAVY, "start", 17)
lab(f, 520, 156, "of all the star's matter", NAVY, "start", 15)
lab(f, 520, 230, "outward: force due to the", RED, "start", 17)
lab(f, 520, 256, "high temperature in the centre", RED, "start", 15)
lab(f, 520, 320, "balanced: the star is stable", GREEN, "start", 17)
f.save(os.path.join(OUT, "fig57-2-stable-star.png"))

# ---------------- Figure 57.3: life cycle of a star
f = Fig(960, 560)
def box(x, y, w, t1, t2, col):
    f.add('<rect x="%d" y="%d" width="%d" height="62" rx="10" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="2.5"/>' % (x - w / 2, y - 31, w, col, col))
    f.text(x, y - 4 if t2 else y + 6, t1, 16, NAVY, halo=False)
    if t2: f.text(x, y + 18, t2, 13, "#4A5568", halo=False, bold=False)
def arr(x1, y1, x2, y2):
    C.L(f, x1, y1, x2, y2, NAVY, 2.5); C.ahead(f, x2, y2, math.atan2(y2 - y1, x2 - x1), NAVY, 10)
box(480, 45, 330, "interstellar cloud of gas and dust", "(contains hydrogen)", GREY)
arr(480, 77, 480, 110)
box(480, 142, 330, "protostar", "collapses under gravity and heats up", ORANGE)
arr(480, 174, 480, 207)
box(480, 239, 330, "stable star", "fusion of H into He; forces balanced", "#D69E2E")
arr(400, 271, 230, 318); arr(560, 271, 730, 318)
lab(f, 230, 290, "most stars", GREY, "middle", 14); lab(f, 735, 290, "more massive stars", GREY, "middle", 14)
box(230, 350, 300, "red giant", "hydrogen in the centre runs out", RED)
box(730, 350, 300, "red supergiant", "hydrogen in the centre runs out", RED)
arr(230, 382, 230, 416); arr(730, 382, 730, 416)
box(230, 448, 300, "planetary nebula", "with a white dwarf at its centre", BLUE)
box(730, 448, 300, "supernova", "explosion makes a nebula with new elements", "#805AD5")
arr(730, 480, 730, 512)
lab(f, 730, 536, "leaves a neutron star or a black hole", NAVY, "middle", 15)
f.add('<path d="M880,448 C950,448 950,45 650,45" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="7,6"/>' % GREEN)
C.ahead(f, 650, 45, math.pi, GREEN, 10)
lab(f, 870, 170, "nebula may form", GREEN, "end", 14); lab(f, 870, 188, "new stars", GREEN, "end", 14); lab(f, 870, 206, "and planets", GREEN, "end", 14)
f.save(os.path.join(OUT, "fig57-3-life-cycle.png"))
print("saved")
