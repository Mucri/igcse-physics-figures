"""Figures for Lesson 55 (The Solar System). Run: python3 fig_l55.py
Planet data (orbital radius / 10^6 km, period / days) as in the lesson table; speeds v = 2 pi r / T.
Elliptical-orbit speeds from energy conservation (vis-viva): v^2 proportional to (2/r - 1/a)."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(55))
SUN = "#F6AD55"

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 55.1: members of the Solar System (not to scale)
f = Fig(960, 400)
f.add('<circle cx="-150" cy="190" r="210" fill="%s"/>' % SUN)
f.text(20, 196, "Sun", 18, "#FFFFFF", "start", halo=False)
planets = [("Mercury", 95, 5, "#A0AEC0"), ("Venus", 140, 9, "#ECC94B"), ("Earth", 190, 9.5, BLUE), ("Mars", 235, 6, "#C05621"),
           ("Jupiter", 375, 34, "#D69E2E"), ("Saturn", 500, 28, "#ECC94B"), ("Uranus", 625, 18, "#81E6D9"), ("Neptune", 735, 17, "#4299E1")]
rng = np.random.default_rng(55)
for x, y in zip(rng.uniform(268, 318, 70), rng.uniform(60, 320, 70)):
    f.add('<circle cx="%.1f" cy="%.1f" r="1.8" fill="#718096"/>' % (x, y))
lab(f, 293, 350, "asteroid", GREY, size=14); lab(f, 293, 368, "belt", GREY, size=14)
for name, x, r, col in planets:
    f.add('<circle cx="%d" cy="190" r="%.1f" fill="%s"/>' % (x, r, col))
    if name == "Saturn":
        f.add('<ellipse cx="%d" cy="190" rx="46" ry="9" fill="none" stroke="#B7791F" stroke-width="3"/>' % x)
    lab(f, x, 190 + max(r, 10) + 26 + (22 if name in ("Venus", "Mars") else 0), name, NAVY, size=14)
f.add('<circle cx="820" cy="190" r="3.5" fill="#A0AEC0"/>'); lab(f, 820, 220, "Pluto", GREY, size=13); lab(f, 820, 236, "(dwarf", GREY, size=13); lab(f, 820, 252, "planet)", GREY, size=13)
# moon around Earth
f.add('<circle cx="205" cy="168" r="2.8" fill="#718096"/>'); lab(f, 212, 150, "Moon", GREY, "start", 12)
# comet
f.add('<path d="M905,80 L940,58" stroke="#90CDF4" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
f.add('<circle cx="902" cy="82" r="5" fill="#2B6CB0"/>'); lab(f, 900, 112, "comet", NAVY, "middle", 14)
lab(f, 480, 30, "Inner planets: small and rocky", "#C05621", "middle", 15) if False else None
lab(f, 165, 40, "inner planets: small, rocky", "#C05621", "middle", 15)
lab(f, 560, 40, "outer planets: large, gaseous", "#2B6CB0", "middle", 15)
lab(f, 480, 392, "sizes and distances not to scale", GREY, size=13)
f.save(os.path.join(OUT, "fig55-1-solar-system.png"))

# ---------------- Figure 55.2: accretion model, three stages
f = Fig(960, 340)
titles = ["1. A rotating cloud of gas and dust", "2. Gravity pulls it into a spinning disc", "3. Planets grow by accretion"]
for k, t in enumerate(titles):
    lab(f, 160 + 320 * k, 36, t, NAVY, size=15)
cx, cy = 160, 180
for x, y in zip(rng.normal(cx, 48, 260), rng.normal(cy, 38, 260)):
    f.add('<circle cx="%.1f" cy="%.1f" r="2" fill="#A0AEC0"/>' % (x, y))
f.add('<path d="M%d,%d A90,30 0 1 1 %d,%d" fill="none" stroke="%s" stroke-width="2.5"/>' % (cx - 90, cy + 90, cx + 90, cy + 90, NAVY))
C.ahead(f, cx + 90, cy + 90, math.radians(110), NAVY, 10)
cx = 480
for x, y in zip(rng.normal(0, 70, 420), rng.normal(0, 9, 420)):
    f.add('<circle cx="%.1f" cy="%.1f" r="1.8" fill="#A0AEC0"/>' % (cx + x, cy + y * (1 - abs(x) / 260)))
f.add('<circle cx="%d" cy="%d" r="16" fill="%s"/>' % (cx, cy, SUN))
lab(f, cx, cy + 62, "young Sun forms at the centre", NAVY, size=14); lab(f, cx, cy + 82, "(accretion disc around it)", GREY, size=14)
cx = 800
f.add('<circle cx="%d" cy="%d" r="18" fill="%s"/>' % (cx, cy, SUN))
f.add('<ellipse cx="%d" cy="%d" rx="140" ry="26" fill="none" stroke="#E2E8F0" stroke-width="16"/>' % (cx, cy))
for dx, r, col in ((40, 4, "#C05621"), (-55, 4.5, "#C05621"), (110, 12, "#D69E2E"), (-125, 10, "#4299E1")):
    f.add('<circle cx="%d" cy="%d" r="%.1f" fill="%s"/>' % (cx + dx, cy + 18 * (1 if dx > 0 else -1) * (abs(dx) / 140), r, col))
lab(f, cx, cy + 62, "hot near the Sun: rocky planets", "#C05621", size=14)
lab(f, cx, cy + 82, "cold further out: gas giants", "#2B6CB0", size=14)
f.save(os.path.join(OUT, "fig55-2-accretion.png"))

# ---------------- Figure 55.3: elliptical orbit with the Sun at one focus
f = Fig(900, 540)
a, e = 280.0, 0.6
b = a * math.sqrt(1 - e * e); c = a * e
ox, oy = 450, 260
f.add('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (ox, oy, a, b, NAVY))
f.add('<circle cx="%d" cy="%d" r="3" fill="%s"/>' % (ox, oy, GREY)); lab(f, ox, oy + 24, "centre", GREY, size=14)
sx = ox - c
f.add('<circle cx="%.1f" cy="%d" r="20" fill="%s"/>' % (sx, oy, SUN)); lab(f, sx, oy + 44, "Sun", ORANGE, size=15)
def speed(r): return math.sqrt(2 / r - 1 / a)
vref = speed(a - c)
for ang in (180, 120, 60, 0, -90):
    t = math.radians(ang)
    px, py = ox + a * math.cos(t), oy - b * math.sin(t)
    r = math.hypot(px - sx, py - oy)
    tx, ty = -a * math.sin(t), -b * math.cos(t)   # anticlockwise on screen
    n = math.hypot(tx, ty); L = 95 * speed(r) / vref
    f.add('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (px, py, BLUE))
    x2, y2 = px - tx / n * L, py - ty / n * L
    C.L(f, px, py, x2, y2, RED, 3); C.ahead(f, x2, y2, math.atan2(y2 - py, x2 - px), RED, 10)
lab(f, ox - a - 16, oy - 60, "closest:", RED, "end", 15); lab(f, ox - a - 16, oy - 40, "fastest", RED, "end", 15)
lab(f, ox + a + 34, oy + 70, "furthest:", RED, "middle", 15); lab(f, ox + a + 34, oy + 90, "slowest", RED, "middle", 15)
lab(f, 450, 528, "arrow lengths show speed (calculated from energy conservation); the orbit is drawn much more elongated than a planet's", GREY, size=13)
f.save(os.path.join(OUT, "fig55-3-elliptical-orbit.png"))

# ---------------- Figure 55.4: orbital speed against distance
data = [("Mercury", 57.9, 88), ("Venus", 108.2, 224.7), ("Earth", 149.6, 365.2), ("Mars", 227.9, 687), ("Jupiter", 778.6, 4331),
        ("Saturn", 1433.5, 10747), ("Uranus", 2872.5, 30589), ("Neptune", 4495.1, 59800)]
f = Fig(900, 440)
ax = Axes(f, (140, 50, 540, 320), (0, 4800), (0, 50))
ax.grid([500 * k for k in range(1, 10)], [10, 20, 30, 40, 50])
ax.func(lambda r: 29.8 * math.sqrt(149.6 / r) if r > 50 else float("nan"), "#CBD5E0", 3, xr=(50, 4800))
for name, r, T in data:
    v = 2 * math.pi * r * 1e9 / (T * 86400) / 1000
    ax.dot(r, v, BLUE, 6)
    dx, dy, anc = (10, -8, "start")
    if name in ("Venus", "Mars"): dx, anc = 10, "start"
    if name == "Earth": dy = 16
    if name == "Mars": dy = 18
    ax.label(r, v, "%s %.0f" % (name, v), dx=dx, dy=dy, color=NAVY, size=13, anchor=anc)
ax.axes([0, 1000, 2000, 3000, 4000], [0, 10, 20, 30, 40, 50], "distance / million km", "orbital speed / km/s", origin=False)
f.save(os.path.join(OUT, "fig55-4-orbital-speeds.png"))
print("saved")
