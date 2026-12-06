import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 46
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 46.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5.6", name="The transformer", page="34",
    core=[("Describe the construction of a simple transformer with a soft-iron core, as used for voltage transformations", ""),
          ("Use the terms primary, secondary, step-up and step-down", ""),
          ("Recall and use the equation V<sub>p</sub>/V<sub>s</sub> = N<sub>p</sub>/N<sub>s</sub> where p and s refer to primary and secondary", ""),
          ("Describe the use of transformers in high-voltage transmission of electricity", ""),
          ("State the advantages of high-voltage transmission", "")],
    ext=[("Explain the principle of operation of a simple iron-cored transformer", ""),
         ("Recall and use the equation for 100% efficiency in a transformer I<sub>p</sub>V<sub>p</sub> = I<sub>s</sub>V<sub>s</sub> where p and s refer to primary and secondary", ""),
         ("Recall and use the equation P = I<sup>2</sup>R to explain why power losses in cables are smaller when the voltage is greater", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 36, 41 and 43 you need:") +
    ul(["a changing magnetic field linking a coil induces an e.m.f. in it; an alternating current gives a changing field",
        "P = IV and V = IR; a current heats a resistance",
        "soft iron is easily magnetised and demagnetised"]))

intro = card(h2("Introduction") +
    p("A phone charger turns the 230 V mains into about 5 V; a power station sends electricity across the country at up to 400 000 V; a Tesla coil produces sparks of hundreds of thousands of volts. All of these depend on the <strong>transformer</strong>, a device with no moving parts that can increase or decrease an alternating voltage.") +
    p("Transformers are vital for the electricity grid. Without them, the huge currents needed to carry power at low voltage would waste most of the energy as heat in the cables. Stepping the voltage up for transmission and back down for use makes the grid efficient.") +
    p("In this lesson you will describe the construction of a transformer, use the turns-ratio equation, and explain why electricity is transmitted at high voltage. Extended candidates will also explain how a transformer works, use I<sub>p</sub>V<sub>p</sub> = I<sub>s</sub>V<sub>s</sub>, and calculate cable losses with P = I<sup>2</sup>R. The lesson ends with the Key Terms for the whole of Topic 4."))

s1 = card(h2("1. Construction and the Turns Ratio") +
    fig("fig46-1-transformer.png", 1, "A simple transformer: primary and secondary coils wound on a laminated soft-iron core. Here the secondary has more turns, so it is a step-up transformer.",
        "A rectangular laminated grey soft-iron core. An orange primary coil with 7 turns is wound on the left side and connected to an a.c. supply. A blue secondary coil with 12 turns is wound on the right side and connected to a lamp.", 680) +
    ul(["The <strong>primary coil</strong> (N<sub>p</sub> turns) is connected to the alternating input voltage V<sub>p</sub>.",
        "The <strong>secondary coil</strong> (N<sub>s</sub> turns) gives the output voltage V<sub>s</sub>.",
        "Both coils are wound on the same <strong>soft-iron core</strong>, which links the magnetic field of the primary to the secondary. The coils are insulated from the core and from each other: there is no electrical connection between them."]) +
    formula("V<sub>p</sub>/V<sub>s</sub> = N<sub>p</sub>/N<sub>s</sub>", "The ratio of the voltages equals the ratio of the numbers of turns (the turns ratio).") +
    ul(["A <strong>step-up</strong> transformer has <strong>more</strong> turns on the secondary than on the primary, so V<sub>s</sub> &gt; V<sub>p</sub>.",
        "A <strong>step-down</strong> transformer has <strong>fewer</strong> turns on the secondary, so V<sub>s</sub> &lt; V<sub>p</sub>.",
        "If the secondary has twice as many turns as the primary, the output voltage is twice the input voltage."]) +
    worked(1, p("A step-down transformer has 200 turns on the primary coil and 50 turns on the secondary. The input voltage is 320 V. Calculate the output voltage."),
           p("V<sub>p</sub>/V<sub>s</sub> = N<sub>p</sub>/N<sub>s</sub>: 320/V<sub>s</sub> = 200/50 = 4.") +
           p("V<sub>s</sub> = 320 &divide; 4 = <strong>80 V</strong>.") +
           p("Check: a quarter of the turns gives a quarter of the voltage.", "color:#4A5568;")) +
    worked(2, p("A phone charger contains a transformer that changes 230 V to 5.0 V. The primary coil has 2300 turns. Calculate the number of turns on the secondary coil, and state the type of transformer."),
           p("N<sub>s</sub> = N<sub>p</sub> &times; V<sub>s</sub>/V<sub>p</sub> = 2300 &times; 5.0 &divide; 230 = <strong>50 turns</strong>. It is a <strong>step-down</strong> transformer.") +
           p("Check: the turns ratio 2300 : 50 = 46 : 1 matches 230 V : 5.0 V.", "color:#4A5568;")) +
    p("Transformers can have hundreds of times more turns on the secondary. A Tesla coil acts as a very large step-up transformer, producing voltages so high that sparks leap through the air to nearby conductors.") +
    note("Take care", "Transformers only work with <strong>alternating</strong> current. A steady d.c. in the primary produces a constant field, so no e.m.f. is induced in the secondary."))

s2 = card(h2("2. High-voltage Transmission") +
    p("Electricity generated in power stations must be carried long distances to homes and industry. Transformers allow it to be transmitted at a very high voltage:") +
    fig("fig46-2-transmission.png", 2, "Electricity transmission. Step-up transformers raise the voltage at the power station; step-down transformers reduce it near the consumers.",
        "A flow diagram of five boxes joined by arrows: power station generator (25 kilovolts), step-up transformer (400 kilovolts), transmission lines on pylons (400 kilovolts), step-down transformers (33 and 11 kilovolts), homes and offices (230 volts). Caption: high voltage means low current in the long cables, so less energy is wasted as heat.", 760) +
    ul(["At the power station, a <strong>step-up</strong> transformer increases the voltage (for example from 25 kV to 400 kV).",
        "The electricity travels along overhead cables on pylons (or underground cables) at this high voltage.",
        "Near towns and cities, <strong>step-down</strong> transformers at substations reduce the voltage in stages (for example to 33 kV and 11 kV for industry), and finally to 230 V for homes and offices."]) +
    h3("Advantages of high-voltage transmission") +
    ul(["For the same power, a higher voltage means a <strong>smaller current</strong> in the cables (P = IV).",
        "A smaller current means <strong>much less energy is wasted</strong> as heat in the resistance of the cables, so transmission is more efficient and cheaper.",
        "<strong>Thinner, lighter cables</strong> can be used, so pylons can be lighter and further apart, saving cost."]) +
    note("Take care", "High voltage is used for <strong>transmission</strong> only. It is far too dangerous for use in homes, so it is stepped down before it reaches consumers."))

s3 = card(h2("3. How a Transformer Works and Its Power (Supplement)") +
    h3("Principle of operation") +
    ul(["An <strong>alternating current</strong> in the primary coil produces an <strong>alternating (continually changing) magnetic field</strong> in the soft-iron core, like a magnet whose poles keep swapping.",
        "The soft-iron core carries this changing field through the <strong>secondary coil</strong>.",
        "The changing magnetic field linking the secondary <strong>induces an alternating e.m.f.</strong> in it (electromagnetic induction). If the secondary is part of a complete circuit, an alternating current flows.",
        "Soft iron is used because it is easily magnetised and demagnetised, so it follows the rapidly changing field. The core is <strong>laminated</strong> (made of thin insulated sheets) to reduce currents induced in the core itself, which would waste energy as heat."]) +
    h3("Power in an ideal transformer") +
    p("For a 100% efficient transformer, the power output equals the power input (energy is conserved):") +
    formula("I<sub>p</sub>V<sub>p</sub> = I<sub>s</sub>V<sub>s</sub>", "If the voltage is stepped up, the current is stepped down by the same factor, and vice versa.") +
    worked(3, p("An ideal step-up transformer has an output power of 1000 W. The current in the primary coil is 25 A. (a) Calculate the input voltage. (b) The output voltage is 400 V. Calculate the output current."),
           p("(a) I<sub>p</sub>V<sub>p</sub> = 1000 W, so V<sub>p</sub> = 1000 &divide; 25 = <strong>40 V</strong>.") +
           p("(b) I<sub>s</sub> = 1000 &divide; 400 = <strong>2.5 A</strong>.") +
           p("Check: voltage &times;10, current &divide;10.", "color:#4A5568;")) +
    p("Real transformers are not quite 100% efficient: some energy is wasted heating the coils and the core. Efficiency = (I<sub>s</sub>V<sub>s</sub>)/(I<sub>p</sub>V<sub>p</sub>) &times; 100%. For example, a transformer taking 0.50 A at 230 V (115 W) and giving 8.5 A at 12 V (102 W) is 102/115 &times; 100% = 89% efficient. Using thick, low-resistance copper coils and a laminated core increases the efficiency.") +
    h3("Power losses in cables: P = I<sup>2</sup>R") +
    p("The power wasted as heat in a cable of resistance R carrying a current I is:") +
    formula("P = I<sup>2</sup>R", "From P = IV and V = IR. The loss depends on the square of the current.") +
    p("Doubling the transmission voltage halves the current (for the same power), which reduces the power loss to a <strong>quarter</strong>. Increasing the voltage by a factor of 10 cuts the loss to 1/100.") +
    worked(4, p("A power station sends 10 MW through cables of total resistance 5.0 &Omega;. Calculate the current and the power lost in the cables when the transmission voltage is (a) 11 kV (b) 400 kV."),
           p("(a) I = P/V = 10 &times; 10<sup>6</sup> &divide; 11 000 = 909 A. Loss = I<sup>2</sup>R = 909<sup>2</sup> &times; 5.0 = 4.1 &times; 10<sup>6</sup> W = <strong>4.1 MW</strong>, about 41% of the power.") +
           p("(b) I = 10 &times; 10<sup>6</sup> &divide; 400 000 = 25 A. Loss = 25<sup>2</sup> &times; 5.0 = 3125 W &asymp; <strong>3.1 kW</strong>, about 0.03%.") +
           p("Check: the voltage is 36 times larger, so the loss is about 36<sup>2</sup> &asymp; 1300 times smaller.", "color:#4A5568;")) +
    fig("fig46-3-power-loss.png", 3, "Percentage of the power lost in the cables against transmission voltage, for 10 MW sent through 5.0 &Omega;. The loss falls steeply as the voltage increases.",
        "A graph of percentage of power lost against transmission voltage in kilovolts. The red curve falls very steeply: 41.3 percent at 11 kilovolts, 4.59 percent at 33 kilovolts, 0.287 percent at 132 kilovolts and 0.0312 percent at 400 kilovolts.", 720) +
    note("Take care", "In P = I<sup>2</sup>R for cable losses, use the current in the cable and the resistance of the cable, not the transmission voltage."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A step-up transformer gives out more power than it takes in.&rdquo;",
     "Energy is conserved. A step-up transformer increases the <strong>voltage</strong> but decreases the <strong>current</strong>; at best, the power out equals the power in."),
    ("&ldquo;Transformers work on d.c. batteries as well as a.c.&rdquo;",
     "A transformer needs a <strong>changing</strong> magnetic field, so it only works with alternating current. Steady d.c. induces no output.")])

apps = applications([
    ("The national grid", "Step-up and step-down transformers let electricity travel hundreds of kilometres with only small losses."),
    ("Chargers and adapters", "Step-down transformers (or switch-mode circuits) reduce the mains to the low voltages phones and laptops need."),
    ("Substations", "Local substations step 11 kV down to 230 V for streets of houses."),
    ("Welding and induction heating", "Step-down transformers give very large currents at low voltage to melt and join metals.")])

summ = summary([
    "A transformer has primary and secondary coils wound on a soft-iron core; it changes the size of an alternating voltage.",
    "V<sub>p</sub>/V<sub>s</sub> = N<sub>p</sub>/N<sub>s</sub>; step-up transformers have more secondary turns, step-down fewer.",
    "Electricity is transmitted at high voltage: the current is smaller, so less energy is wasted heating the cables, and thinner cables can be used.",
    "An alternating current in the primary produces a changing field in the core, which induces an alternating e.m.f. in the secondary (Supplement).",
    "For an ideal transformer I<sub>p</sub>V<sub>p</sub> = I<sub>s</sub>V<sub>s</sub>; cable losses P = I<sup>2</sup>R fall sharply when the voltage is increased (Supplement)."])

terms = key_terms(4, [
    ["Magnetic field", "A region in which a magnetic pole experiences a force; its direction is the direction of the force on a N pole."],
    ["Induced magnetism", "Magnetism produced in a magnetic material placed in a magnetic field."],
    ["Soft iron / steel", "Soft iron is easily magnetised and demagnetised (temporary magnets); steel keeps its magnetism (permanent magnets)."],
    ["Electric charge", "Measured in coulombs (C); like charges repel and unlike charges attract."],
    ["Electric field", "A region in which an electric charge experiences a force; its direction is that of the force on a positive charge (Supplement)."],
    ["Current", "The rate of flow of charge, I = Q/t (Supplement), in amperes; measured with an ammeter in series."],
    ["Electromotive force (e.m.f.)", "The electrical work done by a source in moving a unit charge around a complete circuit, in volts."],
    ["Potential difference (p.d.)", "The work done by a unit charge passing through a component, in volts; measured with a voltmeter in parallel."],
    ["Resistance", "R = V/I, in ohms (&Omega;); for a wire it increases with length and decreases with cross-sectional area."],
    ["Electrical power and energy", "P = IV; E = IVt; 1 kWh = 3.6 &times; 10<sup>6</sup> J."],
    ["Series and parallel", "Series: same current, R = R<sub>1</sub> + R<sub>2</sub>. Parallel: same p.d., combined resistance less than either resistor."],
    ["Potential divider", "Resistors in series sharing a p.d. in the ratio of their resistances, R<sub>1</sub>/R<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub> (Supplement)."],
    ["Thermistor (NTC) / LDR", "Resistance falls as temperature rises / as light intensity increases."],
    ["Diode", "A component that lets current flow in one direction only; an LED also emits light (Supplement)."],
    ["Fuse / trip switch", "Breaks the circuit when the current exceeds its rating or setting."],
    ["Earth wire / double insulation", "Earthing makes a live metal case blow the fuse; double insulation gives a non-conducting case."],
    ["Electromagnetic induction", "An e.m.f. is induced when a conductor cuts magnetic field lines or the field linking it changes."],
    ["Slip rings / split-ring commutator", "Slip rings keep a generator&rsquo;s output alternating; a commutator reverses the current in a motor coil every half turn."],
    ["Solenoid", "A long coil; its field is like a bar magnet&rsquo;s outside and strong and uniform inside."],
    ["Fleming&rsquo;s rules", "Left hand: force on a current (motors). Right hand: induced current (generators) (Supplement)."],
    ["Transformer", "Changes an alternating voltage: V<sub>p</sub>/V<sub>s</sub> = N<sub>p</sub>/N<sub>s</sub>; step-up or step-down."]])

prac = practice([
    (p("(a) Describe the construction of a simple transformer. (b) State what is meant by a step-down transformer."),
     "(a) Two coils of insulated wire, the primary and the secondary, wound on the same (laminated) soft-iron core. &nbsp;(b) A transformer with fewer turns on the secondary coil than on the primary, so the output voltage is smaller than the input voltage."),
    (p("A transformer has 500 turns on its primary coil and 25 000 turns on its secondary coil. The primary is connected to a 230 V a.c. supply. Calculate the output voltage and state the type of transformer."),
     "V<sub>s</sub> = V<sub>p</sub> &times; N<sub>s</sub>/N<sub>p</sub> = 230 &times; 25 000 &divide; 500 = 11 500 V (11.5 kV). It is a step-up transformer."),
    (p("Describe how transformers are used in the transmission of electricity from a power station to homes, and state <strong>two</strong> advantages of transmitting at a high voltage."),
     "A step-up transformer at the power station increases the voltage (for example to 400 kV) for transmission along the cables; step-down transformers at substations reduce it in stages to 230 V for homes. Advantages: the current is smaller, so less energy is wasted as heat in the cables; thinner (cheaper, lighter) cables can be used."),
    (p("(Supplement) Explain how an alternating voltage applied to the primary coil of a transformer produces a voltage across the secondary coil, and why the transformer would not work with a d.c. supply."),
     "The alternating current in the primary produces a continually changing magnetic field in the soft-iron core. The core links this changing field with the secondary coil, so an alternating e.m.f. is induced across the secondary (electromagnetic induction). A d.c. supply gives a steady current and a constant field, so there is no changing field and no e.m.f. is induced."),
    (p("(Supplement) An ideal transformer steps 230 V down to 11.5 V. The output current is 4.0 A.") +
     p("(a) Calculate the input current. &nbsp;(b) Electricity is sent along a cable of resistance 0.50 &Omega;. Calculate the power wasted in the cable for a current of 4.0 A and for a current of 0.20 A, and explain what this shows."),
     "(a) I<sub>p</sub> = I<sub>s</sub>V<sub>s</sub>/V<sub>p</sub> = 4.0 &times; 11.5 &divide; 230 = 0.20 A. &nbsp;(b) P = I<sup>2</sup>R: 4.0<sup>2</sup> &times; 0.50 = 8.0 W; 0.20<sup>2</sup> &times; 0.50 = 0.020 W. A current 20 times smaller wastes 400 times less power, because the loss depends on the square of the current, so transmitting the same power at a higher voltage (smaller current) greatly reduces cable losses.")])

book = bookrefs([dict(section="Topic 4.5 <em>Electromagnetic effects</em>, 4.5.6 The transformer: construction, turns ratio, transmission of electricity, power and cable losses", pages="229&ndash;250")])
res = resources(book, "4.5.6", "34")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 4 Quiz, then Lesson 47: The Atom",
                     "This completes Topic 4. Test yourself with the Topic 4 Quiz, then begin Topic 5, Nuclear Physics, with the structure of the atom.")]
HTML = lesson(N, "The Transformer", "Topic 4: Electricity and Magnetism &middot; Lesson 46", parts)
