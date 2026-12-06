"""Figures for Lesson 58 (The Universe). Run: python3 fig_l58.py
Spectral lines: hydrogen 410, 434, 486, 656 nm; galaxy spectrum shifted by 5% (x 1.05).
Hubble graph: v = H0 d with H0 = 2.2e-18 /s plus scatter."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(58))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def wl_rgb(w):
    """Approximate colour of a visible wavelength in nm."""
    if w < 440: r, g, b = -(w - 440) / 60, 0, 1
    elif w < 490: r, g, b = 0, (w - 440) / 50, 1
    elif w < 510: r, g, b = 0, 1, -(w - 510) / 20
    elif w < 580: r, g, b = (w - 510) / 70, 1, 0
    elif w < 645: r, g, b = 1, -(w - 645) / 65, 0
    else: r, g, b = 1, 0, 0
    fac = 0.4 + 0.6 * (w - 380) / 40 if w < 420 else (0.4 + 0.6 * (700 - w) / 50 if w > 650 else 1)
    return "#%02x%02x%02x" % tuple(int(255 * max(0, min(1, v * fac)) ** 0.8) for v in (r, g, b))

# ---------------- Figure 58.1: redshift of spectral lines
f = Fig(900, 400)
x0, x1 = 120, 820
def X(w): return x0 + (w - 400) / 300 * (x1 - x0)
for row, (y, title, k) in enumerate(((80, "light from a source on the Earth", 1.0), (250, "light from a distant galaxy", 1.05))):
    for w in np.arange(400, 700, 1.0):
        f.add('<rect x="%.1f" y="%d" width="%.1f" height="60" fill="%s"/>' % (X(w), y, (x1 - x0) / 300 + 0.6, wl_rgb(w)))
    for w0 in (410, 434, 486, 656):
        w = w0 * k
        f.add('<rect x="%.1f" y="%d" width="4" height="60" fill="#000000"/>' % (X(w) - 2, y))
    lab(f, x0, y - 12, title, NAVY, "start", 16)
for w0 in (410, 434, 486, 656):
    C.L(f, X(w0), 142, X(w0 * 1.05), 212, GREY, 1.5, "4,4")
    C.ahead(f, X(w0 * 1.05), 212, math.atan2(70, X(w0 * 1.05) - X(w0)), GREY, 8)
C.L(f, x0, 330, x1, 330, NAVY, 2)
for w in (400, 450, 500, 550, 600, 650, 700):
    C.L(f, X(w), 326, X(w), 334, NAVY, 2); lab(f, X(w), 354, str(w), "#4A5568", size=14)
lab(f, 450, 388, "wavelength / nm: the same pattern of dark lines is shifted towards the red (longer wavelengths)", NAVY, size=14)
f.save(os.path.join(OUT, "fig58-1-redshift.png"))

# ---------------- Figure 58.2: expanding Universe (galaxies moving apart)
f = Fig(900, 380)
rng = np.random.default_rng(58)
pts = rng.uniform(-1, 1, (14, 2))
for k, (cx, scale, title) in enumerate(((210, 70, "earlier"), (640, 150, "later"))):
    lab(f, cx, 30, title, NAVY, size=18)
    for i, (px, py) in enumerate(pts):
        x, y = cx + scale * px, 200 + scale * 0.85 * py
        col = RED if i == 0 else BLUE
        f.add('<ellipse cx="%.1f" cy="%.1f" rx="9" ry="5" fill="%s" transform="rotate(%d %.1f %.1f)"/>' % (x, y, col, rng.integers(0, 180), x, y))
    if k == 1:
        hx, hy = cx + scale * pts[0][0], 200 + scale * 0.85 * pts[0][1]
        for (px, py) in pts[1:]:
            gx, gy = cx + scale * px, 200 + scale * 0.85 * py
            d = math.hypot(gx - hx, gy - hy)
            ex, ey = gx + (gx - hx) * 0.11, gy + (gy - hy) * 0.11
            C.L(f, gx, gy, ex, ey, GREY, 2); C.ahead(f, ex, ey, math.atan2(ey - gy, ex - gx), GREY, 8)
C.L(f, 330, 200, 450, 200, NAVY, 3); C.ahead(f, 460, 200, 0, NAVY, 12)
lab(f, 395, 185, "time", NAVY, size=15)
lab(f, 450, 360, "red = our galaxy: every other galaxy moves away from it, and the furthest move away fastest", GREY, size=14)
f.save(os.path.join(OUT, "fig58-2-expanding.png"))

# ---------------- Figure 58.3: speed of recession against distance (Supplement)
H0 = 2.2e-18
f = Fig(900, 440)
ax = Axes(f, (150, 50, 560, 320), (0, 2.0), (0, 4.6))
ax.grid([0.25 * k for k in range(1, 9)], [0.5 * k for k in range(1, 10)])
ds = np.array([0.15, 0.3, 0.42, 0.6, 0.75, 0.9, 1.05, 1.2, 1.38, 1.55, 1.7, 1.85])
vs = H0 * ds * 1e24 / 1e6 * (1 + rng.normal(0, 0.06, len(ds)))
ax.func(lambda d: H0 * d * 1e24 / 1e6, RED, 3, xr=(0, 2.0))
for d, v in zip(ds, vs):
    ax.dot(d, v, BLUE, 6)
ax.axes([0, 0.5, 1.0, 1.5, 2.0], [0, 1, 2, 3, 4], "d / 10²⁴ m", "v / 10⁶ m/s", origin=False)
ax.line(1.0, 0, 1.0, 2.2, ORANGE, 2, "7,5"); ax.line(0, 2.2, 1.0, 2.2, ORANGE, 2, "7,5")
ax.label(0.05, 4.3, "gradient = H₀ = 2.2 × 10⁶ ÷ 1.0 × 10²⁴ = 2.2 × 10⁻¹⁸ /s", color=ORANGE, size=15, anchor="start")
f.save(os.path.join(OUT, "fig58-3-hubble-graph.png"))
print("saved")
