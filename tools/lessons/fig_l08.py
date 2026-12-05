"""Figures for Lesson 8 (Momentum). Run: python3 fig_l08.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(8))
YELLOW = "#D4A017"

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def ball(f, x, y, r, col, lab):
    f.add('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, col))
    f.text(x, y + 7, lab, 19, "#ffffff", halo=False)

# ---------------- Figure 8.1: a collision before and after (momentum conserved)
f = Fig(820, 460)
f.text(60, 50, "before", 22, NAVY, "start")
ball(f, 200, 130, 44, GREEN, "4 kg"); arrow(f, 250, 130, 370, 130, GREEN, 5, 18); f.text(310, 110, "5 m/s", 20, GREEN)
ball(f, 480, 130, 26, YELLOW, "1 kg"); f.text(480, 190, "at rest", 19, GREY)
f.text(810, 135, "total p = 20 kg m/s", 20, NAVY, "end")
line(f, 40, 230, 780, 230, "#CBD5E0", 2, "8,6")
f.text(60, 290, "after", 22, NAVY, "start")
ball(f, 300, 370, 44, GREEN, "4 kg"); arrow(f, 350, 370, 430, 370, GREEN, 5, 18); f.text(390, 350, "3.5 m/s", 20, GREEN)
ball(f, 520, 370, 26, YELLOW, "1 kg"); arrow(f, 552, 370, 650, 370, YELLOW, 5, 18); f.text(600, 350, "6 m/s", 20, YELLOW)
f.text(810, 435, "total p = 14 + 6 = 20 kg m/s", 20, NAVY, "end")
f.save(os.path.join(OUT, "fig8-1-collision-before-after.png"))

# ---------------- Figure 8.2: same impulse, different stopping times (force-time graphs)
J = 1200 * 15.0          # change in momentum, N s
f = Fig(820, 520)
ax = Axes(f, (110, 70, 620, 360), (0, 0.8), (0, 200))
ax.grid([0.1 * k for k in range(9)], range(0, 201, 20))
ax.axes(xticks=[0.1 * k for k in range(0, 9, 2)], yticks=range(0, 201, 40), xlabel="t / s", ylabel="force / kN", size=16,
        xfmt=lambda t: "%.1f" % t)
for dt, col, lab in ((0.10, RED, "no crumple zone: 0.10 s, 180 kN"), (0.60, GREEN, "crumple zone + airbag: 0.60 s, 30 kN")):
    Fk = J / dt / 1000
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.18" stroke="%s" stroke-width="3"/>'
          % (ax.X(0), ax.Y(Fk), ax.X(dt) - ax.X(0), ax.Y(0) - ax.Y(Fk), col, col))
ax.label(0.13, 185, "no crumple zone: 0.10 s, 180 kN", size=17, color=RED, anchor="start")
ax.label(0.62, 45, "crumple zone + airbag: 0.60 s, 30 kN", size=17, color=GREEN, anchor="end")
f.text(420, 505, "both areas = impulse = 18 000 N s", 20, NAVY)
f.save(os.path.join(OUT, "fig8-2-impulse-stopping-time.png"))
print(J)
