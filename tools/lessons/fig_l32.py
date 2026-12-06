"""Figures for Lesson 32 (Electric Charge). Run: python3 fig_l32.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(32))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=13):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=3, size=13):
    line(f, x1, y1, x2, y2, c, w); head(f, x2, y2, math.atan2(y2 - y1, x2 - x1), c, size)

def sign(f, x, y, s, size=18):
    f.text(x, y + size * 0.35, s, size, RED if s == "+" else BLUE, halo=False)

# ---------------- Figure 32.1: (a) charging by friction (b) testing with a suspended rod (c) gold-leaf electroscope
f = Fig(960, 480)
# (a)
f.text(160, 40, "(a) Charging by friction", 18, NAVY)
f.add('<rect x="40" y="150" width="240" height="30" rx="6" fill="#E2E8F0" stroke="%s" stroke-width="2"/>' % NAVY)
for k in range(8):
    sign(f, 60 + k * 28, 165, "−")
f.add('<path d="M120,190 q40,40 90,0 l10,50 q-50,30 -110,0 z" fill="%s" fill-opacity="0.35" stroke="%s" stroke-width="2"/>' % (ORANGE, NAVY))
for k in range(4):
    sign(f, 135 + k * 22, 230, "+")
f.text(160, 130, "polythene rod: gains electrons (−)", 15, NAVY)
f.text(160, 290, "cloth: loses electrons (+)", 15, NAVY)
arrow(f, 230, 250, 230, 192, BLUE, 3, 11)
f.text(240, 225, "e⁻", 16, BLUE, "start")
f.text(160, 330, "Only electrons move.", 15, GREY)
# (b) suspended charged rod
ox = 340
f.text(ox + 140, 40, "(b) Detecting charge", 18, NAVY)
line(f, ox + 140, 70, ox + 140, 150, GREY, 2)
f.add('<rect x="%d" y="150" width="180" height="22" rx="5" fill="#E2E8F0" stroke="%s" stroke-width="2"/>' % (ox + 50, NAVY))
f.add('<path d="M%d,145 l10,-8 l10,8 z" fill="%s"/>' % (ox + 130, GREY))
for k in range(5):
    sign(f, ox + 70 + k * 28, 161, "−", 16)
f.add('<rect x="%d" y="230" width="150" height="22" rx="5" fill="#E2E8F0" stroke="%s" stroke-width="2"/>' % (ox + 140, NAVY))
for k in range(4):
    sign(f, ox + 160 + k * 30, 241, "−", 16)
arrow(f, ox + 215, 140, ox + 260, 120, RED, 3, 11)
f.text(ox + 140, 300, "like charges repel:", 15, NAVY)
f.text(ox + 140, 320, "the hanging rod turns away", 15, NAVY)
f.text(ox + 140, 360, "A charged rod also attracts", 15, GREY)
f.text(ox + 140, 380, "small pieces of paper.", 15, GREY)
# (c) gold-leaf electroscope
ox = 680
f.text(ox + 130, 40, "(c) Gold-leaf electroscope", 18, NAVY)
f.add('<rect x="%d" y="150" width="200" height="220" rx="10" fill="#EDF2F7" stroke="%s" stroke-width="3"/>' % (ox + 30, NAVY))
f.add('<ellipse cx="%d" cy="100" rx="40" ry="10" fill="%s"/>' % (ox + 130, GREY))
line(f, ox + 130, 100, ox + 130, 260, GREY, 6)
f.add('<rect x="%d" y="140" width="20" height="20" fill="#C6A27E"/>' % (ox + 120))
f.add('<path d="M%d,250 L%d,330 L%d,334 L%d,256 z" fill="#ECC94B"/>' % (ox + 130, ox + 96, ox + 102, ox + 134))
f.add('<path d="M%d,250 L%d,330 L%d,334 L%d,256 z" fill="#ECC94B"/>' % (ox + 130, ox + 164, ox + 158, ox + 126))
for (x, y) in [(ox + 105, 85), (ox + 130, 82), (ox + 155, 85)]:
    sign(f, x, y, "−", 16)
sign(f, ox + 98, 300, "−", 15); sign(f, ox + 162, 300, "−", 15)
f.text(ox + 84, 106, "metal cap", 15, NAVY, "end")
f.text(ox + 20, 200, "gold", 15, NAVY, "end")
f.text(ox + 20, 220, "leaves", 15, NAVY, "end")
line(f, ox + 22, 215, ox + 140, 290, GREY, 1.5)
f.text(ox + 130, 410, "charged: the leaves spread apart", 15, NAVY)
f.text(ox + 130, 430, "(like charges repel)", 15, NAVY)
f.save(os.path.join(OUT, "fig32-1-charging-and-detecting.png"))

# ---------------- Figure 32.2: electric field patterns
f = Fig(960, 520)
def radial(cx, cy, r0, r1, outward, n=12):
    for k in range(n):
        a = 2 * math.pi * k / n
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        line(f, x0, y0, x1, y1, ORANGE, 2.5)
        xm, ym = cx + (r0 + r1) * 0.55 * math.cos(a), cy + (r0 + r1) * 0.55 * math.sin(a)
        head(f, xm, ym, a if outward else a + math.pi, ORANGE, 12)
# (a) positive point charge
f.add('<circle cx="120" cy="200" r="16" fill="%s"/>' % RED); sign(f, 120, 200, "+", 22)
radial(120, 200, 18, 105, True)
f.text(120, 345, "(a) positive point charge", 16, NAVY)
# (b) negative point charge
f.add('<circle cx="360" cy="200" r="16" fill="%s"/>' % BLUE); f.text(360, 208, "−", 22, "#FFFFFF", halo=False)
radial(360, 200, 18, 105, False)
f.text(360, 345, "(b) negative point charge", 16, NAVY)
# (c) charged conducting sphere
f.add('<circle cx="600" cy="200" r="48" fill="#EDF2F7" stroke="%s" stroke-width="3"/>' % NAVY)
for k in range(10):
    a = 2 * math.pi * k / 10
    sign(f, 600 + 40 * math.cos(a), 200 + 40 * math.sin(a), "+", 14)
radial(600, 200, 50, 110, True)
f.text(600, 345, "(c) positively charged sphere", 16, NAVY)
f.text(600, 367, "(no field inside)", 15, GREY)
# (d) parallel plates
x0, x1, y0, y1 = 760, 920, 110, 290
f.add('<rect x="%d" y="%d" width="160" height="12" fill="%s"/>' % (x0, y0 - 12, RED))
f.add('<rect x="%d" y="%d" width="160" height="12" fill="%s"/>' % (x0, y1, BLUE))
for k in range(6):
    sign(f, x0 + 14 + k * 27, y0 - 30, "+", 16)
    sign(f, x0 + 14 + k * 27, y1 + 30, "−", 16)
for k in range(6):
    x = x0 + 14 + k * 27
    line(f, x, y0, x, y1, ORANGE, 2.5); head(f, x, (y0 + y1) / 2 + 8, math.pi / 2, ORANGE, 12)
f.text(840, 345, "(d) parallel plates:", 16, NAVY)
f.text(840, 367, "uniform field", 15, GREY)
f.text(480, 440, "Field lines show the direction of the force on a positive charge.", 17, NAVY)
f.text(480, 468, "They point away from + charges and towards − charges.", 17, NAVY)
f.save(os.path.join(OUT, "fig32-3-electric-fields.png"))

# ---------------- Figure 32.3: (a) testing conductors (b) electron model
f = Fig(960, 460)
f.text(230, 40, "(a) Conductor or insulator?", 18, NAVY)
f.add('<polyline points="140,250 60,250 60,110 400,110 400,250 320,250" fill="none" stroke="%s" stroke-width="3"/>' % NAVY)
line(f, 190, 96, 190, 124, NAVY, 3); line(f, 204, 102, 204, 118, NAVY, 7)
f.text(197, 82, "cell", 15, NAVY)
f.add('<circle cx="300" cy="110" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY)
line(f, 287, 97, 313, 123, NAVY, 2.5); line(f, 313, 97, 287, 123, NAVY, 2.5)
f.text(300, 80, "lamp", 15, NAVY)
f.add('<rect x="140" y="238" width="180" height="24" rx="4" fill="#C6A27E" stroke="%s" stroke-width="2"/>' % NAVY)
f.text(230, 300, "test sample between the clips", 15, NAVY)
f.text(230, 340, "lamp lights: conductor", 16, GREEN)
f.text(230, 364, "lamp stays off: insulator", 16, RED)
# (b) electron model
ox = 500
f.text(ox + 220, 40, "(b) Simple electron model", 18, NAVY)
def lattice(x0, y0, free):
    f.add('<rect x="%d" y="%d" width="190" height="170" rx="8" fill="#F7FAFC" stroke="%s" stroke-width="2"/>' % (x0, y0, NAVY))
    for i in range(4):
        for j in range(4):
            cx, cy = x0 + 28 + i * 45, y0 + 25 + j * 40
            f.add('<circle cx="%d" cy="%d" r="13" fill="%s" fill-opacity="0.85"/>' % (cx, cy, RED if free else GREY))
            if not free:
                f.add('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (cx + 13, cy - 10, BLUE))
    if free:
        rng = np.random.default_rng(5)
        for k in range(14):
            x = x0 + 12 + rng.random() * 166; y = y0 + 10 + rng.random() * 150
            f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, BLUE))
lattice(ox, 90, True)
lattice(ox + 240, 90, False)
f.text(ox + 95, 290, "metal (conductor):", 15, NAVY)
f.text(ox + 95, 310, "free electrons move", 15, NAVY)
f.text(ox + 95, 330, "through the lattice", 15, NAVY)
f.text(ox + 335, 290, "insulator: every electron", 15, NAVY)
f.text(ox + 335, 310, "is held by its own atom", 15, NAVY)
f.text(ox + 220, 380, "blue dots = electrons", 15, BLUE)
f.save(os.path.join(OUT, "fig32-2-conductors-insulators.png"))
print("saved")
