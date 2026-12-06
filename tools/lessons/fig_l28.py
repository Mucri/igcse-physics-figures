"""Figures for Lesson 28 (Dispersion of Light). Run: python3 fig_l28.py
The prism ray paths are traced with Snell's law (refractive indices exaggerated so the spread is visible)."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from figkit import line, head, arrow, polyline, arc
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(28))
GLASS = "#E2E8F0"
COLS = [("red", "#E53E3E"), ("orange", "#ED8936"), ("yellow", "#D69E2E"), ("green", "#38A169"),
        ("blue", "#3182CE"), ("indigo", "#4C51BF"), ("violet", "#805AD5")]

def refract(d, nrm, n1, n2):
    """Vector form of Snell's law. d: unit direction, nrm: unit normal pointing against d."""
    d = np.array(d, float); nrm = np.array(nrm, float)
    cosi = -np.dot(nrm, d); eta = n1 / n2
    k = 1 - eta ** 2 * (1 - cosi ** 2)
    return eta * d + (eta * cosi - math.sqrt(k)) * nrm

def intersect(P, d, A, B):
    """Ray P + t d with segment AB: returns point."""
    P, d, A, B = map(lambda v: np.array(v, float), (P, d, A, B))
    M = np.array([d, A - B]).T
    t, s = np.linalg.solve(M, A - P)
    return P + t * d

# ---------------- Figure 28.1: dispersion by a prism
f = Fig(900, 500)
A, B, C = (420, 70), (220, 420), (620, 420)            # apex, bottom-left, bottom-right
f.add('<polygon points="%d,%d %d,%d %d,%d" fill="%s" stroke="%s" stroke-width="3"/>' % (A + B + C + (GLASS, NAVY)))
S = np.array([60.0, 300.0]); d0 = np.array([1.0, -0.36]); d0 /= np.linalg.norm(d0)
P1 = intersect(S, d0, A, B)
line(f, S[0], S[1], P1[0], P1[1], "#FFFFFF", 9)
line(f, S[0], S[1], P1[0], P1[1], NAVY, 4)
head(f, (S[0] + P1[0]) / 2, (S[1] + P1[1]) / 2, math.atan2(d0[1], d0[0]), NAVY, 16)
f.text(S[0], S[1] - 22, "white light", 18, NAVY, "start")
ab = np.array(B, float) - np.array(A, float); nAB = np.array([-ab[1], ab[0]]); nAB /= np.linalg.norm(nAB)
if np.dot(nAB, d0) > 0: nAB = -nAB
ac = np.array(C, float) - np.array(A, float); nAC = np.array([ac[1], -ac[0]]); nAC /= np.linalg.norm(nAC)
ns = np.linspace(1.50, 1.68, 7)       # exaggerated spread of refractive index from red to violet
for (name, col), n in zip(COLS, ns):
    d1 = refract(d0, nAB, 1.0, n)
    P2 = intersect(P1, d1, A, C)
    nout = -nAC if np.dot(nAC, d1) > 0 else nAC
    d2 = refract(d1, nout, n, 1.0)
    E = P2 + d2 * 270
    polyline(f, [P1, P2], col, 2.2)
    line(f, P2[0], P2[1], E[0], E[1], col, 4)
    if name in ("red", "violet"):
        f.text(E[0] + 10, E[1] + (-6 if name == "red" else 18), name, 17, col, "start")
f.text(420, 470, "Violet is refracted most, red least (spread exaggerated).", 17, NAVY)
f.text(420, 340, "glass prism", 17, NAVY, halo=False)
f.save(os.path.join(OUT, "fig28-1-prism-dispersion.png"))

# ---------------- Figure 28.2: the visible spectrum with wavelength and frequency scales
f = Fig(900, 330)
x0, x1, y0, y1 = 80, 820, 110, 190
lam = np.linspace(400, 700, 301)
def wl_color(w):
    stops = [(400, (128, 90, 213)), (440, (76, 81, 191)), (480, (49, 130, 206)), (530, (56, 161, 105)),
             (575, (214, 158, 46)), (605, (237, 137, 54)), (650, (229, 62, 62)), (700, (197, 48, 48))]
    for (wa, ca), (wb, cb) in zip(stops, stops[1:]):
        if wa <= w <= wb:
            t = (w - wa) / (wb - wa)
            return "#%02X%02X%02X" % tuple(int(a + (b - a) * t) for a, b in zip(ca, cb))
    return "#000000"
X = lambda w: x1 - (w - 400) / 300 * (x1 - x0)          # red on the left, violet on the right
for w in lam[:-1]:
    f.add('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s"/>' % (X(w + 1), y0, X(w) - X(w + 1) + 0.6, y1 - y0, wl_color(w)))
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2"/>' % (x0, y0, x1 - x0, y1 - y0, NAVY))
centres = [("red", 680), ("orange", 610), ("yellow", 580), ("green", 530), ("blue", 470), ("indigo", 435), ("violet", 410)]
for name, w in centres:
    f.text(X(w), y0 - 14, name, 15, NAVY)
for w in (400, 450, 500, 550, 600, 650, 700):
    line(f, X(w), y1, X(w), y1 + 8, NAVY, 2)
    f.text(X(w), y1 + 28, "%d" % w, 15, "#4A5568", bold=False)
f.text(450, y1 + 52, "wavelength / nm (1 nm = 10⁻⁹ m)", 16, NAVY)
for w in (700, 600, 500, 400):
    fr = 3e8 / (w * 1e-9) / 1e14
    f.text(X(w), y1 + 84, "%.1f" % fr, 15, "#4A5568", bold=False)
f.text(450, y1 + 108, "frequency / ×10¹⁴ Hz", 16, NAVY)
arrow(f, 300, 50, 600, 50, ORANGE, 3, 14)
f.text(450, 40, "increasing frequency, decreasing wavelength", 16, ORANGE)
f.save(os.path.join(OUT, "fig28-2-visible-spectrum.png"))

# ---------------- Figure 28.3: rainbow - dispersion in a raindrop
f = Fig(820, 520)
cx, cy, R = 380, 225, 160
f.add('<circle cx="%d" cy="%d" r="%d" fill="#EBF8FF" stroke="%s" stroke-width="3"/>' % (cx, cy, R, NAVY))
y_in = cy - 0.86 * R
S = np.array([40.0, y_in]); d0 = np.array([1.0, 0.0])
x_hit = cx - math.sqrt(R ** 2 - (y_in - cy) ** 2)
P1 = np.array([x_hit, y_in])
line(f, S[0], S[1], P1[0], P1[1], NAVY, 4); head(f, 160, y_in, 0, NAVY, 16)
f.text(50, y_in - 16, "sunlight (white)", 17, NAVY, "start")
def circle_hit(P, d):
    P = np.array(P); c = np.array([cx, cy], float)
    b = np.dot(d, P - c); cc = np.dot(P - c, P - c) - R ** 2
    t = -b + math.sqrt(b * b - cc)
    return P + t * d
for (name, col), n in zip([COLS[0], COLS[3], COLS[6]], (1.331, 1.36, 1.39)):
    nrm = (P1 - np.array([cx, cy])) / R
    d1 = refract(d0, nrm, 1.0, n)
    P2 = circle_hit(P1, d1)
    nrm2 = (P2 - np.array([cx, cy])) / R
    d2 = d1 - 2 * np.dot(d1, nrm2) * nrm2          # internal reflection
    P3 = circle_hit(P2, d2)
    nrm3 = -(P3 - np.array([cx, cy])) / R
    d3 = refract(d2, nrm3, n, 1.0)
    E = P3 + d3 * 110
    polyline(f, [P1, P2, P3], col, 2.4)
    line(f, P3[0], P3[1], E[0], E[1], col, 4)
    if name != "green":
        f.text(E[0] + (-10 if name == "violet" else 10), E[1] + 6, name, 16, col, "end" if name == "violet" else "start")
f.text(cx + 40, cy - 40, "raindrop", 18, NAVY, halo=False)
f.text(600, 40, "refracted in, reflected at the back, refracted out", 16, NAVY)
f.save(os.path.join(OUT, "fig28-3-raindrop.png"))
