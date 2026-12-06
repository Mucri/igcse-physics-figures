import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 38
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 38.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.3.2", name="Series and parallel circuits", page="31",
    core=[("Know that the current at every point in a series circuit is the same", ""),
          ("Know how to construct and use series and parallel circuits", ""),
          ("Calculate the combined e.m.f. of several sources in series", ""),
          ("Calculate the combined resistance of two or more resistors in series", ""),
          ("State that, for a parallel circuit, the current from the source is larger than the current in each branch", ""),
          ("State that the combined resistance of two resistors in parallel is less than that of either resistor by itself", ""),
          ("State the advantages of connecting lamps in parallel in a lighting circuit", "")],
    ext=[("Recall and use in calculations, the fact that:<br>(a) the sum of the currents entering a junction in a parallel circuit is equal to the sum of the currents that leave the junction<br>(b) the total p.d. across the components in a series circuit is equal to the sum of the individual p.d.s across each component<br>(c) the p.d. across an arrangement of parallel resistances is the same as the p.d. across one branch in the arrangement of the parallel resistances", ""),
         ("Explain that the sum of the currents into a junction is the same as the sum of the currents out of the junction", ""),
         ("Calculate the combined resistance of two resistors in parallel", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 33 to 37 you need:") +
    ul(["R = V/I, so V = IR and I = V/R",
        "ammeters in series, voltmeters in parallel, and the circuit symbols",
        "charge is not used up in a circuit; p.d. is energy transferred per coulomb (Supplement)"]))

intro = card(h2("Introduction") +
    p("Imagine if every light in your home went out whenever one lamp failed, or if switching off the kitchen light also switched off the fridge. That is what would happen if everything were connected in a single loop. Real wiring uses two basic arrangements, <strong>series</strong> and <strong>parallel</strong>, each with its own rules for current, p.d. and resistance.") +
    p("In a <strong>series</strong> circuit the components are connected one after another in a single loop, so the same current flows through all of them and the p.d. of the supply is shared. In a <strong>parallel</strong> circuit the components are on separate branches, each connected across the supply, so they all get the full p.d. and the current is shared between the branches.") +
    p("In this lesson you will use these rules to calculate currents, p.d.s and resistances, and explain why lighting circuits are wired in parallel."))

s1 = card(h2("1. Series Circuits") +
    p("Components in <strong>series</strong> are connected end to end in a single loop. There is only one path for the current. A useful relation in any circuit is V = IR, which applies to each resistor.") +
    fig("fig38-1-series-circuit.png", 1, "A series circuit: a 12 V battery and two 2 &Omega; resistors. Both ammeters read 3 A; the voltmeters show the 12 V shared as 6 V across each resistor.",
        "A single-loop circuit with a 12 volt battery at the top, an ammeter on each side, both reading 3 amps, and two 2 ohm resistors along the bottom. A voltmeter across each resistor reads 6 volts.", 640) +
    ul(["<strong>Current:</strong> the current is the <strong>same at every point</strong> in a series circuit (3 A everywhere in Figure 38.1). Charge is not used up; it flows round the single loop.",
        "<strong>Resistance:</strong> the current has to pass through every resistor, so the combined resistance is the sum: R = R<sub>1</sub> + R<sub>2</sub> + R<sub>3</sub> + &hellip; (2 &Omega; + 2 &Omega; = 4 &Omega;; check: 12 V &divide; 4 &Omega; = 3 A).",
        "<strong>Sources in series:</strong> when cells are connected in series (positive to negative), their e.m.f.s add: three 1.5 V cells give 4.5 V. (A cell connected the wrong way round subtracts its e.m.f.)",
        "<strong>P.d. (Supplement):</strong> the total p.d. across the components equals the sum of the individual p.d.s, and this equals the supply e.m.f.: V = V<sub>1</sub> + V<sub>2</sub> + V<sub>3</sub>. The larger resistance gets the larger share."]) +
    p("Adding more lamps in series increases the total resistance, so the current falls and every lamp is dimmer.") +
    worked(1, p("Three 1.5 V cells in series are connected to resistors of 10 &Omega;, 20 &Omega; and 30 &Omega; in series. Calculate (a) the combined e.m.f. (b) the combined resistance (c) the current (d) (Supplement) the p.d. across each resistor."),
           p("(a) E = 1.5 + 1.5 + 1.5 = <strong>4.5 V</strong>.") +
           p("(b) R = 10 + 20 + 30 = <strong>60 &Omega;</strong>.") +
           p("(c) I = V/R = 4.5 &divide; 60 = <strong>0.075 A</strong> (75 mA), the same through every resistor.") +
           p("(d) V = IR: 0.075 &times; 10 = <strong>0.75 V</strong>; 0.075 &times; 20 = <strong>1.5 V</strong>; 0.075 &times; 30 = <strong>2.25 V</strong>.") +
           p("Check: 0.75 + 1.5 + 2.25 = 4.5 V, the e.m.f.", "color:#4A5568;")) +
    note("Take care", "In a series circuit the <strong>current</strong> is the same everywhere; it is the <strong>p.d.</strong> that is shared."))

s2 = card(h2("2. Parallel Circuits") +
    p("Components in <strong>parallel</strong> are on separate branches, and each branch is connected directly across the supply. The current splits at a junction and rejoins at another.") +
    fig("fig38-2-parallel-circuit.png", 2, "A parallel circuit: a 12 V battery with a 2 &Omega; and a 4 &Omega; resistor on separate branches. 9 A from the battery splits into 6 A and 3 A at junction X and rejoins at Y.",
        "A circuit with a 12 volt battery at the top and an ammeter reading 9 amps in the main wire on the left. At junction X the wire splits into two branches: the upper branch has a 2 ohm resistor and an ammeter reading 6 amps; the lower has a 4 ohm resistor and an ammeter reading 3 amps. They rejoin at junction Y.", 640) +
    ul(["<strong>Current:</strong> the current from the source is <strong>larger</strong> than the current in each branch (9 A compared with 6 A and 3 A). The branch with the smaller resistance carries the larger current.",
        "<strong>Resistance:</strong> the combined resistance of two resistors in parallel is <strong>less than that of either resistor by itself</strong>: adding a branch gives the current another path, so more current flows from the same supply.",
        "<strong>P.d. (Supplement):</strong> the p.d. across an arrangement of parallel resistances is the same as the p.d. across one branch; each branch here has the full 12 V across it (6 A &times; 2 &Omega; = 12 V; 3 A &times; 4 &Omega; = 12 V)."]) +
    h3("Currents at a junction (Supplement)") +
    p("The sum of the currents entering a junction equals the sum of the currents leaving it. Charge is conserved: it cannot be created, destroyed or stored at a junction, so every coulomb that arrives each second must leave. At X: 9 A = 6 A + 3 A; at Y: 6 A + 3 A = 9 A.") +
    h3("Combined resistance of two resistors in parallel (Supplement)") +
    formula("1/R = 1/R<sub>1</sub> + 1/R<sub>2</sub>", "Remember to take the reciprocal at the end. The answer is always smaller than the smaller resistor.") +
    worked(2, p("(Supplement) (a) Calculate the combined resistance of 14 &Omega; and 20 &Omega; in parallel. (b) For Figure 38.2, calculate the combined resistance of 2 &Omega; and 4 &Omega; in parallel and use it to check the 9 A from the battery."),
           p("(a) 1/R = 1/14 + 1/20 = 0.0714 + 0.0500 = 0.1214; R = 1 &divide; 0.1214 = <strong>8.2 &Omega;</strong>.") +
           p("(b) 1/R = 1/2 + 1/4 = 0.75; R = 1 &divide; 0.75 = <strong>1.33 &Omega;</strong>. I = V/R = 12 &divide; 1.333 = <strong>9.0 A</strong>, as shown.") +
           p("Check: 8.2 &Omega; is less than 14 &Omega;; 1.33 &Omega; is less than 2 &Omega;.", "color:#4A5568;")) +
    worked(3, p("A 12 V supply is connected across a 4.0 &Omega; resistor and a 6.0 &Omega; resistor in parallel. Calculate (a) the current in each resistor (b) the current from the supply."),
           p("(a) Each has 12 V across it: I = 12 &divide; 4.0 = <strong>3.0 A</strong>; I = 12 &divide; 6.0 = <strong>2.0 A</strong>.") +
           p("(b) I = 3.0 + 2.0 = <strong>5.0 A</strong>.") +
           p("Check (Supplement): 1/R = 1/4 + 1/6 gives R = 2.4 &Omega;, and 12 &divide; 2.4 = 5.0 A.", "color:#4A5568;")) +
    note("Take care", "A common slip in 1/R = 1/R<sub>1</sub> + 1/R<sub>2</sub> is to forget the final step. 1/R = 0.1214 is <strong>not</strong> the resistance; R = 1/0.1214 = 8.2 &Omega;."))

s3 = card(h2("3. Why Lighting Circuits Are Wired in Parallel") +
    fig("fig38-3-lighting-circuits.png", 3, "(a) In series, one broken lamp breaks the whole circuit. (b) In parallel, the other lamps stay on at full brightness.",
        "Panel a: a cell and three lamps in one loop; the middle lamp is drawn broken, and the caption says all go out. Panel b: a cell with three lamps on separate parallel branches; the middle lamp is broken but the other two stay on.", 760) +
    p("The lamps in a house are connected in parallel. The advantages are:") +
    ul(["each lamp has the <strong>full supply p.d.</strong> across it, so it works at its normal brightness (in series the p.d. would be shared and each lamp would be dim);",
        "if one lamp <strong>breaks</strong> or is removed, the others <strong>stay on</strong>, because their branches are still complete;",
        "each lamp can be <strong>switched on and off independently</strong> with its own switch in its own branch."]) +
    p("The disadvantage is that the total current from the supply is larger (it is the sum of the branch currents), so the main cables must carry more current. You will see in Lesson 40 how fuses and trip switches protect them.") +
    worked(4, p("Two identical lamps are connected to a 6 V battery, first in series and then in parallel. Compare (a) the p.d. across each lamp (b) the brightness (c) what happens if one lamp fails."),
           p("(a) Series: 3 V each (shared). Parallel: <strong>6 V each</strong> (the full supply p.d.).") +
           p("(b) The lamps are <strong>brighter in parallel</strong>: each has a larger p.d. and a larger current.") +
           p("(c) Series: both go out. Parallel: the other lamp stays on.") +
           p("Check: the parallel arrangement has the smaller total resistance, so the battery supplies more current (and runs down faster).", "color:#4A5568;")) +
    note("Take care", "Do not say that parallel lamps are brighter because &ldquo;they share the current&rdquo;. They are brighter because each has the <strong>full p.d.</strong> across it."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Current gets used up as it passes through each lamp in series, so the last lamp gets less.&rdquo;",
     "The current is the <strong>same at every point</strong> in a series circuit. Energy is transferred by each lamp, but the charge is not used up."),
    ("&ldquo;Adding another resistor always increases the total resistance.&rdquo;",
     "Only in <strong>series</strong>. Adding a resistor in <strong>parallel</strong> provides another path, so the combined resistance <strong>decreases</strong> and the total current increases.")])

apps = applications([
    ("House wiring", "Lamps and sockets are wired in parallel so each gets the full mains p.d. and can be switched independently."),
    ("Battery packs", "Cells in a torch or remote control are connected in series to add their e.m.f.s."),
    ("Decorative lights", "Some old strings of lights were wired in series, so one failed bulb put them all out; modern sets use parallel sections or LEDs with bypasses."),
    ("Car electrics", "Headlamps, indicators and the radio are on separate parallel branches from the 12 V battery, so a fault in one does not stop the others.")])

summ = summary([
    "Series: the current is the same at every point; combined resistance R = R<sub>1</sub> + R<sub>2</sub> + &hellip;; e.m.f.s of sources in series add.",
    "Parallel: the current from the source is larger than the current in each branch; the combined resistance of two resistors is less than either one.",
    "Lamps in a lighting circuit are in parallel: each gets the full p.d., keeps working if another fails, and can be switched independently.",
    "Supplement: currents into a junction = currents out (charge is conserved); in series the p.d.s add up to the supply e.m.f.; in parallel each branch has the same p.d.",
    "Supplement: for two resistors in parallel, 1/R = 1/R<sub>1</sub> + 1/R<sub>2</sub>."])

prac = practice([
    (p("(a) Four 1.5 V cells are connected in series. Calculate the combined e.m.f. (b) Resistors of 5 &Omega;, 10 &Omega; and 15 &Omega; are connected in series. Calculate the combined resistance. (c) State what you know about the current in each of these resistors."),
     "(a) 4 &times; 1.5 = 6.0 V. &nbsp;(b) 5 + 10 + 15 = 30 &Omega;. &nbsp;(c) It is the same in each resistor (the current is the same at every point in a series circuit)."),
    (p("State <strong>three</strong> advantages of connecting the lamps in a house in parallel rather than in series."),
     "Each lamp gets the full supply p.d. so it is at full brightness; if one lamp fails the others stay on; each lamp can be switched on and off independently."),
    (p("A 6 &Omega; resistor and a 3 &Omega; resistor are connected in parallel to a battery. (a) State how the current from the battery compares with the current in each resistor. (b) State how the combined resistance compares with 3 &Omega;. (c) (Supplement) Calculate the combined resistance."),
     "(a) The current from the battery is larger than the current in either resistor (it is the sum of the branch currents). &nbsp;(b) It is less than 3 &Omega; (less than either resistor by itself). &nbsp;(c) 1/R = 1/6 + 1/3 = 0.5; R = 2.0 &Omega;."),
    (p("(Supplement) An 8.0 &Omega; resistor and a 16 &Omega; resistor are connected in series to a 12 V battery. Calculate (a) the current (b) the p.d. across each resistor, and show that the p.d.s add up to the e.m.f."),
     "(a) R = 8.0 + 16 = 24 &Omega;; I = 12 &divide; 24 = 0.50 A. &nbsp;(b) V<sub>1</sub> = 0.50 &times; 8.0 = 4.0 V; V<sub>2</sub> = 0.50 &times; 16 = 8.0 V; 4.0 + 8.0 = 12 V."),
    (p("(Supplement) A 12 &Omega; resistor and a 6.0 &Omega; resistor are connected in parallel across a 6.0 V supply.") +
     p("(a) Calculate the current in each resistor and the total current from the supply. &nbsp;(b) Calculate the combined resistance, and check it against your total current. &nbsp;(c) Explain, in terms of charge, why the currents in the branches add up to the total current."),
     "(a) 6.0 &divide; 12 = 0.50 A; 6.0 &divide; 6.0 = 1.0 A; total = 1.5 A. &nbsp;(b) 1/R = 1/12 + 1/6 = 0.25; R = 4.0 &Omega;; check: 6.0 &divide; 4.0 = 1.5 A. &nbsp;(c) Charge is conserved: it is not created, destroyed or stored at a junction, so the charge flowing into the junction each second (the total current) equals the charge flowing out along the branches each second.")])

book = bookrefs([dict(section="Topic 4.3 <em>Electric circuits</em>, 4.3.2 Series and parallel circuits: current, p.d. and resistance in series and parallel, junctions, lighting circuits", pages="209&ndash;221")])
res = resources(book, "4.3.2", "31")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 39: Action and Use of Circuit Components",
                     "You will see how sensing components change the p.d. in a circuit and how potential dividers split a voltage.")]
HTML = lesson(N, "Series and Parallel Circuits", "Topic 4: Electricity and Magnetism &middot; Lesson 38", parts)
