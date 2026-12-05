"""Figures for Lesson 19 (Melting, Boiling and Evaporation). Run: python3 fig_l19.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(19))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 19.1: heating curve of 1.0 kg of ice at -20 C heated at a steady 2.0 kW (computed)
P = 2000.0; m = 1.0
stages = [("ice", 2100 * m * 20, -20, 0), ("melt", 334000 * m, 0, 0), ("water", 4200 * m * 100, 0, 100),
          ("boil", 2260000 * m, 100, 100), ("steam", 2010 * m * 20, 100, 120)]
ts, Ts, t = [0.0], [-20.0], 0.0
bounds = []
for name, E, T0, T1 in stages:
    dt = E / P / 60.0
    bounds.append((name, t, t + dt))
    t += dt; ts.append(t); Ts.append(T1)
f = Fig(860, 520)
ax = Axes(f, (110, 60, 660, 360), (0, 27), (-30, 130))
ax.grid(range(5, 26, 5), [-20, 0, 20, 40, 60, 80, 100, 120])
ax.axes(xticks=range(0, 26, 5), yticks=[-20, 0, 20, 40, 60, 80, 100, 120], xlabel="", ylabel="", size=17, origin=False)
f.text(ax.X(27), ax.Y(-30) + 52, "time / minutes", 18, NAVY, "end")
f.text(ax.X(0) + 12, 38, "temperature / °C", 18, NAVY, "start")
ax.curve(ts, Ts, RED, 4)
b = dict((n, (a, c)) for n, a, c in bounds)
ax.label(8.0, 22, "melting at 0 °C (solid + liquid)", 0, 6, BLUE, 17, "start")
ax.line(7.9, 20, (b["melt"][0] + b["melt"][1]) / 2, 1.5, BLUE, 1.5)
ax.label((b["boil"][0] + b["boil"][1]) / 2, 100, "boiling at 100 °C (liquid + gas)", 0, -14, BLUE, 17, "middle")
ax.label(b["water"][0] + 2.6, 50, "water warms", 0, 0, GREEN, 16, "start")
ax.label(b["ice"][1] + 0.4, -20, "ice warms", 0, 6, GREEN, 16, "start")
ax.label(b["steam"][1] - 0.2, 120, "steam", 0, -12, GREEN, 16, "end")
f.text(440, 506, "1.0 kg of ice at −20 °C heated by a steady 2.0 kW heater", 16, GREY)
f.save(os.path.join(OUT, "fig19-1-heating-curve.png"))

# ---------------- Figure 19.2: cooling curve of stearic acid (melting point 69 C), room at 20 C (Newton cooling, computed)
room, mp = 20.0, 69.0
k1 = math.log((90 - room) / (mp - room)) / 2.0   # liquid reaches 69 C after 2.0 min
t_end_plateau = 8.0
k2 = 0.16
tt = np.linspace(0, 16, 641)
def T(t):
    if t <= 2.0: return room + (90 - room) * math.exp(-k1 * t)
    if t <= t_end_plateau: return mp
    return room + (mp - room) * math.exp(-k2 * (t - t_end_plateau))
f = Fig(840, 500)
ax = Axes(f, (110, 60, 640, 340), (0, 16), (20, 100))
ax.grid(range(2, 17, 2), range(30, 101, 10))
ax.axes(xticks=range(0, 17, 2), yticks=range(20, 101, 10), xlabel="", ylabel="", size=17, origin=False)
f.text(ax.X(16) + 10, ax.Y(20) + 52, "time / minutes", 18, NAVY, "end")
f.text(ax.X(0) + 12, 38, "temperature / °C", 18, NAVY, "start")
ax.curve(tt, [T(x) for x in tt], BLUE, 4)
ax.label(5.6, 69, "solidifying at 69 °C (liquid + solid)", 0, -16, RED, 17)
ax.label(0.5, 86, "liquid cools", 0, 0, GREEN, 16, "start")
ax.label(11.0, 52, "solid cools", 0, 0, GREEN, 16, "start")
f.text(430, 488, "stearic acid cooling in a boiling tube in air at 20 °C", 16, GREY)
f.save(os.path.join(OUT, "fig19-2-cooling-curve.png"))

# ---------------- Figure 19.3: evaporation - the most energetic particles escape from the surface
f = Fig(840, 480)
f.add('<path d="M120,180 L120,420 L620,420 L620,180" fill="none" stroke="%s" stroke-width="4"/>' % NAVY)
f.add('<rect x="122" y="240" width="496" height="178" fill="%s" fill-opacity="0.18"/>' % BLUE)
line(f, 122, 240, 618, 240, BLUE, 2.5)
rng = np.random.default_rng(7)
pts = []
for r in range(5):
    for c in range(14):
        x = 150 + c * 34 + (r % 2) * 14 + rng.uniform(-5, 5)
        y = 262 + r * 34 + rng.uniform(-4, 4)
        if x < 600: pts.append((x, y))
for k, (x, y) in enumerate(pts):
    f.add('<circle cx="%.1f" cy="%.1f" r="10" fill="%s" stroke="%s" stroke-width="1.5"/>' % (x, y, BLUE, NAVY))
    a = rng.uniform(0, 2 * math.pi); L = rng.uniform(8, 20)
    arrow(f, x, y, x + L * math.cos(a), y + L * math.sin(a), GREY, 1.6, 7) if k % 3 == 0 else None
# escaping fast particles
for (x0, y0, x1, y1) in [(250, 250, 300, 130), (470, 250, 430, 110)]:
    f.add('<circle cx="%d" cy="%d" r="10" fill="%s" stroke="%s" stroke-width="1.5"/>' % (x1, y1, RED, NAVY))
    arrow(f, x0, y0 - 4, x1 + (x0 - x1) * 0.13, y1 + (y0 - y1) * 0.13, RED, 3.5, 13)
f.text(370, 60, "fast (more energetic) particles near the surface escape", 18, RED)
f.text(640, 300, "slower particles", 17, NAVY, "start")
f.text(640, 324, "are left behind:", 17, NAVY, "start")
f.text(640, 348, "average kinetic", 17, NAVY, "start")
f.text(640, 372, "energy falls, so", 17, NAVY, "start")
f.text(640, 396, "the liquid cools", 17, NAVY, "start")
arrow(f, 660, 170, 760, 170, ORANGE, 4, 15)
f.text(710, 156, "air flow", 17, ORANGE)
f.text(710, 200, "carries vapour away", 15, ORANGE)
f.save(os.path.join(OUT, "fig19-3-evaporation.png"))
