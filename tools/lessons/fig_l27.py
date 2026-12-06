"""Figures for Lesson 27 (Thin Lenses). Run: python3 fig_l27.py
Ray diagrams are computed from the thin-lens geometry (rays through the centre, parallel rays through F)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from figkit import line, head, arrow, polyline
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(27))
GLASS = "#BEE3F8"

def lens(f, x, y, h, kind):
    """Lens symbol: converging = double convex outline; diverging = double concave outline."""
    if kind == "conv":
        f.add('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f Q%.1f,%.1f %.1f,%.1f z" fill="%s" fill-opacity="0.8" stroke="%s" stroke-width="2.5"/>'
              % (x, y - h, x + 22, y, x, y + h, x - 22, y, x, y - h, GLASS, NAVY))
    else:
        f.add('<path d="M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f z" fill="%s" fill-opacity="0.8" stroke="%s" stroke-width="2.5"/>'
              % (x - 14, y - h, x + 14, y - h, x + 2, y, x + 14, y + h, x - 14, y + h, x - 2, y, x - 14, y - h, GLASS, NAVY))

def seg(f, P, Q, c=RED, w=2.8, arrowmid=True, dash=None):
    line(f, P[0], P[1], Q[0], Q[1], c, w, dash)
    if arrowmid and not dash:
        head(f, (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2, math.atan2(Q[1] - P[1], Q[0] - P[0]), c, 13)

def obj_arrow(f, x, y, h, c=NAVY, dash=None, w=4):
    line(f, x, y, x, y - h, c, w, dash)
    head(f, x, y - h, -math.pi / 2 if h > 0 else math.pi / 2, c, 16)

def axis(f, x0, x1, y):
    line(f, x0, y, x1, y, GREY, 2)

def focus_marks(f, x, y, fpx, two=True):
    for s in (-1, 1):
        f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x + s * fpx, y, NAVY))
        f.text(x + s * fpx, y + 26, "F", 17, NAVY)
        if two:
            f.add('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (x + s * 2 * fpx, y, GREY))
            f.text(x + s * 2 * fpx, y + 26, "2F", 15, GREY)

# ---------------- Figure 27.1: converging and diverging lenses on a parallel beam
f = Fig(940, 400)
for ox, kind, title in ((20, "conv", "(a) Converging lens"), (490, "div", "(b) Diverging lens")):
    Lx, Ay, fp = ox + 190, 210, 150
    axis(f, ox, ox + 430, Ay)
    lens(f, Lx, Ay, 120, kind)
    f.text(ox + 215, 40, title, 19, NAVY)
    for yy in (-90, -45, 45, 90):
        seg(f, (ox + 20, Ay + yy), (Lx, Ay + yy), RED, 2.5)
        if kind == "conv":
            F = (Lx + fp, Ay)
            dx, dy = F[0] - Lx, F[1] - (Ay + yy); L = math.hypot(dx, dy)
            seg(f, (Lx, Ay + yy), (Lx + dx / L * 230, Ay + yy + dy / L * 230), RED, 2.5)
        else:
            F = (Lx - fp, Ay)
            dx, dy = Lx - F[0], (Ay + yy) - F[1]; L = math.hypot(dx, dy)
            seg(f, (Lx, Ay + yy), (Lx + dx / L * 130, Ay + yy + dy / L * 130), RED, 2.5)
            line(f, F[0], F[1], Lx, Ay + yy, RED, 1.8, "6,6")
    f.add('<circle cx="%.1f" cy="%.1f" r="6" fill="%s"/>' % (F[0], F[1], NAVY))
    f.text(F[0], F[1] + 30, "F", 18, NAVY)
    xa, xb = sorted((Lx, F[0]))
    line(f, xa, Ay + 140, xb, Ay + 140, NAVY, 2); head(f, xb, Ay + 140, 0, NAVY, 11); head(f, xa, Ay + 140, math.pi, NAVY, 11)
    f.text((xa + xb) / 2, Ay + 168, "focal length f", 16, NAVY)
f.text(705, 384, "", 14, NAVY)
f.save(os.path.join(OUT, "fig27-1-parallel-beams.png"))

# ---------------- Figure 27.2: real images by a converging lens
def real_panel(f, ox, oy, u_cm, title, fcm=10.0, s=9.0, h_cm=4.0):
    Lx, Ay = ox + 270, oy + 150
    v_cm = u_cm * fcm / (u_cm - fcm)
    hi_cm = -h_cm * v_cm / u_cm
    axis(f, ox + 10, ox + 640, Ay)
    lens(f, Lx, Ay, 105, "conv")
    focus_marks(f, Lx, Ay, fcm * s)
    O = (Lx - u_cm * s, Ay); T = (O[0], Ay - h_cm * s)
    I = (Lx + v_cm * s, Ay); Ti = (I[0], Ay - hi_cm * s)
    obj_arrow(f, O[0], Ay, h_cm * s, NAVY)
    obj_arrow(f, I[0], Ay, hi_cm * s, ORANGE)
    # ray 1: parallel then through F
    seg(f, T, (Lx, T[1])); seg(f, (Lx, T[1]), Ti)
    # ray 2: through the centre
    seg(f, T, Ti, BLUE)
    # ray 3: through F on the object side, then parallel
    yl = Ay - h_cm * s * (fcm / (u_cm - fcm)) * -1  # where the ray through F meets the lens
    yl = T[1] + (Ay - T[1]) * (u_cm * s) / ((u_cm - fcm) * s)
    seg(f, T, (Lx, yl), GREEN); seg(f, (Lx, yl), (Ti[0], yl), GREEN)
    f.text(ox + 320, oy + 10, title, 18, NAVY)
    f.text(O[0], T[1] - 14, "object", 15, NAVY)
    f.text(I[0] + 8, Ti[1] + 20, "image", 15, ORANGE, "start")
    return v_cm, hi_cm
f = Fig(680, 720)
r1 = real_panel(f, 10, 40, 25.0, "(a) Object beyond 2F: image diminished, inverted, real")
r2 = real_panel(f, 10, 400, 15.0, "(b) Object between F and 2F: image enlarged, inverted, real")
f.save(os.path.join(OUT, "fig27-2-real-images.png"))
print("real images v, h:", r1, r2)

# ---------------- Figure 27.3: virtual images - magnifying glass and diverging lens
f = Fig(940, 430)
# (a) converging lens, object inside F
fcm, s, u, h = 10.0, 13.0, 6.0, 3.0
ox = 10; Lx, Ay = ox + 300, 250
v = u * fcm / (u - fcm)          # negative: virtual, same side as object
hi = -h * v / u                  # positive: upright
axis(f, ox, ox + 450, Ay)
lens(f, Lx, Ay, 110, "conv")
focus_marks(f, Lx, Ay, fcm * s, two=False)
T = (Lx - u * s, Ay - h * s); Ti = (Lx + v * s, Ay - hi * s)
obj_arrow(f, T[0], Ay, h * s, NAVY)
obj_arrow(f, Ti[0], Ay, hi * s, ORANGE, "7,5", 3)
Fr = (Lx + fcm * s, Ay)
seg(f, T, (Lx, T[1])); dx, dy = Fr[0] - Lx, Fr[1] - T[1]; L = math.hypot(dx, dy)
seg(f, (Lx, T[1]), (Lx + dx / L * 190, T[1] + dy / L * 190))
line(f, Lx, T[1], Ti[0], Ti[1], RED, 1.8, "6,6")
dx, dy = Lx - T[0], Ay - T[1]; L = math.hypot(dx, dy)
seg(f, T, (Lx + dx / L * 150, Ay + dy / L * 150), BLUE)
line(f, T[0], T[1], Ti[0], Ti[1], BLUE, 1.8, "6,6")
f.text(T[0] + 4, Ay + 48, "object", 15, NAVY)
f.text(Ti[0] - 6, Ti[1] - 12, "virtual image", 15, ORANGE, "start")
f.text(230, 40, "(a) Converging lens, object inside F", 18, NAVY)
f.text(230, 64, "(magnifying glass)", 16, GREY)
print("magnifier v, h:", v, hi)
# (b) diverging lens
fcm, s, u, h = 10.0, 13.0, 14.0, 6.0
ox = 480; Lx, Ay = ox + 300, 250
v = -u * fcm / (u + fcm)          # virtual, same side
hi = h * (-v) / u
axis(f, ox, ox + 450, Ay)
lens(f, Lx, Ay, 110, "div")
for sgn in (-1, 1):
    f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (Lx + sgn * fcm * s, Ay, NAVY)); f.text(Lx + sgn * fcm * s, Ay + 26, "F", 17, NAVY)
T = (Lx - u * s, Ay - h * s); Ti = (Lx + v * s, Ay - hi * s)
obj_arrow(f, T[0], Ay, h * s, NAVY)
obj_arrow(f, Ti[0], Ay, hi * s, ORANGE, "7,5", 3)
Fl = (Lx - fcm * s, Ay)
seg(f, T, (Lx, T[1])); dx, dy = Lx - Fl[0], T[1] - Fl[1]; L = math.hypot(dx, dy)
seg(f, (Lx, T[1]), (Lx + dx / L * 150, T[1] + dy / L * 150))
line(f, Fl[0], Fl[1], Lx, T[1], RED, 1.8, "6,6")
dx, dy = Lx - T[0], Ay - T[1]; L = math.hypot(dx, dy)
seg(f, T, (Lx + dx / L * 150, Ay + dy / L * 150), BLUE)
f.text(T[0], T[1] - 12, "object", 15, NAVY)
f.text(Ti[0] + 10, Ay + 52, "virtual image", 15, ORANGE, "middle")
f.text(705, 40, "(b) Diverging lens", 18, NAVY)
f.text(705, 64, "(image always virtual, upright, diminished)", 16, GREY)
f.save(os.path.join(OUT, "fig27-3-virtual-images.png"))
print("diverging v, h:", v, hi)

# ---------------- Figure 27.4: short sight and long sight, with correction
f = Fig(940, 560)
def eye(cx, cy):
    f.add('<circle cx="%.1f" cy="%.1f" r="70" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (cx, cy, NAVY))
    f.add('<path d="M%.1f,%.1f A70,70 0 0,1 %.1f,%.1f" fill="none" stroke="%s" stroke-width="7"/>' % (cx + 40, cy - 57, cx + 40, cy + 57, RED))
    f.add('<ellipse cx="%.1f" cy="%.1f" rx="9" ry="30" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - 52, cy, GLASS, NAVY))
    return cx - 52, cx + 70          # lens x, retina x
def panel(ox, oy, title, defect, corrected):
    cx, cy = ox + 330, oy + 120
    lx, rx = eye(cx, cy)
    f.text(ox + 225, oy + 10, title, 17, NAVY)
    if defect == "short":
        src = None; focus = rx - 40 if not corrected else rx
    else:
        focus = rx + 45 if not corrected else rx
    if corrected:
        L2 = lx - 70
        lens(f, L2, cy, 55, "div" if defect == "short" else "conv")
    for yy in (-32, 32):
        if defect == "short":
            start = (ox + 30, cy + yy)                            # parallel rays from a distant object
            if corrected:
                k = lx - 70; spread = yy * 1.25
                seg(f, start, (k, cy + yy), RED, 2.5); seg(f, (k, cy + yy), (lx, cy + spread), RED, 2.5)
                seg(f, (lx, cy + spread), (focus, cy), RED, 2.5, False)
            else:
                seg(f, start, (lx, cy + yy), RED, 2.5)
                seg(f, (lx, cy + yy), (focus, cy), RED, 2.5, False)
                ext = (focus + (focus - lx) * 0.45, cy - yy * 0.45)
                seg(f, (focus, cy), ext, RED, 2.5, False)
        else:
            P = (ox + 110, cy)                                    # near object (a point)
            if corrected:
                k = lx - 70; ya = yy * 0.75
                seg(f, P, (k, cy + ya), RED, 2.5); seg(f, (k, cy + ya), (lx, cy + yy * 0.85), RED, 2.5)
                seg(f, (lx, cy + yy * 0.85), (focus, cy), RED, 2.5, False)
            else:
                seg(f, P, (lx, cy + yy), RED, 2.5)
                seg(f, (lx, cy + yy), (rx - 4, cy + yy * (1 - (rx - 4 - lx) / (focus - lx))), RED, 2.5, False)
                line(f, rx - 4, cy + yy * (1 - (rx - 4 - lx) / (focus - lx)), focus, cy, RED, 1.8, "5,5")
    if defect == "long":
        f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (ox + 110, cy, NAVY))
        f.text(ox + 110, cy + 26, "near object", 14, NAVY)
    f.text(ox + 225, oy + 222, ("focus in front of retina" if defect == "short" else "focus behind retina") if not corrected else "focused on retina", 15, RED if not corrected else GREEN)
panel(0, 20, "(a) Short sight: distant object", "short", False)
panel(470, 20, "(b) Corrected with a diverging lens", "short", True)
panel(0, 300, "(c) Long sight: near object", "long", False)
panel(470, 300, "(d) Corrected with a converging lens", "long", True)
f.save(os.path.join(OUT, "fig27-4-sight-correction.png"))
