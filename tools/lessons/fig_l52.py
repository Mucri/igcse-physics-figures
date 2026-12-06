"""Figures for Lesson 52 (Half-life). Run: python3 fig_l52.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(52))

def construct(ax, t, y, col=ORANGE):
    ax.line(0, y, t, y, col, 2, "7,5"); ax.line(t, y, t, 0, col, 2, "7,5"); ax.dot(t, y, col, 6)

# ---------------- Figure 52.1: decay curve of cobalt-60
f = Fig(900, 460)
T = 5.27
ax = Axes(f, (120, 50, 600, 330), (0, 22), (0, 100))
ax.grid([2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], [10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
for k, y in ((1, 50), (2, 25), (3, 12.5)):
    construct(ax, k * T, y)
ax.func(lambda t: 100 * 0.5 ** (t / T), RED, 4, xr=(0, 22))
ax.axes([0, 5, 10, 15, 20], [0, 25, 50, 75, 100], "time / years", "% of cobalt-60 nuclei left", origin=False)
for k, y, s in ((1, 50, "after 1 half-life: 50%"), (2, 25, "after 2: 25%"), (3, 12.5, "after 3: 12.5%")):
    ax.label(k * T, y, s, dx=12, dy=-10, color=NAVY, size=15, anchor="start")
f.text(450, 445, "half-life of cobalt-60 = 5.27 years; three half-lives take 15.8 years", 15, GREY)
f.save(os.path.join(OUT, "fig52-1-cobalt-decay-curve.png"))

# ---------------- Figure 52.2: count rate against time for worked example 2 (half-life 8 days)
f = Fig(900, 460)
ax = Axes(f, (190, 50, 560, 330), (0, 40), (0, 16000))
ax.grid([5, 10, 15, 20, 25, 30, 35, 40], [2000, 4000, 6000, 8000, 10000, 12000, 14000, 16000])
construct(ax, 8, 8000, ORANGE); construct(ax, 16, 4000, GREEN)
ax.func(lambda t: 16000 * 0.5 ** (t / 8), BLUE, 4, xr=(0, 40))
ax.axes([0, 10, 20, 30, 40], [0, 4000, 8000, 12000, 16000], "time / days", "count rate / counts per minute", origin=False)
ax.label(8, 8000, "8000 at 8 days", dx=12, dy=-10, color=ORANGE, size=15, anchor="start")
ax.label(16, 4000, "4000 at 16 days", dx=12, dy=-10, color=GREEN, size=15, anchor="start")
f.save(os.path.join(OUT, "fig52-2-count-rate-curve.png"))

# ---------------- Figure 52.3: measured count rate including background (Supplement)
f = Fig(900, 460)
B = 20.0
ax = Axes(f, (210, 50, 540, 330), (0, 20), (0, 450))
ax.grid([2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [50, 100, 150, 200, 250, 300, 350, 400, 450])
ax.line(0, B, 20, B, GREY, 2.5, "9,6")
ax.label(11, B, "background = 20 counts/min", dx=0, dy=-10, color=GREY, size=15, anchor="middle")
construct(ax, 4, 220, GREEN)
ax.func(lambda t: B + 400 * 0.5 ** (t / 4), RED, 4, xr=(0, 20))
for t in (0, 4, 8, 12, 16):
    ax.dot(t, B + 400 * 0.5 ** (t / 4), NAVY, 6)
ax.axes([0, 4, 8, 12, 16, 20], [0, 100, 200, 300, 400], "time / min", "measured count rate / counts per min", origin=False)
ax.label(0, 420, "420 measured = 400 from source + 20 background", dx=14, dy=-2, color=NAVY, size=15, anchor="start")
ax.label(4, 220, "220 = 200 + 20: half-life 4.0 min", dx=12, dy=-12, color=GREEN, size=15, anchor="start")
f.save(os.path.join(OUT, "fig52-3-background-not-subtracted.png"))
print("saved")
