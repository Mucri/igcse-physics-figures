"""Figures for Lesson 10 (Work). Run: python3 fig_l10.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(10))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

# ---------------- Figure 10.1: work done (or not) in three situations
f = Fig(840, 470)
ground = 390
for x in (20, 300, 580):
    line(f, x, ground, x + 240, ground, NAVY, 3)
# (a) pulling a sled
f.add('<rect x="40" y="%d" width="70" height="40" fill="%s"/>' % (ground - 40, GREY))
arrow(f, 110, ground - 20, 230, ground - 20, RED, 5, 18)
f.text(170, ground - 34, "F = 500 N", 18, RED)
arrow(f, 40, ground + 30, 240, ground + 30, BLUE, 3, 14)
f.text(140, ground + 58, "d = 20 m", 18, BLUE)
f.text(140, 40, "(a) pulling a sled", 20, NAVY); f.text(140, 66, "work done = Fd", 18, GREEN)
# (b) lifting a box
f.add('<rect x="380" y="%d" width="60" height="50" fill="%s" fill-opacity="0.35" stroke="%s" stroke-width="2" stroke-dasharray="6,5"/>' % (ground - 50, GREY, GREY))
f.add('<rect x="380" y="%d" width="60" height="50" fill="%s"/>' % (ground - 170, GREY))
arrow(f, 410, ground - 170, 410, ground - 215, RED, 5, 18)
f.text(424, ground - 196, "F = mg (lift)", 18, RED, "start")
arrow(f, 470, ground - 30, 470, ground - 150, BLUE, 3, 14)
f.text(482, ground - 95, "d up", 18, BLUE, "start")
f.text(420, 40, "(b) lifting a box", 20, NAVY); f.text(420, 66, "work done = mg × height", 18, GREEN)
# (c) holding still
f.add('<rect x="670" y="%d" width="60" height="50" fill="%s"/>' % (ground - 170, GREY))
arrow(f, 700, ground - 170, 700, ground - 215, RED, 5, 18)
f.text(714, ground - 196, "F", 18, RED, "start")
f.text(700, ground - 60, "no movement", 18, BLUE)
f.text(700, 40, "(c) holding still", 20, NAVY); f.text(700, 66, "no work done (d = 0)", 18, RED)
f.save(os.path.join(OUT, "fig10-1-work-done-situations.png"))

# ---------------- Figure 10.2: climbing stairs - work done against gravity uses the vertical height
f = Fig(820, 440)
x0, y0, n, sw, sh = 70, 380, 8, 52, 34
pts = [(x0, y0)]
for k in range(n):
    pts += [(x0 + k * sw, y0 - (k + 1) * sh), (x0 + (k + 1) * sw, y0 - (k + 1) * sh)]
pts += [(x0 + n * sw, y0)]
f.add('<polygon points="%s" fill="%s" fill-opacity="0.18" stroke="%s" stroke-width="3"/>' % (" ".join("%.1f,%.1f" % p for p in pts), BLUE, NAVY))
xr = x0 + n * sw + 40
line(f, xr, y0, xr, y0 - n * sh, ORANGE, 2.5)
for yy in (y0, y0 - n * sh):
    line(f, xr - 10, yy, xr + 10, yy, ORANGE, 2.5)
f.text(xr + 16, y0 - n * sh / 2 - 6, "vertical height", 20, ORANGE, "start")
f.text(xr + 16, y0 - n * sh / 2 + 20, "= number of steps", 19, ORANGE, "start")
f.text(xr + 16, y0 - n * sh / 2 + 44, "× height of one step", 19, ORANGE, "start")
arrow(f, x0 + 30, y0 - 40, x0 + 30, y0 - 120, RED, 5, 18)
f.text(x0 + 44, y0 - 100, "F = mg", 20, RED, "start")
f.text(410, 36, "work done against gravity = mg × vertical height", 21, NAVY)
f.save(os.path.join(OUT, "fig10-2-climbing-stairs.png"))
