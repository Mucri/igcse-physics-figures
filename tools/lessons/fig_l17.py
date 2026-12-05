"""Figures for Lesson 17 (Thermal Expansion). Run: python3 fig_l17.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(17))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 17.1: particles in a solid, cold and hot
f = Fig(840, 420)
def lattice(cx, cy, gap, r, wiggle):
    xs = [cx + (i - 2) * gap for i in range(5)]
    ys = [cy + (j - 2) * gap for j in range(5)]
    left, right = xs[0] - r - 10, xs[-1] + r + 10
    top, bot = ys[0] - r - 10, ys[-1] + r + 10
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="7,5"/>'
          % (left, top, right - left, bot - top, GREY))
    for x in xs:
        for y in ys:
            if wiggle:
                f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="3,3"/>' % (x, y, r + 7, ORANGE))
            f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, r, BLUE, NAVY))
    return left, right, bot
l1, r1, b1 = lattice(210, 215, 44, 15, False)
l2, r2, b2 = lattice(610, 215, 54, 15, True)
f.text(210, 36, "cold solid", 22, NAVY)
f.text(610, 36, "hot solid", 22, NAVY)
f.text(210, b1 + 40, "particles vibrate a little", 18, GREY)
f.text(610, b2 + 34, "particles vibrate more and", 18, ORANGE)
f.text(610, b2 + 58, "push each other further apart", 18, ORANGE)
arrow(f, 345, 215, 445, 215, RED, 5, 18)
f.text(395, 198, "heat", 20, RED)
f.save(os.path.join(OUT, "fig17-1-particles-in-a-solid.png"))

# ---------------- Figure 17.2: percentage increase in volume for a 50 degC rise (computed)
data = [("steel", 3 * 1.2e-5 * 50 * 100, GREY), ("mercury", 1.82e-4 * 50 * 100, BLUE),
        ("ethanol", 1.09e-3 * 50 * 100, GREEN), ("air", 50 / 293 * 100, ORANGE)]
f = Fig(820, 500)
ax = Axes(f, (120, 70, 640, 330), (0, 4), (0, 20))
ax.grid([], [5, 10, 15, 20])
for k, (name, val, col) in enumerate(data):
    x0, x1 = ax.X(k + 0.2), ax.X(k + 0.8)
    y = ax.Y(val)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (x0, y, x1 - x0, ax.Y(0) - y, col))
    f.text((x0 + x1) / 2, y - 10, ("%.2f%%" % val) if val < 1 else ("%.1f%%" % val) if val < 10 else ("%.0f%%" % val), 18, NAVY)
    f.text((x0 + x1) / 2, ax.Y(0) + 30, name, 19, NAVY)
for t in (0, 5, 10, 15, 20):
    f.text(ax.X(0) - 10, ax.Y(t) + 6, "%d" % t, 17, "#4A5568", "end", bold=False)
line(f, ax.X(0), ax.Y(0), ax.X(4), ax.Y(0), NAVY, 2.2)
line(f, ax.X(0), ax.Y(0), ax.X(0), ax.Y(20) - 10, NAVY, 2.2)
f.text(ax.X(0) - 10, 44, "increase in volume / %", 18, NAVY, "start")
f.text(ax.X(0.5), 462, "solid", 17, GREY); f.text(ax.X(2), 462, "liquids", 17, GREY); f.text(ax.X(3.5), 462, "gas at constant pressure", 17, GREY)
line(f, ax.X(1.2), 448, ax.X(2.8), 448, GREY, 2)
f.save(os.path.join(OUT, "fig17-2-relative-expansion.png"))

# ---------------- Figure 17.3: (a) expansion gap in a bridge (b) bimetallic strip
f = Fig(860, 460)
# (a) bridge deck with gap
f.text(200, 36, "(a) expansion gap", 21, NAVY)
f.add('<rect x="30" y="170" width="200" height="34" fill="%s"/>' % GREY)          # road on land
f.add('<rect x="30" y="204" width="200" height="120" fill="#C9B79C"/>')           # bank
f.add('<rect x="252" y="170" width="140" height="34" fill="%s"/>' % NAVY)         # bridge deck
f.add('<rect x="300" y="204" width="40" height="120" fill="#A0AEC0"/>')            # pier
arrow(f, 300, 145, 238, 145, RED, 3.5, 14)
f.text(300, 128, "deck expands", 17, RED, "start")
f.text(241, 240, "gap", 17, ORANGE, "middle")
line(f, 241, 222, 241, 207, ORANGE, 2.5)
f.text(200, 370, "Gaps at the ends of bridges and", 17, GREY)
f.text(200, 394, "between rails leave room to expand", 17, GREY)
f.text(200, 418, "on hot days.", 17, GREY)
# (b) bimetallic strip: straight when cold, bends when hot
f.text(640, 36, "(b) bimetallic strip", 21, NAVY)
x0 = 470
f.add('<rect x="%d" y="90" width="26" height="80" fill="%s"/>' % (x0 - 26, GREY))
f.add('<rect x="%d" y="112" width="300" height="12" fill="%s"/>' % (x0, ORANGE))
f.add('<rect x="%d" y="124" width="300" height="12" fill="%s"/>' % (x0, BLUE))
f.text(x0 + 310, 118, "brass", 17, ORANGE, "start")
f.text(x0 + 310, 142, "invar", 17, BLUE, "start")
f.text(x0 + 150, 100, "cold: straight", 18, NAVY)
# hot: arc bending downwards (brass on the outside)
R = 800.0; C = 242 + R
def arcpts(rad, n=40, L=300):
    pts = []
    for i in range(n + 1):
        th = L * i / n / R
        pts.append((x0 + rad * math.sin(th), C - rad * math.cos(th)))
    return pts
outer = arcpts(R); mid = arcpts(R - 12); inner = arcpts(R - 24)
f.add('<rect x="%d" y="220" width="26" height="80" fill="%s"/>' % (x0 - 26, GREY))
def band(a, b, col):
    pts = a + b[::-1]
    f.add('<polygon points="%s" fill="%s"/>' % (" ".join("%.1f,%.1f" % p for p in pts), col))
band(outer, mid, ORANGE); band(mid, inner, BLUE)
f.text(x0 + 150, 216, "hot: bends", 18, RED)
f.text(640, 370, "Brass expands more than invar, so", 17, GREY)
f.text(640, 394, "the strip bends with brass on the", 17, GREY)
f.text(640, 418, "outside (used in thermostats).", 17, GREY)
f.save(os.path.join(OUT, "fig17-3-gap-and-bimetallic-strip.png"))
