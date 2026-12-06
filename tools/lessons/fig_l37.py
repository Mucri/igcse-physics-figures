"""Figures for Lesson 37 (Circuit diagrams and components). Run: python3 fig_l37.py"""
import sys, os, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from figs import Fig, Axes, NAVY, ORANGE, BLUE, RED, GREEN, GREY
import circuit as C
from plan import folder
OUT = os.path.join(HERE, "..", "..", folder(37))

# ---------------- Figure 37.1: symbol chart
syms = [("cell", C.cell), ("battery of cells", C.battery), ("d.c. power supply", C.dc_supply), ("a.c. power supply", C.ac_supply), ("generator", C.generator),
        ("fixed resistor", C.resistor), ("variable resistor", C.variable_resistor), ("thermistor (NTC)", C.thermistor), ("light-dependent resistor", C.ldr), ("heater", C.heater),
        ("potential divider", C.potential_divider), ("switch", C.switch), ("lamp", C.lamp), ("motor", C.motor), ("electric bell", C.bell),
        ("ammeter", C.ammeter), ("voltmeter", C.voltmeter), ("fuse", C.fuse), ("magnetising coil", C.coil), ("transformer", C.transformer),
        ("relay (coil and switch)", C.relay), ("diode (S)", C.diode), ("LED (S)", C.led), ("earth", None), ("junction", None)]
cols, cw, ch = 5, 190, 132
f = Fig(cols * cw, 5 * ch + 20)
for k, (name, fn) in enumerate(syms):
    r, c = divmod(k, cols)
    x = c * cw + cw / 2; y = r * ch + 66
    f.add('<rect x="%d" y="%d" width="%d" height="%d" rx="8" fill="#FFFFFF" stroke="#CBD5E0" stroke-width="1.5"/>' % (c * cw + 6, r * ch + 8, cw - 12, ch - 12))
    if fn is C.battery:
        C.L(f, x - 60, y, x - 40, y); C.L(f, x + 40, y, x + 60, y); fn(f, x, y)
    elif fn is C.transformer:
        for s in (-1, 1):
            C.L(f, x + s * 22, y - 30, x + s * 60, y - 30); C.L(f, x + s * 22, y + 30, x + s * 60, y + 30)
        fn(f, x, y - 2)
    elif fn is C.relay:
        fn(f, x, y + 16)
    elif name == "earth":
        C.L(f, x, y - 30, x, y - 10); C.earth(f, x, y - 10)
    elif name == "junction":
        C.L(f, x - 50, y, x + 50, y); C.L(f, x, y, x, y + 34); C.junction(f, x, y)
    else:
        C.L(f, x - 55, y, x - 30, y); C.L(f, x + 30, y, x + 55, y); fn(f, x, y)
    f.text(x, r * ch + ch - 14, name, 15, NAVY)
f.save(os.path.join(OUT, "fig37-2-circuit-symbols.png"))

# ---------------- Figure 37.2: a circuit diagram drawn with the conventions
f = Fig(820, 440)
x0, y0, x1, y1 = 140, 90, 640, 300
C.wire(f, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
C.battery(f, 300, y0); C.switch(f, 500, y0); C.ammeter(f, x1, 195, 90); C.lamp(f, 390, y1)
C.wire(f, [(330, y1), (330, 390), (370, 390)]); C.wire(f, [(410, 390), (450, 390), (450, y1)])
C.voltmeter(f, 390, 390); C.junction(f, 330, y1); C.junction(f, 450, y1)
f.text(300, 50, "battery", 15, NAVY); f.text(500, 50, "switch", 15, NAVY)
f.text(x1 + 30, 200, "ammeter in series", 15, NAVY, "start")
f.text(390, 345, "lamp", 15, NAVY)
f.text(480, 396, "voltmeter in parallel", 15, NAVY, "start")
f.text(x0 - 20, 200, "straight", 15, GREY, "end"); f.text(x0 - 20, 220, "wires", 15, GREY, "end")
f.save(os.path.join(OUT, "fig37-1-example-circuit.png"))

# ---------------- Figure 37.3: diode and LED in forward and reverse bias
f = Fig(940, 310)
def loop(ox, oy, forward, led, label):
    x0, y0, x1, y1 = ox, oy, ox + 340, oy + 150
    C.wire(f, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)])
    C.cell(f, ox + 170, y0, 0 if forward else 180)
    (C.led if led else C.diode)(f, ox + 90, y1, 0)
    if not led: C.lamp(f, ox + 250, y1)
    else: C.resistor(f, ox + 250, y1)
    f.text(ox + 170, y1 + 60, label, 16, GREEN if forward else RED)
loop(60, 60, True, False, "lamp lights: forward")
loop(520, 60, False, False, "lamp off: reverse")
f.text(230, 30, "cell + on the left: current reaches the diode from the left", 14, GREY)
f.text(690, 30, "cell reversed: current would enter the diode from the right", 14, GREY)
f.save(os.path.join(OUT, "fig37-4-diode-circuits.png"))

# ---------------- Figure 37.4: behaviour of a thermistor and an LDR
f = Fig(940, 400)
ax = Axes(f, (90, 50, 290, 260), (0, 100), (0, 10))
ax.axes([20, 40, 60, 80, 100], [], "\u03b8 / °C", "resistance", origin=False)
ax.func(lambda t: 9.5 * math.exp(-t / 30), RED, 4, xr=(0, 100))
f.text(250, 380, "(a) NTC thermistor: R falls as T rises", 16, NAVY)
ax2 = Axes(f, (540, 50, 290, 260), (0, 10), (0, 10))
ax2.axes([], [], "light", "resistance", origin=False)
ax2.func(lambda l: 9.0 / (1 + 1.5 * l), ORANGE, 4, xr=(0, 10))
f.text(720, 380, "(b) LDR: R falls as light gets brighter", 16, NAVY)
f.save(os.path.join(OUT, "fig37-3-thermistor-ldr.png"))
print("saved")
