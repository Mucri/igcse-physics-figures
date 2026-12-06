"""Figures for Lesson 31 (Simple Phenomena of Magnetism). Run: python3 fig_l31.py
Field lines are traced numerically from a pole (monopole-pair) model of each magnet."""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(31))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=13):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def B(p, poles):
    bx = by = 0.0
    for (x, y, q) in poles:
        dx, dy = p[0] - x, p[1] - y
        r3 = (dx * dx + dy * dy) ** 1.5 + 1e-9
        bx += q * dx / r3; by += q * dy / r3
    return bx, by

def trace(start, poles, box, step=2.0, nmax=3000, sign=1):
    pts = [start]; p = start
    for _ in range(nmax):
        bx, by = B(p, poles); m = math.hypot(bx, by)
        if m == 0: break
        p = (p[0] + sign * step * bx / m, p[1] + sign * step * by / m)
        pts.append(p)
        if not (box[0] < p[0] < box[2] and box[1] < p[1] < box[3]): break
        if any(q < 0 and math.hypot(p[0] - x, p[1] - y) < 6 for (x, y, q) in poles): break
    return pts

def draw_line(f, pts, color=BLUE, arrow_at=0.5, w=2.5):
    if len(pts) < 4: return
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (" ".join("%.1f,%.1f" % q for q in pts), color, w))
    k = int(len(pts) * arrow_at); k = max(1, min(k, len(pts) - 2))
    a = math.atan2(pts[k + 1][1] - pts[k - 1][1], pts[k + 1][0] - pts[k - 1][0])
    head(f, pts[k][0], pts[k][1], a, color, 13)

def magnet(f, cx, cy, w=160, h=50, left="N"):
    cN, cS = (RED, BLUE) if left == "N" else (BLUE, RED)
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (cx - w / 2, cy - h / 2, w / 2, h, cN))
    f.add('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (cx, cy - h / 2, w / 2, h, cS))
    f.add('<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="none" stroke="%s" stroke-width="2.5"/>' % (cx - w / 2, cy - h / 2, w, h, NAVY))
    f.text(cx - w / 4, cy + 9, left, 24, "#FFFFFF", halo=False)
    f.text(cx + w / 4, cy + 9, "S" if left == "N" else "N", 24, "#FFFFFF", halo=False)

# ---------------- Figure 31.1: field of a bar magnet, with plotting compasses
f = Fig(900, 600)
cx, cy = 450, 300; a = 62
poles = [(cx - a, cy, 1.0), (cx + a, cy, -1.0)]
box = (10, 10, 890, 590)
f.add('<defs><clipPath id="fld"><rect x="0" y="0" width="900" height="555"/></clipPath></defs>')
f.add('<g clip-path="url(#fld)">')
seeds = [((cx - a + 8 * math.cos(t), cy + 8 * math.sin(t)), 1) for t in np.linspace(0, 2 * math.pi, 26, endpoint=False)]
esc = []
for t in np.linspace(0, 2 * math.pi, 26, endpoint=False):
    q = trace((cx - a + 8 * math.cos(t), cy + 8 * math.sin(t)), poles, box)[-1]
    if not (box[0] < q[0] < box[2] and box[1] < q[1] < box[3]): esc.append(t)
seeds += [((cx + a + 8 * math.cos(math.pi - t), cy + 8 * math.sin(math.pi - t)), -1) for t in esc]
for s, sg in seeds:
    pts = trace(s, poles, box, sign=sg)
    if sg < 0:
        if box[0] < pts[-1][0] < box[2] and box[1] < pts[-1][1] < box[3]: continue
        pts = pts[::-1]
    # skip the part inside the magnet body
    pts = [q for q in pts if not (cx - 80 < q[0] < cx + 80 and cy - 25 < q[1] < cy + 25)]
    # split into continuous runs
    runs, cur = [], []
    for q in pts:
        if cur and math.hypot(q[0] - cur[-1][0], q[1] - cur[-1][1]) > 5:
            runs.append(cur); cur = []
        cur.append(q)
    if cur: runs.append(cur)
    for r in runs:
        draw_line(f, r, BLUE, 0.5)
f.add('</g>')
magnet(f, cx, cy)
# compasses
def compass(x, y):
    bx, by = B((x, y), poles); ang = math.atan2(by, bx)
    f.add('<circle cx="%.1f" cy="%.1f" r="16" fill="#FFFFFF" stroke="%s" stroke-width="2"/>' % (x, y, NAVY))
    dx, dy = 12 * math.cos(ang), 12 * math.sin(ang)
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x + dx, y + dy, x - 4 * math.sin(ang), y + 4 * math.cos(ang), x + 4 * math.sin(ang), y - 4 * math.cos(ang), RED))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x - dx, y - dy, x - 4 * math.sin(ang), y + 4 * math.cos(ang), x + 4 * math.sin(ang), y - 4 * math.cos(ang), GREY))
for (x, y) in [(450, 150), (300, 200), (600, 200), (700, 300), (200, 300), (450, 450)]:
    compass(x, y)
f.text(450, 585, "Field lines go from N to S outside the magnet; red compass tips point along the field.", 16, NAVY)
f.save(os.path.join(OUT, "fig31-2-bar-magnet-field.png"))

# ---------------- Figure 31.2: two magnets - (a) N facing S: attraction (b) N facing N: repulsion, neutral point
f = Fig(940, 520)
def pair(ox, attract, title):
    W, H = 440, 400; cy = 80 + H / 2
    c1, c2 = ox + 90, ox + W - 90
    a = 40
    if attract:
        poles = [(c1 - a, cy, 1), (c1 + a, cy, -1), (c2 - a, cy, 1), (c2 + a, cy, -1)]
    else:
        poles = [(c1 - a, cy, -1), (c1 + a, cy, 1), (c2 - a, cy, 1), (c2 + a, cy, -1)]
    box = (ox, 80, ox + W, 80 + H)
    starts = [(x, y, q) for (x, y, q) in poles if q > 0]
    for (x, y, q) in starts:
        for ang in np.linspace(0, 2 * math.pi, 16, endpoint=False):
            s = (x + 7 * math.cos(ang), y + 7 * math.sin(ang))
            pts = trace(s, poles, box, 2.0, 2500)
            pts = [p for p in pts if not any(abs(p[0] - c) < 62 and abs(p[1] - cy) < 22 for c in (c1, c2))]
            runs, cur = [], []
            for p in pts:
                if cur and math.hypot(p[0] - cur[-1][0], p[1] - cur[-1][1]) > 5:
                    runs.append(cur); cur = []
                cur.append(p)
            if cur: runs.append(cur)
            for r in runs:
                draw_line(f, r, BLUE, 0.5, 2.2)
    magnet(f, c1, cy, 120, 40, "S" if not attract else "N")
    magnet(f, c2, cy, 120, 40, "N")
    if not attract:
        f.add('<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="%s" stroke-width="3"/>' % ((c1 + c2) / 2, cy, ORANGE))
        f.text((c1 + c2) / 2, cy + 120, "neutral point X", 16, ORANGE)
        line(f, (c1 + c2) / 2, cy + 102, (c1 + c2) / 2, cy + 10, ORANGE, 2)
    f.text(ox + W / 2, 50, title, 19, NAVY)
pair(20, True, "(a) N facing S: attraction")
pair(480, False, "(b) N facing N: repulsion")
f.save(os.path.join(OUT, "fig31-3-attraction-repulsion.png"))

# ---------------- Figure 31.3: (a) induced magnetism in iron nails (b) an electromagnet
f = Fig(940, 480)
f.text(230, 40, "(a) Induced magnetism", 19, NAVY)
# magnet vertical, N at bottom
f.add('<rect x="200" y="70" width="60" height="70" fill="%s"/>' % BLUE)
f.add('<rect x="200" y="140" width="60" height="70" fill="%s"/>' % RED)
f.add('<rect x="200" y="70" width="60" height="140" fill="none" stroke="%s" stroke-width="2.5"/>' % NAVY)
f.text(230, 115, "S", 22, "#FFFFFF", halo=False); f.text(230, 185, "N", 22, "#FFFFFF", halo=False)
for k, top in enumerate([212, 312]):
    f.add('<rect x="222" y="%d" width="16" height="96" fill="%s" stroke="%s" stroke-width="2"/>' % (top, GREY, NAVY))
    f.add('<path d="M214,%d L246,%d L230,%d z" fill="%s"/>' % (top + 96, top + 96, top + 112, GREY))
    f.text(254, top + 18, "S", 18, BLUE, "start"); f.text(254, top + 92, "N", 18, RED, "start")
f.text(150, 270, "iron nails", 16, NAVY, "end")
f.text(150, 292, "(magnetic", 15, GREY, "end")
f.text(150, 312, "material)", 15, GREY, "end")
f.text(320, 290, "induced poles:", 15, NAVY, "start")
f.text(320, 310, "S next to the magnet's N", 15, NAVY, "start")
f.text(230, 460, "Remove the magnet: soft iron nails lose their magnetism.", 15, NAVY)
# (b) electromagnet
ox = 520
f.text(ox + 190, 40, "(b) Electromagnet", 19, NAVY)
f.add('<rect x="%d" y="190" width="260" height="30" fill="%s" stroke="%s" stroke-width="2"/>' % (ox + 60, GREY, NAVY))
for k in range(14):
    x = ox + 80 + k * 16
    f.add('<ellipse cx="%d" cy="205" rx="6" ry="24" fill="none" stroke="%s" stroke-width="3"/>' % (x, ORANGE))
f.add('<polyline points="%d,205 %d,205 %d,330 %d,330" fill="none" stroke="%s" stroke-width="3"/>' % (ox + 80, ox + 40, ox + 40, ox + 160, NAVY))
f.add('<polyline points="%d,205 %d,205 %d,330 %d,330" fill="none" stroke="%s" stroke-width="3"/>' % (ox + 288, ox + 340, ox + 340, ox + 220, NAVY))
line(f, ox + 160, 312, ox + 160, 348, NAVY, 3); line(f, ox + 175, 320, ox + 175, 340, NAVY, 6)
line(f, ox + 200, 322, ox + 220, 330, NAVY, 3)
f.add('<circle cx="%d" cy="330" r="4" fill="%s"/><circle cx="%d" cy="330" r="4" fill="%s"/>' % (ox + 198, NAVY, ox + 222, NAVY))
line(f, ox + 175, 330, ox + 198, 330, NAVY, 3)
f.text(ox + 168, 380, "battery", 15, NAVY)
f.text(ox + 222, 360, "switch", 15, NAVY, "start")
f.text(ox + 190, 150, "coil of insulated wire", 16, ORANGE)
f.text(ox + 190, 260, "soft iron core", 16, NAVY)
f.text(ox + 190, 420, "Switch on: the core becomes a magnet.", 15, NAVY)
f.text(ox + 190, 442, "Switch off: it loses its magnetism.", 15, NAVY)
f.save(os.path.join(OUT, "fig31-1-induced-and-electromagnet.png"))
print("saved")
