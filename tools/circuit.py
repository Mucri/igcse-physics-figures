"""Circuit-symbol helpers for figures (IGCSE 0625 symbol set). Each symbol is drawn horizontally,
centred at (x, y), occupying about 60 px of wire; wires join at x-30 and x+30 (WIRE).
Use rot=90 for a vertical symbol. Written 6 Dec 2026 for Lessons 37-46."""
import math
from figs import NAVY, ORANGE, BLUE, RED, GREY

W = 30  # half-width of every symbol along the wire

def _g(f, x, y, rot):
    f.add('<g transform="translate(%.1f,%.1f) rotate(%d)">' % (x, y, rot))

def _e(f):
    f.add('</g>')

def L(f, x1, y1, x2, y2, c=NAVY, w=3, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def wire(f, pts, c=NAVY, w=3):
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (" ".join("%.1f,%.1f" % p for p in pts), c, w))

def ahead(f, x, y, a, c=NAVY, s=11):
    p1 = (x - s * math.cos(a - 0.4), y - s * math.sin(a - 0.4)); p2 = (x - s * math.cos(a + 0.4), y - s * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x, y, p1[0], p1[1], p2[0], p2[1], c))

def _txt(f, x, y, s, size=16):
    f.add('<text x="%.1f" y="%.1f" font-family="Liberation Sans" font-size="%d" font-weight="bold" fill="%s" text-anchor="middle">%s</text>' % (x, y, size, NAVY, s))

def _white(f, hw=W, hh=26):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#FFFFFF"/>' % (-hw + 2, -hh, 2 * hw - 4, 2 * hh))

def cell(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f)
    L(f, -W, 0, -5, 0); L(f, 7, 0, W, 0)
    L(f, -5, -22, -5, 22); L(f, 7, -11, 7, 11, NAVY, 7); _e(f)

def battery(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f, 40)
    L(f, -40, 0, -24, 0); L(f, 24, 0, 40, 0)
    L(f, -24, -22, -24, 22); L(f, -12, -11, -12, 11, NAVY, 7)
    L(f, -8, 0, 8, 0, NAVY, 2, "3,3")
    L(f, 12, -22, 12, 22); L(f, 24, -11, 24, 11, NAVY, 7); _e(f)

def dc_supply(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f)
    L(f, -W, 0, -14, 0); L(f, 14, 0, W, 0)
    f.add('<circle cx="-10" cy="0" r="4" fill="#FFFFFF" stroke="%s" stroke-width="2.5"/><circle cx="10" cy="0" r="4" fill="#FFFFFF" stroke="%s" stroke-width="2.5"/>' % (NAVY, NAVY))
    _txt(f, -10, -10, "+"); _txt(f, 10, -10, "−"); _e(f)

def ac_supply(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f)
    L(f, -W, 0, -14, 0); L(f, 14, 0, W, 0)
    f.add('<circle cx="-10" cy="0" r="4" fill="#FFFFFF" stroke="%s" stroke-width="2.5"/><circle cx="10" cy="0" r="4" fill="#FFFFFF" stroke="%s" stroke-width="2.5"/>' % (NAVY, NAVY))
    _txt(f, 0, -10, "~", 20); _e(f)

def circ(f, x, y, ch, rot=0):
    _g(f, x, y, rot); _white(f)
    L(f, -W, 0, -18, 0); L(f, 18, 0, W, 0)
    f.add('<circle cx="0" cy="0" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY)
    f.add('<text x="0" y="7" font-family="Liberation Sans" font-size="20" font-weight="bold" fill="%s" text-anchor="middle" transform="rotate(%d)">%s</text>' % (NAVY, -rot, ch))
    _e(f)

def generator(f, x, y, rot=0): circ(f, x, y, "G", rot)
def motor(f, x, y, rot=0): circ(f, x, y, "M", rot)
def ammeter(f, x, y, rot=0): circ(f, x, y, "A", rot)
def voltmeter(f, x, y, rot=0): circ(f, x, y, "V", rot)

def lamp(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f)
    L(f, -W, 0, -18, 0); L(f, 18, 0, W, 0)
    f.add('<circle cx="0" cy="0" r="18" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY)
    L(f, -12.7, -12.7, 12.7, 12.7, NAVY, 2.5); L(f, 12.7, -12.7, -12.7, 12.7, NAVY, 2.5); _e(f)

def _box(f, w=24, h=12):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % (-w, -h, 2 * w, 2 * h, NAVY))

def resistor(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f); _e(f)

def variable_resistor(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f)
    L(f, -20, 18, 18, -18, NAVY, 2.5); ahead(f, 20, -20, math.atan2(-38, 38)); _e(f)

def thermistor(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f)
    L(f, -26, 18, -16, 18, NAVY, 2.5); L(f, -16, 18, 18, -18, NAVY, 2.5); _e(f)

def ldr(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f, W, 34); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f)
    for dx in (-10, 6):
        L(f, dx - 12, -32, dx, -18, NAVY, 2); ahead(f, dx + 1, -17, math.atan2(14, 12), NAVY, 9)
    _e(f)

def heater(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f)
    for dx in (-12, 0, 12):
        L(f, dx, -12, dx, 12, NAVY, 2)
    _e(f)

def fuse(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f, 24, 9)
    L(f, -24, 0, 24, 0, NAVY, 2); _e(f)

def potential_divider(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f, W, 34); L(f, -W, 0, -24, 0); L(f, 24, 0, W, 0); _box(f)
    L(f, 0, 34, 0, 16, NAVY, 2.5); ahead(f, 0, 14, -math.pi / 2); _e(f)

def switch(f, x, y, rot=0, closed=False):
    _g(f, x, y, rot); _white(f)
    L(f, -W, 0, -14, 0); L(f, 14, 0, W, 0)
    f.add('<circle cx="-14" cy="0" r="3.5" fill="%s"/><circle cx="14" cy="0" r="3.5" fill="%s"/>' % (NAVY, NAVY))
    if closed: L(f, -14, 0, 14, 0)
    else: L(f, -14, 0, 12, -14)
    _e(f)

def diode(f, x, y, rot=0, led=False):
    _g(f, x, y, rot); _white(f, W, 30); L(f, -W, 0, -10, 0); L(f, 10, 0, W, 0)
    f.add('<path d="M-10,-12 L-10,12 L10,0 z" fill="%s"/>' % NAVY)
    L(f, 10, -12, 10, 12)
    if led:
        for dx in (-2, 8):
            L(f, dx, -16, dx + 10, -28, NAVY, 2); ahead(f, dx + 11, -29, math.atan2(-12, 10), NAVY, 8)
    _e(f)

def led(f, x, y, rot=0): diode(f, x, y, rot, True)

def coil(f, x, y, rot=0, n=4):
    _g(f, x, y, rot); _white(f)
    w = 48 / n
    d = "M-30,0 L-24,0 " + " ".join("a%.1f,%.1f 0 0 1 %.1f,0" % (w / 2, w / 2, w) for _ in range(n)) + " L30,0"
    f.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (d, NAVY)); _e(f)

def transformer(f, x, y, rot=0):
    """Two coils facing each other with a core (two lines) between; terminals left and right at y-20 and y+20."""
    _g(f, x, y, rot)
    for s in (-1, 1):
        cx = s * 22
        d = "M%d,-30 " % cx + " ".join("a8,8 0 0 %d 0,15" % (0 if s < 0 else 1) for _ in range(4))
        f.add('<path d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (d, NAVY))
    L(f, -5, -30, -5, 30); L(f, 5, -30, 5, 30); _e(f)

def earth(f, x, y):
    L(f, x, y, x, y + 14)
    for k, w in enumerate((22, 14, 6)):
        L(f, x - w, y + 14 + k * 7, x + w, y + 14 + k * 7)

def junction(f, x, y):
    f.add('<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, NAVY))

def bell(f, x, y, rot=0):
    _g(f, x, y, rot); _white(f, W, 30)
    L(f, -W, 0, -12, 0); L(f, 12, 0, W, 0)
    L(f, -12, 0, -12, -8); L(f, 12, 0, 12, -8)
    f.add('<path d="M-18,-8 A18,18 0 0 1 18,-8 z" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY); _e(f)

def relay(f, x, y, rot=0):
    """Relay coil (rectangle with a diagonal) on the left wire and its switch above, linked by a dashed line."""
    _g(f, x, y, rot); _white(f, W, 50)
    L(f, -W, 0, -16, 0); L(f, 16, 0, W, 0)
    f.add('<rect x="-16" y="-10" width="32" height="20" fill="#FFFFFF" stroke="%s" stroke-width="3"/>' % NAVY)
    L(f, -16, 10, 16, -10, NAVY, 2)
    L(f, 0, -10, 0, -30, NAVY, 2, "4,3")
    L(f, -W, -42, -14, -42); L(f, 14, -42, W, -42)
    f.add('<circle cx="-14" cy="-42" r="3" fill="%s"/><circle cx="14" cy="-42" r="3" fill="%s"/>' % (NAVY, NAVY))
    L(f, -14, -42, 12, -54, NAVY, 2.5); _e(f)
