"""Figures for Lesson 34 (E.m.f. and potential difference). Run: python3 fig_l34.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(34))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=13):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def cellh(f, x, y):
    f.add('<rect x="%d" y="%d" width="22" height="50" fill="#FFFFFF"/>' % (x - 6, y - 25))
    line(f, x, y - 22, x, y + 22, NAVY, 3); line(f, x + 12, y - 11, x + 12, y + 11, NAVY, 7)

def lamp(f, x, y):
    f.add('<circle cx="%d" cy="%d" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, NAVY))
    line(f, x - 13, y - 13, x + 13, y + 13, NAVY, 2.5); line(f, x + 13, y - 13, x - 13, y + 13, NAVY, 2.5)

def meter(f, x, y, ch):
    f.add('<circle cx="%d" cy="%d" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (x, y, NAVY))
    f.text(x, y + 7, ch, 20, NAVY, halo=False)

def dot(f, x, y):
    f.add('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (x, y, NAVY))

# ---------------- Figure 34.1: water model of a circuit
f = Fig(900, 470)
# raised tank
f.add('<rect x="80" y="70" width="150" height="80" fill="%s" fill-opacity="0.4" stroke="%s" stroke-width="3"/>' % (BLUE, NAVY))
f.text(155, 55, "raised tank", 16, NAVY)
# pipe down to wheel
f.add('<polyline points="230,130 520,130 520,250" fill="none" stroke="%s" stroke-width="14" stroke-opacity="0.6"/>' % BLUE)
head(f, 400, 130, 0, NAVY, 16)
# water wheel
cx, cy = 560, 300
f.add('<circle cx="%d" cy="%d" r="55" fill="none" stroke="%s" stroke-width="4"/>' % (cx, cy, ORANGE))
for k in range(8):
    a = k * math.pi / 4
    line(f, cx, cy, cx + 55 * math.cos(a), cy + 55 * math.sin(a), ORANGE, 3)
f.text(cx + 70, cy - 40, "water wheel", 16, ORANGE, "start")
f.text(cx + 70, cy - 18, "(energy transferred)", 15, GREY, "start")
# return pipe along bottom back to a pump under the tank
f.add('<polyline points="560,355 560,410 155,410 155,150" fill="none" stroke="%s" stroke-width="14" stroke-opacity="0.6"/>' % BLUE)
head(f, 350, 410, math.pi, NAVY, 16)
f.add('<circle cx="155" cy="300" r="34" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY)
f.text(155, 306, "pump", 16, NAVY, halo=False)
head(f, 155, 230, -math.pi / 2, NAVY, 16)
# height arrow
line(f, 40, 110, 40, 410, GREY, 2); head(f, 40, 110, -math.pi / 2, GREY, 12); head(f, 40, 410, math.pi / 2, GREY, 12)
f.text(50, 372, "height", 14, GREY, "start")
f.text(50, 392, "(like e.m.f.)", 14, GREY, "start")
f.text(450, 455, "The pump lifts water (gives it energy); the water transfers energy at the wheel.", 16, NAVY)
f.save(os.path.join(OUT, "fig34-1-water-model.png"))

# ---------------- Figure 34.2: voltmeters measuring e.m.f. and p.d.
f = Fig(860, 500)
x0, y0, x1, y1 = 160, 150, 640, 360
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="3"/>' % (x0, y0, x1 - x0, y1 - y0, NAVY))
cellh(f, 400, y0)
meter(f, x0, 255, "A")
lamp(f, 400, y1)
# voltmeter across the lamp (below)
f.add('<polyline points="330,%d 330,440 380,440" fill="none" stroke="%s" stroke-width="3"/>' % (y1, NAVY))
f.add('<polyline points="420,440 470,440 470,%d" fill="none" stroke="%s" stroke-width="3"/>' % (y1, NAVY))
meter(f, 400, 440, "V"); dot(f, 330, y1); dot(f, 470, y1)
f.text(520, 446, "V₂: p.d. across the lamp", 16, GREEN, "start")
# voltmeter across the cell (above)
f.add('<polyline points="350,%d 350,70 380,70" fill="none" stroke="%s" stroke-width="3"/>' % (y0, NAVY))
f.add('<polyline points="420,70 450,70 450,%d" fill="none" stroke="%s" stroke-width="3"/>' % (y0, NAVY))
meter(f, 400, 70, "V"); dot(f, 350, y0); dot(f, 450, y0)
f.text(440, 40, "V₁: e.m.f. of the cell", 16, RED, "start")
f.text(x0 - 30, 300, "ammeter", 15, NAVY, "end")
f.text(x0 - 30, 320, "in series", 15, NAVY, "end")
f.text(690, 230, "voltmeters", 16, NAVY, "start")
f.text(690, 252, "in parallel", 16, NAVY, "start")
f.save(os.path.join(OUT, "fig34-2-voltmeters.png"))
print("saved")
