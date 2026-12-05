"""Figures for Lesson 2 (Motion). Run: python3 fig_l02.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(2))

# ---------------- Figure 2.1: four distance-time graph shapes
f = Fig(820, 640)
panels = [("at rest", lambda t: 3.0 + 0 * t, BLUE),
          ("constant speed", lambda t: 0.8 * t, GREEN),
          ("accelerating", lambda t: 0.08 * t * t, ORANGE),
          ("decelerating", lambda t: 1.6 * t - 0.08 * t * t, RED)]
for k, (name, fn, col) in enumerate(panels):
    cx, cy = 90 + (k % 2) * 400, 60 + (k // 2) * 300
    ax = Axes(f, (cx, cy, 270, 190), (0, 10), (0, 9))
    ax.axes(xlabel="time", ylabel="distance", size=16)
    ax.func(fn, col, 4, xr=(0, 10))
    f.text(cx + 135, cy + 240, name, 22, col)
f.save(os.path.join(OUT, "fig2-1-distance-time-shapes.png"))

# ---------------- Figure 2.2: speed-time graph of a journey, area = distance
f = Fig(820, 520)
ax = Axes(f, (100, 60, 620, 360), (0, 16), (0, 15))
ax.grid(range(0, 17, 1), range(0, 16, 1))
ax.axes(xticks=range(0, 17, 2), yticks=range(0, 16, 3), xlabel="t / s", ylabel="speed / (m/s)", size=16)
ts = [0, 4, 10, 15]; vs = [0, 12, 12, 0]
ax.shade(np.array([0, 4, 10, 15]), np.array([0, 0, 0, 0]), np.array(vs), BLUE, 0.15)
ax.curve(ts, vs, NAVY, 4)
for x in (4, 10):
    ax.line(x, 0, x, 12, GREY, 1.5, "6,5")
ax.label(2.4, 3.5, "A", size=22, color=BLUE)
ax.label(7, 6, "B", size=22, color=BLUE)
ax.label(11.6, 3.5, "C", size=22, color=BLUE)
ax.label(2.0, 13.2, "accelerating", size=17, color=ORANGE)
ax.label(7, 13.2, "constant speed", size=17, color=GREEN)
ax.label(13.2, 13.2, "decelerating", size=17, color=RED)
f.text(410, 505, "area under the graph = distance travelled", 20, BLUE)
f.save(os.path.join(OUT, "fig2-2-speed-time-area.png"))

# ---------------- Figure 2.3: falling with and without air resistance
f = Fig(820, 520)
g, vt = 9.8, 55.0
tau = vt / g
ax = Axes(f, (100, 70, 620, 350), (0, 30), (0, 70))
ax.grid(range(0, 31, 5), range(0, 71, 10))
ax.axes(xticks=range(0, 31, 5), yticks=range(0, 71, 10), xlabel="t / s", ylabel="speed / (m/s)", size=16)
ax.func(lambda t: g * t, RED, 3.5, dash="10,7", xr=(0, 70 / g))
ax.func(lambda t: vt * (1 - math.exp(-t / tau)), BLUE, 4, xr=(0, 30))
ax.line(0, vt, 30, vt, GREEN, 2, "4,5")
ax.label(29.5, vt + 4.5, "terminal velocity", size=17, color=GREEN, anchor="end")
ax.label(7.6, 66, "no air resistance:", size=17, color=RED, anchor="start")
ax.label(7.6, 60, "gradient 9.8 m/s² all the way", size=17, color=RED, anchor="start")
ax.label(17, 38, "with air resistance:", size=17, color=BLUE, anchor="start")
ax.label(17, 32, "gradient falls to zero", size=17, color=BLUE, anchor="start")
f.save(os.path.join(OUT, "fig2-3-falling-terminal-velocity.png"))
print("tau", tau)
