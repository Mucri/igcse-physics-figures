"""Figures for Lesson 39 (Action and use of circuit components). Run: python3 fig_l39.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(39))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 39.1: potential divider, 10 V split as 2 V and 4x8 V
f = Fig(860, 470)
xs, xr = 160, 420
yt, yb = 70, 400
C.wire(f, [(xs, yt), (xr, yt), (xr, 130)])
C.wire(f, [(xs, yb), (xr, yb), (xr, 340)])
C.wire(f, [(xs, yt), (xs, 200)]); C.wire(f, [(xs, 260), (xs, yb)])
C.battery(f, xs, 230, 90); lab(f, xs - 40, 236, "10 V", NAVY, "end")
C.wire(f, [(xr, 190), (xr, 280)])
C.resistor(f, xr, 160, 90); C.resistor(f, xr, 310, 90)
lab(f, xr - 34, 166, "R₁ = 1 Ω", NAVY, "end"); lab(f, xr - 34, 316, "R₂ = 4 Ω", NAVY, "end")
C.junction(f, xr, 235)
for (ya, yb2, val, col) in ((yt + 30, 235, "2 V", GREEN), (235, yb - 30, "8 V", RED)):
    C.wire(f, [(xr, ya), (560, ya), (560, (ya + yb2) / 2 - 20)]); C.wire(f, [(560, (ya + yb2) / 2 + 20), (560, yb2), (xr, yb2)])
    C.voltmeter(f, 560, (ya + yb2) / 2, 90); C.junction(f, xr, ya) if ya != 235 else None
    lab(f, 600, (ya + yb2) / 2 + 6, val, col, "start", 18)
C.junction(f, xr, yb - 30)
lab(f, 430, 450, "The p.d.s are in the same ratio as the resistances: 2 V : 8 V = 1 : 4", NAVY)
f.save(os.path.join(OUT, "fig39-1-potential-divider.png"))

# ---------------- Figure 39.2: variable potential divider (potentiometer) and its output
f = Fig(940, 430)
# potentiometer as a long resistor with a slider
x0, x1, y = 80, 420, 150
f.add('<rect x="%d" y="%d" width="%d" height="34" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x0, y - 17, x1 - x0, NAVY))
C.wire(f, [(x0, y), (40, y), (40, 300), (180, 300)]); C.wire(f, [(x1, y), (460, y), (460, 300), (300, 300)])
C.battery(f, 240, 300); lab(f, 240, 345, "supply 12 V")
xs = 300
C.L(f, xs, 80, xs, y - 20, ORANGE, 3); C.ahead(f, xs, y - 18, math.pi / 2, ORANGE, 14)
lab(f, xs + 14, 100, "sliding contact (wiper)", ORANGE, "start")
C.wire(f, [(xs, 80), (190, 80)]); C.voltmeter(f, 160, 80); C.wire(f, [(130, 80), (60, 80), (60, y)]); C.junction(f, 60, y); C.junction(f, xs, 80)
lab(f, 160, 50, "output")
lab(f, x0 + 6, y + 50, "A", NAVY, "start"); lab(f, x1 - 6, y + 50, "B", NAVY, "end")
lab(f, 250, 400, "output p.d. taken between the wiper and end A", GREY, size=15)
# graph of output vs slider position
ax = Axes(f, (580, 60, 300, 260), (0, 1.0), (0, 13))
ax.grid([0.25, 0.5, 0.75, 1.0], [3, 6, 9, 12])
ax.axes([0.25, 0.5, 0.75, 1.0], [3, 6, 9, 12], "x", "output / V", origin=False, xfmt=lambda t: "%g" % t)
ax.func(lambda s: 12 * s, BLUE, 4, xr=(0, 1))
f.text(730, 385, "x = fraction of AB between A and the wiper", 15, NAVY)
f.text(730, 408, "the output rises steadily from 0 to 12 V", 15, NAVY)
f.save(os.path.join(OUT, "fig39-2-potentiometer.png"))

# ---------------- Figure 39.3: sensing circuit - thermistor in a potential divider
f = Fig(860, 470)
xs, xr = 160, 420
yt, yb = 70, 400
C.wire(f, [(xs, yt), (xr, yt), (xr, 130)]); C.wire(f, [(xs, yb), (xr, yb), (xr, 340)])
C.wire(f, [(xs, yt), (xs, 200)]); C.wire(f, [(xs, 260), (xs, yb)])
C.battery(f, xs, 230, 90); lab(f, xs - 40, 236, "9.0 V", NAVY, "end")
C.wire(f, [(xr, 190), (xr, 280)])
C.thermistor(f, xr, 160, 90); C.resistor(f, xr, 310, 90)
lab(f, xr - 40, 166, "thermistor", NAVY, "end"); lab(f, xr - 40, 316, "fixed 2.0 kΩ", NAVY, "end")
C.junction(f, xr, 235); C.junction(f, xr, yb)
C.wire(f, [(xr, 235), (620, 235)]); C.wire(f, [(xr, yb), (620, yb)])
f.add('<circle cx="620" cy="235" r="6" fill="#FFFFFF" stroke="%s" stroke-width="3"/><circle cx="620" cy="%d" r="6" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (NAVY, yb, NAVY))
C.L(f, 660, 245, 660, yb - 10, GREY, 2); C.ahead(f, 660, 241, -math.pi / 2, GREY); C.ahead(f, 660, yb - 6, math.pi / 2, GREY)
lab(f, 680, 300, "output p.d.", NAVY, "start"); lab(f, 680, 322, "to an alarm", NAVY, "start"); lab(f, 680, 344, "or relay", NAVY, "start")
lab(f, 430, 30, "Hotter: thermistor R falls, so the output p.d. across the fixed resistor rises", NAVY)
f.save(os.path.join(OUT, "fig39-3-sensing-circuit.png"))
print("saved")
