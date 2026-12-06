"""Figures for Lesson 53 (Safety precautions). Run: python3 fig_l53.py
Figure 53.2 uses the inverse-square fall-off of gamma intensity from a small source (absorption in air neglected)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(53))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def trefoil(f, cx, cy, R, bg="#F6E05E"):
    f.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#1A202C" stroke-width="2"/>' % (cx, cy, R * 1.25, bg))
    r0, r1 = 0.2 * R, R
    for k in range(3):
        a0 = math.radians(-90 + 120 * k - 30); a1 = math.radians(-90 + 120 * k + 30)
        p = "M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0 1 %.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f z" % (
            cx + 1.5 * r0 * math.cos(a0), cy + 1.5 * r0 * math.sin(a0), cx + r1 * math.cos(a0), cy + r1 * math.sin(a0),
            r1, r1, cx + r1 * math.cos(a1), cy + r1 * math.sin(a1), cx + 1.5 * r0 * math.cos(a1), cy + 1.5 * r0 * math.sin(a1),
            1.5 * r0, 1.5 * r0, cx + 1.5 * r0 * math.cos(a0), cy + 1.5 * r0 * math.sin(a0))
        f.add('<path d="%s" fill="#1A202C"/>' % p)
    f.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#1A202C"/>' % (cx, cy, r0))

# ---------------- Figure 53.1: handling and storing a source
f = Fig(900, 420)
# hand + long tongs holding source
f.add('<rect x="60" y="150" width="70" height="44" rx="18" fill="#F6AD55"/>')
lab(f, 95, 230, "gloved hand,", NAVY, size=15); lab(f, 95, 250, "arm extended", NAVY, size=15)
C.L(f, 130, 162, 360, 150, "#718096", 6); C.L(f, 130, 182, 360, 160, "#718096", 6)
f.add('<rect x="360" y="142" width="22" height="26" rx="3" fill="#4A5568"/>')
lab(f, 250, 132, "long-handled tongs", NAVY, size=15)
lab(f, 371, 205, "source, never", NAVY, size=15); lab(f, 371, 225, "pointed at people", NAVY, size=15)
for k in (-1, 0, 1):
    C.L(f, 386, 155 + 6 * k, 440, 155 + 26 * k, RED, 2, "5,5")
# storage box
f.add('<rect x="560" y="110" width="260" height="190" rx="6" fill="#4A5568"/>')
f.add('<rect x="578" y="128" width="224" height="154" rx="4" fill="#E2E8F0"/>')
f.add('<rect x="660" y="196" width="60" height="40" rx="4" fill="#718096"/>')
trefoil(f, 690, 72, 26)
lab(f, 690, 330, "lead-lined box, labelled with the", NAVY, size=15); lab(f, 690, 350, "radiation hazard symbol, locked away", NAVY, size=15)
lab(f, 745, 72, "hazard symbol", NAVY, "start", 15)
lab(f, 450, 400, "Short handling time, large distance, shielding when stored", GREY, size=15)
f.save(os.path.join(OUT, "fig53-1-handling-storage.png"))

# ---------------- Figure 53.2: count rate against distance (gamma, inverse square)
f = Fig(900, 440)
ax = Axes(f, (190, 50, 530, 320), (0, 60), (0, 1700))
ax.grid([10, 20, 30, 40, 50, 60], [200, 400, 600, 800, 1000, 1200, 1400, 1600])
ax.func(lambda d: 1600 * (10.0 / d) ** 2 if d >= 9.7 else float("nan"), RED, 4, xr=(9.7, 60))
for d in (10, 20, 40):
    c = 1600 * (10.0 / d) ** 2
    ax.dot(d, c, NAVY, 6)
    ax.label(d, c, "%d cm: %d counts/min" % (d, c), dx=12, dy=-10, color=NAVY, size=15, anchor="start")
ax.axes([0, 10, 20, 30, 40, 50, 60], [0, 400, 800, 1200, 1600], "distance / cm", "count rate / counts per min", origin=False)
f.text(470, 425, "gamma from a small source: doubling the distance cuts the count rate to a quarter", 15, GREY)
f.save(os.path.join(OUT, "fig53-2-distance.png"))
print("saved")
