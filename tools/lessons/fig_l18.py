"""Figures for Lesson 18 (Specific Heat Capacity). Run: python3 fig_l18.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(18))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

# ---------------- Figure 18.1: temperature rise of 1 kg of water, aluminium and copper against energy supplied (dT = E/(m c))
f = Fig(820, 520)
ax = Axes(f, (110, 60, 620, 380), (0, 40), (0, 100))
ax.grid(range(10, 41, 10), range(20, 101, 20))
ax.axes(xticks=range(0, 41, 10), yticks=range(0, 101, 20), xlabel="", ylabel="", size=17)
f.text(ax.X(40) + 10, ax.Y(0) + 50, "energy supplied / kJ", 18, NAVY, "end")
f.text(ax.X(0) + 12, 38, "temperature rise / °C", 18, NAVY, "start")
for c, name, col in [(390, "copper (c = 390)", RED), (900, "aluminium (c = 900)", BLUE), (4200, "water (c = 4200)", GREEN)]:
    ax.func(lambda E, c=c: E * 1000 / (1.0 * c), col, 4, xr=(0, 40))
Ecu = 100 * 390 / 1000
ax.label(28, 86, "copper (c = 390)", 0, 0, RED, 18, "end")
ax.label(40, 40000 / 900, "aluminium (c = 900)", -6, -14, BLUE, 18, "end")
ax.label(40, 40000 / 4200, "water (c = 4200)", -6, -14, GREEN, 18, "end")
f.text(730, 38, "mass of each = 1.0 kg; c in J/(kg °C)", 16, GREY, "end")
f.save(os.path.join(OUT, "fig18-1-temperature-rise-graph.png"))

# ---------------- Figure 18.2: apparatus to measure the specific heat capacity of a solid block (and of a liquid)
f = Fig(860, 520)
def apparatus(cx, title, liquid):
    base = 430
    # insulation
    f.add('<rect x="%d" y="%d" width="220" height="230" rx="6" fill="#F6E7C1" stroke="%s" stroke-width="2"/>' % (cx - 110, base - 230, GREY))
    if liquid:
        f.add('<rect x="%d" y="%d" width="160" height="190" fill="none" stroke="%s" stroke-width="3"/>' % (cx - 80, base - 200, NAVY))
        f.add('<rect x="%d" y="%d" width="157" height="150" fill="%s" fill-opacity="0.35"/>' % (cx - 78, base - 162, BLUE))
    else:
        f.add('<rect x="%d" y="%d" width="160" height="190" fill="#B8C2CC" stroke="%s" stroke-width="3"/>' % (cx - 80, base - 200, NAVY))
    # heater
    f.add('<rect x="%d" y="%d" width="22" height="200" rx="4" fill="%s"/>' % (cx - 45, base - 170 - 70, RED))
    # thermometer
    f.add('<rect x="%d" y="%d" width="10" height="220" rx="5" fill="#ffffff" stroke="%s" stroke-width="2"/>' % (cx + 35, base - 160 - 100, NAVY))
    f.add('<circle cx="%d" cy="%d" r="9" fill="%s"/>' % (cx + 40, base - 40, RED))
    f.add('<rect x="%d" y="%d" width="4" height="90" fill="%s"/>' % (cx + 38, base - 125, RED))
    f.text(cx - 52, base - 238, "heater", 17, RED, "end")
    f.text(cx + 40, base - 268, "thermometer", 17, NAVY)
    f.text(cx, base + 30, "insulation", 17, GREY)
    f.text(cx, 40, title, 20, NAVY)
    if liquid:
        f.text(cx + 118, base - 110, "stirrer", 15, GREY, "start")
        line(f, cx + 10, base - 230, cx + 10, base - 30, GREY, 3)
        line(f, cx - 5, base - 30, cx + 25, base - 30, GREY, 3)
        line(f, cx + 114, base - 115, cx + 14, base - 115, GREY, 1.5)
    # joulemeter
    f.add('<rect x="%d" y="70" width="150" height="56" rx="6" fill="#ffffff" stroke="%s" stroke-width="2.5"/>' % (cx - 170, NAVY))
    f.text(cx - 95, 97, "joulemeter", 17, NAVY)
    f.text(cx - 95, 118, "(measures ΔE)", 15, GREY)
    line(f, cx - 95, 126, cx - 95, 160, NAVY, 2)
    line(f, cx - 95, 160, cx - 34, 160, NAVY, 2)
    line(f, cx - 34, 160, cx - 34, 190, NAVY, 2)
apparatus(230, "(a) solid: aluminium block", False)
apparatus(640, "(b) liquid: water in a beaker", True)
f.text(430, 500, "Measure m with a balance; record θ before and after heating; c = ΔE ÷ (mΔθ)", 17, GREY)
f.save(os.path.join(OUT, "fig18-2-measuring-shc.png"))
