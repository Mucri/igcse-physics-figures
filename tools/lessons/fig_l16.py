"""Figures for Lesson 16 (Gases and the Absolute Scale of Temperature). Run: python3 fig_l16.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(16))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

# ---------------- Figure 16.1: pressure against temperature at constant volume
f = Fig(880, 460)
ax = Axes(f, (110, 70, 680, 310), (-300, 130), (0, 160))
ax.grid(range(-300, 131, 50), range(0, 161, 20))
ax.axes(xticks=[-273, -200, -100, 0, 100], yticks=[0, 40, 80, 120, 160], xlabel="θ / °C", ylabel="p / kPa", origin=False)
p = lambda t: 100 * (t + 273) / 273
ax.func(p, BLUE, 3.5, xr=(0, 120))
ax.func(p, BLUE, 2.5, dash="9,7", xr=(-273, 0))
for t in range(0, 101, 20):
    ax.dot(t, p(t), RED, 6)
ax.dot(-273, 0, ORANGE, 8)
ax.label(-232, 0, "← absolute zero, −273 °C", dx=0, dy=-6, color=ORANGE, size=18, anchor="start")
ax.label(-150, p(-150), "extrapolated (dashed)", dx=-6, dy=-22, color=BLUE, size=18, anchor="end")
ax.label(50, p(50), "measured", dx=0, dy=40, color=RED, size=18, anchor="middle")
f.text(450, 34, "fixed mass of gas at constant volume", 20, NAVY)
f.save(os.path.join(OUT, "fig16-1-pressure-temperature.png"))

# ---------------- Figure 16.2: p against V and p against 1/V at constant temperature
f = Fig(970, 490)
k = 4000.0  # kPa cm^3
a1 = Axes(f, (90, 80, 330, 290), (0, 70), (0, 450))
a1.grid(range(0, 71, 10), range(0, 451, 50))
a1.axes(xticks=[10, 20, 30, 40, 50, 60], yticks=[0, 100, 200, 300, 400], xlabel="V / cm³", ylabel="p / kPa", origin=False)
a1.func(lambda V: k / V, BLUE, 3.5, xr=(9.0, 66))
for V in (10, 20, 40, 50):
    a1.dot(V, k / V, RED, 6)
a1.label(35, 400, "p × V = 4000 for every point", color=NAVY, size=17)
f.text(255, 438, "(a) p against V: a curve", 19, NAVY)
a2 = Axes(f, (540, 80, 290, 290), (0, 0.12), (0, 450))
a2.grid([0.02 * i for i in range(7)], range(0, 451, 50))
a2.axes(xticks=[0.02, 0.04, 0.06, 0.08, 0.10], yticks=[0, 100, 200, 300, 400], xlabel="1/V / cm⁻³", ylabel="p / kPa", origin=False)
a2.func(lambda x: k * x, BLUE, 3.5, xr=(0, 0.11))
for V in (10, 20, 40, 50):
    a2.dot(1 / V, k / V, RED, 6)
f.text(710, 438, "(b) p against 1/V: straight line", 19, NAVY)
f.text(710, 464, "through the origin", 19, NAVY)
f.save(os.path.join(OUT, "fig16-2-pressure-volume.png"))

# ---------------- Figure 16.3: Celsius and kelvin scales side by side
f = Fig(760, 500)
top, bot = 70, 440
def Y(T):  # T in K, 0..400
    return bot - T / 400 * (bot - top)
for x in (250, 510):
    f.add('<rect x="%d" y="%d" width="26" height="%d" rx="13" fill="#ffffff" stroke="%s" stroke-width="3"/>' % (x - 13, top - 10, bot - top + 20, NAVY))
f.text(250, 40, "Celsius, θ / °C", 21, NAVY); f.text(510, 40, "kelvin, T / K", 21, NAVY)
marks = [(0, "absolute zero", RED), (273, "ice melts", BLUE), (293, "room", GREEN), (373, "water boils", ORANGE)]
for T, name, c in marks:
    y = Y(T)
    line(f, 237, y, 523, y, c, 2, "7,6")
    f.text(225, y + 6, ("%d" % (T - 273)).replace("-", "−"), 19, c, "end")
    f.text(535, y + 6, "%d" % T, 19, c, "start")
    f.text(380, y + 24 if T == 273 else y - 8, name, 18, c)
f.text(380, 478, "T (in K) = θ (in °C) + 273", 21, NAVY)
f.save(os.path.join(OUT, "fig16-3-temperature-scales.png"))
