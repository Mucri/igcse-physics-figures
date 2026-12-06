"""Figures for Lesson 51 (Radioactive decay). Run: python3 fig_l51.py
Line of stability from the liquid-drop estimate Z = A / (1.98 + 0.0155 A^(2/3))."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(51))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def nuclide(f, x, y, A, Z, X, size=26, col=NAVY):
    s = int(size * 0.62)
    f.text(x - 2, y - size * 0.55, str(A), s, col, "end")
    f.text(x - 2, y + s * 0.35, str(Z), s, col, "end")
    f.text(x, y, X, size, col, "start")

def cluster(f, cx, cy, npro, nneu, r=9):
    n = npro + nneu
    kinds = [1 if (i * npro) // n != ((i + 1) * npro) // n else 0 for i in range(n)]
    for i in range(n):
        rr = 1.18 * r * math.sqrt(i + 0.5)
        a = i * 2.39996
        f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" stroke="#FFFFFF" stroke-width="1.5"/>' % (cx + rr * math.cos(a), cy + rr * math.sin(a), r, RED if kinds[i] else GREY))

# ---------------- Figure 51.1: neutron number against proton number, line of stability
f = Fig(900, 520)
ax = Axes(f, (100, 40, 520, 410), (0, 100), (0, 160))
ax.grid([20, 40, 60, 80, 100], [25, 50, 75, 100, 125, 150])
A = np.arange(2, 239, 1.0)
Z = A / (1.98 + 0.0155 * A ** (2 / 3)); Nn = A - Z
upper = [(ax.X(z), ax.Y(n + 0.06 * n + 1.5)) for z, n in zip(Z, Nn)]
lower = [(ax.X(z), ax.Y(n - 0.06 * n - 1.5)) for z, n in zip(Z, Nn)]
f.add('<polygon points="%s" fill="%s" fill-opacity="0.25"/>' % (" ".join("%.1f,%.1f" % p for p in upper + lower[::-1]), GREEN))
ax.curve(list(Z), list(Nn), GREEN, 3)
ax.line(0, 0, 100, 100, GREY, 2, "7,6")
ax.label(98, 100, "N = Z", dx=0, dy=-10, color=GREY, size=15, anchor="end")
ax.axes([20, 40, 60, 80, 100], [25, 50, 75, 100, 125, 150], "proton number Z", "neutron number N", origin=False)
ax.dot(6, 8, RED, 6); ax.label(6, 8, "carbon-14 (N = 8, Z = 6)", dx=-8, dy=-14, color=RED, size=14, anchor="start")
ax.dot(92, 146, RED, 6); ax.label(92, 146, "uranium-238", dx=-12, dy=-2, color=RED, size=14, anchor="end")
lab(f, 760, 120, "band of stable nuclei", GREEN, size=16)
lab(f, 760, 160, "Light stable nuclei have", NAVY, size=15); lab(f, 760, 180, "N ≈ Z; heavy ones need", NAVY, size=15); lab(f, 760, 200, "more neutrons than protons.", NAVY, size=15)
lab(f, 760, 250, "Above the band: too many", NAVY, size=15); lab(f, 760, 270, "neutrons, so β-decay.", NAVY, size=15)
lab(f, 760, 320, "Very heavy nuclei (Z > 83):", NAVY, size=15); lab(f, 760, 340, "too heavy, often α-decay.", NAVY, size=15)
f.save(os.path.join(OUT, "fig51-2-stability.png"))

# ---------------- Figure 51.2: alpha, beta and gamma decay of a nucleus
f = Fig(960, 560)
def arrow(x1, x2, y):
    C.L(f, x1, y, x2 - 10, y, NAVY, 3); C.ahead(f, x2, y, 0, NAVY, 12)
lab(f, 30, 50, "α-decay", RED, "start", 18)
cluster(f, 150, 110, 8, 10); arrow(225, 300, 110); cluster(f, 380, 110, 6, 8)
lab(f, 440, 116, "+", NAVY, size=26); cluster(f, 490, 110, 2, 2)
lab(f, 640, 95, "A falls by 4, Z falls by 2:", NAVY, "start", 15); lab(f, 640, 117, "a new element", NAVY, "start", 15)
lab(f, 640, 139, "(2 protons + 2 neutrons leave)", GREY, "start", 14)
C.L(f, 30, 190, 930, 190, "#E2E8F0", 2)
lab(f, 30, 230, "β-decay", BLUE, "start", 18)
cluster(f, 150, 290, 6, 8); arrow(225, 300, 290); cluster(f, 380, 290, 7, 7)
lab(f, 440, 296, "+", NAVY, size=26); f.add('<circle cx="485" cy="290" r="10" fill="%s"/>' % BLUE); f.text(485, 296, "−", 16, "#FFFFFF", halo=False)
lab(f, 640, 270, "a neutron changes into a proton", NAVY, "start", 15); lab(f, 640, 292, "+ an electron, which is emitted:", NAVY, "start", 15)
lab(f, 640, 314, "A unchanged, Z rises by 1", NAVY, "start", 15)
C.L(f, 30, 370, 930, 370, "#E2E8F0", 2)
lab(f, 30, 410, "γ-emission", "#805AD5", "start", 18)
cluster(f, 150, 470, 6, 8); arrow(225, 300, 470); cluster(f, 380, 470, 6, 8)
lab(f, 440, 476, "+", NAVY, size=26)
pts = " ".join("%.1f,%.1f" % (465 + t, 470 - 10 * math.sin(t / 5.0)) for t in np.arange(0, 70, 1.5))
f.add('<polyline points="%s" fill="none" stroke="#805AD5" stroke-width="3"/>' % pts)
lab(f, 640, 460, "the nucleus loses energy only:", NAVY, "start", 15); lab(f, 640, 482, "A and Z unchanged, same element", NAVY, "start", 15)
lab(f, 480, 545, "red = proton, grey = neutron (examples drawn with small nuclei)", GREY, size=14)
f.save(os.path.join(OUT, "fig51-1-decay-types.png"))
print("saved")
