"""Figures for Lesson 38 (Series and parallel circuits). Run: python3 fig_l38.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(38))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 38.1: series circuit, 12 V, two 2-ohm resistors
f = Fig(860, 470)
x0, y0, x1, y1 = 150, 110, 710, 300
C.wire(f, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
C.battery(f, 430, y0); lab(f, 430, 70, "12 V")
C.ammeter(f, x0, 205, 90); lab(f, x0 - 30, 212, "3 A", RED, "end")
C.ammeter(f, x1, 205, 90); lab(f, x1 + 30, 212, "3 A", RED, "start")
C.resistor(f, 320, y1); C.resistor(f, 540, y1)
lab(f, 320, y1 - 26, "2 Ω"); lab(f, 540, y1 - 26, "2 Ω")
for cx in (320, 540):
    C.wire(f, [(cx - 50, y1), (cx - 50, 390), (cx - 20, 390)]); C.wire(f, [(cx + 20, 390), (cx + 50, 390), (cx + 50, y1)])
    C.voltmeter(f, cx, 390); C.junction(f, cx - 50, y1); C.junction(f, cx + 50, y1)
    lab(f, cx, 440, "6 V", GREEN)
lab(f, 430, 30, "Same current everywhere; the 12 V is shared: 6 V + 6 V", NAVY, size=17)
f.save(os.path.join(OUT, "fig38-1-series-circuit.png"))

# ---------------- Figure 38.2: parallel circuit, 12 V, 2-ohm and 4-ohm branches
f = Fig(860, 500)
xl, xr = 220, 640
yt, yb1, yb2 = 100, 260, 400
C.wire(f, [(xl, yt), (xr, yt)])
C.battery(f, 430, yt); lab(f, 430, 62, "12 V")
C.wire(f, [(xl, yt), (xl, yb2), (xr, yb2), (xr, yt)])
C.wire(f, [(xl, yb1), (xr, yb1)])
C.ammeter(f, xl - 0, 180, 90); lab(f, xl - 30, 187, "9 A", RED, "end")
C.resistor(f, 380, yb1); lab(f, 380, yb1 - 26, "2 Ω")
C.ammeter(f, 530, yb1); lab(f, 530, yb1 - 30, "6 A", RED)
C.resistor(f, 380, yb2); lab(f, 380, yb2 - 26, "4 Ω")
C.ammeter(f, 530, yb2); lab(f, 530, yb2 - 30, "3 A", RED)
C.junction(f, xl, yb1); C.junction(f, xr, yb1)
lab(f, xl - 18, yb1 + 6, "X", ORANGE, "end"); lab(f, xr + 18, yb1 + 6, "Y", ORANGE, "start")
lab(f, 430, 470, "9 A = 6 A + 3 A at junction X; each branch has the full 12 V across it", NAVY, size=16)
f.save(os.path.join(OUT, "fig38-2-parallel-circuit.png"))

# ---------------- Figure 38.3: lamps in series vs lamps in parallel, one lamp broken
f = Fig(940, 400)
def broken(cx, cy):
    f.add('<circle cx="%d" cy="%d" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (cx, cy, GREY))
    C.L(f, cx - 12, cy - 12, cx - 2, cy - 2, GREY, 2.5); C.L(f, cx + 12, cy + 12, cx + 2, cy + 2, GREY, 2.5)
    C.L(f, cx - 30, cy, cx - 18, cy); C.L(f, cx + 18, cy, cx + 30, cy)
def glow(cx, cy):
    f.add('<circle cx="%d" cy="%d" r="26" fill="#F6E05E" fill-opacity="0.6"/>' % (cx, cy))
# (a) series
x0, y0, x1, y1 = 40, 90, 420, 260
C.wire(f, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
C.cell(f, 230, y0)
C.lamp(f, 110, y1); broken(230, y1); C.lamp(f, 350, y1)
f.text(230, 320, "(a) Series: one lamp breaks,", 17, NAVY)
f.text(230, 344, "the circuit is broken, all go out", 17, RED)
# (b) parallel
x0, x1 = 520, 900
C.wire(f, [(x0, 90), (x1, 90)]); C.cell(f, 710, 90)
C.wire(f, [(x0, 90), (x0, 270), (x1, 270), (x1, 90)])
for k, yy in enumerate((150, 210, 270)):
    if k < 2: C.wire(f, [(x0, yy), (x1, yy)]); C.junction(f, x0, yy); C.junction(f, x1, yy)
for yy in (150, 270):
    glow(710, yy); C.lamp(f, 710, yy)
broken(710, 210)
f.text(710, 320, "(b) Parallel: the other lamps", 17, NAVY)
f.text(710, 344, "stay on at full brightness", 17, GREEN)
f.save(os.path.join(OUT, "fig38-3-lighting-circuits.png"))
print("saved")
