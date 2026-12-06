"""Figures for Lesson 56 (The Sun as a star). Run: python3 fig_l56.py
Spectrum: Planck curve for 5772 K (the Sun's surface), fractions 12% UV (<400 nm), 37% visible, 51% IR (>700 nm)."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(56))
SUN = "#F6AD55"

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

h, c, k, T = 6.626e-34, 3e8, 1.381e-23, 5772.0
def planck(lnm):
    l = lnm * 1e-9
    return 1 / l ** 5 / (math.exp(h * c / (l * k * T)) - 1)
peak = planck(502)

# ---------------- Figure 56.1: the Sun's spectrum
f = Fig(900, 440)
ax = Axes(f, (110, 50, 620, 300), (0, 2500), (0, 1.1))
ax.shade(list(np.linspace(100, 400, 60)), [0] * 60, [planck(x) / peak for x in np.linspace(100, 400, 60)], "#805AD5", 0.25)
xs = np.linspace(400, 700, 60)
ax.shade(list(xs), [0] * 60, [planck(x) / peak for x in xs], "#ECC94B", 0.45)
xs = np.linspace(700, 2500, 200)
ax.shade(list(xs), [0] * 200, [planck(x) / peak for x in xs], RED, 0.18)
ax.func(lambda x: planck(x) / peak if x > 100 else float("nan"), NAVY, 3.5, xr=(100, 2500))
ax.axes([0, 500, 1000, 1500, 2000, 2500], [], "wavelength / nm", "energy emitted (relative)", origin=False)
ax.label(260, 0.18, "ultraviolet", dx=0, dy=0, color="#553C9A", size=15)
ax.label(260, 0.08, "about 12%", color="#553C9A", size=14)
ax.label(550, 0.45, "visible", color="#744210", size=15); ax.label(550, 0.35, "about 37%", color="#744210", size=14)
ax.label(1300, 0.45, "infrared", color=RED, size=15); ax.label(1300, 0.35, "about 51%", color=RED, size=14)
f.text(450, 425, "most of the Sun's energy is infrared, visible and ultraviolet radiation", 15, GREY)
f.save(os.path.join(OUT, "fig56-1-sun-spectrum.png"))

# ---------------- Figure 56.2: inside the Sun: fusion in the core
f = Fig(900, 420)
cx, cy = 260, 210
for r, col in ((180, "#FBD38D"), (125, "#F6AD55"), (60, "#DD6B20")):
    f.add('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, col))
f.text(cx, cy + 6, "core", 16, "#FFFFFF", halo=False)
for a in range(0, 360, 45):
    t = math.radians(a)
    C.L(f, cx + 186 * math.cos(t), cy + 186 * math.sin(t), cx + 204 * math.cos(t), cy + 204 * math.sin(t), ORANGE, 3)
lab(f, 560, 80, "Core: about 15 million °C.", NAVY, "start", 16)
lab(f, 560, 104, "Hydrogen nuclei fuse into", NAVY, "start", 16)
lab(f, 560, 128, "helium, releasing energy.", NAVY, "start", 16)
f.add('<rect x="550" y="160" width="330" height="110" rx="10" fill="#FFF4E6" stroke="%s" stroke-width="2"/>' % ORANGE)
lab(f, 715, 196, "overall:", NAVY, "middle", 15)
lab(f, 715, 228, "4 hydrogen nuclei → 1 helium nucleus", NAVY, "middle", 15)
lab(f, 715, 254, "+ energy (mass decreases)", ORANGE, "middle", 15)
lab(f, 560, 320, "Energy travels out and leaves the", NAVY, "start", 16)
lab(f, 560, 344, "surface (about 5500 °C) as", NAVY, "start", 16)
lab(f, 560, 368, "electromagnetic radiation.", NAVY, "start", 16)
C.L(f, cx + 50, cy - 30, 552, 98, GREY, 1.5)
f.save(os.path.join(OUT, "fig56-2-fusion-core.png"))
print("saved")
