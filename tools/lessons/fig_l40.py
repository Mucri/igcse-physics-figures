"""Figures for Lesson 40 (Electrical safety). Run: python3 fig_l40.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(40))
BROWN = "#8B5A2B"; GY = "#2F855A"; YEL = "#ECC94B"

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 40.1: three-core cable
f = Fig(900, 360)
# outer sheath
f.add('<rect x="40" y="130" width="330" height="100" rx="40" fill="#E2E8F0" stroke="%s" stroke-width="3"/>' % NAVY)
lab(f, 200, 110, "outer insulation (plastic sheath)", NAVY)
ys = [150, 180, 210]
cols = [BROWN, BLUE, GY]
names = ["live (line): brown", "neutral: blue", "earth: green and yellow"]
for y, c, n in zip(ys, cols, names):
    f.add('<rect x="330" y="%d" width="300" height="20" rx="10" fill="%s"/>' % (y - 10, c))
    if c == GY:
        for k in range(8):
            f.add('<rect x="%d" y="%d" width="14" height="20" fill="%s"/>' % (345 + k * 36, y - 10, YEL))
    f.add('<rect x="630" y="%d" width="40" height="8" fill="#B7791F"/>' % (y - 4))
    lab(f, 690, y + 6, n, NAVY, "start")
lab(f, 450, 290, "each wire is a copper conductor inside its own plastic insulation", GREY, size=15)
lab(f, 450, 320, "(colours used in Europe and many other countries, following IEC guidelines)", GREY, size=15)
f.save(os.path.join(OUT, "fig40-1-three-core-cable.png"))

# ---------------- Figure 40.2: earthed metal case with a fault
f = Fig(940, 470)
# mains supply on the left
lab(f, 90, 60, "mains supply", NAVY)
C.wire(f, [(60, 110), (60, 400)], GREY)
lab(f, 40, 116, "L", BROWN, "end"); lab(f, 40, 256, "N", BLUE, "end"); lab(f, 40, 396, "E", GY, "end")
# live with fuse
f.add('<rect x="430" y="80" width="300" height="250" rx="10" fill="#EDF2F7" stroke="%s" stroke-width="5"/>' % GREY)
C.wire(f, [(80, 110), (300, 110)], BROWN); C.fuse(f, 200, 110); lab(f, 200, 85, "fuse in the live wire")
C.wire(f, [(80, 250), (520, 250)], BLUE)
C.wire(f, [(80, 390), (700, 390), (700, 330)], GY)
C.earth(f, 160, 390)
# appliance metal case
lab(f, 580, 360, "earthed metal case", GREY)
C.junction(f, 700, 330)
# heating element inside
C.wire(f, [(300, 110), (520, 110), (520, 140)], BROWN)
C.heater(f, 520, 190, 90)
C.wire(f, [(520, 220), (520, 250)], BLUE)
# fault: live wire touching case
f.add('<path d="M520,125 L600,100 L615,85" fill="none" stroke="%s" stroke-width="4"/>' % BROWN)
f.add('<path d="M600,70 l10,15 l-6,0 l10,15" fill="none" stroke="%s" stroke-width="3"/>' % RED)
lab(f, 640, 30, "fault: live wire", RED, "start", 15); lab(f, 640, 50, "touches the case", RED, "start", 15)
# large fault current path
C.L(f, 735, 120, 735, 320, RED, 3, "8,5"); C.ahead(f, 735, 324, math.pi / 2, RED)
lab(f, 750, 220, "large current", RED, "start", 15); lab(f, 750, 240, "to earth", RED, "start", 15)
lab(f, 470, 440, "Large current flows through the low-resistance earth wire, so the fuse melts and cuts off the live supply.", NAVY, size=15)
f.save(os.path.join(OUT, "fig40-2-earthing.png"))

# ---------------- Figure 40.3: switch in live vs switch in neutral
f = Fig(940, 360)
def panel(ox, live_switch, title, col):
    lab(f, ox + 210, 40, title, col)
    C.wire(f, [(ox + 30, 100), (ox + 400, 100), (ox + 400, 230), (ox + 30, 230)], NAVY)
    lab(f, ox + 20, 106, "L", BROWN, "end"); lab(f, ox + 20, 236, "N", BLUE, "end")
    C.lamp(f, ox + 400, 165, 90)
    if live_switch:
        C.switch(f, ox + 200, 100)
        lab(f, ox + 210, 290, "switch off: the lamp is", NAVY); lab(f, ox + 210, 312, "disconnected from the live wire", GREEN)
    else:
        C.switch(f, ox + 200, 230)
        lab(f, ox + 210, 290, "switch off: the lamp still", NAVY); lab(f, ox + 210, 312, "connected to the live wire", RED)
panel(20, True, "(a) Switch in the live wire: safe", GREEN)
panel(490, False, "(b) Switch in the neutral wire: dangerous", RED)
f.save(os.path.join(OUT, "fig40-3-switch-position.png"))
print("saved")
