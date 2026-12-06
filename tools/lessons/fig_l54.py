"""Figures for Lesson 54 (The Earth). Run: python3 fig_l54.py
Moon appearance: lit fraction of the disc seen from Earth bounded by the limb and the terminator x = +/-R cos(theta) sqrt(1 - y^2/R^2),
theta measured anticlockwise from the Sun direction (theta = 0 new moon, 180 full moon), viewed from the northern hemisphere."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(54))
SUN = "#F6AD55"; NIGHT = "#2D3748"

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def half_lit(f, cx, cy, R, sun_dir, day=BLUE, night=NIGHT):
    """Disc lit on the side facing sun_dir (radians, screen angle)."""
    f.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (cx, cy, R, night))
    a0, a1 = sun_dir - math.pi / 2, sun_dir + math.pi / 2
    pts = [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in np.linspace(a0, a1, 40)]
    f.add('<polygon points="%s" fill="%s"/>' % (" ".join("%.1f,%.1f" % p for p in pts), day))

# ---------------- Figure 54.1: day and night
f = Fig(900, 400)
f.add('<circle cx="-60" cy="200" r="180" fill="%s"/>' % SUN)
lab(f, 40, 380, "Sun (far away)", ORANGE, "start", 15)
for y in (90, 150, 200, 250, 310):
    C.L(f, 140, y, 380, y, ORANGE, 2); C.ahead(f, 388, y, 0, ORANGE, 9)
cx, cy, R = 560, 200, 130
half_lit(f, cx, cy, R, math.pi)
C.L(f, cx - 30, cy - R - 30, cx + 30, cy + R + 30, "#E2E8F0", 3, "8,6")
lab(f, cx - 40, cy - R - 38, "axis (tilted)", GREY, "middle", 14)
f.add('<path d="M%.1f,%.1f A60,18 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="3"/>' % (cx - 60, cy - 70, cx + 60, cy - 70, "#FFFFFF"))
C.ahead(f, cx + 62, cy - 72, math.radians(-25), "#FFFFFF", 10)
lab(f, cx - 70, cy + 10, "DAY", "#FFFFFF", size=20) if False else f.text(cx - 70, cy + 10, "DAY", 20, "#FFFFFF", halo=False)
f.text(cx + 70, cy + 10, "NIGHT", 20, "#FFFFFF", halo=False)
lab(f, 790, 160, "The Earth spins once", NAVY, "middle", 15); lab(f, 790, 180, "in about 24 hours.", NAVY, "middle", 15)
lab(f, 790, 230, "The half facing the Sun", NAVY, "middle", 15); lab(f, 790, 250, "has day; the other", NAVY, "middle", 15); lab(f, 790, 270, "half has night.", NAVY, "middle", 15)
f.save(os.path.join(OUT, "fig54-1-day-night.png"))

# ---------------- Figure 54.2: seasons (orbit seen at an angle)
f = Fig(960, 440)
sx, sy = 480, 210
f.add('<ellipse cx="%d" cy="%d" rx="330" ry="110" fill="none" stroke="#CBD5E0" stroke-width="2" stroke-dasharray="7,6"/>' % (sx, sy))
f.add('<circle cx="%d" cy="%d" r="48" fill="%s"/>' % (sx, sy, SUN)); lab(f, sx, sy + 6, "Sun", "#FFFFFF", size=16) if False else f.text(sx, sy + 6, "Sun", 16, "#FFFFFF", halo=False)
tilt = math.radians(23.4)
for (ex, label, sub) in ((150, "June", "northern hemisphere tilted towards the Sun:"), (810, "December", "northern hemisphere tilted away from the Sun:")):
    sun_dir = 0.0 if ex < sx else math.pi
    half_lit(f, ex, sy, 50, sun_dir)
    dx, dy = 80 * math.sin(tilt), 80 * math.cos(tilt)
    C.L(f, ex - dx, sy + dy, ex + dx, sy - dy, NAVY, 2.5)
    lab(f, ex + dx + 4, sy - dy - 6, "N", NAVY, "start", 15)
    # equator perpendicular to the axis
    ux, uy = math.cos(tilt), math.sin(tilt)
    C.L(f, ex - 50 * ux, sy - 50 * uy, ex + 50 * ux, sy + 50 * uy, "#FFFFFF", 1.5, "4,4")
    lab(f, ex, 330, label, NAVY, size=18)
lab(f, 150, 356, "summer in the north,", NAVY, size=15); lab(f, 150, 376, "winter in the south", NAVY, size=15)
lab(f, 810, 356, "winter in the north,", NAVY, size=15); lab(f, 810, 376, "summer in the south", NAVY, size=15)
lab(f, 480, 425, "The axis points the same way in space all year; one orbit takes about 365 days.", GREY, size=15)
lab(f, 480, 70, "Earth's orbit", GREY, size=15)
f.save(os.path.join(OUT, "fig54-2-seasons.png"))

# ---------------- Figure 54.3: phases of the Moon
f = Fig(960, 690)
ecx, ecy = 400, 320
for y in range(80, 600, 70):
    C.L(f, 900, y, 860, y, ORANGE, 2); C.ahead(f, 852, y, math.pi, ORANGE, 9)
lab(f, 900, 40, "sunlight", ORANGE, "end", 15)
half_lit(f, ecx, ecy, 36, 0.0)
lab(f, ecx, ecy + 60, "Earth", NAVY, size=15)
f.add('<circle cx="%d" cy="%d" r="170" fill="none" stroke="#CBD5E0" stroke-width="2" stroke-dasharray="6,6"/>' % (ecx, ecy))
names = {0: "new", 45: "waxing crescent", 90: "first quarter", 135: "waxing gibbous", 180: "full", 225: "waning gibbous", 270: "third quarter", 315: "waning crescent"}
for th in range(0, 360, 45):
    t = math.radians(th)
    mx, my = ecx + 170 * math.cos(t), ecy - 170 * math.sin(t)
    half_lit(f, mx, my, 18, 0.0, "#F7FAFC", NIGHT)
    f.add('<circle cx="%.1f" cy="%.1f" r="18" fill="none" stroke="#A0AEC0" stroke-width="1"/>' % (mx, my))
    # appearance from Earth
    ax_, ay_ = ecx + 275 * math.cos(t), ecy - 255 * math.sin(t)
    R = 24
    f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s"/>' % (ax_, ay_, R, NIGHT))
    ys = np.linspace(-R, R, 61)
    s = np.sqrt(np.clip(1 - (ys / R) ** 2, 0, 1))
    if 0 < th < 180:
        limb = [(ax_ + R * q, ay_ + y) for y, q in zip(ys, s)]
        term = [(ax_ + R * math.cos(t) * q, ay_ + y) for y, q in zip(ys, s)][::-1]
    elif th > 180:
        limb = [(ax_ - R * q, ay_ + y) for y, q in zip(ys, s)]
        term = [(ax_ - R * math.cos(t) * q, ay_ + y) for y, q in zip(ys, s)][::-1]
    elif th == 180:
        limb = [(ax_ + R * math.cos(a), ay_ + R * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)]; term = []
    else:
        limb, term = [], []
    if limb:
        f.add('<polygon points="%s" fill="#F7FAFC"/>' % " ".join("%.1f,%.1f" % p for p in limb + term))
    f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="none" stroke="#A0AEC0" stroke-width="1.2"/>' % (ax_, ay_, R))
    ly = ay_ + (42 if math.sin(t) <= 0.01 else -34)
    lab(f, ax_, ly, names[th], NAVY, size=14)
f.add('<path d="M%.1f,%.1f A190,190 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="2.5"/>' % (ecx + 190 * math.cos(math.radians(20)), ecy - 190 * math.sin(math.radians(20)), ecx + 190 * math.cos(math.radians(60)), ecy - 190 * math.sin(math.radians(60)), NAVY))
C.ahead(f, ecx + 190 * math.cos(math.radians(60)), ecy - 190 * math.sin(math.radians(60)), math.radians(-150), NAVY, 10)
lab(f, 120, 672, "Inner ring: the Moon in its orbit, always half lit by the Sun. Outer ring: how it looks from Earth.", GREY, "start", 14)
f.save(os.path.join(OUT, "fig54-3-moon-phases.png"))
print("saved")
