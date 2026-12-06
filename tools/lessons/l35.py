import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 35
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 35.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.2.4", name="Resistance", page="30",
    core=[("Recall and use the equation for resistance R = V/I", ""),
          ("Describe an experiment to determine resistance using a voltmeter and an ammeter and do the appropriate calculations", ""),
          ("State, qualitatively, the relationship of the resistance of a metallic wire to its length and to its cross-sectional area", "")],
    ext=[("Sketch and explain the current&ndash;voltage graphs for a resistor of constant resistance, a filament lamp and a diode", ""),
         ("Recall and use the following relationship for a metallic electrical conductor:<br>(a) resistance is directly proportional to length<br>(b) resistance is inversely proportional to cross-sectional area", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 33 and 34 you need:") +
    ul(["current is measured with an ammeter in series; p.d. with a voltmeter in parallel",
        "in a metal the current is a drift of free electrons",
        "direct and inverse proportion, and reading the gradient of a straight-line graph"]))

intro = card(h2("Introduction") +
    p("Connect the same battery to a short, thick copper wire and to the thin coiled wire inside a toaster, and very different currents flow. The copper lets charge through easily; the toaster wire opposes the current, and the electrical energy transferred in it makes it glow red hot. This opposition to current is called <strong>resistance</strong>.") +
    p("Resistance is useful as well as wasteful. Resistors control the current in every electronic circuit; heating elements, filament lamps and fuses all depend on it; and power cables are made thick to keep their resistance, and wasted energy, small.") +
    p("In this lesson you will define resistance with R = V/I, measure it with an ammeter and a voltmeter, and describe how the length and thickness of a wire affect it. Extended candidates will also use proportionality and explain the current&ndash;voltage graphs of a resistor, a filament lamp and a diode."))

s1 = card(h2("1. Resistance and R = V/I") +
    p("The <strong>resistance</strong> of a component tells you how hard it is for a current to flow through it. For a given p.d., the higher the resistance, the smaller the current. Resistance is defined by:") +
    formula("R = V/I", "R = resistance in ohms (&Omega;); V = p.d. across the component in volts (V); I = current through it in amperes (A). So 1 &Omega; = 1 V/A.") +
    p("Rearranging gives V = IR and I = V/R. Large resistances are often given in kilohms (1 k&Omega; = 1000 &Omega;) and megohms (1 M&Omega; = 10<sup>6</sup> &Omega;).") +
    worked(1, p("(a) The p.d. across a lamp is 6.0 V and the current through it is 0.25 A. Calculate its resistance. (b) A 480 &Omega; resistor is connected to a 12 V supply. Calculate the current in mA."),
           p("(a) R = V/I = 6.0 &divide; 0.25 = <strong>24 &Omega;</strong>.") +
           p("(b) I = V/R = 12 &divide; 480 = 0.025 A = <strong>25 mA</strong>.") +
           p("Check: a large resistance gives a small current for the same p.d.", "color:#4A5568;")) +
    note("Take care", "In R = V/I, V must be the p.d. across the <strong>same component</strong> that carries the current I, and the current must be in amperes (convert mA first)."))

s2 = card(h2("2. Measuring Resistance") +
    fig("fig35-1-measuring-resistance.png", 1, "Circuit to measure resistance: an ammeter in series measures the current I through the resistor, a voltmeter in parallel measures the p.d. V across it, and a variable resistor changes the current.",
        "A circuit diagram: a battery of two cells, a variable resistor, an ammeter and a resistor labelled R in series; a voltmeter is connected across the resistor. The equation R equals V divided by I is written above.", 640) +
    ul(["Set up the circuit: the component (a resistor or a length of wire) in series with an ammeter, a variable resistor and a battery or low-voltage supply; connect a voltmeter in parallel across the component.",
        "Switch on and record the current I and the p.d. V.",
        "Adjust the variable resistor to change the current and record several more pairs of readings.",
        "Calculate R = V/I for each pair and find the mean. Alternatively plot a graph of I against V: for a resistor of constant resistance it is a straight line through the origin, and R = 1/gradient.",
        "Switch off between readings so that the component does not heat up, which would change its resistance."]) +
    worked(2, p("A student measures the resistance of a resistor and obtains these results.") +
           table(["V / V", "1.0", "2.0", "3.0", "4.0", "5.0"], [["I / A", "0.10", "0.20", "0.31", "0.40", "0.50"]]) +
           p("(a) Calculate the resistance for each pair of readings. (b) Calculate the mean resistance. (c) State why the variable resistor is used."),
           p("(a) R = V/I: 10.0, 10.0, 9.7, 10.0 and 10.0 &Omega;.") +
           p("(b) Mean = (10.0 + 10.0 + 9.68 + 10.0 + 10.0) &divide; 5 = 9.94 &asymp; <strong>9.9 &Omega;</strong> (about 10 &Omega;).") +
           p("(c) To change the current (and the p.d. across the resistor) so that several sets of readings can be taken.") +
           p("Check: the resistance is the same for every reading, as expected for a resistor of constant resistance at constant temperature.", "color:#4A5568;")) +
    note("Take care", "Draw the voltmeter <strong>across</strong> only the component being tested, not across the ammeter or the variable resistor as well."))

s3 = card(h2("3. Length and Cross-sectional Area of a Wire") +
    p("The resistance of a metal wire depends on its material, its temperature, its length and its cross-sectional area (thickness):") +
    ul(["A <strong>longer</strong> wire has a <strong>greater</strong> resistance: the free electrons have further to travel through the metal, colliding with more ions on the way.",
        "A <strong>thicker</strong> wire (larger cross-sectional area) has a <strong>smaller</strong> resistance: there are more free electrons and more paths side by side for the current.",
        "So long, thin wires have a high resistance (used in heating elements) and short, thick wires have a low resistance (used for power cables and jump leads)."]) +
    h3("Proportionality (Supplement)") +
    p("For a metallic conductor at constant temperature:") +
    formula("R &prop; L &nbsp;&nbsp;&nbsp;&nbsp; R &prop; 1/A", "Resistance is directly proportional to length L, and inversely proportional to cross-sectional area A.") +
    fig("fig35-3-length-and-area.png", 2, "Measured resistances for wires of the same material: (a) the resistance is proportional to the length; (b) for the same length, the resistance is inversely proportional to the cross-sectional area.",
        "Two graphs. a: resistance in ohms against length in metres; five points lie on a straight line through the origin, reaching 4 ohms at 1 metre. b: resistance against cross-sectional area in square millimetres; five points lie on a falling curve, 8 ohms at 0.1 square millimetres, 4 ohms at 0.2, 2 ohms at 0.4 and 1.6 ohms at 0.5.", 760) +
    worked(3, p("A 2.0 m length of constantan wire has a resistance of 6.0 &Omega;. Calculate the resistance of (a) a 5.0 m length of the same wire (b) a 2.0 m length of constantan wire with twice the cross-sectional area (c) a 3.0 m length with three times the cross-sectional area."),
           p("(a) R &prop; L: R = 6.0 &times; (5.0/2.0) = <strong>15 &Omega;</strong>.") +
           p("(b) R &prop; 1/A: doubling the area halves the resistance: R = 6.0 &divide; 2 = <strong>3.0 &Omega;</strong>.") +
           p("(c) Length &times;1.5 and area &times;3: R = 6.0 &times; 1.5 &divide; 3 = <strong>3.0 &Omega;</strong>.") +
           p("Check: making a wire longer increases R; making it thicker decreases R.", "color:#4A5568;")) +
    note("Take care", "If the <strong>diameter</strong> of a wire doubles, its cross-sectional area (&pi;d<sup>2</sup>/4) increases <strong>four</strong> times, so its resistance falls to a quarter."))

s4 = card(h2("4. Current&ndash;Voltage Graphs (Supplement)") +
    p("Using the circuit of Figure 35.1, and reversing the supply connections to obtain negative values, we can plot current against p.d. for different components.") +
    fig("fig35-2-iv-graphs.png", 3, "Current&ndash;voltage (I&ndash;V) graphs for (a) a resistor of constant resistance, (b) a filament lamp, (c) a diode.",
        "Three sketch graphs of current I against p.d. V with both axes through the origin. a: a straight line through the origin. b: an S-shaped curve through the origin, steep near the origin and becoming less steep at larger positive and negative voltages. c: almost zero current for all negative voltages and for small positive voltages, then a steep rise in current above a small positive voltage.", 760) +
    ul(["<strong>Resistor of constant resistance</strong> (or a metal wire at constant temperature): a <strong>straight line through the origin</strong>. The current is directly proportional to the p.d., so V/I, the resistance, is constant. Reversing the p.d. reverses the current, with the same size.",
        "<strong>Filament lamp:</strong> a curve whose gradient <strong>decreases</strong> as the p.d. increases (in either direction). As the current increases, the filament gets hotter; its metal ions vibrate more, so the free electrons collide with them more often, and the <strong>resistance increases</strong>.",
        "<strong>Diode:</strong> the current flows in <strong>one direction only</strong>. In the reverse direction the current is almost zero (very high resistance). In the forward direction there is almost no current until the p.d. reaches a small value (about 0.6 V for a silicon diode); then the current rises steeply (low resistance). Diodes are used to make sure current flows only one way, for example in rectifiers that change a.c. to d.c. (Lesson 39)."]) +
    worked(4, p("A filament lamp has a current of 0.20 A when the p.d. across it is 2.0 V, and 0.30 A when the p.d. is 6.0 V. (a) Calculate its resistance at each p.d. (b) Explain the change."),
           p("(a) At 2.0 V: R = 2.0 &divide; 0.20 = <strong>10 &Omega;</strong>. At 6.0 V: R = 6.0 &divide; 0.30 = <strong>20 &Omega;</strong>.") +
           p("(b) The larger current heats the filament to a higher temperature. The metal ions vibrate more, the free electrons collide with them more often, and the resistance increases.") +
           p("Check: the p.d. trebled but the current rose by only half, so V/I must have increased.", "color:#4A5568;")) +
    note("Take care", "The resistance at a point on an I&ndash;V graph is V/I at that point, not the gradient of the curve there (unless the graph is a straight line through the origin)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A component with a high resistance lets a large current through, because it is &lsquo;resisting&rsquo; strongly.&rdquo;",
     "For a given p.d., a <strong>higher</strong> resistance gives a <strong>smaller</strong> current: I = V/R."),
    ("&ldquo;Every component obeys R = V/I with a constant R, so its I&ndash;V graph is a straight line.&rdquo;",
     "R = V/I always gives the resistance at that moment, but R is only constant for a resistor at constant temperature. A filament lamp&rsquo;s resistance rises as it heats up, and a diode&rsquo;s depends on the direction of the current.")])

apps = applications([
    ("Heating elements", "Kettles, toasters and hair dryers use long, thin coils of high-resistance nichrome wire that get very hot when a current flows."),
    ("Power transmission", "Overhead cables are thick and made of aluminium so that their resistance, and the energy wasted in them, is small."),
    ("Electronics", "Resistors set and limit the currents in circuits, for example protecting an LED from too large a current."),
    ("Rectifiers", "Diodes let current flow one way only, so they are used in chargers to change alternating current into direct current.")])

summ = summary([
    "Resistance R = V/I, measured in ohms (&Omega;); for a given p.d., a larger resistance gives a smaller current.",
    "Resistance is measured with an ammeter in series and a voltmeter in parallel, taking several readings with a variable resistor and finding the mean R.",
    "A longer wire has a greater resistance; a thicker wire has a smaller resistance.",
    "For a metal wire, R is directly proportional to length and inversely proportional to cross-sectional area (Supplement).",
    "I&ndash;V graphs: straight line through the origin for a constant resistor; a curve of decreasing gradient for a filament lamp, whose resistance rises as it heats up; current in one direction only for a diode (Supplement)."])

prac = practice([
    (p("A current of 0.30 A flows through a resistor when the p.d. across it is 9.0 V. (a) State the equation linking resistance, p.d. and current. (b) Calculate the resistance."),
     "(a) R = V/I. &nbsp;(b) R = 9.0 &divide; 0.30 = 30 &Omega;."),
    (p("Describe an experiment to determine the resistance of a length of wire. Include a description of the circuit, the measurements and the calculation."),
     "Connect the wire in series with an ammeter, a variable resistor and a battery, with a voltmeter in parallel across the wire. Record the current and p.d.; change the variable resistor and record several more pairs of readings. Calculate R = V/I for each pair and take the mean (or plot I against V and use R = V/I from the straight line). Switch off between readings so the wire does not heat up."),
    (p("Two wires are made of the same metal. Wire P is long and thin. Wire Q is short and thick. State which wire has the greater resistance, and explain your answer in terms of length and cross-sectional area."),
     "Wire P. A longer wire has a greater resistance (the electrons have further to travel through the metal), and a thinner wire (smaller cross-sectional area) has a greater resistance (fewer free electrons and paths side by side). P is both longer and thinner."),
    (p("(Supplement) A 1.5 m length of nichrome wire has a resistance of 4.0 &Omega;. Calculate the resistance of (a) a 6.0 m length of the same wire (b) a 1.5 m length of nichrome wire whose diameter is twice as large."),
     "(a) R &prop; L: 4.0 &times; (6.0/1.5) = 16 &Omega;. &nbsp;(b) Doubling the diameter makes the cross-sectional area four times larger, so R = 4.0 &divide; 4 = 1.0 &Omega;."),
    (p("(Supplement) (a) Sketch the current&ndash;voltage graph for a diode and describe its shape. &nbsp;(b) A student finds that the current in a filament lamp is 0.10 A at 1.0 V and 0.25 A at 6.0 V. Calculate the resistance at each p.d. and explain the difference."),
     "(a) The current is almost zero for all negative p.d.s (and for small positive p.d.s); above a small forward p.d. (about 0.6 V) the current rises steeply: current flows in one direction only. &nbsp;(b) At 1.0 V: R = 1.0 &divide; 0.10 = 10 &Omega;. At 6.0 V: R = 6.0 &divide; 0.25 = 24 &Omega;. The higher current makes the filament hotter; its ions vibrate more and the free electrons collide with them more often, so its resistance is greater.")])

book = bookrefs([dict(section="Topic 4.2 <em>Electrical quantities</em>, 4.2.4 Resistance: R = V/I, measuring resistance, length and cross-sectional area, I&ndash;V graphs", pages="184&ndash;208")])
res = resources(book, "4.2.4", "30")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 36: Electrical Energy and Electrical Power",
                     "You will calculate electrical power with P = IV and energy with E = IVt, and work out the cost of using appliances in kilowatt-hours.")]
HTML = lesson(N, "Resistance", "Topic 4: Electricity and Magnetism &middot; Lesson 35", parts)
