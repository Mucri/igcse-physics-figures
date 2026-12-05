"""Figures for Lesson 20 (Conduction). Run: python3 fig_l20.py"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(20))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=4, head=16):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4))
    p2 = (x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def flame(f, cx, base, h=70, w=34):
    f.add('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f z" fill="%s"/>'
          % (cx - w / 2, base, cx - w / 2, base - h * 0.5, cx - 4, base - h * 0.6, cx, base - h,
             cx + 4, base - h * 0.6, cx + w / 2, base - h * 0.5, cx + w / 2, base, ORANGE))
    f.add('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f z" fill="#F6E05E"/>'
          % (cx - w / 4, base, cx - w / 4, base - h * 0.3, cx - 2, base - h * 0.35, cx, base - h * 0.55,
             cx + 2, base - h * 0.35, cx + w / 4, base - h * 0.3, cx + w / 4, base))

# ---------------- Figure 20.1: comparing conductors - pins stuck on with wax along four rods
f = Fig(880, 520)
cx, cy = 170, 300          # common heated end (copper block over the flame)
names = [("copper", "#B7652B"), ("aluminium", "#A0AEC0"), ("steel", "#4A5568"), ("glass", "#90CDF4")]
fallen = [5, 3, 1, 0]      # pins already fallen after the same time
ys = [130, 210, 290, 370]
f.add('<rect x="%d" y="%d" width="60" height="290" rx="6" fill="%s"/>' % (cx - 30, 100, "#C05621"))
f.text(cx, 88, "heated end", 18, RED)
flame(f, cx, 470, 70, 40)
line(f, cx - 40, 470, cx + 40, 470, NAVY, 4)
f.text(cx, 500, "flame", 17, ORANGE)
for (nm, col), y, nf in zip(names, ys, fallen):
    f.add('<rect x="%d" y="%d" width="520" height="20" rx="4" fill="%s"/>' % (cx + 30, y - 10, col))
    f.text(cx + 560, y + 2, nm, 19, NAVY, "start")
    f.text(cx + 560, y + 26, "%d fallen" % nf, 17, GREEN if nf else GREY, "start")
    for k in range(5):
        x = cx + 110 + k * 85
        if k < nf:
            # fallen pin: only an empty dashed outline is left
            f.add('<circle cx="%.1f" cy="%.1f" r="9" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="4,3"/>' % (x, y + 20, GREY))
        else:
            f.add('<ellipse cx="%.1f" cy="%.1f" rx="9" ry="6" fill="#FEFCBF" stroke="#B7791F" stroke-width="1.5"/>' % (x, y + 13))
            line(f, x, y + 16, x, y + 34, GREY, 3)
            f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (x, y + 36, RED))
f.text(470, 40, "Pins stuck on with wax: after the same time,", 20, NAVY)
f.text(470, 66, "most pins have fallen from the best conductor", 20, GREEN)
f.save(os.path.join(OUT, "fig20-1-comparing-conductors.png"))

# ---------------- Figure 20.2: water is a poor conductor - ice at the bottom, boiling at the top
f = Fig(760, 560)
tx, top, bot, w = 300, 90, 470, 70
# water fill
f.add('<path d="M%d,%d L%d,%d A35,35 0 0 0 %d,%d L%d,%d z" fill="%s" fill-opacity="0.25"/>' % (tx, top + 30, tx, bot, tx + w, bot, tx + w, top + 30, BLUE))
# test tube outline (open top, rounded bottom), tilted look avoided for clarity
f.add('<path d="M%d,%d L%d,%d A35,35 0 0 0 %d,%d L%d,%d" fill="none" stroke="%s" stroke-width="3.5"/>'
      % (tx, top, tx, bot, tx + w, bot, tx + w, top, NAVY))
# ice + gauze weight at bottom
f.add('<rect x="%d" y="%d" width="40" height="34" rx="4" fill="#EBF8FF" stroke="%s" stroke-width="2.5"/>' % (tx + 15, bot - 30, BLUE))
for k in range(5):
    line(f, tx + 6, bot - 40 - k * 0, tx + w - 6, bot - 40, GREY, 3)
line(f, tx + 6, bot - 46, tx + w - 6, bot - 46, GREY, 3)
# bubbles near top
random.seed(3)
for k in range(9):
    f.add('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#ffffff" stroke="%s" stroke-width="2"/>'
          % (tx + 12 + random.random() * (w - 24), top + 45 + random.random() * 60, 4 + random.random() * 3, BLUE))
# flame heating near the top, from the side
flame(f, tx + w + 26, top + 140, 80, 40)
f.add('<rect x="%d" y="%d" width="22" height="150" fill="%s"/>' % (tx + w + 15, top + 142, GREY))
f.add('<rect x="%d" y="%d" width="70" height="14" rx="3" fill="%s"/>' % (tx + w - 9, top + 292, NAVY))
f.text(tx + w + 60, top + 120, "Bunsen flame", 18, ORANGE, "start")
f.text(tx + w + 60, top + 144, "heats the top", 18, ORANGE, "start")
# labels
line(f, tx - 10, top + 75, tx - 70, top + 75, NAVY, 2)
f.text(tx - 78, top + 70, "water boiling", 19, RED, "end")
f.text(tx - 78, top + 94, "at the top", 19, RED, "end")
line(f, tx + 10, bot - 13, tx - 70, bot - 13, NAVY, 2)
f.text(tx - 78, bot - 18, "ice still solid", 19, BLUE, "end")
f.text(tx - 78, bot + 6, "at the bottom", 19, BLUE, "end")
line(f, tx + 4, bot - 46, tx - 70, bot - 70, NAVY, 2)
f.text(tx - 78, bot - 74, "metal gauze keeps", 18, GREY, "end")
f.text(tx - 78, bot - 52, "the ice down", 18, GREY, "end")
f.text(380, 40, "Water is a poor thermal conductor", 22, NAVY)
f.save(os.path.join(OUT, "fig20-2-water-poor-conductor.png"))

# ---------------- Figure 20.3 (Supplement): lattice vibrations vs free electrons
f = Fig(880, 520)
def lattice(x0, y0, metal):
    for i in range(7):
        for j in range(4):
            x, y = x0 + i * 52, y0 + j * 52
            amp = (6 - i) * 2.2  # bigger vibration near the hot (left) end
            if amp > 0:
                f.add('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="4,3"/>'
                      % (x, y, 17 + amp, 17 + amp * 0.5, RED))
            f.add('<circle cx="%.1f" cy="%.1f" r="16" fill="%s"/>' % (x, y, "#A0AEC0"))
    if metal:
        for k in range(12):
            ex = x0 + 8 + (k % 6) * 58 + (k // 6) * 20
            ey = y0 + 26 + (k // 6) * 104
            f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (ex, ey, BLUE))
        arrow(f, x0 + 20, y0 + 26, x0 + 300, y0 + 26, BLUE, 3, 13)
        arrow(f, x0 + 40, y0 + 130, x0 + 280, y0 + 130, BLUE, 3, 13)
# panel (a) non-metal
lattice(70, 150, False)
f.text(225, 60, "(a) non-metal: lattice vibrations only", 19, NAVY)
f.text(225, 86, "energy passed atom to atom (slow)", 18, GREY)
f.text(70, 380, "hot end", 18, RED, "middle")
f.text(382, 380, "cold end", 18, BLUE, "middle")
arrow(f, 110, 410, 340, 410, ORANGE, 4, 16)
f.text(225, 445, "energy", 18, ORANGE)
# panel (b) metal
lattice(500, 150, True)
f.text(660, 60, "(b) metal: vibrations + free electrons", 19, NAVY)
f.text(660, 86, "electrons carry energy quickly", 18, GREY)
f.text(500, 380, "hot end", 18, RED, "middle")
f.text(812, 380, "cold end", 18, BLUE, "middle")
arrow(f, 540, 410, 770, 410, ORANGE, 7, 22)
f.text(655, 445, "energy (faster)", 18, ORANGE)
# key
f.add('<circle cx="250" cy="490" r="7" fill="%s"/>' % BLUE); f.text(264, 496, "free electron", 17, BLUE, "start")
f.add('<circle cx="440" cy="490" r="9" fill="#A0AEC0"/>'); f.text(456, 496, "atom / ion", 17, NAVY, "start")
f.add('<ellipse cx="590" cy="490" rx="14" ry="9" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="4,3"/>' % RED)
f.text(612, 496, "vibration", 17, RED, "start")
f.save(os.path.join(OUT, "fig20-3-conduction-mechanisms.png"))
