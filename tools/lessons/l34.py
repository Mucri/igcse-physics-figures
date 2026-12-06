import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 34
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 34.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.2.3", name="Electromotive force and potential difference", page="30",
    core=[("Define electromotive force (e.m.f.) as the electrical work done by a source in moving a unit charge around a complete circuit", ""),
          ("Know that e.m.f. is measured in volts (V)", ""),
          ("Define potential difference (p.d.) as the work done by a unit charge passing through a component", ""),
          ("Know that the p.d. between two points is measured in volts (V)", ""),
          ("Describe the use of voltmeters (analogue and digital) with different ranges", "")],
    ext=[("Recall and use the equation for e.m.f. E = W/Q", ""),
         ("Recall and use the equation for p.d. V = W/Q", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 10 and 33 you need:") +
    ul(["work done = energy transferred, measured in joules (J)",
        "current is a flow of charge; charge Q = It, in coulombs (Supplement)",
        "ammeters are connected in series and have different ranges"]))

intro = card(h2("Introduction") +
    p("&ldquo;Voltage&rdquo; is a word you meet every day: a 1.5 V torch cell, a 9 V battery, a 12 V car battery, 230 V from a wall socket, and lightning strikes that can reach hundreds of millions of volts. But what does a volt actually measure?") +
    p("A current is a flow of charge, but charge only flows if something pushes it round the circuit and gives it energy. The cell or battery does work on the charge; the charge then transfers that energy to the lamps, heaters and motors it passes through. The <strong>volt</strong> measures this energy transfer for each coulomb of charge.") +
    p("In this lesson you will define <strong>electromotive force (e.m.f.)</strong> and <strong>potential difference (p.d.)</strong>, use a water model to picture them, and measure them with voltmeters. Extended candidates will also calculate with E = W/Q and V = W/Q."))

s1 = card(h2("1. Electromotive Force and Potential Difference") +
    h3("Electromotive force (e.m.f.)") +
    p("The <strong>electromotive force (e.m.f.)</strong> of a source is the electrical work done by the source in moving a unit charge around a complete circuit. In other words, it is the energy the cell or power supply gives to each coulomb of charge that passes through it. E.m.f. is measured in <strong>volts (V)</strong>. Despite its name, it is not a force.") +
    h3("Potential difference (p.d.)") +
    p("The <strong>potential difference (p.d.)</strong> across a component is the work done by a unit charge passing through the component: the energy transferred by each coulomb from the electrical store to the component (and then to the surroundings) as it passes through. The p.d. between two points is also measured in <strong>volts (V)</strong>, and it is often called the voltage.") +
    ul(["The e.m.f. is about energy <strong>given to</strong> the charge by the source, for the whole circuit.",
        "A p.d. is about energy <strong>transferred by</strong> the charge between two points, for example across one lamp or one resistor.",
        "The e.m.f. of a source is fixed, but the p.d. depends on which two points you measure between."]) +
    h3("A water model") +
    p("A circuit can be pictured as water flowing round a closed system of pipes. A pump lifts water up to a raised tank; the water flows down a pipe and turns a water wheel, then returns to the pump. The higher the tank, the more energy each kilogram of water carries to the wheel, just as a higher e.m.f. gives more energy to each coulomb of charge.") +
    fig("fig34-1-water-model.png", 1, "A water model of an electric circuit. The pump gives the water energy, like a cell; the water transfers energy at the wheel, like charge at a lamp.",
        "A pump at the bottom left lifts water up into a raised tank. Water flows from the tank along a pipe to a water wheel on the right, then back along the bottom pipe to the pump. A grey double arrow on the left shows the height, labelled like e.m.f.", 680) +
    table(["Water model", "Electric circuit"], [
        ["pump and raised tank (energy store)", "cell or battery (energy store)"],
        ["height of the tank", "e.m.f."],
        ["tap", "switch"],
        ["water", "charge (electrons)"],
        ["pipes", "connecting wires"],
        ["water wheel, where energy is transferred", "lamp, where energy is transferred"],
        ["flow rate of water", "current"]]) +
    note("Take care", "A volt is a <strong>unit</strong>, not a quantity. Say &ldquo;the e.m.f. of the battery is 9 V&rdquo; or &ldquo;the p.d. across the lamp is 6 V&rdquo;."))

s2 = card(h2("2. Measuring E.m.f. and P.d. with Voltmeters") +
    p("E.m.f. and p.d. are measured with a <strong>voltmeter</strong>, drawn as a circle containing the letter V. A voltmeter is always connected in <strong>parallel</strong>, across the component (or source): one lead on each side of it. The circuit is not broken. A voltmeter has a very large resistance, so very little current flows through it.") +
    fig("fig34-2-voltmeters.png", 2, "Voltmeter V<sub>1</sub>, connected across the cell, measures its e.m.f.; voltmeter V<sub>2</sub>, connected across the lamp, measures the p.d. across the lamp. The ammeter is in series.",
        "A circuit with a cell at the top, an ammeter on the left side and a lamp at the bottom. Voltmeter V1 is connected across the two ends of the cell, labelled e.m.f. of the cell. Voltmeter V2 is connected across the two ends of the lamp, labelled p.d. across the lamp. Labels: ammeter in series; voltmeters in parallel.", 640) +
    ul(["<strong>Analogue voltmeters</strong> have a needle and a scale: work out the value of one small division and read with your eye directly above the needle.",
        "<strong>Digital voltmeters</strong> display a number; check the unit (V or mV). Digital multimeters can be switched between voltage, current and resistance.",
        "<strong>Ranges:</strong> choose the lowest range that is still larger than the voltage expected, for a precise reading. If unsure, start on the highest range."]) +
    worked(1, p("A student wants to measure the e.m.f. of a 4.5 V battery. Her analogue voltmeter has two ranges, 0&ndash;3 V and 0&ndash;15 V, each with 30 small divisions. (a) State which range to use. (b) State the value of one small division on that range. (c) The needle points to the 9th small division after the 0 mark. State the reading."),
           p("(a) <strong>0&ndash;15 V</strong>: 4.5 V is above the 3 V range.") +
           p("(b) 15 V &divide; 30 = <strong>0.5 V</strong> per division.") +
           p("(c) 9 &times; 0.5 = <strong>4.5 V</strong>.") +
           p("Check: the reading is within the range and matches the battery&rsquo;s labelled e.m.f.", "color:#4A5568;")) +
    note("Take care", "Ammeters in <strong>series</strong>, voltmeters in <strong>parallel</strong>. A voltmeter connected in series would let almost no current flow, because of its very large resistance."))

s3 = card(h2("3. Energy per Coulomb: E = W/Q and V = W/Q (Supplement)") +
    p("Because e.m.f. and p.d. are work done (energy transferred) per unit charge, they can be calculated from:") +
    formula("E = W/Q &nbsp;&nbsp;&nbsp;&nbsp; V = W/Q", "E = e.m.f. in V; V = p.d. in V; W = work done (energy transferred) in J; Q = charge in C.") +
    p("So <strong>1 V = 1 J/C</strong>: a 1.5 V cell gives 1.5 J of energy to every coulomb of charge that passes through it, and a lamp with a p.d. of 6 V across it transfers 6 J of energy for every coulomb that passes through it.") +
    worked(2, p("A battery of e.m.f. 9.0 V drives 30 C of charge round a circuit. (a) Calculate the work done by the battery. (b) A lamp in the circuit has a p.d. of 6.0 V across it and transfers 240 J of energy. Calculate the charge that has passed through the lamp."),
           p("(a) W = EQ = 9.0 &times; 30 = <strong>270 J</strong>.") +
           p("(b) Q = W/V = 240 &divide; 6.0 = <strong>40 C</strong>.") +
           p("Check: units V &times; C = (J/C) &times; C = J.", "color:#4A5568;")) +
    worked(3, p("An electron (charge 1.6 &times; 10<sup>&minus;19</sup> C) is moved through a p.d. of 10 V. Calculate the energy transferred."),
           p("W = VQ = 10 &times; 1.6 &times; 10<sup>&minus;19</sup> = <strong>1.6 &times; 10<sup>&minus;18</sup> J</strong>.") +
           p("Check: a tiny charge, so a tiny energy: each coulomb would gain 10 J.", "color:#4A5568;")) +
    worked(4, p("A current of 0.50 A flows through a lamp for 60 s. The p.d. across the lamp is 12 V. Calculate (a) the charge passing through the lamp (b) the energy transferred by the lamp."),
           p("(a) Q = It = 0.50 &times; 60 = <strong>30 C</strong>.") +
           p("(b) W = VQ = 12 &times; 30 = <strong>360 J</strong>.") +
           p("Check: you will meet the same result as E = IVt in Lesson 36: 0.50 &times; 12 &times; 60 = 360 J.", "color:#4A5568;")) +
    note("Take care", "Use the <strong>charge</strong> Q in coulombs in E = W/Q and V = W/Q, not the current. If you are given a current and a time, find Q = It first."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Voltage flows through a circuit.&rdquo;",
     "<strong>Current</strong> flows through a circuit. A voltage (p.d.) exists <strong>across</strong> a component or between two points, and measures the energy transferred per coulomb."),
    ("&ldquo;E.m.f. is a force that pushes the electrons.&rdquo;",
     "Despite its name, e.m.f. is <strong>not a force</strong>. It is the work done by the source per unit charge, measured in volts (J/C), not newtons.")])

apps = applications([
    ("Batteries", "Cells are labelled with their e.m.f.: 1.5 V for an AA cell, 3.7 V for a phone battery, 12 V for a car battery; cells in series add their e.m.f.s."),
    ("Mains supply", "A 230 V mains supply transfers 230 J to every coulomb of charge, so mains appliances can transfer energy very rapidly, and the mains is dangerous."),
    ("Electrical fault finding", "Electricians use voltmeters across components to find a broken fuse, switch or wire: a break shows the full supply p.d. across the gap."),
    ("Electronics", "Many circuits work at a few volts; voltage regulators keep the p.d. across sensitive chips constant.")])

summ = summary([
    "E.m.f. is the electrical work done by a source in moving a unit charge around a complete circuit; it is measured in volts (V).",
    "P.d. is the work done by a unit charge passing through a component; it is measured in volts (V).",
    "In a water model the pump and raised tank are the cell, the height is the e.m.f., the water is the charge and the water wheel is the lamp.",
    "Voltmeters (analogue or digital) are connected in parallel across a component; choose the lowest suitable range.",
    "E = W/Q and V = W/Q, so 1 V = 1 J/C (Supplement)."])

prac = practice([
    (p("(a) Define the electromotive force (e.m.f.) of a cell. &nbsp;(b) State the unit of e.m.f."),
     "(a) The electrical work done by the cell in moving a unit charge around a complete circuit. &nbsp;(b) The volt (V)."),
    (p("Describe how a voltmeter is connected to measure the potential difference across a lamp in a circuit, and explain why it is connected in this way."),
     "The voltmeter is connected in parallel with the lamp, with one lead on each side of it, without breaking the circuit. It measures the energy transferred per unit charge between those two points; its very high resistance means it takes almost no current, so it does not change the circuit."),
    (p("In a water model of a circuit, state what corresponds to (a) the cell (b) the current (c) the lamp (d) the e.m.f."),
     "(a) The pump (lifting water to the raised tank). &nbsp;(b) The flow rate of the water. &nbsp;(c) The water wheel (where energy is transferred). &nbsp;(d) The height of the tank (the energy given to each unit of water)."),
    (p("(Supplement) (a) A 6.0 V battery moves 250 C of charge round a circuit. Calculate the work done by the battery. (b) 360 J of energy is transferred when 30 C of charge flows through a resistor. Calculate the p.d. across the resistor."),
     "(a) W = EQ = 6.0 &times; 250 = 1500 J. &nbsp;(b) V = W/Q = 360 &divide; 30 = 12 V."),
    (p("(Supplement) A kettle is connected to a 230 V mains supply. A current of 9.0 A flows through it for 2.0 minutes.") +
     p("(a) Calculate the charge passing through the kettle. &nbsp;(b) Calculate the energy transferred by the kettle. &nbsp;(c) Calculate the energy transferred by each electron (charge 1.6 &times; 10<sup>&minus;19</sup> C) as it passes through the kettle."),
     "(a) t = 120 s; Q = It = 9.0 &times; 120 = 1080 C (about 1100 C). &nbsp;(b) W = VQ = 230 &times; 1080 = 2.5 &times; 10<sup>5</sup> J (248 400 J). &nbsp;(c) W = VQ = 230 &times; 1.6 &times; 10<sup>&minus;19</sup> = 3.7 &times; 10<sup>&minus;17</sup> J.")])

book = bookrefs([dict(section="Topic 4.2 <em>Electrical quantities</em>, 4.2.3 Electromotive force and potential difference: e.m.f., p.d., voltmeters, energy per unit charge", pages="184&ndash;208")])
res = resources(book, "4.2.3", "30")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 35: Resistance",
                     "You will define resistance with R = V/I, measure it with an ammeter and a voltmeter, and find how the length and thickness of a wire affect it.")]
HTML = lesson(N, "Electromotive Force and Potential Difference", "Topic 4: Electricity and Magnetism &middot; Lesson 34", parts)
