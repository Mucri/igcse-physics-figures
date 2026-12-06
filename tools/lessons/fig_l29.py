"""Figures for Lesson 29 (Electromagnetic Spectrum). Run: python3 fig_l29.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, rich, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from figkit import line, head, arrow, polyline, arc
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(29))

# ---------------- Figure 29.1: the electromagnetic spectrum on a logarithmic wavelength scale
f = Fig(960, 400)
x0, x1 = 60, 900
lmax, lmin = 3, -13              # log10 wavelength / m, from 10^3 m (left) to 10^-13 m (right)
X = lambda lg: x0 + (lmax - lg) / (lmax - lmin) * (x1 - x0)
regions = [("radio", 3, -1, "#C6F6D5"), ("micro-", -1, -3, "#BEE3F8"), ("infrared", -3, -6.15, "#FED7D7"),
           ("", -6.15, -6.4, None), ("ultra-", -6.4, -8, "#E9D8FD"), ("X-rays", -8, -11, "#E2E8F0"), ("gamma", -11, -13, "#CBD5E0")]
y0, y1 = 120, 200
for name, a, b, col in regions:
    if col:
        f.add('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" stroke="%s" stroke-width="1.5"/>' % (X(a), y0, X(b) - X(a), y1 - y0, col, NAVY))
# visible band as a rainbow strip
vis = ["#E53E3E", "#ED8936", "#ECC94B", "#38A169", "#3182CE", "#4C51BF", "#805AD5"]
va, vb = X(-6.15), X(-6.4)
for k, c in enumerate(vis):
    f.add('<rect x="%.2f" y="%d" width="%.2f" height="%d" fill="%s"/>' % (va + k * (vb - va) / 7, y0, (vb - va) / 7 + 0.3, y1 - y0, c))
f.add('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="none" stroke="%s" stroke-width="1.5"/>' % (va, y0, vb - va, y1 - y0, NAVY))
labels = [("radio waves", 1, 1), ("micro-", -2, 1), ("infrared", -4.6, 1), ("ultra-", -7.2, 1), ("X-rays", -9.5, 1), ("gamma", -12, 1)]
for name, lg, _ in labels:
    f.text(X(lg), 166, name, 16, NAVY, halo=False)
f.text(X(-2), 186, "waves", 16, NAVY, halo=False)
f.text(X(-7.2), 186, "violet", 16, NAVY, halo=False)
f.text(X(-12), 186, "rays", 16, NAVY, halo=False)
line(f, (va + vb) / 2, y0, (va + vb) / 2, 92, NAVY, 2)
f.text((va + vb) / 2, 84, "visible light", 16, NAVY)
# wavelength scale
for lg in range(3, -14, -2):
    line(f, X(lg), y1, X(lg), y1 + 8, NAVY, 2)
    f.text(X(lg), y1 + 30, "10%s" % "", 15, "#4A5568", bold=False)
    f.add('<text x="%.1f" y="%d" font-family="Liberation Sans" font-size="11" fill="#4A5568" text-anchor="start">%d</text>' % (X(lg) + 9, y1 + 21, lg))
f.text(480, y1 + 56, "wavelength / m", 16, NAVY)
# frequency scale (f = c / lambda)
f.text(480, 40, "", 15, NAVY)
arrow(f, 300, 300, 660, 300, ORANGE, 3, 14)
f.text(480, 290, "increasing frequency and energy, decreasing wavelength", 16, ORANGE)
rich(f, 480, 340, [("All travel at 3.0 × 10", False), ("8", True), (" m/s in a vacuum.", False)], 17, NAVY, "middle")
f.items[-1] = f.items[-1].replace("<text ", '<text xml:space="preserve" ', 1)
f.save(os.path.join(OUT, "fig29-1-em-spectrum.png"))

# ---------------- Figure 29.2: low-orbit and geostationary satellites
f = Fig(900, 580)
cx, cy, Re = 450, 270, 110
f.add('<circle cx="%d" cy="%d" r="%d" fill="#BEE3F8" stroke="%s" stroke-width="3"/>' % (cx, cy, Re, NAVY))
f.text(cx, cy + 6, "Earth", 20, NAVY, halo=False)
f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="7,6"/>' % (cx, cy, Re + 35, GREEN))
f.add('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="7,6"/>' % (cx, cy, 235, ORANGE))
def sat(x, y, c):
    f.add('<rect x="%.1f" y="%.1f" width="16" height="16" fill="%s"/>' % (x - 8, y - 8, c))
    line(f, x - 22, y, x + 22, y, c, 4)
a1 = math.radians(-60); s1 = (cx + (Re + 35) * math.cos(a1), cy + (Re + 35) * math.sin(a1))
sat(*s1, GREEN)
a2 = math.radians(-125); s2 = (cx + 235 * math.cos(a2), cy + 235 * math.sin(a2))
sat(*s2, ORANGE)
# ground stations and microwave links
g1 = (cx + Re * math.cos(math.radians(-80)), cy + Re * math.sin(math.radians(-80)))
g2 = (cx + Re * math.cos(math.radians(-150)), cy + Re * math.sin(math.radians(-150)))
line(f, g1[0], g1[1], s1[0], s1[1], GREEN, 2.5, "4,4")
line(f, g2[0], g2[1], s2[0], s2[1], ORANGE, 2.5, "4,4")
f.text(s1[0] + 30, s1[1] - 30, "low-orbit satellite", 17, GREEN, "start")
f.text(s1[0] + 30, s1[1] - 8, "(a few hundred km up, orbits in about 90 min)", 14, GREEN, "start")
f.text(s2[0] - 30, s2[1] - 10, "geostationary satellite", 17, ORANGE, "end")
f.text(s2[0] - 30, s2[1] + 12, "(about 36 000 km up, orbits once a day)", 14, ORANGE, "end")
f.text(cx, 562, "Satellite links use microwaves, which pass through the atmosphere (not to scale).", 16, NAVY)
f.save(os.path.join(OUT, "fig29-2-satellites.png"))

# ---------------- Figure 29.3: analogue and digital signals, with noise and regeneration
f = Fig(940, 560)
rng = np.random.default_rng(3)
t = np.linspace(0, 1, 600)
ana = np.sin(2 * math.pi * 2 * t) * 0.8 + 0.25 * np.sin(2 * math.pi * 5 * t)
bits = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1]
dig = np.array([bits[min(int(x * len(bits)), len(bits) - 1)] for x in t]) * 1.6 - 0.8
noise = 0.22 * np.convolve(rng.normal(size=t.size), np.ones(9) / 3, mode="same")
def panel(ox, oy, w, h, ys, title, col):
    ax = Axes(f, (ox, oy, w, h), (0, 1), (-1.4, 1.4))
    line(f, ox, oy + h / 2, ox + w, oy + h / 2, GREY, 1.5)
    ax.curve(t, ys, col, 3)
    f.text(ox + w / 2, oy - 12, title, 16, NAVY)
panel(40, 60, 400, 150, ana, "(a) Analogue: varies continuously", BLUE)
panel(500, 60, 400, 150, dig, "(b) Digital: only two values (1 and 0)", ORANGE)
panel(40, 330, 400, 150, ana + noise, "(c) Analogue + noise: noise cannot be removed", BLUE)
panel(500, 330, 400, 150, dig + noise, "(d) Digital + noise: still clearly 1s and 0s", ORANGE)
f.text(250, 520, "amplified with the signal", 15, GREY)
f.text(700, 520, "regenerated as a clean signal", 15, GREEN)
f.save(os.path.join(OUT, "fig29-3-analogue-digital.png"))
