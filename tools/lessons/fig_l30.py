"""Figures for Lesson 30 (Sound). Run: python3 fig_l30.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(30))

def line(f, x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    f.add('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s/>'
          % (x1, y1, x2, y2, c, w, (' stroke-dasharray="%s"' % dash) if dash else ""))

def head(f, x2, y2, a, c, size=14):
    p1 = (x2 - size * math.cos(a - 0.4), y2 - size * math.sin(a - 0.4))
    p2 = (x2 - size * math.cos(a + 0.4), y2 - size * math.sin(a + 0.4))
    f.add('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f z" fill="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], c))

def arrow(f, x1, y1, x2, y2, c=ORANGE, w=3, size=14, both=False):
    line(f, x1, y1, x2, y2, c, w)
    a = math.atan2(y2 - y1, x2 - x1)
    head(f, x2, y2, a, c, size)
    if both: head(f, x1, y1, a + math.pi, c, size)

# ---------------- Figure 30.1: compressions and rarefactions in air from a loudspeaker
f = Fig(940, 470)
rng = np.random.default_rng(3)
x0, x1, y0, y1 = 170, 900, 90, 330
lam = 180.0
# place particles by inverting a density proportional to 1 + 0.75 cos(k(x - x0))
xs = np.linspace(x0, x1, 4000)
dens = 1 + 0.75 * np.cos(2 * math.pi * (xs - x0) / lam)
cdf = np.cumsum(dens); cdf /= cdf[-1]
for _ in range(900):
    x = np.interp(rng.random(), cdf, xs); y = y0 + rng.random() * (y1 - y0)
    f.add('<circle cx="%.1f" cy="%.1f" r="3.2" fill="%s"/>' % (x, y, BLUE))
# loudspeaker
f.add('<rect x="70" y="170" width="40" height="80" fill="%s"/>' % NAVY)
f.add('<path d="M110,170 L160,110 L160,310 L110,250 z" fill="%s" stroke="%s" stroke-width="2"/>' % (GREY, NAVY))
arrow(f, 120, 360, 170, 360, RED, 3, 12, both=True)
f.text(145, 392, "cone vibrates", 15, RED)
for k in range(4):
    xc = x0 + k * lam
    if xc + 10 < x1:
        f.text(xc + 4, 72, "C", 20, RED)
    xr = x0 + lam / 2 + k * lam
    if xr < x1:
        f.text(xr, 72, "R", 20, BLUE)
line(f, x0, 350, x0 + lam, 350, NAVY, 2)
head(f, x0, 350, math.pi, NAVY, 12); head(f, x0 + lam, 350, 0, NAVY, 12)
f.text(x0 + lam / 2, 380, "wavelength", 16, NAVY)
arrow(f, 640, 380, 860, 380, GREEN, 4, 16)
f.text(750, 410, "direction of travel", 16, GREEN)
f.text(520, 450, "C = compression (particles closer, higher pressure); R = rarefaction (further apart, lower pressure)", 15, NAVY)
f.save(os.path.join(OUT, "fig30-1-compressions-rarefactions.png"))

# ---------------- Figure 30.2: oscilloscope traces - loudness and pitch
f = Fig(940, 560)
def trace(ox, oy, A, n, title, sub):
    W, H = 400, 190
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="#1A202C"/>' % (ox, oy, W, H))
    for k in range(1, 8):
        line(f, ox + k * W / 8, oy, ox + k * W / 8, oy + H, "#2D3748", 1)
    for k in range(1, 4):
        line(f, ox, oy + k * H / 4, ox + W, oy + k * H / 4, "#2D3748", 1)
    pts = " ".join("%.1f,%.1f" % (ox + 10 + t * (W - 20), oy + H / 2 - A * math.sin(2 * math.pi * n * t)) for t in np.linspace(0, 1, 500))
    f.add('<polyline points="%s" fill="none" stroke="#68D391" stroke-width="3"/>' % pts)
    f.text(ox + W / 2, oy - 34, title, 18, NAVY)
    f.text(ox + W / 2, oy - 12, sub, 15, GREY)
trace(40, 90, 40, 3, "(a) Original note", "")
trace(500, 90, 80, 3, "(b) Louder: larger amplitude", "same frequency, same pitch")
trace(40, 350, 40, 6, "(c) Higher pitch: higher frequency", "more waves on the screen, same loudness")
trace(500, 350, 20, 1.5, "(d) Quieter and lower pitch", "smaller amplitude, lower frequency")
f.save(os.path.join(OUT, "fig30-2-oscilloscope-traces.png"))

# ---------------- Figure 30.3: (a) measuring the speed of sound outdoors (b) sonar
f = Fig(960, 520)
f.text(240, 40, "(a) Measuring the speed of sound", 19, NAVY)
gy = 300
line(f, 30, gy, 450, gy, GREEN, 4)
def person(x, c):
    f.add('<circle cx="%d" cy="%d" r="12" fill="%s"/>' % (x, gy - 78, c))
    line(f, x, gy - 66, x, gy - 30, c, 5); line(f, x, gy - 30, x - 12, gy, c, 5); line(f, x, gy - 30, x + 12, gy, c, 5)
    line(f, x, gy - 56, x + 20, gy - 70, c, 5)
person(70, RED); person(410, NAVY)
f.add('<rect x="84" y="%d" width="22" height="12" rx="3" fill="%s"/>' % (gy - 84, GREY))
f.text(70, gy + 30, "starter: bangs", 15, RED)
f.text(70, gy + 50, "two blocks", 15, RED)
f.text(410, gy + 30, "timer starts on", 15, NAVY)
f.text(410, gy + 50, "seeing, stops on hearing", 15, NAVY)
line(f, 70, gy + 80, 410, gy + 80, NAVY, 2); head(f, 70, gy + 80, math.pi, NAVY, 12); head(f, 410, gy + 80, 0, NAVY, 12)
f.text(240, gy + 108, "measured distance, e.g. 400 m", 16, NAVY)
for k in range(3):
    f.add('<path d="M%d,%d a%d,%d 0 0 1 0,%d" fill="none" stroke="%s" stroke-width="3"/>' % (130 + k * 26, gy - 110 - k * 12, 20 + k * 12, 30 + k * 12, 60 + k * 24, ORANGE))
f.text(240, 120, "light arrives almost at once;", 15, GREY)
f.text(240, 140, "sound takes about 1.2 s", 15, GREY)
# (b) sonar
ox = 500
f.text(ox + 225, 40, "(b) Sonar", 19, NAVY)
sea = 150
f.add('<rect x="%d" y="%d" width="440" height="%d" fill="%s" fill-opacity="0.25"/>' % (ox + 10, sea, 300, BLUE))
f.add('<path d="M%d,%d L%d,%d L%d,%d L%d,%d z" fill="%s"/>' % (ox + 140, sea - 30, ox + 300, sea - 30, ox + 280, sea + 10, ox + 160, sea + 10, NAVY))
f.add('<rect x="%d" y="%d" width="40" height="26" fill="%s"/>' % (ox + 200, sea - 56, NAVY))
bed = [(ox + 10, 430), (ox + 120, 445), (ox + 220, 440), (ox + 330, 450), (ox + 450, 435), (ox + 450, 470), (ox + 10, 470)]
f.add('<polygon points="%s" fill="#C6A27E"/>' % " ".join("%d,%d" % p for p in bed))
arrow(f, ox + 205, sea + 18, ox + 205, 432, RED, 3, 14)
arrow(f, ox + 245, 432, ox + 245, sea + 18, GREEN, 3, 14)
f.text(ox + 195, 300, "ultrasound pulse", 15, RED, "end")
f.text(ox + 255, 300, "echo", 15, GREEN, "start")
f.text(ox + 225, 495, "seabed", 16, NAVY)
f.text(ox + 225, 78, "depth = speed × time ÷ 2", 17, NAVY)
f.save(os.path.join(OUT, "fig30-3-speed-of-sound-and-sonar.png"))

# ---------------- Figure 30.4: bell in a jar - sound needs a medium
f = Fig(820, 470)
cx = 300
f.add('<path d="M%d,380 L%d,170 Q%d,90 %d,90 Q%d,90 %d,170 L%d,380" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="4"/>'
      % (cx - 130, cx - 130, cx - 130, cx, cx + 130, cx + 130, cx + 130, BLUE, NAVY))
line(f, cx - 180, 380, cx + 180, 380, NAVY, 6)
# electric bell
line(f, cx, 380, cx, 230, GREY, 4)
f.add('<path d="M%d,230 Q%d,160 %d,160 Q%d,160 %d,230 z" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - 45, cx - 45, cx, cx + 45, cx + 45, ORANGE, NAVY))
f.add('<circle cx="%d" cy="238" r="9" fill="%s"/>' % (cx + 30, NAVY))
line(f, cx - 20, 380, cx - 60, 430, NAVY, 2); line(f, cx + 20, 380, cx + 60, 430, NAVY, 2)
f.text(cx, 455, "to battery and switch", 15, NAVY)
# pipe to pump
f.add('<polyline points="%d,376 %d,400 %d,400" fill="none" stroke="%s" stroke-width="10"/>' % (cx + 100, cx + 100, cx + 300, GREY))
f.add('<rect x="%d" y="360" width="110" height="80" rx="8" fill="%s"/>' % (cx + 300, NAVY))
f.text(cx + 355, 396, "vacuum", 16, "#FFFFFF", halo=False)
f.text(cx + 355, 418, "pump", 16, "#FFFFFF", halo=False)
f.text(cx + 225, 425, "air removed", 15, GREY)
f.text(cx + 150, 150, "glass bell jar", 16, NAVY, "start")
f.text(cx - 140, 210, "bell still seen", 15, ORANGE, "end")
f.text(cx - 140, 230, "vibrating", 15, ORANGE, "end")
f.text(cx, 50, "As the air is pumped out the sound fades away.", 18, NAVY)
f.save(os.path.join(OUT, "fig30-4-bell-in-vacuum.png"))
print("saved")
