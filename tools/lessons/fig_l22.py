"""Figures for Lesson 22 (Radiation). Run: python3 fig_l22.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(22))
SILVER = "#CBD5E0"; BLACK = "#1A202C"

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=14):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def wavy(f, x1, y1, x2, y2, c=RED, w=3, amp=7, waves=4):
    """A wavy infrared arrow from (x1,y1) to (x2,y2)."""
    L = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1)
    pts = []
    for s in np.linspace(0, L - 14, 120):
        o = amp * math.sin(2 * math.pi * waves * s / (L - 14))
        pts.append("%.1f,%.1f" % (x1 + s * math.cos(a) - o * math.sin(a), y1 + s * math.sin(a) + o * math.cos(a)))
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (" ".join(pts), c, w))
    head(f, x2, y2, a, c, 16)

# ---------------- Figure 22.1: Leslie's cube emission experiment, top view + relative readings
f = Fig(960, 520)
cx, cy, s = 250, 270, 150          # cube centre and side (top view)
x0, y0 = cx - s / 2, cy - s / 2
f.add('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" fill-opacity="0.25"/>' % (x0, y0, s, s, BLUE))
# four faces drawn as thick edges
faces = [("matt black", BLACK, (x0 + s, y0, x0 + s, y0 + s)),        # right face (towards detector)
         ("shiny black", "#4A5568", (x0, y0, x0 + s, y0)),          # top
         ("matt white", "#E2E8F0", (x0, y0, x0, y0 + s)),           # left
         ("shiny silver", "#A0AEC0", (x0, y0 + s, x0 + s, y0 + s))] # bottom
for name, col, (a, b, c, d) in faces:
    line(f, a, b, c, d, col, 12)
f.add('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="none" stroke="%s" stroke-width="1.5"/>' % (x0 - 6, y0 - 6, s + 12, s + 12, NAVY))
f.text(cx, cy - 6, "hot water", 17, NAVY, halo=False)
f.text(cx, cy + 16, "(same temperature", 15, NAVY, halo=False, bold=False)
f.text(cx, cy + 34, "for every face)", 15, NAVY, halo=False, bold=False)
f.text(x0 + s + 14, y0 - 16, "matt black", 16, NAVY, "start")
f.text(cx, y0 - 22, "shiny black", 16, NAVY)
f.text(x0 - 14, cy + 6, "matt white", 16, NAVY, "end")
f.text(cx, y0 + s + 36, "shiny silver", 16, NAVY)
# detector facing the matt black face
dx = x0 + s + 120
f.add('<rect x="%.1f" y="%.1f" width="70" height="44" rx="6" fill="%s"/>' % (dx, cy - 22, GREY))
f.add('<path d="M%.1f,%.1f l-18,-14 l0,28 z" fill="%s"/>' % (dx, cy, GREY))
f.text(dx + 35, cy + 50, "infrared", 16, NAVY)
f.text(dx + 35, cy + 70, "detector", 16, NAVY)
wavy(f, x0 + s + 12, cy, dx - 20, cy, RED, 3, 6, 3)
f.text((x0 + s + dx) / 2 + 6, cy - 26, "same distance", 14, GREY)
f.text(cx, 60, "Top view of a Leslie's cube", 20, NAVY)
# bar chart of relative readings
ax = Axes(f, (640, 120, 280, 290), (0, 4), (0, 100))
vals = [("matt black", 100, BLACK), ("shiny black", 70, "#4A5568"), ("matt white", 45, "#A0AEC0"), ("shiny silver", 12, "#CBD5E0")]
for k, (n, v, c) in enumerate(vals):
    X0, X1 = ax.X(k + 0.18), ax.X(k + 0.82)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="1.5"/>' % (X0, ax.Y(v), X1 - X0, ax.Y(0) - ax.Y(v), c, NAVY))
line(f, ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), NAVY, 2.2)
line(f, ax.X(0), ax.Y(0), ax.X(0), ax.Y(105), NAVY, 2.2)
for k, (n, v, c) in enumerate(vals):
    w1, w2 = n.split()
    f.text(ax.X(k + 0.5), ax.Y(0) + 24, w1, 15, NAVY)
    f.text(ax.X(k + 0.5), ax.Y(0) + 42, w2, 15, NAVY)
f.text(780, 95, "Detector reading (most to least)", 17, NAVY)
f.text(480, 500, "Best emitter: matt black. Worst: shiny silver.", 17, RED)
f.save(os.path.join(OUT, "fig22-1-leslies-cube.png"))

# ---------------- Figure 22.2: absorption experiment - black and shiny plates either side of a heater
f = Fig(900, 470)
hx = 450
f.add('<rect x="%d" y="140" width="60" height="200" rx="8" fill="%s"/>' % (hx - 30, RED))
for k in range(5):
    line(f, hx - 18, 165 + k * 38, hx + 18, 165 + k * 38, "#FBD38D", 4)
f.text(hx, 375, "radiant heater", 17, RED)
for side, col, name in ((-1, BLACK, "matt black plate"), (1, SILVER, "shiny silver plate")):
    px = hx + side * 260
    f.add('<rect x="%d" y="130" width="16" height="220" fill="%s" stroke="%s" stroke-width="2"/>' % (px - 8, col, NAVY))
    # wax blob and drawing pin on the far side of the plate
    bx = px + side * 8
    f.add('<circle cx="%d" cy="240" r="9" fill="#F6E05E" stroke="%s" stroke-width="1.5"/>' % (bx + side * 6, GREY))
    line(f, bx + side * 14, 240, bx + side * 34, 240, NAVY, 3)
    line(f, bx + side * 34, 226, bx + side * 34, 254, NAVY, 4)
    for yy in (180, 240, 300):
        wavy(f, hx - side * -36 if False else hx + side * 36, yy, px - side * 14, yy, RED, 2.5, 5, 3)
    f.text(px, 110, name, 17, NAVY)
f.text(hx - 260 - 40, 290, "wax and", 15, GREY, "end")
f.text(hx - 260 - 40, 308, "drawing pin", 15, GREY, "end")
f.text(hx + 260 + 40, 290, "wax and", 15, GREY, "start")
f.text(hx + 260 + 40, 308, "drawing pin", 15, GREY, "start")
f.text(hx - 130, 410, "pin drops first", 18, GREEN)
f.text(hx + 130, 410, "pin stays longer", 18, ORANGE)
f.text(hx, 50, "Plates at equal distances from the heater", 20, NAVY)
f.text(hx, 448, "The matt black plate absorbs infrared faster, so its wax melts first.", 16, NAVY)
f.save(os.path.join(OUT, "fig22-2-absorbers.png"))

# ---------------- Figure 22.3: cooling curves of matt black and shiny silver cans
f = Fig(860, 500)
ax = Axes(f, (100, 70, 640, 340), (0, 20), (10, 90))
ax.grid(range(0, 21, 2), range(10, 91, 10))
ax.axes(range(0, 21, 4), range(10, 91, 10), "t / min", "T / °C", origin=False)
Troom = 20.0
kb, ks = 0.060, 0.040
Tb = lambda t: Troom + 60 * math.exp(-kb * t)
Ts = lambda t: Troom + 60 * math.exp(-ks * t)
ax.func(Ts, ORANGE, 3.5)
ax.func(Tb, NAVY, 3.5)
ax.line(0, Troom, 20, Troom, GREY, 2, "8,6")
ax.label(17, Troom, "room temperature", dy=-10, color=GREY, size=15)
ax.label(11.5, Ts(11.5), "shiny silver can", dx=10, dy=-14, color=ORANGE, size=17, anchor="start")
ax.label(9, Tb(9), "matt black can", dx=-8, dy=26, color=NAVY, size=17, anchor="end")
f.text(430, 470, "Both cans start with the same volume of water at 80 °C.", 17, NAVY)
f.save(os.path.join(OUT, "fig22-3-cooling-curves.png"))
print("saved", [Tb(10), Ts(10)])
