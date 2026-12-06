"""Figures for Lesson 48 (The nucleus). Run: python3 fig_l48.py"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(48))

def lab(f, x, y, s, col=NAVY, anchor="middle", size=16):
    f.text(x, y, s, size, col, anchor)

def nuclide(f, x, y, A, Z, X, size=26, col=NAVY):
    """Nuclide symbol with A above Z on the left; (x, y) is the baseline start of the element symbol."""
    s = int(size * 0.62)
    f.text(x - 2, y - size * 0.55, str(A), s, col, "end")
    f.text(x - 2, y + s * 0.35, str(Z), s, col, "end")
    f.text(x, y, X, size, col, "start")

def cluster(f, cx, cy, npro, nneu, r=9):
    """Sunflower packing of nucleons, protons and neutrons interleaved."""
    n = npro + nneu
    kinds = []
    p, q = npro, nneu
    for i in range(n):
        if (p * (n - i) >= q * (n - i) and p > 0) and (p / max(1, p + q) >= 0.5 or q == 0):
            kinds.append(1); p -= 1
        else:
            if q > 0: kinds.append(0); q -= 1
            else: kinds.append(1); p -= 1
    for i in range(n):
        rr = 1.9 * r * math.sqrt(i + 0.5) * 0.62
        a = i * 2.39996
        f.add('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" stroke="#FFFFFF" stroke-width="1.5"/>' % (cx + rr * math.cos(a), cy + rr * math.sin(a), r, RED if kinds[i] else GREY))

# ---------------- Figure 48.1: nuclide notation
f = Fig(900, 360)
nuclide(f, 230, 190, "A", "Z", "X", 80)
C.L(f, 150, 120, 80, 90, GREY, 1.5); lab(f, 70, 62, "nucleon number A", NAVY, "start", 16); lab(f, 70, 82, "(mass number)", GREY, "start", 14)
C.L(f, 150, 215, 80, 260, GREY, 1.5); lab(f, 70, 285, "proton number Z", NAVY, "start", 16); lab(f, 70, 305, "(atomic number)", GREY, "start", 14)
C.L(f, 290, 200, 345, 250, GREY, 1.5); lab(f, 350, 270, "symbol of", NAVY, "start", 16); lab(f, 350, 290, "the element", NAVY, "start", 16)
# example
f.add('<rect x="520" y="60" width="350" height="250" rx="12" fill="#F7FAFC" stroke="#CBD5E0" stroke-width="2"/>')
lab(f, 695, 92, "Example: lithium-7", NAVY, size=17)
nuclide(f, 590, 170, 7, 3, "Li", 46)
cluster(f, 770, 160, 3, 4, 12)
lab(f, 695, 232, "protons Z = 3", RED, size=16)
lab(f, 695, 256, "neutrons n = A − Z = 7 − 3 = 4", GREY, size=16)
lab(f, 695, 280, "electrons (neutral atom) = 3", BLUE, size=16)
f.save(os.path.join(OUT, "fig48-1-nuclide-notation.png"))

# ---------------- Figure 48.2: isotopes of carbon
f = Fig(900, 330)
for (x, A, nn, col) in ((240, 12, 6, NAVY), (660, 14, 8, NAVY)):
    cluster(f, x, 130, 6, nn, 13)
    nuclide(f, x - 20, 260, A, 6, "C", 40)
    lab(f, x, 305, "6 protons, %d neutrons" % nn, NAVY, size=16)
lab(f, 450, 135, "same Z,", NAVY, size=16); lab(f, 450, 157, "different A", NAVY, size=16)
lab(f, 120, 40, "carbon-12", NAVY, size=17); lab(f, 780, 40, "carbon-14", NAVY, size=17)
f.save(os.path.join(OUT, "fig48-2-carbon-isotopes.png"))

# ---------------- Figure 48.3: fusion and fission
f = Fig(960, 560)
lab(f, 480, 34, "Nuclear fusion: light nuclei join", ORANGE, size=18)
cluster(f, 90, 120, 1, 1, 11); nuclide(f, 75, 195, 2, 1, "H", 28)
lab(f, 170, 128, "+", NAVY, size=28)
cluster(f, 250, 120, 1, 2, 11); nuclide(f, 235, 195, 3, 1, "H", 28)
C.L(f, 320, 120, 400, 120, NAVY, 3); C.ahead(f, 410, 120, 0, NAVY, 12)
cluster(f, 500, 120, 2, 2, 11); nuclide(f, 485, 195, 4, 2, "He", 28)
lab(f, 575, 128, "+", NAVY, size=28)
cluster(f, 630, 120, 0, 1, 11); nuclide(f, 618, 195, 1, 0, "n", 28)
lab(f, 680, 128, "+  energy", ORANGE, "start", 22)
lab(f, 480, 240, "nucleon numbers: 2 + 3 = 4 + 1;  proton numbers: 1 + 1 = 2 + 0", GREY, size=15)
C.L(f, 40, 270, 920, 270, "#E2E8F0", 2)
lab(f, 480, 304, "Nuclear fission: a heavy nucleus splits", ORANGE, size=18)
cluster(f, 70, 400, 0, 1, 11); nuclide(f, 58, 470, 1, 0, "n", 28)
C.L(f, 90, 400, 135, 400, NAVY, 2.5); C.ahead(f, 145, 400, 0, NAVY, 10)
f.add('<circle cx="220" cy="400" r="58" fill="%s" fill-opacity="0.85"/>' % RED)
f.text(220, 406, "uranium", 15, "#FFFFFF", "middle", halo=False)
nuclide(f, 200, 490, 235, 92, "U", 28)
C.L(f, 300, 400, 380, 400, NAVY, 3); C.ahead(f, 390, 400, 0, NAVY, 12)
f.add('<circle cx="480" cy="370" r="46" fill="%s" fill-opacity="0.85"/>' % ORANGE)
f.text(480, 376, "barium", 15, "#FFFFFF", "middle", halo=False)
f.add('<circle cx="480" cy="465" r="38" fill="%s" fill-opacity="0.85"/>' % BLUE)
f.text(480, 471, "krypton", 14, "#FFFFFF", "middle", halo=False)
nuclide(f, 560, 380, 141, 56, "Ba", 26); nuclide(f, 560, 475, 92, 36, "Kr", 26)
for k, yy in enumerate((360, 410, 460)):
    cluster(f, 700, yy, 0, 1, 11)
    C.L(f, 716, yy, 750, yy - 10 + 10 * k, NAVY, 2); C.ahead(f, 758, yy - 12 + 12 * k, math.atan2(-10 + 10 * k, 34), NAVY, 9)
f.text(775, 420, "3", 26, NAVY, "start"); nuclide(f, 818, 420, 1, 0, "n", 26)
lab(f, 820, 470, "+  energy", ORANGE, "start", 20)
lab(f, 480, 540, "nucleon numbers: 1 + 235 = 141 + 92 + 3;  proton numbers: 0 + 92 = 56 + 36 + 0", GREY, size=15)
f.save(os.path.join(OUT, "fig48-3-fusion-fission.png"))
print("saved")
