"""Figures for Lesson 14 (States of Matter). Run: python3 fig_l14.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(14))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def jar(f, x, top, w, h):
    # open-topped glass container
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="%s" stroke-width="3.5"/>'
          % (x, top, x, top + h, x + w, top + h, x + w, top, NAVY))

# ---------------- Figure 14.1: a solid, a liquid and a gas in containers
f = Fig(900, 440)
top, h, w = 110, 230, 200
xs = [40, 350, 660]
for x in xs:
    jar(f, x, top, w, h)
# solid: a block that keeps its own shape
f.add('<rect x="%d" y="%d" width="110" height="90" fill="%s" stroke="%s" stroke-width="2.5"/>' % (xs[0] + 45, top + h - 90, GREY, NAVY))
# liquid: settles at the bottom, flat surface
f.add('<rect x="%d" y="%d" width="%d" height="95" fill="%s" fill-opacity="0.45"/>' % (xs[1] + 2, top + h - 95, w - 4, BLUE))
# gas: lid on, fills the whole container (dots)
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.10"/>' % (xs[2] + 2, top + 2, w - 4, h - 4, ORANGE))
line(f, xs[2] - 6, top, xs[2] + w + 6, top, NAVY, 6)
import random
random.seed(4)
pts = []
while len(pts) < 22:
    cx = xs[2] + 16 + random.random() * (w - 32); cy = top + 16 + random.random() * (h - 32)
    if any((cx - a) ** 2 + (cy - b) ** 2 < 30 ** 2 for a, b in pts): continue
    pts.append((cx, cy))
    f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (cx, cy, ORANGE))
f.text(xs[0] + w / 2, 50, "solid", 24, NAVY); f.text(xs[0] + w / 2, 78, "fixed shape and volume", 18, GREY)
f.text(xs[1] + w / 2, 50, "liquid", 24, NAVY); f.text(xs[1] + w / 2, 78, "flows to the bottom; fixed volume", 18, GREY)
f.text(xs[2] + w / 2, 50, "gas", 24, NAVY); f.text(xs[2] + w / 2, 78, "fills the whole container", 18, GREY)
f.text(xs[0] + w / 2, top + h + 40, "hard to compress", 19, RED)
f.text(xs[1] + w / 2, top + h + 40, "hard to compress", 19, RED)
f.text(xs[2] + w / 2, top + h + 40, "easy to compress", 19, GREEN)
f.save(os.path.join(OUT, "fig14-1-three-states.png"))

# ---------------- Figure 14.2: the names of the changes of state
f = Fig(900, 470)
boxes = {"solid": (90, 330), "liquid": (450, 90), "gas": (810, 330)}
for name, (cx, cy) in boxes.items():
    f.add('<rect x="%d" y="%d" width="150" height="62" rx="10" fill="%s"/>' % (cx - 75, cy - 31, NAVY))
    f.text(cx, cy + 9, name, 24, "#ffffff", halo=False)
# solid <-> liquid
arrow(f, 120, 290, 390, 130, RED, 4)
arrow(f, 400, 150, 150, 305, BLUE, 4)
f.text(205, 175, "melting", 21, RED, "middle")
f.text(320, 270, "freezing", 21, BLUE, "middle")
f.text(320, 294, "(solidifying)", 18, BLUE, "middle")
# liquid <-> gas
arrow(f, 510, 130, 780, 290, RED, 4)
arrow(f, 750, 305, 500, 150, BLUE, 4)
f.text(700, 160, "boiling or", 21, RED, "middle")
f.text(700, 184, "evaporation", 21, RED, "middle")
f.text(580, 280, "condensation", 21, BLUE, "middle")
# legend
arrow(f, 250, 430, 300, 430, RED, 4); f.text(310, 437, "energy supplied (heating)", 19, RED, "start")
arrow(f, 560, 430, 610, 430, BLUE, 4); f.text(620, 437, "energy removed (cooling)", 19, BLUE, "start")
f.save(os.path.join(OUT, "fig14-2-changes-of-state.png"))
