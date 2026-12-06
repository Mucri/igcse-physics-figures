"""Figures for Lesson 50 (The three types of nuclear emission). Run: python3 fig_l50.py
Magnetic deflection directions from F = q v x B (x right, y up, z out of page): B into page (-z), v = +x:
alpha (q > 0): x cross -z = +y, so up; beta (q < 0): down."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(50))
v = np.cross([1, 0, 0], [0, 0, -1]); assert list(v) == [0, 1, 0]

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def ball(f, x, y, p, r=13):
    f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" stroke="#FFFFFF" stroke-width="1.5"/>' % (x, y, r, RED if p else GREY))

# ---------------- Figure 50.1: nature of alpha, beta and gamma
f = Fig(900, 300)
for (x, title, col) in ((150, "alpha (α) particle", RED), (450, "beta (β) particle", BLUE), (750, "gamma (γ) ray", "#805AD5")):
    lab(f, x, 40, title, col, size=18)
for dx, dy, p in ((-11, -11, 1), (11, 11, 1), (11, -11, 0), (-11, 11, 0)):
    ball(f, 150 + dx, 130 + dy, p)
f.add('<circle cx="450" cy="130" r="12" fill="%s"/>' % BLUE); f.text(450, 136, "−", 18, "#FFFFFF", halo=False)
pts = " ".join("%.1f,%.1f" % (650 + t, 130 - 22 * math.sin(t / 9.0)) for t in np.arange(0, 190, 2))
f.add('<polyline points="%s" fill="none" stroke="#805AD5" stroke-width="3"/>' % pts)
for x, lines in ((150, ["2 protons + 2 neutrons", "(a helium nucleus)", "charge +2, mass 4"]),
                 (450, ["a fast-moving electron", "from the nucleus", "charge −1, mass ≈ 1/2000"]),
                 (750, ["electromagnetic radiation", "(very short wavelength)", "no charge, no mass"])):
    for k, t in enumerate(lines):
        lab(f, x, 200 + 24 * k, t, NAVY if k != 2 else GREY, size=15)
f.save(os.path.join(OUT, "fig50-1-alpha-beta-gamma.png"))

# ---------------- Figure 50.2: penetrating abilities
f = Fig(900, 380)
rows = [("α", RED, 230), ("β", BLUE, 380), ("γ", "#805AD5", 800)]
xs = {"paper": 240, "aluminium": 390, "lead": 560}
for (sym, col, stop), y in zip(rows, (110, 200, 290)):
    f.add('<circle cx="80" cy="%d" r="18" fill="#4A5568"/>' % y)
    f.text(80, y + 6, sym, 18, "#FFFFFF", halo=False)
    if sym == "γ":
        C.L(f, 100, y, 548, y, col, 3); C.L(f, 580, y, 790, y, col, 1.5, "6,5"); C.ahead(f, 800, y, 0, col, 10)
    else:
        C.L(f, 100, y, stop - 6, y, col, 3); C.ahead(f, stop - 2, y, 0, col, 10)
f.add('<rect x="236" y="70" width="8" height="250" fill="#EDF2F7" stroke="#A0AEC0"/>')
f.add('<rect x="384" y="70" width="14" height="250" fill="#CBD5E0" stroke="#718096"/>')
f.add('<rect x="550" y="70" width="40" height="250" fill="#4A5568"/>')
lab(f, 240, 52, "paper", NAVY, size=15)
lab(f, 391, 34, "aluminium:", NAVY, size=15); lab(f, 391, 52, "a few mm", NAVY, size=15)
lab(f, 570, 34, "lead: several cm", NAVY, size=15); lab(f, 570, 52, "(or thick concrete)", NAVY, size=15)
lab(f, 700, 272, "reduced, not fully stopped", "#805AD5", size=14)
lab(f, 450, 360, "α is stopped by paper (or a few cm of air); β by a few mm of aluminium; γ is only reduced by thick lead", GREY, size=14)
f.save(os.path.join(OUT, "fig50-2-penetration.png"))

# ---------------- Figure 50.3: deflection in an electric field and in a magnetic field
f = Fig(960, 420)
def track(pts, col, w=3):
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%d"/>' % (" ".join("%.1f,%.1f" % q for q in pts), col, w))
    (x1, y1), (x2, y2) = pts[-3], pts[-1]
    C.ahead(f, x2, y2, math.atan2(y2 - y1, x2 - x1), col, 11)
# (a) electric field: + plate on top, - plate below; region x 140..400
lab(f, 240, 30, "(a) electric field", NAVY, size=17)
f.add('<rect x="120" y="70" width="300" height="12" fill="%s"/>' % RED); lab(f, 270, 64, "+ + + + + + + + +", RED, size=15)
f.add('<rect x="120" y="318" width="300" height="12" fill="%s"/>' % BLUE); lab(f, 270, 352, "− − − − − − − − −", BLUE, size=15)
f.add('<rect x="20" y="182" width="40" height="36" fill="#4A5568"/>'); lab(f, 40, 240, "source", NAVY, size=14)
y0 = 200
def efield(k, x_end=440):
    pts = []
    for x in np.arange(60, x_end, 4):
        d = max(0.0, x - 120); d2 = min(d, 300)
        y = y0 + k * d2 ** 2 + (2 * k * 300 * (d - 300) if d > 300 else 0)
        pts.append((x, y))
    return pts
track(efield(0.0004), RED); track(efield(-0.0018)[:52], BLUE); track(efield(0.0), "#805AD5")
lab(f, 450, 248, "α", RED, "start", 20); lab(f, 272, 168, "β", BLUE, "start", 20); lab(f, 450, 206, "γ", "#805AD5", "start", 20)
# (b) magnetic field into the page: crosses; alpha curves up (large radius), beta curves down (small radius)
X0 = 520
lab(f, X0 + 210, 30, "(b) magnetic field into the page", NAVY, size=17)
for gx in range(X0 + 80, X0 + 400, 40):
    for gy in range(80, 340, 40):
        lab(f, gx, gy + 6, "×", "#A0AEC0", size=18)
f.add('<rect x="%d" y="182" width="40" height="36" fill="#4A5568"/>' % X0); lab(f, X0 + 20, 240, "source", NAVY, size=14)
def bfield(R, sign, n=60, arc=1.0):
    pts = [(x, y0) for x in np.arange(X0 + 40, X0 + 80, 4)]
    for t in np.linspace(0, arc, n):
        pts.append((X0 + 80 + R * math.sin(t), y0 - sign * R * (1 - math.cos(t))))
    return pts
track(bfield(600, 1, arc=0.52), RED); track(bfield(110, -1, arc=1.45), BLUE)
track([(x, y0) for x in np.arange(X0 + 40, X0 + 410, 4)], "#805AD5")
lab(f, X0 + 380, 140, "α", RED, "start", 20); lab(f, X0 + 200, 292, "β", BLUE, "start", 20); lab(f, X0 + 405, 225, "γ", "#805AD5", "start", 20)
lab(f, 480, 405, "α deflected a little (heavy); β deflected a lot, the opposite way (light, opposite charge); γ not deflected (no charge)", GREY, size=14)
f.save(os.path.join(OUT, "fig50-3-deflection.png"))
print("saved")
