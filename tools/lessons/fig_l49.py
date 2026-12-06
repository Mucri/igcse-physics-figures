"""Figures for Lesson 49 (Detection of radioactivity). Run: python3 fig_l49.py
Background shares are approximate world averages (radon 1.26, ground and buildings 0.48, food and drink 0.29,
cosmic 0.39, medical 0.6, other 0.01 mSv per year)."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(49))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

# ---------------- Figure 49.1: sources of background radiation (pie chart)
f = Fig(900, 440)
cx, cy, R = 260, 225, 170
data = [("radon gas in the air", 1.26, RED), ("rocks and buildings", 0.48, ORANGE), ("cosmic rays", 0.39, BLUE),
        ("food and drink", 0.29, GREEN), ("medical (X-rays, scans)", 0.60, "#805AD5"), ("other, e.g. nuclear industry", 0.0115, GREY)]
tot = sum(d[1] for d in data)
a0 = -math.pi / 2
for i, (name, v, col) in enumerate(data):
    a1 = a0 + 2 * math.pi * v / tot
    large = 1 if a1 - a0 > math.pi else 0
    f.add('<path d="M%d,%d L%.1f,%.1f A%d,%d 0 %d 1 %.1f,%.1f z" fill="%s" stroke="#FFFFFF" stroke-width="2"/>' % (
        cx, cy, cx + R * math.cos(a0), cy + R * math.sin(a0), R, R, large, cx + R * math.cos(a1), cy + R * math.sin(a1), col))
    pc = 100 * v / tot
    if pc > 5:
        am = (a0 + a1) / 2
        f.text(cx + 0.65 * R * math.cos(am), cy + 0.65 * R * math.sin(am) + 6, "%d%%" % round(pc), 17, "#FFFFFF", halo=False)
    a0 = a1
    y = 90 + 52 * i
    f.add('<rect x="500" y="%d" width="24" height="24" rx="4" fill="%s"/>' % (y - 18, col))
    lab(f, 536, y, name + ("  (%d%%)" % round(pc) if pc > 1 else "  (under 1%)"), NAVY, "start", 16)
lab(f, 450, 425, "approximate world averages; the shares vary greatly from place to place", GREY, size=14)
f.save(os.path.join(OUT, "fig49-1-background-sources.png"))

# ---------------- Figure 49.2: GM tube and counter
f = Fig(900, 340)
f.add('<rect x="60" y="150" width="70" height="40" rx="4" fill="#4A5568"/>')
lab(f, 95, 220, "radioactive", NAVY, size=15); lab(f, 95, 240, "source", NAVY, size=15)
for dy in (-12, 0, 12):
    C.L(f, 135, 170 + dy, 225, 170 + dy * 1.6, RED, 2, "6,5")
# GM tube: thin window at the left
f.add('<rect x="240" y="140" width="300" height="60" rx="8" fill="#E2E8F0" stroke="%s" stroke-width="3"/>' % NAVY)
f.add('<rect x="234" y="140" width="8" height="60" fill="%s"/>' % ORANGE)
C.L(f, 260, 170, 520, 170, NAVY, 2)
lab(f, 238, 120, "thin mica window", ORANGE, "middle", 15)
lab(f, 390, 230, "Geiger-Müller (GM) tube: the detector", NAVY, size=15)
C.wire(f, [(540, 160), (640, 160)]); C.wire(f, [(540, 180), (640, 180)])
f.add('<rect x="640" y="110" width="200" height="120" rx="10" fill="%s"/>' % NAVY)
f.add('<rect x="660" y="130" width="160" height="50" rx="4" fill="#C6F6D5"/>')
f.text(740, 165, "0 4 7 3", 28, NAVY, halo=False)
lab(f, 740, 214, "counter", "#FFFFFF", size=15) if False else f.text(740, 214, "counter", 15, "#FFFFFF", halo=False)
lab(f, 740, 268, "counts each particle or ray detected;", NAVY, size=15)
lab(f, 740, 290, "count rate = counts ÷ time", NAVY, size=15)
f.save(os.path.join(OUT, "fig49-2-gm-tube-counter.png"))

# ---------------- Figure 49.3: background count in successive minutes (random)
rng = np.random.default_rng(49)
counts = rng.poisson(24, 10)
while abs(counts.mean() - 24) > 0.05:
    counts = rng.poisson(24, 10)
print("background counts", counts.tolist(), counts.mean())
f = Fig(900, 420)
ax = Axes(f, (90, 50, 690, 290), (0, 10.5), (0, 40))
ax.grid([], [10, 20, 30, 40])
ax.line(0, 24, 10.5, 24, RED, 2.5, "8,6")
for i, c in enumerate(counts):
    x0, x1 = ax.X(i + 0.15), ax.X(i + 0.85)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.8"/>' % (x0, ax.Y(c), x1 - x0, ax.Y(0) - ax.Y(c), BLUE))
    f.text((x0 + x1) / 2, ax.Y(c) - 6, str(int(c)), 14, NAVY)
ax.axes([i + 0.5 for i in range(10)], [10, 20, 30, 40], "minute", "background counts", origin=False, xfmt=lambda v: "%d" % (v + 0.5))
ax.label(10.5, 35, "mean = 24 counts/min (dashed line)", color=RED, size=15, anchor="end")
f.save(os.path.join(OUT, "fig49-3-background-counts.png"))
print("saved")
