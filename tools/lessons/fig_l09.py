"""Figures for Lesson 9 (Energy). Run: python3 fig_l09.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(9))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def box(f, x, y, w, h, col, lines):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" fill-opacity="0.15" stroke="%s" stroke-width="3"/>' % (x, y, w, h, col, col))
    for k, t in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + 8 + (k - (len(lines) - 1) / 2) * 26, t, 20, NAVY)

# ---------------- Figure 9.1: flow diagram for a stone dropped from a cliff
f = Fig(820, 300)
box(f, 20, 90, 220, 90, BLUE, ["gravitational", "potential store"])
box(f, 300, 90, 220, 90, GREEN, ["kinetic store", "(falling stone)"])
box(f, 580, 40, 220, 80, ORANGE, ["internal (thermal)", "store of stone, ground"])
box(f, 580, 170, 220, 80, GREY, ["sound waves", "(spread out)"])
arrow(f, 240, 135, 296, 135, NAVY, 4)
arrow(f, 520, 125, 576, 85, NAVY, 4); arrow(f, 520, 145, 576, 205, NAVY, 4)
f.text(268, 120, "falls", 17, GREY)
f.text(548, 82, "hits", 17, GREY, "end")
f.text(410, 285, "total energy stays the same at every stage", 20, NAVY)
f.save(os.path.join(OUT, "fig9-1-flow-diagram.png"))

# ---------------- Figure 9.2: Sankey diagram for a petrol engine (widths to scale)
f = Fig(820, 440)
s = 2.2                    # px per joule
x0, x1, xs = 60, 330, 470
yt = 80
win, wu, ww = 100 * s, 40 * s, 60 * s
f.add('<rect x="%d" y="%d" width="%d" height="%.1f" fill="%s" fill-opacity="0.85"/>' % (x0, yt, x1 - x0, win, BLUE))
# useful branch straight on
f.add('<polygon points="%d,%d %d,%d %d,%.1f %d,%.1f" fill="%s" fill-opacity="0.85"/>' % (x1, yt, 700, yt, 700, yt + wu, x1, yt + wu, GREEN))
f.add('<path d="M700,%d l40,%.1f l-40,%.1f z" fill="%s" fill-opacity="0.85"/>' % (yt - 10, wu / 2 + 10, wu / 2 + 10, GREEN))
# wasted branch turns down (a mitred band)
yb = yt + wu
f.add('<rect x="%d" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.85"/>' % (x1, yb, ww, ww + 60, RED))
f.add('<path d="M%.1f,%.1f l%.1f,34 l%.1f,-34 z" fill="%s" fill-opacity="0.85"/>' % (x1 - 10, yb + ww + 60, ww / 2 + 10, ww / 2 + 10, RED))
cx, cy, r_out = x1, yb, ww
f.text((x0 + x1) / 2, yt + win / 2 + 8, "100 J chemical", 22, "#ffffff", halo=False)
f.text(560, yt + wu / 2 + 8, "40 J kinetic (useful)", 21, "#ffffff", halo=False)
f.text(cx + r_out + 20, cy + 150, "60 J internal energy", 21, RED, "start")
f.text(cx + r_out + 20, cy + 176, "(wasted, heats the", 19, RED, "start")
f.text(cx + r_out + 20, cy + 200, "engine and the air)", 19, RED, "start")
f.text(410, 40, "arrow widths are to scale: 100 J = 40 J + 60 J", 20, NAVY)
f.save(os.path.join(OUT, "fig9-3-sankey-engine.png"))

# ---------------- Figure 9.3: energy of a 0.50 kg ball falling 20 m (no air resistance)
m, g, H = 0.50, 9.8, 20.0
f = Fig(820, 500)
ax = Axes(f, (100, 70, 620, 340), (0, 3), (0, 120))
ax.grid([], range(0, 121, 20))
ax.axes(yticks=range(0, 121, 20), xlabel="", ylabel="energy / J", size=16)
for k, h in enumerate((20.0, 10.0, 0.0)):
    gpe = m * g * h; ke = m * g * (H - h)
    xc = 0.5 + k
    for dx, val, col in ((-0.17, gpe, BLUE), (0.17, ke, GREEN)):
        f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="0.85"/>'
              % (ax.X(xc + dx - 0.15), ax.Y(val), ax.X(0.3) - ax.X(0), ax.Y(0) - ax.Y(val), col))
        ax.label(xc + dx, val, "%g J" % val, dy=-10, size=17, color=col)
    ax.label(xc, 0, "height %g m" % h, dy=28, size=18)
ax.label(0.1, 113, "■ gravitational potential", size=17, color=BLUE, anchor="start")
ax.label(1.5, 113, "■ kinetic", size=17, color=GREEN, anchor="start")
f.text(410, 485, "at every height: GPE + KE = 98 J", 20, NAVY)
f.save(os.path.join(OUT, "fig9-2-falling-ball-energy.png"))
