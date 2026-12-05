"""Figures for Lesson 21 (Convection). Run: python3 fig_l21.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(21))
PURPLE = "#805AD5"

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=16):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, size=16):
    line(f, x1, y1, x2, y2, c, w)
    head(f, x2, y2, math.atan2(y2 - y1, x2 - x1), c, size)

def flame(f, cx, base, h=70, w=34):
    f.add('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f z" fill="%s"/>'
          % (cx - w / 2, base, cx - w / 2, base - h * 0.5, cx - 4, base - h * 0.6, cx, base - h,
             cx + 4, base - h * 0.6, cx + w / 2, base - h * 0.5, cx + w / 2, base, ORANGE))
    f.add('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f z" fill="#F6E05E"/>'
          % (cx - w / 4, base, cx - w / 4, base - h * 0.3, cx - 2, base - h * 0.35, cx, base - h * 0.55,
             cx + 2, base - h * 0.35, cx + w / 4, base - h * 0.3, cx + w / 4, base))

def loop(f, x0, y0, x1, y1, c, clockwise=True, w=4):
    """A rounded rectangular circulation loop with arrowheads on each side."""
    r = 40
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="none" stroke="%s" stroke-width="%s"/>'
          % (x0, y0, x1 - x0, y1 - y0, r, c, w))
    xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    if clockwise:   # up on the left, right along the top, down on the right, left along the bottom
        head(f, x0, ym - 10, -math.pi / 2, c); head(f, xm + 10, y0, 0, c)
        head(f, x1, ym + 10, math.pi / 2, c); head(f, xm - 10, y1, math.pi, c)
    else:
        head(f, x1, ym - 10, -math.pi / 2, c); head(f, xm - 10, y0, math.pi, c)
        head(f, x0, ym + 10, math.pi / 2, c); head(f, xm + 10, y1, 0, c)

# ---------------- Figure 21.1: convection current in water shown by a coloured crystal
f = Fig(820, 600)
bx0, bx1, by0, by1 = 200, 560, 110, 430
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.18"/>' % (bx0, by0 + 20, bx1 - bx0, by1 - by0 - 20, BLUE))
f.add('<path d="M%d,%d L%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="4"/>' % (bx0, by0, bx0, by1, bx1, by1, bx1, by0, NAVY))
# crystal at the bottom left corner, above the flame
f.add('<path d="M%d,%d l10,-14 l10,14 z" fill="%s"/>' % (bx0 + 50, by1 - 2, PURPLE))
loop(f, bx0 + 60, by0 + 50, bx1 - 50, by1 - 40, PURPLE, True)
# flame under left corner
line(f, bx0 - 20, by1 + 14, bx1 + 20, by1 + 14, GREY, 6)   # tripod gauze
flame(f, bx0 + 60, by1 + 100, 80, 42)
f.add('<rect x="%d" y="%d" width="24" height="40" fill="%s"/>' % (bx0 + 48, by1 + 100, GREY))
# labels
f.text(bx0 - 14, by0 + 175, "hot water", 18, RED, "end")
f.text(bx0 - 14, by0 + 199, "expands, less", 18, RED, "end")
f.text(bx0 - 14, by0 + 223, "dense, rises", 18, RED, "end")
f.text(bx1 + 14, by0 + 175, "water cools,", 18, BLUE, "start")
f.text(bx1 + 14, by0 + 199, "becomes denser,", 18, BLUE, "start")
f.text(bx1 + 14, by0 + 223, "sinks", 18, BLUE, "start")
f.text(bx0 + 140, by1 + 52, "purple crystal", 18, PURPLE, "start")
line(f, bx0 + 136, by1 + 46, bx0 + 72, by1 - 8, PURPLE, 2)
f.text(bx0 + 92, by1 + 95, "heat here", 18, ORANGE, "start")
f.text(410, 50, "Convection current in water", 22, NAVY)
f.save(os.path.join(OUT, "fig21-1-convection-in-water.png"))

# ---------------- Figure 21.2: convection in air - box with two chimneys
f = Fig(820, 540)
x0, x1, y0, y1 = 150, 650, 200, 430
cw = 60
cA, cB = 250, 550       # chimney centres: A above the candle, B above nothing
pts = [(x0, y1), (x0, y0), (cA - cw / 2, y0), (cA - cw / 2, 90), (cA + cw / 2, 90), (cA + cw / 2, y0),
       (cB - cw / 2, y0), (cB - cw / 2, 90), (cB + cw / 2, 90), (cB + cw / 2, y0), (x1, y0), (x1, y1)]
f.add('<polygon points="%s" fill="%s" fill-opacity="0.08"/>' % (" ".join("%.1f,%.1f" % q for q in pts), BLUE))
for seg in ([(cA - cw / 2, 90), (cA - cw / 2, y0), (x0, y0), (x0, y1), (x1, y1), (x1, y0), (cB + cw / 2, y0), (cB + cw / 2, 90)],
            [(cA + cw / 2, 90), (cA + cw / 2, y0), (cB - cw / 2, y0), (cB - cw / 2, 90)]):
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="4"/>' % (" ".join("%.1f,%.1f" % q for q in seg), NAVY))
# glass front shown by label; candle under chimney A
f.add('<rect x="%d" y="%d" width="20" height="60" fill="#FEFCBF" stroke="%s" stroke-width="2"/>' % (cA - 10, y1 - 60, GREY))
flame(f, cA, y1 - 62, 40, 20)
# smouldering paper above chimney B, smoke going down
f.add('<rect x="%d" y="%d" width="50" height="10" fill="%s" transform="rotate(-20 %d %d)"/>' % (cB - 25, 52, GREY, cB, 57))
for k in range(4):
    f.add('<circle cx="%d" cy="%d" r="%d" fill="%s" fill-opacity="0.35"/>' % (cB - 6 + (k % 2) * 12, 72 + k * 30, 9, GREY))
# path: down chimney B, across, up chimney A
f.add('<path d="M%d,%d L%d,%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d L%d,%d" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="10,6"/>'
      % (cB, 110, cB, 330, cB, 360, cB - 40, 360, cA + 60, 360, cA, 360, cA, 300, cA, 70, GREY))
head(f, cB, 200, math.pi / 2, GREY); head(f, 400, 360, math.pi, GREY); head(f, cA, 70, -math.pi / 2, GREY)
f.text(cA, 40, "hot air and smoke rise", 18, RED)
f.text(cB + 40, 40, "smouldering paper", 18, GREY, "start")
f.text(cB + 45, 150, "cool air and", 18, BLUE, "start")
f.text(cB + 45, 174, "smoke sink", 18, BLUE, "start")
f.text(cA + 22, y1 - 20, "candle", 18, ORANGE, "start")
f.text(400, 480, "Smoke is drawn down one chimney and up the other", 20, NAVY)
f.text(400, 506, "(box with a glass front)", 17, GREY)
f.save(os.path.join(OUT, "fig21-2-smoke-chimneys.png"))

# ---------------- Figure 21.3: sea breeze (day) and land breeze (night)
f = Fig(900, 420)
def panel(ox, day):
    W = 400; gy = 330
    # land (left half) and sea (right half)
    f.add('<rect x="%d" y="%d" width="%d" height="60" fill="#C6A27E"/>' % (ox, gy, W / 2))
    f.add('<rect x="%d" y="%d" width="%d" height="60" fill="%s" fill-opacity="0.6"/>' % (ox + W / 2, gy + 10, W / 2, BLUE))
    f.text(ox + W / 4, gy + 40, "land", 18, NAVY, halo=False)
    f.text(ox + 3 * W / 4, gy + 44, "sea", 18, "#ffffff", halo=False)
    if day:
        loop(f, ox + 70, 140, ox + W - 60, gy - 55, NAVY, True, 4)   # rises over land, back over sea
        f.text(ox + 70, 120, "warm air rises", 17, RED, "middle")
        f.text(ox + W - 70, 120, "cool air sinks", 17, BLUE, "middle")
        f.text(ox + W / 2, gy - 16, "sea breeze", 18, GREEN)
        f.add('<circle cx="%d" cy="70" r="22" fill="#F6E05E" stroke="%s" stroke-width="2"/>' % (ox + 30, ORANGE))
        f.text(ox + W / 2, 40, "(a) Day: land warmer than sea", 19, NAVY)
    else:
        loop(f, ox + 70, 140, ox + W - 60, gy - 55, NAVY, False, 4)    # rises over sea
        f.text(ox + 70, 120, "cool air sinks", 17, BLUE, "middle")
        f.text(ox + W - 70, 120, "warm air rises", 17, RED, "middle")
        f.text(ox + W / 2, gy - 16, "land breeze", 18, GREEN)
        f.add('<circle cx="%d" cy="70" r="20" fill="#E2E8F0" stroke="%s" stroke-width="2"/>' % (ox + 30, GREY))
        f.text(ox + W / 2, 40, "(b) Night: sea warmer than land", 19, NAVY)
panel(30, True)
panel(470, False)
f.save(os.path.join(OUT, "fig21-3-sea-and-land-breezes.png"))
