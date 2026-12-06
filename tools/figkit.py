"""Small drawing helpers shared by the figure scripts from Lesson 24 on (lines, arrowheads, arrows, wavy rays, clip paths)."""
import math
import numpy as np
from figs import NAVY, ORANGE, RED

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None, extra=""):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else "", extra))

def head(f, x2, y2, a, c, size=14):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=3, size=14, dash=None):
    line(f, x1, y1, x2, y2, c, w, dash)
    head(f, x2, y2, math.atan2(y2 - y1, x2 - x1), c, size)

def darrow(f, x1, y1, x2, y2, c=NAVY, w=2.5, size=12):
    """Double-headed arrow (for dimensions and vibrations)."""
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    head(f, x2, y2, a, c, size); head(f, x1, y1, a + math.pi, c, size)

def polyline(f, pts, c=NAVY, w=3, dash=None, extra=""):
    f.add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s%s/>'
          % (" ".join("%.1f,%.1f" % (float(p[0]), float(p[1])) for p in pts), c, w, (' stroke-dasharray="%s"' % dash) if dash else "", extra))

def clip_rect(f, cid, x, y, w, h):
    f.add('<clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f"/></clipPath>' % (cid, x, y, w, h))

def arc(f, cx, cy, r, a0, a1, c=NAVY, w=3, extra=""):
    """Arc from angle a0 to a1 (radians, screen coordinates: y down)."""
    pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(a0, a1, 60)]
    polyline(f, pts, c, w, extra=extra)
