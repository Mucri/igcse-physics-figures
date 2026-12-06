"""Figures for Lesson 46 (The transformer). Run: python3 fig_l46.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(46))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 46.1: transformer construction
f = Fig(900, 420)
# laminated soft-iron core: square ring
f.add('<path d="M250,80 L650,80 L650,340 L250,340 z M310,140 L590,140 L590,280 L310,280 z" fill="%s" fill-rule="evenodd"/>' % GREY)
for y in range(86, 340, 10):
    C.L(f, 252, y, 648, y, "#A0AEC0", 1)
f.add('<path d="M310,140 L590,140 L590,280 L310,280 z" fill="#FFFFFF"/>')
# primary coil on left limb
for k in range(7):
    y = 110 + k * 30
    f.add('<ellipse cx="280" cy="%d" rx="44" ry="9" fill="none" stroke="%s" stroke-width="4"/>' % (y, ORANGE))
# secondary coil on right limb (more turns)
for k in range(12):
    y = 100 + k * 19
    f.add('<ellipse cx="620" cy="%d" rx="44" ry="7" fill="none" stroke="%s" stroke-width="3.5"/>' % (y, BLUE))
C.wire(f, [(236, 110), (150, 110), (150, 180)]); C.wire(f, [(236, 290), (150, 290), (150, 240)])
C.circ(f, 150, 210, "~", 90)
C.wire(f, [(664, 100), (760, 100), (760, 180)]); C.wire(f, [(664, 309), (760, 309), (760, 240)])
C.lamp(f, 760, 210, 90)
lab(f, 280, 380, "primary coil, Nₚ turns", ORANGE); lab(f, 620, 380, "secondary coil, Nₛ turns", BLUE)
lab(f, 450, 60, "laminated soft-iron core", GREY)
lab(f, 120, 214, "a.c. in, Vₚ", NAVY, "end"); lab(f, 795, 214, "Vₛ out", NAVY, "start")
f.save(os.path.join(OUT, "fig46-1-transformer.png"))

# ---------------- Figure 46.2: electricity transmission
f = Fig(960, 330)
boxes = [("power station", "generator", "25 kV", 20), ("step-up", "transformer", "400 kV", 210), ("transmission", "lines (pylons)", "400 kV", 400), ("step-down", "transformers", "33 kV, 11 kV", 590), ("homes", "and offices", "230 V", 780)]
for (t1, t2, v, x) in boxes:
    col = RED if t1 == "power station" else (BLUE if t1 == "homes" else (ORANGE if "step" in t1 else GREEN))
    f.add('<rect x="%d" y="110" width="160" height="90" rx="10" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="2.5"/>' % (x, col, col))
    f.text(x + 80, 148, t1, 16, NAVY, halo=False); f.text(x + 80, 170, t2, 15, NAVY, halo=False, bold=False)
    lab(f, x + 80, 240, v, col, size=17)
for x in (180, 370, 560, 750):
    C.L(f, x + 2, 155, x + 26, 155, NAVY, 3); C.ahead(f, x + 30, 155, 0, NAVY, 12)
lab(f, 480, 50, "High voltage means low current in the long cables, so less energy is wasted as heat.", NAVY, size=16)
lab(f, 480, 295, "(typical values; they vary from country to country)", GREY, size=14)
f.save(os.path.join(OUT, "fig46-2-transmission.png"))

# ---------------- Figure 46.3: percentage of power lost against transmission voltage (10 MW through 5.0 ohm cables)
f = Fig(900, 440)
P, R = 10e6, 5.0
ax = Axes(f, (100, 50, 700, 300), (0, 420), (0, 50))
ax.grid([50, 100, 150, 200, 250, 300, 350, 400], [10, 20, 30, 40, 50])
ax.axes([100, 200, 300, 400], [10, 20, 30, 40, 50], "V / kV", "power lost / %", origin=False)
ax.func(lambda v: 100 * (P / (v * 1e3)) ** 2 * R / P if v > 9.5 else float("nan"), RED, 4, xr=(9.5, 420))
for v in (11, 33, 132, 400):
    pc = 100 * (P / (v * 1e3)) ** 2 * R / P
    ax.dot(v, pc, NAVY, 6)
    ax.label(v, pc, "%g kV: %.3g%%" % (v, pc), dx=10 if v != 400 else -10, dy=-10 if v != 11 else 4, color=NAVY, size=14, anchor="start" if v != 400 else "end")
f.text(450, 425, "10 MW sent through cables of total resistance 5.0 Ω: loss = I²R with I = P/V", 15, NAVY)
f.save(os.path.join(OUT, "fig46-3-power-loss.png"))
print("saved")
