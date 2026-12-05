"""Figures for Lesson 11 (Energy Resources). Run: python3 fig_l11.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(11))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def box(f, x, y, w, h, col, lines, size=19):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (x, y, w, h, col, col))
    for k, t in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + 7 + (k - (len(lines) - 1) / 2) * 24, t, size, NAVY)

# ---------------- Figure 11.1: a thermal power station
f = Fig(840, 400)
W, H, y = 170, 110, 120
xs = [20, 230, 440, 650]
box(f, xs[0], y, W, H, RED, ["boiler", "fuel burns or", "reactor heats water"], 17)
box(f, xs[1], y, W, H, BLUE, ["high-pressure", "steam"], 18)
box(f, xs[2], y, W, H, GREEN, ["turbine", "spins"], 18)
box(f, xs[3], y, W, H, ORANGE, ["generator", "electricity", "to the grid"], 17)
for k in range(3):
    arrow(f, xs[k] + W, y + H / 2, xs[k + 1] - 4, y + H / 2, NAVY, 4)
stores = ["chemical or nuclear", "internal (thermal)", "kinetic", "electrical work"]
for k, s in enumerate(stores):
    f.text(xs[k] + W / 2, y + H + 40, s, 17, GREY)
f.text(420, 60, "fossil fuel, biofuel, nuclear and geothermal stations all work this way", 19, NAVY)
f.add('<rect x="410" y="290" width="230" height="60" rx="10" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="2" stroke-dasharray="7,5"/>' % (BLUE, BLUE))
f.text(525, 326, "condenser: steam → water", 15, BLUE)
arrow(f, 525, y + H + 52, 525, 288, BLUE, 2.5, 12)
arrow(f, 410, 320, 105, 320, BLUE, 2.5, 12); line(f, 105, 320, 105, y + H + 50, BLUE, 2.5)
f.text(270, 344, "water returns to the boiler", 16, BLUE)
f.save(os.path.join(OUT, "fig11-1-thermal-power-station.png"))

# ---------------- Figure 11.2: a hydroelectric dam
f = Fig(820, 440)
# reservoir
f.add('<polygon points="20,140 330,140 330,380 20,380" fill="%s" fill-opacity="0.3"/>' % BLUE)
f.add('<polygon points="330,90 400,90 440,380 330,380" fill="%s" fill-opacity="0.6"/>' % GREY)   # dam wall
# river below
f.add('<polygon points="440,330 800,330 800,380 440,380" fill="%s" fill-opacity="0.3"/>' % BLUE)
line(f, 20, 380, 800, 380, NAVY, 3)
# pipe (penstock) through the dam
f.add('<path d="M300,300 L470,355" stroke="%s" stroke-width="16" fill="none" stroke-linecap="round"/>' % NAVY)
f.add('<circle cx="490" cy="355" r="22" fill="%s"/>' % GREEN)
f.text(490, 410, "turbine + generator", 18, GREEN)
arrow(f, 520, 355, 600, 355, BLUE, 4)
f.text(170, 120, "reservoir: water stored high up", 18, BLUE)
f.text(170, 170, "gravitational potential store", 18, NAVY)
# height marker
line(f, 760, 140, 760, 330, ORANGE, 2.5)
for yy in (140, 330):
    line(f, 750, yy, 770, yy, ORANGE, 2.5)
f.text(750, 240, "height", 18, ORANGE, "end")
f.text(750, 262, "difference", 18, ORANGE, "end")
line(f, 330, 140, 760, 140, ORANGE, 1.5, "6,5")
f.text(420, 40, "falling water turns the turbine: GPE → kinetic → electrical", 19, NAVY)
f.save(os.path.join(OUT, "fig11-2-hydroelectric-dam.png"))

# ---------------- Figure 11.3: where energy resources get their energy from
f = Fig(840, 420)
box(f, 300, 20, 240, 70, ORANGE, ["the Sun", "(nuclear fusion)"], 19)
sun_res = [("fossil fuels", "ancient plants"), ("biofuels", "plants today"), ("wind", "Sun heats air"), ("waves", "made by wind"), ("solar", "light, infrared"), ("hydro", "rain cycle")]
for k, (a, b) in enumerate(sun_res):
    x = 20 + k * 137
    box(f, x, 160, 125, 76, ORANGE, [a, b], 14)
    arrow(f, 420, 92, x + 62, 156, ORANGE, 2.5, 12)
others = [("nuclear fuel", "energy in nuclei"), ("geothermal", "hot rocks inside Earth"), ("tidal", "Moon's gravity")]
for k, (a, b) in enumerate(others):
    x = 110 + k * 220
    box(f, x, 300, 190, 76, GREY, [a, b], 16)
f.text(420, 280, "not from the Sun:", 19, GREY)
f.save(os.path.join(OUT, "fig11-3-energy-from-the-sun.png"))
