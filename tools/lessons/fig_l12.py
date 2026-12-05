"""Figures for Lesson 12 (Power). Run: python3 fig_l12.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(12))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 12.1: two athletes pull identical blocks 20 m with 500 N
f = Fig(840, 420)
for k, (name, t, col) in enumerate((("Athlete A", 20, BLUE), ("Athlete B", 15, GREEN))):
    y = 150 + k * 170
    line(f, 40, y, 800, y, NAVY, 3)
    f.add('<rect x="60" y="%d" width="70" height="44" fill="%s"/>' % (y - 44, GREY))
    f.add('<circle cx="250" cy="%d" r="14" fill="%s"/>' % (y - 82, col))
    line(f, 250, y - 68, 250, y - 30, col, 6); line(f, 250, y - 30, 236, y, col, 6); line(f, 250, y - 30, 266, y, col, 6)
    line(f, 130, y - 22, 248, y - 55, NAVY, 2.5)
    arrow(f, 290, y - 55, 380, y - 55, RED, 5, 18)
    f.text(395, y - 48, "F = 500 N", 19, RED, "start")
    arrow(f, 60, y + 24, 760, y + 24, BLUE, 3, 14)
    f.text(560, y + 50, "d = 20 m", 18, BLUE)
    f.text(60, y - 110, name, 21, col, "start")
    f.text(780, y - 48, "time = %d s" % t, 20, NAVY, "end")
f.text(420, 410, "same work (10 000 J); B does it in less time, so B has the greater power", 18, NAVY)
f.save(os.path.join(OUT, "fig12-1-athletes-power.png"))

# ---------------- Figure 12.2: energy transferred against time for two kettles (gradient = power)
f = Fig(820, 500)
ax = Axes(f, (110, 70, 600, 340), (0, 120), (0, 300))
ax.grid(range(0, 121, 20), range(0, 301, 50))
ax.axes(xticks=range(0, 121, 20), yticks=range(0, 301, 50), xlabel="t / s", ylabel="energy transferred / kJ", size=16)
ax.func(lambda t: 2.4 * t, RED, 4)          # 2400 W kettle, in kJ
ax.func(lambda t: 1.2 * t, BLUE, 4)         # 1200 W kettle
ax.label(118, 288, "2.4 kW kettle", dx=-4, size=18, color=RED, anchor="end")
ax.label(58, 35, "1.2 kW kettle", size=18, color=BLUE, anchor="start")
ax.line(100, 0, 100, 240, GREY, 2, "6,5"); ax.line(0, 240, 100, 240, GREY, 2, "6,5")
ax.dot(100, 240, RED); ax.dot(100, 120, BLUE)
f.text(410, 488, "gradient = energy ÷ time = power: the steeper line is the more powerful kettle", 17, NAVY)
f.save(os.path.join(OUT, "fig12-2-energy-time-graph.png"))
