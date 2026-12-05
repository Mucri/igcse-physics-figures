"""Figures for Lesson 7 (Centre of Gravity). Run: python3 fig_l07.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(7))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def poly(f, pts, fill, op=0.25, stroke=NAVY, w=3):
    f.add('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>'
          % (" ".join("%.1f,%.1f" % p for p in pts), fill, op, stroke, w))

def cog(f, x, y):
    f.add('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (x, y, RED))

# ---------------- Figure 7.1: centres of gravity of regular shapes (on lines of symmetry)
f = Fig(820, 330)
# rectangle with diagonals
poly(f, [(40, 60), (240, 60), (240, 200), (40, 200)], BLUE)
line(f, 40, 60, 240, 200, GREY, 2, "7,5"); line(f, 240, 60, 40, 200, GREY, 2, "7,5")
cog(f, 140, 130); f.text(140, 250, "rectangle:", 20, NAVY); f.text(140, 276, "diagonals cross", 20, GREY)
# circle
f.add('<circle cx="410" cy="130" r="78" fill="%s" fill-opacity="0.25" stroke="%s" stroke-width="3"/>' % (BLUE, NAVY))
line(f, 332, 130, 488, 130, GREY, 2, "7,5"); line(f, 410, 52, 410, 208, GREY, 2, "7,5")
cog(f, 410, 130); f.text(410, 250, "circle:", 20, NAVY); f.text(410, 276, "at the centre", 20, GREY)
# equilateral triangle with medians
A, B, C = (600, 205), (780, 205), (690, 49)
poly(f, [A, B, C], BLUE)
for P, Q, R in ((A, B, C), (B, C, A), (C, A, B)):
    line(f, P[0], P[1], (Q[0] + R[0]) / 2, (Q[1] + R[1]) / 2, GREY, 2, "7,5")
cog(f, (A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
f.text(690, 250, "triangle:", 20, NAVY); f.text(690, 276, "medians cross", 20, GREY)
f.text(410, 318, "● centre of gravity: where the lines of symmetry meet", 19, RED)
f.save(os.path.join(OUT, "fig7-1-regular-shapes.png"))

# ---------------- Figure 7.2: plumb-line method for an irregular lamina
f = Fig(820, 520)
lam = [(120, 120), (330, 90), (380, 230), (300, 400), (150, 360), (90, 240)]
pin = lam[0]
poly(f, lam, ORANGE, 0.25)
# clamp and pin
f.add('<rect x="60" y="80" width="40" height="22" fill="%s"/>' % NAVY)
line(f, 100, 91, pin[0], pin[1], NAVY, 4)
f.add('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (pin[0], pin[1], NAVY))
# plumb line from the pin (lamina hangs so that its CoG is below the pin: draw with the CoG on this vertical)
G = (pin[0] + 0, 260)
line(f, pin[0], pin[1], pin[0], 460, GREEN, 2.5)
f.add('<path d="M%d,460 l-12,0 l12,28 l12,-28 z" fill="%s"/>' % (pin[0], GREEN))
f.text(pin[0] + 16, 480, "plumb line (bob)", 19, GREEN, "start")
f.text(240, 50, "1  hang from a pin; draw along the plumb line", 20, NAVY)
# second panel: two lines crossing
lam2 = [(x + 400, y) for x, y in lam]
poly(f, lam2, ORANGE, 0.25)
c1 = lam2[0]; c2 = lam2[2]
gx, gy = 120 + 400, 260
line(f, c1[0], c1[1], gx + (gx - c1[0]) * 0.9, gy + (gy - c1[1]) * 0.9, GREEN, 2.5, "8,6")
line(f, c2[0], c2[1], gx + (gx - c2[0]) * 0.5, gy + (gy - c2[1]) * 0.5, BLUE, 2.5, "8,6")
for P in (c1, c2):
    f.add('<circle cx="%d" cy="%d" r="7" fill="%s"/>' % (P[0], P[1], NAVY))
cog(f, gx, gy)
f.text(gx + 18, gy + 32, "G", 22, RED, "start")
f.text(620, 460, "2  repeat from another hole:", 20, NAVY)
f.text(620, 486, "the lines cross at the centre of gravity", 20, NAVY)
f.save(os.path.join(OUT, "fig7-2-plumb-line-method.png"))

# ---------------- Figure 7.3: stability - tilted objects
f = Fig(820, 400)
def tilted(cx0, w, h, gh, ang, label):
    a = math.radians(ang)
    pivot = (cx0 + w / 2, 330)                        # tilting about the right-hand bottom corner
    def R(x, y):                                      # (x, y) in the object's frame from the pivot, y up
        return (pivot[0] + x * math.cos(a) - y * math.sin(a), pivot[1] - (x * math.sin(a) + y * math.cos(a)))
    pts = [R(-w, 0), R(0, 0), R(0, h), R(-w, h)]
    poly(f, pts, BLUE, 0.25)
    G = R(-w / 2, gh)
    cog(f, *G)
    inside = G[0] < pivot[0]
    col = GREEN if inside else RED
    arrow(f, G[0], G[1], G[0], G[1] + 90, col, 4, 16)
    line(f, G[0], G[1] + 90, G[0], 330, col, 2, "6,5")
    f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (pivot[0], pivot[1], NAVY))
    f.text(cx0, 370, label, 20, col)
line(f, 20, 330, 800, 330, NAVY, 3)
tilted(200, 180, 110, 50, -25, "low and wide: falls back")
tilted(580, 80, 240, 120, -25, "tall and narrow: topples")
f.text(410, 36, "weight acts through the centre of gravity", 20, NAVY)
f.save(os.path.join(OUT, "fig7-3-stability.png"))
