"""Figures for Lesson 1 (Physical Quantities and Measurement Techniques). Run: python3 fig_l01.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(1))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 1.1: reading a measuring cylinder (scale 30-50 cm3, 2 cm3 per division)
f = Fig(760, 560)
cx0, cx1 = 250, 430          # inner walls of the cylinder
top, bot = 40, 520
v_lo, v_hi = 30, 50          # scale shown
y_of = lambda v: bot - 30 - (v - v_lo) / (v_hi - v_lo) * (bot - 30 - top - 40)
reading = 46.0
ym = y_of(reading)
# liquid (below the meniscus curve)
curve = " ".join("%.1f,%.1f" % (x, ym - 22 * (((x - (cx0 + cx1) / 2) / ((cx1 - cx0) / 2)) ** 2)) for x in [cx0 + k * (cx1 - cx0) / 40 for k in range(41)])
f.add('<polygon points="%.1f,%.1f %s %.1f,%.1f" fill="%s" fill-opacity="0.22" stroke="none"/>' % (cx0, bot, curve, cx1, bot, BLUE))
f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>' % (curve, BLUE))
# walls
line(f, cx0, top, cx0, bot, NAVY, 4); line(f, cx1, top, cx1, bot, NAVY, 4); line(f, cx0, bot, cx1, bot, NAVY, 4)
# scale on the left wall: a mark every 2 cm3, long marks and labels every 10 cm3
for v in range(v_lo, v_hi + 1, 2):
    y = y_of(v)
    long_ = (v % 10 == 0)
    line(f, cx0, y, cx0 + (60 if long_ else 34), y, NAVY, 2.5 if long_ else 2)
    if long_:
        f.text(cx0 - 14, y + 7, "%d" % v, 22, NAVY, "end")
f.text(cx0 - 14, top + 14, "cm³", 20, NAVY, "end")
# eye level line through the bottom of the meniscus
line(f, 120, ym, 600, ym, RED, 2.5, "10,7")
f.add('<ellipse cx="640" cy="%.1f" rx="26" ry="15" fill="#ffffff" stroke="%s" stroke-width="3"/>' % (ym, NAVY))
f.add('<circle cx="634" cy="%.1f" r="8" fill="%s"/>' % (ym, NAVY))
f.text(640, ym - 28, "eye level", 20, RED)
f.text(520, ym + 34, "read the bottom", 19, BLUE)
f.text(520, ym + 58, "of the meniscus", 19, BLUE)
f.text(560, 470, "1 division = 2 cm³", 20, ORANGE)
f.text(560, 500, "reading = 46 cm³", 22, NAVY)
f.save(os.path.join(OUT, "fig1-1-measuring-cylinder.png"))

# ---------------- Figure 1.2: one complete oscillation of a pendulum
f = Fig(760, 470)
px, py, Lp = 380, 50, 330
amp = math.radians(22)
line(f, 200, py, 560, py, NAVY, 6)
for k in range(12):
    line(f, 210 + 30 * k, py, 196 + 30 * k, py - 18, NAVY, 2)
pos = {}
for name, th in (("A", -amp), ("O", 0.0), ("B", amp)):
    bx, by = px + Lp * math.sin(th), py + Lp * math.cos(th)
    pos[name] = (bx, by)
    dash = None if name == "A" else "8,6"
    line(f, px, py, bx, by, GREY if name != "A" else NAVY, 2.5, dash)
    f.add('<circle cx="%.1f" cy="%.1f" r="20" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"/>'
          % (bx, by, NAVY if name == "A" else "#ffffff", 1 if name == "A" else 1, NAVY))
    f.text(bx + (-38 if name == "A" else 38), by + 8, name, 24, NAVY)
# arc showing the swing A -> B -> A
r = Lp + 46
pts = " ".join("%.1f,%.1f" % (px + r * math.sin(t), py + r * math.cos(t)) for t in [-amp + k * 2 * amp / 40 for k in range(41)])
f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="3"/>' % (pts, ORANGE))
end = (px + r * math.sin(amp), py + r * math.cos(amp)); pre = (px + r * math.sin(amp - 0.05), py + r * math.cos(amp - 0.05))
arrow(f, pre[0], pre[1], end[0], end[1], ORANGE, 3, 16)
f.text(px, py + r + 40, "one oscillation: A → O → B → O → A", 22, ORANGE)
f.text(150, 170, "fiducial mark at O:", 19, GREY)
f.text(150, 194, "start and stop timing", 19, GREY)
f.text(150, 218, "as the bob passes it", 19, GREY)
f.save(os.path.join(OUT, "fig1-2-pendulum-oscillation.png"))

# ---------------- Figure 1.3: resultant of two forces at right angles, drawn to scale (1 cm = 1 N, 60 px = 1 N)
f = Fig(760, 470)
s = 60.0
Fx, Fy = 6.0, 4.5                      # newtons
ox, oy = 120, 400
ex, ey = ox + Fx * s, oy - Fy * s
arrow(f, ox, oy, ex, oy, BLUE, 5, 20)
arrow(f, ex, oy, ex, ey, GREEN, 5, 20)
arrow(f, ox, oy, ex, ey, RED, 5, 20)
f.add('<path d="M%.1f,%.1f l-18,0 l0,-18" fill="none" stroke="%s" stroke-width="2"/>' % (ex, oy, NAVY))
f.text((ox + ex) / 2, oy + 40, "6.0 N", 24, BLUE)
f.text(ex + 18, (oy + ey) / 2 + 8, "4.5 N", 24, GREEN, "start")
R = math.hypot(Fx, Fy); ang = math.degrees(math.atan2(Fy, Fx))
f.text((ox + ex) / 2 - 40, (oy + ey) / 2 - 18, "resultant %.1f N" % R, 24, RED)
pts = " ".join("%.1f,%.1f" % (ox + 90 * math.cos(math.radians(t)), oy - 90 * math.sin(math.radians(t))) for t in [k * ang / 30 for k in range(31)])
f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (pts, NAVY))
f.text(ox + 112, oy - 22, "θ", 24, NAVY, "start", italic=True)
f.text(380, 50, "drawn to scale: each 1.0 N is the same length", 20, GREY)
f.save(os.path.join(OUT, "fig1-3-resultant-forces.png"))
print("R = %.2f N, angle = %.1f deg" % (R, ang))
