import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 39
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 39.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.3.3", name="Action and use of circuit components", page="32",
    core=[("Know that the p.d. across an electrical conductor increases as its resistance increases for a constant current", "")],
    ext=[("Describe the action of a variable potential divider", ""),
         ("Recall and use the equation for two resistors used as a potential divider R<sub>1</sub>/R<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub>", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 35, 37 and 38 you need:") +
    ul(["V = IR for each component",
        "in a series circuit the current is the same everywhere and the supply p.d. is shared",
        "an NTC thermistor&rsquo;s resistance falls as it gets hotter; an LDR&rsquo;s falls in brighter light"]))

intro = card(h2("Introduction") +
    p("A robot vacuum cleaner must sense walls, stairs and dirt; a street light must notice when it gets dark; a fire alarm must respond to heat. Circuits like these <strong>sense</strong> a change in their surroundings and then <strong>act</strong>, switching on a motor, a lamp, a heater or an alarm.") +
    p("The sensing is done by components whose resistance changes with the conditions, such as thermistors and light-dependent resistors. A change in resistance changes the p.d. across the component, and that change in p.d. can then switch another part of the circuit, often through a relay.") +
    p("In this lesson you will link p.d. and resistance for a constant current, see how sensing circuits work, and (for Extended candidates) use potential dividers to split a p.d. in any ratio."))

s1 = card(h2("1. P.d. and Resistance at Constant Current") +
    p("Rearranging R = V/I gives V = IR. If the same current flows through several conductors, for example resistors in series, then:") +
    formula("for a constant current, V &prop; R", "The p.d. across an electrical conductor increases as its resistance increases.") +
    p("This is why, in a series circuit, the component with the largest resistance has the largest share of the supply p.d. It also means that if the resistance of a sensing component changes, the p.d. across it changes too.") +
    worked(1, p("A current of 0.20 A flows through three resistors in series: 10 &Omega;, 20 &Omega; and 50 &Omega;. Calculate the p.d. across each and describe the pattern."),
           p("V = IR: 0.20 &times; 10 = <strong>2.0 V</strong>; 0.20 &times; 20 = <strong>4.0 V</strong>; 0.20 &times; 50 = <strong>10 V</strong>.") +
           p("The current is the same, so the p.d. is proportional to the resistance: doubling R doubles V.") +
           p("Check: the supply must provide 2.0 + 4.0 + 10 = 16 V.", "color:#4A5568;")) +
    h3("Sensing circuits") +
    ul(["An <strong>LDR</strong> in series with a fixed resistor: in the dark the LDR&rsquo;s resistance is high, so it takes a large share of the supply p.d.; in bright light its resistance is low and its p.d. is small. The changing p.d. can switch on a street light at dusk.",
        "A <strong>thermistor</strong> in series with a fixed resistor: as the temperature rises the thermistor&rsquo;s resistance falls, so the p.d. across it falls and the p.d. across the fixed resistor rises. This can trigger a fire alarm or switch off a heater.",
        "The output p.d. is usually connected to an electronic switch or a <strong>relay</strong>, so that a small sensing current can switch on a much larger current for a motor, lamp or heater."]) +
    note("Take care", "V &prop; R only when the <strong>current is constant</strong> (the same current through each resistor). Across a fixed supply, a component with a larger resistance takes a smaller current."))

s2 = card(h2("2. Potential Dividers (Supplement)") +
    p("A <strong>potential divider</strong> is simply two (or more) resistors in series across a supply. It splits (divides) the supply p.d. into parts, in the <strong>same ratio as the resistances</strong>. For example, if a lamp needs only 2 V but the supply is 10 V, a potential divider can split the 10 V into 2 V and 8 V.") +
    formula("R<sub>1</sub>/R<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub>", "V<sub>1</sub> and V<sub>2</sub> are the p.d.s across R<sub>1</sub> and R<sub>2</sub>; V<sub>1</sub> + V<sub>2</sub> = supply p.d.") +
    fig("fig39-1-potential-divider.png", 1, "A potential divider: 1 &Omega; and 4 &Omega; in series across 10 V. The total of 5 &Omega; splits the 10 V into five parts: 2 V across R<sub>1</sub> and 8 V across R<sub>2</sub>.",
        "A 10 volt battery connected across two resistors in series, R1 of 1 ohm and R2 of 4 ohms. A voltmeter across R1 reads 2 volts and a voltmeter across R2 reads 8 volts.", 600) +
    p("It does not matter which resistor you call R<sub>1</sub>, as long as V<sub>1</sub> is the p.d. across R<sub>1</sub>. Think in terms of the ratio of p.d.s: a resistance four times as big needs four times the p.d. (each coulomb transfers four times as much energy in it).") +
    worked(2, p("In Figure 39.1, show that the p.d.s are 2 V and 8 V."),
           p("Total resistance = 1 + 4 = 5 &Omega;, so the 10 V is shared in 5 equal parts of 2 V.") +
           p("V<sub>1</sub> = 1 part = <strong>2 V</strong>; V<sub>2</sub> = 4 parts = <strong>8 V</strong>.") +
           p("Check: R<sub>1</sub>/R<sub>2</sub> = 1/4 and V<sub>1</sub>/V<sub>2</sub> = 2/8 = 1/4.", "color:#4A5568;")) +
    worked(3, p("A 10 &Omega; resistor and a 20 &Omega; resistor are in series. The p.d. across the 10 &Omega; resistor is 5.0 V. Calculate (a) the p.d. across the 20 &Omega; resistor (b) the supply p.d."),
           p("(a) R<sub>1</sub>/R<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub>: 10/20 = 5.0/V<sub>2</sub>, so V<sub>2</sub> = 20 &times; 5.0 &divide; 10 = <strong>10 V</strong>. (The resistance is twice as big, so the p.d. is twice as big.)") +
           p("(b) 5.0 + 10 = <strong>15 V</strong>.") +
           p("Check: current = 5.0 &divide; 10 = 0.50 A; 0.50 &times; 20 = 10 V.", "color:#4A5568;")) +
    h3("The variable potential divider (potentiometer)") +
    p("A <strong>variable potential divider</strong> (potentiometer) is a single long resistor with a <strong>sliding contact</strong> (wiper). The supply is connected across the whole resistor AB, and the output p.d. is taken between the wiper and one end, A. The wiper divides the resistor into two parts in series: moving it changes the ratio of the two resistances, and so changes the output p.d. smoothly from <strong>zero</strong> (wiper at A) up to the <strong>full supply p.d.</strong> (wiper at B).") +
    fig("fig39-2-potentiometer.png", 2, "A variable potential divider. The output p.d. between end A and the wiper rises steadily from 0 to the full 12 V as the wiper moves from A to B.",
        "Left: a long resistor AB connected across a 12 volt supply, with an orange sliding contact on top; a voltmeter labelled output is connected between the wiper and end A. Right: a graph of output in volts against x, the fraction of AB between A and the wiper; a straight line rises from 0 at x equals 0 to 12 volts at x equals 1.", 760) +
    p("Potentiometers are used as volume controls, dimmer switches and to provide an adjustable p.d. in experiments; unlike a variable resistor in series, they can reduce the output right down to zero.") +
    worked(4, p("A thermistor and a fixed 2.0 k&Omega; resistor form a potential divider across a 9.0 V supply (Figure 39.3). The thermistor&rsquo;s resistance is 4.0 k&Omega; when cold and 1.0 k&Omega; when hot. Calculate the output p.d. across the fixed resistor in each case and explain how the circuit can act as a fire alarm."),
           p("Cold: total 6.0 k&Omega;; V = 9.0 &times; 2.0/6.0 = <strong>3.0 V</strong>.") +
           p("Hot: total 3.0 k&Omega;; V = 9.0 &times; 2.0/3.0 = <strong>6.0 V</strong>.") +
           p("As the temperature rises, the thermistor&rsquo;s resistance falls, so its share of the 9.0 V falls and the output p.d. across the fixed resistor rises. When the output passes a set value it can switch on an alarm, through a relay or an electronic switch.") +
           p("Check: in each case the two p.d.s add up to 9.0 V (6.0 + 3.0 and 3.0 + 6.0).", "color:#4A5568;")) +
    fig("fig39-3-sensing-circuit.png", 3, "A temperature-sensing potential divider: as the thermistor warms up, its resistance falls and the output p.d. across the fixed resistor rises.",
        "A 9 volt battery across a thermistor (top) and a fixed 2 kilohm resistor (bottom) in series. Output terminals are taken across the fixed resistor, labelled output p.d. to an alarm or relay.", 600) +
    note("Take care", "In a potential divider the larger resistor always has the larger p.d. Check that your two p.d.s add up to the supply p.d."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The bigger resistor in a series circuit has the smaller p.d., because it lets less current through.&rdquo;",
     "The current is the <strong>same</strong> through both. With the same current, V = IR, so the <strong>larger</strong> resistance has the <strong>larger</strong> p.d."),
    ("&ldquo;A potential divider changes the supply&rsquo;s e.m.f.&rdquo;",
     "The supply e.m.f. is unchanged. A potential divider <strong>shares</strong> it between resistors; the output is just one part of the total.")])

apps = applications([
    ("Automatic lighting", "An LDR potential divider switches on street lights, garden lights and phone screen brightness changes as the light level changes."),
    ("Temperature control", "Thermistor potential dividers are used in thermostats, fire alarms and to protect phone batteries from overheating."),
    ("Volume and dimmer controls", "Potentiometers in audio equipment and dimmer switches give a smooth, adjustable output."),
    ("Robots and sensors", "Robot vacuum cleaners and other smart devices use sensing resistors and potential dividers to detect their surroundings and decide when to act.")])

summ = summary([
    "For a constant current, the p.d. across a conductor increases as its resistance increases (V = IR).",
    "Sensing circuits use thermistors and LDRs, whose changing resistance changes the p.d. across them; the output can switch a relay.",
    "A potential divider is two resistors in series; it splits the supply p.d. in the ratio of the resistances: R<sub>1</sub>/R<sub>2</sub> = V<sub>1</sub>/V<sub>2</sub> (Supplement).",
    "A variable potential divider (potentiometer) gives an output that can be adjusted smoothly from zero to the full supply p.d. by moving the sliding contact (Supplement)."])

prac = practice([
    (p("A current of 0.15 A flows through a 20 &Omega; resistor and a 60 &Omega; resistor in series. (a) Calculate the p.d. across each resistor. (b) State the relationship between p.d. and resistance shown by your answers."),
     "(a) 0.15 &times; 20 = 3.0 V; 0.15 &times; 60 = 9.0 V. &nbsp;(b) For a constant current, the p.d. increases as the resistance increases (it is proportional to the resistance)."),
    (p("An LDR is connected in series with a fixed resistor and a battery. Describe what happens to the p.d. across the LDR as the room gets darker, and suggest how this could be used."),
     "In the dark the LDR&rsquo;s resistance increases, so it takes a larger share of the battery p.d.: the p.d. across the LDR rises (and the p.d. across the fixed resistor falls). The rising p.d. can switch on a lamp (for example a street light or night light) through a relay or electronic switch."),
    (p("(Supplement) Describe the action of a variable potential divider."),
     "A long resistor is connected across the supply, with a sliding contact (wiper) that can move along it. The output p.d. is taken between the wiper and one end. Moving the wiper changes the ratio of the resistances of the two parts on either side of it, so the output p.d. changes smoothly from zero (wiper at that end) to the full supply p.d. (wiper at the other end)."),
    (p("(Supplement) A 3.0 k&Omega; resistor and a 9.0 k&Omega; resistor are connected in series across a 12 V supply. Calculate the p.d. across each resistor."),
     "Ratio 3 : 9 = 1 : 3, so the 12 V is split into 4 parts of 3.0 V: 3.0 V across 3.0 k&Omega; and 9.0 V across 9.0 k&Omega; (check: 3.0/9.0 = 3.0/9.0 and 3.0 + 9.0 = 12 V)."),
    (p("(Supplement) An LDR and a 10 k&Omega; fixed resistor form a potential divider across a 6.0 V supply. The LDR&rsquo;s resistance is 50 k&Omega; in the dark and 2.0 k&Omega; in daylight.") +
     p("(a) Calculate the p.d. across the LDR in the dark and in daylight. &nbsp;(b) Suggest how the circuit could switch on a night light."),
     "(a) Dark: V = 6.0 &times; 50/(50 + 10) = 5.0 V. Daylight: V = 6.0 &times; 2.0/(2.0 + 10) = 1.0 V. &nbsp;(b) Connect the output across the LDR to an electronic switch or relay that switches on the lamp when the p.d. rises above a set value (in the dark), and off when it falls (in daylight).")])

book = bookrefs([dict(section="Topic 4.3 <em>Electric circuits</em>, 4.3.3 Action and use of circuit components: sensing circuits, potential dividers and potentiometers", pages="209&ndash;221")])
res = resources(book, "4.3.3", "32")

parts = [obj, intro, s1, s2, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 40: Electrical Safety",
                     "You will learn the hazards of mains electricity and how fuses, trip switches, earthing and double insulation keep people safe.")]
HTML = lesson(N, "Action and Use of Circuit Components", "Topic 4: Electricity and Magnetism &middot; Lesson 39", parts)
