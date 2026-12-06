"""Figures for Lesson 24 (General Properties of Waves). Run: python3 fig_l24.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from figkit import line, head, arrow, darrow, polyline, clip_rect, arc
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(24))

# ---------------- Figure 24.1: transverse wave on a rope, longitudinal wave on a spring
f = Fig(900, 600)
# (a) rope
y0, A, lam, x0, x1 = 150, 50, 240, 80, 800
pts = [(x, y0 - A * math.sin(2 * math.pi * (x - x0) / lam)) for x in np.linspace(x0, x1, 400)]
polyline(f, pts, BLUE, 4)
line(f, x0, y0, x1, y0, GREY, 1.5, "6,6")
f.text(40, 40, "(a) Transverse wave on a rope", 20, NAVY, "start")
xp = x0 + lam * 1.25 + lam   # a trough position? choose a particle
xp = x0 + 2 * lam
f.add('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (xp, y0, RED))
darrow(f, xp, y0 - 60, xp, y0 + 60, RED, 3)
f.text(xp - 16, y0 - 50, "rope vibrates", 16, RED, "end")
f.text(xp - 16, y0 - 30, "up and down", 16, RED, "end")
arrow(f, 560, 250, 760, 250, ORANGE, 4, 16)
f.text(660, 278, "direction of travel", 16, ORANGE)
f.text(x0 + lam / 4, y0 - A - 12, "crest", 16, NAVY)
f.text(x0 + 3 * lam / 4, y0 + A + 26, "trough", 16, NAVY)
# (b) spring
yb = 420
f.text(40, 330, "(b) Longitudinal wave on a spring", 20, NAVY, "start")
lamb, amp = 240, 26
for k in range(60):
    xr = x0 + k * (x1 - x0) / 59
    x = xr + amp * math.sin(2 * math.pi * (xr - x0) / lamb)
    line(f, x, yb - 40, x, yb + 40, BLUE, 3)
for n in range(3):
    xc = x0 + lamb / 2 + n * lamb
    f.text(xc, yb - 52, "C", 17, RED)
    f.text(xc + lamb / 2 if xc + lamb / 2 < x1 else xc - lamb / 2, yb - 52, "R", 17, GREEN)
darrow(f, 380, yb + 70, 460, yb + 70, RED, 3)
f.text(420, yb + 100, "coils vibrate backwards and forwards", 16, RED)
arrow(f, 560, yb + 70, 760, yb + 70, ORANGE, 4, 16)
f.text(660, yb + 100, "direction of travel", 16, ORANGE)
f.text(450, 585, "C = compression (coils close together)    R = rarefaction (coils far apart)", 16, NAVY)
f.save(os.path.join(OUT, "fig24-1-transverse-longitudinal.png"))

# ---------------- Figure 24.2: displacement-distance graph with wavelength and amplitude
f = Fig(900, 470)
ax = Axes(f, (100, 80, 640, 300), (0, 1.0), (-4.5, 4.5))
ax.grid([k / 10 for k in range(11)], range(-4, 5, 1))
ax.axes([0.1, 0.3, 0.5, 0.7, 0.9], [-3, 0, 3], "distance / m", "displacement / cm", origin=False)
ax.func(lambda x: 3 * math.sin(2 * math.pi * x / 0.40), BLUE, 4)
# wavelength between crests at 0.1 and 0.5
ax.line(0.1, 3, 0.1, 4.0, GREY, 1.5, "4,4"); ax.line(0.5, 3, 0.5, 4.0, GREY, 1.5, "4,4")
X1, X2, Y = ax.X(0.1), ax.X(0.5), ax.Y(3.9)
darrow(f, X1, Y, X2, Y, RED, 2.5)
f.text((X1 + X2) / 2, Y - 10, "wavelength λ", 17, RED)
# amplitude at crest 0.9
darrow(f, ax.X(0.9), ax.Y(0), ax.X(0.9), ax.Y(3), GREEN, 2.5)
f.text(ax.X(0.9) + 10, ax.Y(1.5), "amplitude", 17, GREEN, "start")
ax.label(0.3, -3, "trough", dy=28, size=16)
ax.label(0.5, 3, "crest", dx=34, dy=-4, size=16)
f.save(os.path.join(OUT, "fig24-2-wavelength-amplitude.png"))

# ---------------- Figure 24.3: (a) reflection at a plane barrier (b) refraction at a change of depth
f = Fig(940, 470)
# (a) reflection: barrier along the bottom; ray in and out at 40 degrees to the normal
f.text(220, 34, "(a) Reflection", 20, NAVY)
bx0, bx1, by = 30, 420, 400
f.add('<rect x="%d" y="%d" width="%d" height="14" fill="%s"/>' % (bx0, by, bx1 - bx0, GREY))
f.text(225, by + 44, "plane barrier", 16, NAVY)
th = math.radians(40)
P = (225, by)
din = (math.sin(th), math.cos(th))           # travelling down-right
dout = (math.sin(th), -math.cos(th))         # up-right
lam = 34; L = 90
line(f, P[0], P[1], P[0], P[1] - 300, GREY, 1.5, "6,5")
for n in range(2, 9):
    s = n * lam
    c = (P[0] - din[0] * s, P[1] - din[1] * s)          # incident wavefront centres
    ux, uy = din[1], -din[0]
    line(f, c[0] - ux * L / 2, c[1] - uy * L / 2, c[0] + ux * L / 2, c[1] + uy * L / 2, BLUE, 3)
for n in range(2, 9):
    s = n * lam
    c = (P[0] + dout[0] * s, P[1] + dout[1] * s)
    ux, uy = dout[1], -dout[0]
    line(f, c[0] - ux * L / 2, c[1] - uy * L / 2, c[0] + ux * L / 2, c[1] + uy * L / 2, GREEN, 3)
arrow(f, P[0] - din[0] * 290, P[1] - din[1] * 290, P[0] - din[0] * 10, P[1] - din[1] * 10, RED, 2.5)
arrow(f, P[0], P[1], P[0] + dout[0] * 290, P[1] + dout[1] * 290, RED, 2.5)
f.text(60, 70, "incident", 16, BLUE, "start")
f.text(390, 70, "reflected", 16, GREEN, "end")
# (b) refraction: deep water above, shallow water below the boundary
ox, oy, W, H = 500, 60, 420, 360
yb_ = oy + 170
f.text(ox + W / 2, 34, "(b) Refraction", 20, NAVY)
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.10"/>' % (ox, oy, W, yb_ - oy, BLUE))
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity="0.30"/>' % (ox, yb_, W, oy + H - yb_, BLUE))
clip_rect(f, "deep", ox, oy, W, yb_ - oy)
clip_rect(f, "shallow", ox, yb_, W, oy + H - yb_)
i = math.radians(40); l1 = 36.0; l2 = l1 * 2 / 3
r = math.asin(math.sin(i) * l2 / l1)
for n in range(-30, 40):
    # region 1: x sin i + y cos i = n l1  (lines perpendicular to the direction of travel)
    c0 = n * l1
    xa, xb = ox - 50, ox + W + 50
    ya = (c0 - xa * math.sin(i)) / math.cos(i); yb2 = (c0 - xb * math.sin(i)) / math.cos(i)
    line(f, xa, ya, xb, yb2, NAVY, 2.5, extra=' clip-path="url(#deep)"')
for n in range(-60, 60):
    # region 2: phase continuous at the boundary
    k = n - yb_ * math.cos(i) / l1
    c0 = l2 * k
    xa, xb = ox - 50, ox + W + 50
    ya = yb_ + (c0 - xa * math.sin(r)) / math.cos(r); yb2 = yb_ + (c0 - xb * math.sin(r)) / math.cos(r)
    line(f, xa, ya, xb, yb2, NAVY, 2.5, extra=' clip-path="url(#shallow)"')
f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2"/>' % (ox, oy, W, H, NAVY))
line(f, ox, yb_, ox + W, yb_, NAVY, 3)
Q = (ox + 190, yb_)
line(f, Q[0], Q[1] - 140, Q[0], Q[1] + 150, GREY, 1.5, "6,5")
arrow(f, Q[0] - 150 * math.sin(i), Q[1] - 150 * math.cos(i), Q[0], Q[1], RED, 3)
arrow(f, Q[0], Q[1], Q[0] + 160 * math.sin(r), Q[1] + 160 * math.cos(r), RED, 3)
f.text(ox + W - 10, oy + 30, "deep water: faster", 16, NAVY, "end")
f.text(ox + W - 10, oy + H - 14, "shallow water: slower, shorter λ", 16, NAVY, "end")
f.save(os.path.join(OUT, "fig24-3-reflection-refraction.png"))
print("r =", math.degrees(r))

# ---------------- Figure 24.4: diffraction - narrow gap, wide gap, edge
f = Fig(960, 420)
lam = 26
def panel(ox, title, kind):
    W = 290; by = 170
    f.text(ox + W / 2, 30, title, 18, NAVY)
    for n in range(1, 4):                              # incoming plane wavefronts
        line(f, ox + 10, by - n * lam, ox + W - 10, by - n * lam, BLUE, 3)
    if kind == "narrow":
        g0, g1 = ox + W / 2 - 14, ox + W / 2 + 14
    elif kind == "wide":
        g0, g1 = ox + 50, ox + W - 50
    else:
        g0, g1 = ox + W / 2, ox + W + 0
    f.add('<rect x="%.1f" y="%d" width="%.1f" height="12" fill="%s"/>' % (ox, by - 6, g0 - ox, NAVY))
    if kind != "edge":
        f.add('<rect x="%.1f" y="%d" width="%.1f" height="12" fill="%s"/>' % (g1, by - 6, ox + W - g1, NAVY))
    for n in range(1, {"narrow": 6, "wide": 7, "edge": 7}[kind]):
        R = n * lam
        if kind == "narrow":
            arc(f, (g0 + g1) / 2, by, R, math.radians(8), math.radians(172), BLUE, 3)
        elif kind == "wide":
            line(f, g0, by + R, g1, by + R, BLUE, 3)
            arc(f, g0, by, R, math.radians(90), math.radians(90 + 20), BLUE, 3)
            arc(f, g1, by, R, math.radians(90 - 20), math.radians(90), BLUE, 3)
        else:
            line(f, g0, by + R, ox + W - 10, by + R, BLUE, 3)
            arc(f, g0, by, R, math.radians(90), math.radians(90 + 45), BLUE, 3)
    return by
panel(20, "(a) Gap similar to λ", "narrow")
panel(335, "(b) Gap much wider than λ", "wide")
by = panel(650, "(c) Waves at an edge", "edge")
f.text(165, 395, "strong spreading", 16, RED)
f.text(480, 395, "little spreading", 16, RED)
f.text(795, 395, "waves bend into the shadow", 16, RED)
f.save(os.path.join(OUT, "fig24-4-diffraction.png"))
