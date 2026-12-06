import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 37
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 37.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.3.1", name="Circuit diagrams and circuit components", page="31",
    core=[("Draw and interpret circuit diagrams containing cells, batteries, power supplies, generators, potential dividers, switches, resistors (fixed and variable), heaters, thermistors (NTC only), light-dependent resistors (LDRs), lamps, motors, bells, ammeters, voltmeters, magnetising coils, transformers, fuses and relays and know how these components behave in the circuit", "")],
    ext=[("Draw and interpret circuit diagrams containing diodes and light-emitting diodes (LEDs) and know how these components behave in the circuit", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 33 to 35 you need:") +
    ul(["ammeters are connected in series and voltmeters in parallel",
        "resistance R = V/I: for a fixed p.d., a larger resistance gives a smaller current",
        "the I&ndash;V graphs of a filament lamp and a diode (Supplement)"]))

intro = card(h2("Introduction") +
    p("An architect&rsquo;s plan of a railway station shows platforms, ticket machines, waiting areas and shops as simple shapes, so that anyone trained to read it understands the design at a glance. An electronic circuit diagram does the same job for a printed circuit board: hundreds of components, each with its own function, are shown by agreed symbols joined by lines.") +
    p("Every phone, washing machine and car contains circuits built from a small set of basic components: sources of energy, switches, resistors, sensors, lamps, motors, meters and protection devices. To design, build or repair a circuit you must be able to read and draw its diagram, and know what each component does.") +
    p("In this lesson you will learn the conventions for circuit diagrams, the symbols for all the components in the syllabus, and how each component behaves. Extended candidates will also study diodes and light-emitting diodes."))

s1 = card(h2("1. Drawing Circuit Diagrams") +
    p("Circuit diagrams follow agreed conventions so that other people can interpret them:") +
    ul(["draw wires as <strong>straight lines</strong> with right-angled corners, joined in a complete loop;",
        "use the standard <strong>symbols</strong> for components, not pictures of the real objects;",
        "connect <strong>ammeters in series</strong> and <strong>voltmeters in parallel</strong> across the component being measured;",
        "mark a <strong>junction</strong>, where wires join, with a dot; wires that cross without a dot are not connected."]) +
    fig("fig37-1-example-circuit.png", 1, "A circuit diagram drawn with the conventions: straight wires, standard symbols, the ammeter in series and the voltmeter in parallel with the lamp.",
        "A rectangular circuit: a battery of two cells and a switch along the top, an ammeter on the right side and a lamp along the bottom. A voltmeter is connected across the lamp, joined at two junction dots.", 640) +
    worked(1, p("Look at Figure 37.1. (a) Name the components connected in series with the lamp. (b) State what the voltmeter measures. (c) State what happens to the ammeter reading when the switch is opened."),
           p("(a) The battery, the switch and the ammeter (all in the same single loop as the lamp).") +
           p("(b) The p.d. across the lamp.") +
           p("(c) It falls to <strong>zero</strong>: the circuit is broken, so no current flows.") +
           p("Check: the voltmeter is not in series, because it is connected across the lamp at two junctions.", "color:#4A5568;")) +
    note("Take care", "Leave no gaps in the wires of a circuit diagram (except in an open switch), and draw a cell with the long thin line as the positive terminal."))

s2 = card(h2("2. Component Symbols and What They Do") +
    fig("fig37-2-circuit-symbols.png", 2, "Circuit symbols for the components in the syllabus. Diodes and LEDs (S) are for Extended candidates.",
        "A chart of 25 circuit symbols with labels: cell, battery of cells, d.c. power supply, a.c. power supply, generator, fixed resistor, variable resistor, thermistor, light-dependent resistor, heater, potential divider, switch, lamp, motor, electric bell, ammeter, voltmeter, fuse, magnetising coil, transformer, relay coil and switch, diode, LED, earth and junction.", 780) +
    table(["Component", "How it behaves in a circuit"], [
        ["cell, battery, d.c. power supply", "source of e.m.f. that drives a direct current; a battery is two or more cells in series"],
        ["a.c. power supply, generator", "source of alternating current (a generator produces it by electromagnetic induction, Lesson 42)"],
        ["switch", "closed: completes the circuit; open: breaks it so no current flows"],
        ["fixed resistor", "limits the current; R stays constant"],
        ["variable resistor", "resistance can be changed to vary the current, e.g. to dim a lamp or control a motor&rsquo;s speed"],
        ["potential divider", "a resistor with a sliding contact that supplies a variable p.d. (Lesson 39)"],
        ["heater", "a resistor designed to transfer electrical energy to the thermal store of its surroundings"],
        ["thermistor (NTC)", "resistance decreases as its temperature increases; used to sense temperature"],
        ["light-dependent resistor (LDR)", "resistance decreases as the light falling on it gets brighter; used to sense light"],
        ["lamp", "lights up when current flows; brighter for a larger current"],
        ["motor", "transfers electrical energy to kinetic energy (Lesson 45)"],
        ["electric bell", "rings when current flows, using an electromagnet"],
        ["ammeter / voltmeter", "measure current (in series) and p.d. (in parallel)"],
        ["magnetising coil", "becomes an electromagnet when current flows (Lesson 43)"],
        ["transformer", "changes the size of an alternating p.d. (Lesson 46)"],
        ["fuse", "a thin wire that melts and breaks the circuit if the current is too large (Lesson 40)"],
        ["relay", "a switch operated by an electromagnet: a small current in the relay coil switches a separate circuit on or off"]]) +
    fig("fig37-3-thermistor-ldr.png", 3, "How the resistance of (a) an NTC thermistor changes with temperature and (b) an LDR changes with light intensity.",
        "Two graphs. a: resistance against temperature from 0 to 100 degrees Celsius, falling steeply at first and then more gradually. b: resistance against light intensity, falling steeply at low light and levelling off in bright light.", 760) +
    worked(2, p("A thermistor is connected to a 6.0 V supply. Its resistance is 1500 &Omega; at 20 &deg;C and 300 &Omega; at 60 &deg;C. (a) Calculate the current at each temperature, in mA. (b) Suggest a use for this behaviour."),
           p("(a) At 20 &deg;C: I = V/R = 6.0 &divide; 1500 = 0.004 0 A = <strong>4.0 mA</strong>. At 60 &deg;C: I = 6.0 &divide; 300 = 0.020 A = <strong>20 mA</strong>.") +
           p("(b) The current (or the p.d. across another resistor in series) changes with temperature, so the circuit can sense temperature: for example a fire alarm, an electronic thermometer or a thermostat that switches a heater on and off.") +
           p("Check: NTC means negative temperature coefficient: hotter, lower resistance, more current.", "color:#4A5568;")) +
    note("Take care", "Do not mix up the thermistor and LDR symbols. The thermistor has a bent line through the box; the LDR has two arrows pointing in (light arriving)."))

s3 = card(h2("3. Diodes and Light-emitting Diodes (Supplement)") +
    p("A <strong>diode</strong> is a semiconductor component that lets current flow in <strong>one direction only</strong>. Its symbol is an arrowhead with a bar: conventional current can flow in the direction the arrowhead points.") +
    ul(["When the diode points in the direction of the conventional current (<strong>forward bias</strong>), it has a low resistance once the p.d. across it is more than about 0.6&ndash;0.7 V, and the current flows.",
        "When it is connected the other way round (<strong>reverse bias</strong>), its resistance is very high and almost no current flows.",
        "A diode is non-ohmic: its I&ndash;V graph is not a straight line (Lesson 35)."]) +
    fig("fig37-4-diode-circuits.png", 4, "A diode in series with a lamp. Left: the diode points along the conventional current, so the lamp lights. Right: the cell is reversed, the diode is reverse biased and the lamp stays off.",
        "Two identical circuits each with a cell, a diode and a lamp in one loop. In the left circuit the cell's positive terminal is on the left, so current reaches the diode from the left in the direction its arrow points; the caption says lamp lights, forward. In the right circuit the cell is reversed; caption: lamp off, reverse.", 760) +
    p("A <strong>light-emitting diode (LED)</strong> behaves like a diode but also gives out light, of a single colour, when a current flows through it in the forward direction. It is drawn as a diode symbol with two arrows pointing outwards. LEDs are used as indicator lights, in displays and in very efficient lamps; a resistor is usually connected in series to limit the current.") +
    worked(3, p("A diode is connected in series with a lamp and an a.c. supply. (a) Describe the current in the lamp. (b) Explain why the lamp is dimmer than when it is connected directly to the same supply."),
           p("(a) Current flows only during the half of each cycle when the diode is forward biased; during the other half there is almost no current. The current is in one direction only (it has been rectified).") +
           p("(b) Current flows for only about half the time, so the lamp receives energy for only half of each cycle.") +
           p("Check: a diode blocks current in the reverse direction.", "color:#4A5568;")) +
    note("Take care", "Draw a diode so that its arrowhead points in the direction of the <strong>conventional current</strong> (from + towards &minus;) if you want the current to flow."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Wires that cross on a circuit diagram are always connected.&rdquo;",
     "Wires are connected only where a <strong>junction dot</strong> is drawn. Crossing lines without a dot are not joined."),
    ("&ldquo;A thermistor&rsquo;s resistance increases when it gets hotter, like a lamp filament.&rdquo;",
     "An <strong>NTC thermistor</strong> does the opposite: its resistance <strong>decreases</strong> as its temperature increases. Similarly, an LDR&rsquo;s resistance decreases in brighter light.")])

apps = applications([
    ("Automatic street lights", "An LDR senses the evening darkness; its rising resistance is used to switch the lamps on through a relay."),
    ("Thermostats and fire alarms", "Thermistors sense temperature changes and switch heaters, fans or alarms on or off."),
    ("Indicator lights", "LEDs show when a phone is charging or a device is on, using very little power."),
    ("Car starter motors", "A small current through a relay coil switches on the very large current needed by the starter motor.")])

summ = summary([
    "Circuit diagrams use straight wires, standard symbols, junction dots, ammeters in series and voltmeters in parallel.",
    "Sources (cells, batteries, power supplies, generators) provide the e.m.f.; switches open and close the circuit.",
    "Fixed and variable resistors control the current; heaters transfer energy by heating; lamps, motors and bells transfer energy usefully.",
    "An NTC thermistor&rsquo;s resistance falls as temperature rises; an LDR&rsquo;s resistance falls as light intensity increases.",
    "Fuses protect circuits; relays let a small current switch a separate circuit; transformers change alternating p.d.s; magnetising coils become electromagnets.",
    "A diode lets current flow in one direction only; an LED is a diode that emits light (Supplement)."])

prac = practice([
    (p("Name the component that: (a) has a resistance that decreases as it gets warmer (b) melts to break a circuit when the current is too large (c) lets a small current switch on a larger current in a separate circuit (d) can be adjusted to change the current in a circuit."),
     "(a) NTC thermistor. &nbsp;(b) Fuse. &nbsp;(c) Relay. &nbsp;(d) Variable resistor."),
    (p("Describe how the resistance of a light-dependent resistor changes from a dark room to bright sunlight, and suggest one use of an LDR."),
     "Its resistance is very high in the dark and decreases as the light becomes brighter. Uses: automatic street lights or security lights, camera light meters, burglar alarms, light-sensing switches."),
    (p("A student builds a circuit containing a battery, a switch, a lamp, a variable resistor and an ammeter, all in series, with a voltmeter across the lamp. (a) Describe or draw the circuit diagram. (b) State what happens to the ammeter reading and the brightness of the lamp when the resistance of the variable resistor is increased."),
     "(a) One loop with the battery, switch, lamp, variable resistor and ammeter in series, drawn with straight wires and standard symbols; the voltmeter connected in parallel across the lamp, joined with junction dots. &nbsp;(b) The total resistance increases, so the current (ammeter reading) decreases and the lamp becomes dimmer."),
    (p("An LDR is connected to a 9.0 V supply. Its resistance is 90 k&Omega; in the dark and 450 &Omega; in bright light. Calculate the current in each case."),
     "Dark: I = 9.0 &divide; 90 000 = 1.0 &times; 10<sup>&minus;4</sup> A (0.10 mA). Bright light: I = 9.0 &divide; 450 = 0.020 A (20 mA)."),
    (p("(Supplement) A red LED, a resistor and a cell are connected in series, and the LED lights. (a) State what happens when the cell is turned round, and explain why. (b) Suggest why a resistor is connected in series with the LED. (c) State <strong>one</strong> advantage of LEDs as indicator lamps."),
     "(a) The LED goes out: it is now reverse biased, so its resistance is very high and almost no current flows (current can only flow in the direction of the arrow in its symbol). &nbsp;(b) To limit the current so that the LED is not damaged. &nbsp;(c) Any one: uses very little power; long-lasting; small; gives a single bright colour; switches on instantly.")])

book = bookrefs([dict(section="Topic 4.3 <em>Electric circuits</em>, 4.3.1 Circuit diagrams and circuit components: symbols, conventions, thermistors and LDRs, relays, diodes and LEDs", pages="209&ndash;221")])
res = resources(book, "4.3.1", "31")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 38: Series and Parallel Circuits",
                     "You will compare current, p.d. and resistance in series and parallel circuits, and see why lighting circuits are wired in parallel.")]
HTML = lesson(N, "Circuit Diagrams and Circuit Components", "Topic 4: Electricity and Magnetism &middot; Lesson 37", parts)
