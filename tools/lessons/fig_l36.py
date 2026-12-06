"""Figures for Lesson 36 (Electrical energy and power). Run: python3 fig_l36.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(36))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=14):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def box(f, x, y, w, h, t1, t2, col):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="2.5"/>' % (x, y, w, h, col, col))
    f.text(x + w / 2, y + h / 2 + (-4 if t2 else 6), t1, 17, NAVY, halo=False)
    if t2: f.text(x + w / 2, y + h / 2 + 18, t2, 14, NAVY, halo=False, bold=False)

# ---------------- Figure 36.1: energy path from source to surroundings
f = Fig(940, 360)
box(f, 20, 120, 200, 90, "source", "cell or mains supply", BLUE)
box(f, 370, 120, 200, 90, "components", "lamp, heater, motor", ORANGE)
box(f, 720, 120, 200, 90, "surroundings", "light, thermal, sound", RED)
for xa in (220, 570):
    line(f, xa + 8, 165, xa + 142, 165, NAVY, 5); head(f, xa + 146, 165, 0, NAVY, 18)
f.text(295, 145, "electrical", 15, NAVY); f.text(295, 195, "work done", 15, NAVY)
f.text(645, 145, "energy", 15, NAVY); f.text(645, 195, "transferred", 15, NAVY)
f.text(470, 60, "The current carries energy from the source to the components;", 17, NAVY)
f.text(470, 85, "the components transfer it to the surroundings.", 17, NAVY)
f.text(470, 290, "Power P = IV is the rate of this energy transfer (joules per second).", 17, RED)
f.save(os.path.join(OUT, "fig36-1-energy-transfer.png"))

# ---------------- Figure 36.2: unit conversions for kilowatt-hours
f = Fig(940, 400)
box(f, 40, 60, 220, 80, "power in W", "", BLUE)
box(f, 360, 60, 220, 80, "power in kW", "", BLUE)
box(f, 40, 220, 220, 80, "time in s or min", "", GREEN)
box(f, 360, 220, 220, 80, "time in h", "", GREEN)
box(f, 680, 140, 220, 80, "energy in kWh", "", ORANGE)
for (y, lab) in ((100, "÷ 1000"), (260, "÷ 3600 (s) or ÷ 60 (min)")):
    line(f, 268, y, 346, y, NAVY, 4); head(f, 352, y, 0, NAVY, 16)
    f.text(310, y - 14, lab if y == 100 else "", 15, NAVY)
f.text(310, 330, "÷ 3600 (from s)", 15, NAVY)
f.text(310, 352, "÷ 60 (from min)", 15, NAVY)
line(f, 580, 100, 672, 165, NAVY, 3); head(f, 676, 168, math.atan2(68, 96), NAVY, 14)
line(f, 580, 260, 672, 200, NAVY, 3); head(f, 676, 197, math.atan2(-63, 96), NAVY, 14)
f.text(790, 255, "E = P × t", 18, RED)
f.text(790, 290, "1 kWh = 3.6 × 10⁶ J", 16, NAVY)
f.text(790, 315, "cost = kWh × price per kWh", 16, NAVY)
f.save(os.path.join(OUT, "fig36-2-kwh-conversions.png"))

# ---------------- Figure 36.3: typical power ratings (bar chart)
f = Fig(900, 430)
data = [("LED lamp", 0.010), ("laptop", 0.060), ("TV", 0.100), ("fridge", 0.150), ("microwave", 0.80), ("iron", 1.20), ("kettle", 2.20), ("shower", 8.5)]
import math as m
ax = Axes(f, (190, 40, 640, 330), (0, 9.5), (0, len(data)))
for k, (n, p) in enumerate(data):
    y0 = ax.Y(len(data) - k - 0.15); y1 = ax.Y(len(data) - k - 0.85)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (ax.X(0), y0, max(2, ax.X(p) - ax.X(0)), y1 - y0, ORANGE))
    f.text(ax.X(0) - 10, (y0 + y1) / 2 + 6, n, 16, NAVY, "end")
    f.text(ax.X(p) + 8, (y0 + y1) / 2 + 6, ("%g kW" % p), 15, NAVY, "start")
line(f, ax.X(0), ax.Y(0), ax.X(0), ax.Y(len(data)), NAVY, 2.5)
line(f, ax.X(0), ax.Y(0), ax.X(9.5), ax.Y(0), NAVY, 2.5)
for t in range(0, 10, 2):
    line(f, ax.X(t), ax.Y(0), ax.X(t), ax.Y(0) + 6, NAVY, 2)
    f.text(ax.X(t), ax.Y(0) + 26, str(t), 15, "#4A5568", bold=False)
f.text(510, 420, "typical power / kW", 17, NAVY)
f.save(os.path.join(OUT, "fig36-3-power-ratings.png"))
print("saved")
