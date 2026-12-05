"""Figures for Lesson 1 (Types of Number). Run: python3 fig_l01.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(1))

def rect(f, x, y, w, h, stroke, fill, op=1.0, r=18):
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="3"/>' % (x, y, w, h, r, fill, op, stroke))

# Figure 1.1: nested number sets
f = Fig(900, 520)
rect(f, 20, 20, 860, 480, NAVY, "#F4F7F9")
f.text(40, 56, "Real numbers", 24, NAVY, "start")
rect(f, 45, 75, 560, 405, BLUE, "#EBF4FF")
f.text(65, 110, "Rational numbers", 22, BLUE, "start")
rect(f, 70, 130, 400, 330, GREEN, "#EAF7EF")
f.text(90, 165, "Integers", 22, GREEN, "start")
rect(f, 95, 185, 230, 255, ORANGE, "#FFF4E6")
f.text(115, 220, "Natural numbers", 20, ORANGE, "start")
for k, s in enumerate(["1", "2", "3", "17", "100"]):
    f.text(150 + (k % 2) * 90, 275 + (k // 2) * 55, s, 24, NAVY)
for k, s in enumerate(["0", "−4", "−25"]):
    f.text(395, 240 + k * 70, s, 24, NAVY)
for k, s in enumerate(["½", "−0.75", "0.333…", "22/7"]):
    f.text(537, 175 + k * 75, s, 24, NAVY)
f.text(742, 110, "Irrational numbers", 20, RED)
for k, s in enumerate(["√2", "π", "√7", "3√5"]):
    f.text(742, 175 + k * 75, s, 24, NAVY)
f.save(os.path.join(OUT, "fig1-1-number-sets.png"))

# Figure 1.2: factor tree of 72
f = Fig(620, 470)
nodes = {  # name: (x, y, label, prime?)
    "72": (310, 50, "72", False), "8": (190, 160, "8", False), "9": (430, 160, "9", False),
    "2a": (110, 270, "2", True), "4": (260, 270, "4", False), "3a": (380, 270, "3", True), "3b": (490, 270, "3", True),
    "2b": (200, 380, "2", True), "2c": (320, 380, "2", True)}
edges = [("72", "8"), ("72", "9"), ("8", "2a"), ("8", "4"), ("9", "3a"), ("9", "3b"), ("4", "2b"), ("4", "2c")]
for a, b in edges:
    xa, ya = nodes[a][:2]; xb, yb = nodes[b][:2]
    f.add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (xa, ya + 22, xb, yb - 26, GREY))
for k, (x, y, lab, pr) in nodes.items():
    if pr:
        f.add('<circle cx="%d" cy="%d" r="28" fill="#FFF4E6" stroke="%s" stroke-width="3"/>' % (x, y - 8, ORANGE))
    f.text(x, y, lab, 28, ORANGE if pr else NAVY)
f.text(310, 450, "72 = 2 × 2 × 2 × 3 × 3 = 2³ × 3²", 24, NAVY)
f.save(os.path.join(OUT, "fig1-2-factor-tree-72.png"))

# Figure 1.3: Venn diagram of prime factors of 72 and 60
f = Fig(760, 470)
f.add('<circle cx="280" cy="210" r="165" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (BLUE, BLUE))
f.add('<circle cx="480" cy="210" r="165" fill="%s" fill-opacity="0.12" stroke="%s" stroke-width="3"/>' % (ORANGE, ORANGE))
f.text(170, 40, "Prime factors of 72", 22, BLUE)
f.text(590, 40, "Prime factors of 60", 22, ORANGE)
for x, y, s in [(190, 180, "2"), (230, 260, "3")]:
    f.text(x, y, s, 32, NAVY)
for x, y, s in [(360, 160, "2"), (400, 220, "2"), (380, 285, "3")]:
    f.text(x, y, s, 32, NAVY)
f.text(570, 220, "5", 32, NAVY)
f.text(380, 418, "HCF = 2 × 2 × 3 = 12 (the overlap)", 21, NAVY)
f.text(380, 452, "LCM = 2 × 2 × 2 × 3 × 3 × 5 = 360 (everything)", 21, NAVY)
f.save(os.path.join(OUT, "fig1-3-venn-hcf-lcm.png"))
print("figures written to", OUT)
