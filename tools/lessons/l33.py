import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 33
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 33.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.2.2", name="Electric current", page="29",
    core=[("Know that electric current is related to the flow of charge", ""),
          ("Describe the use of ammeters (analogue and digital) with different ranges", ""),
          ("Describe electrical conduction in metals in terms of the movement of free electrons", ""),
          ("Know the difference between direct current (d.c.) and alternating current (a.c.)", "")],
    ext=[("Define electric current as the charge passing a point per unit time; recall and use the equation I = Q/t", ""),
         ("State that conventional current is from positive to negative and that the flow of free electrons is from negative to positive", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lesson 32 you need:") +
    ul(["charge is carried by electrons; the charge on an electron is &minus;1.6 &times; 10<sup>&minus;19</sup> C, and charge is measured in coulombs (Supplement)",
        "metals contain free electrons; insulators do not",
        "rearranging simple equations and converting minutes and hours to seconds"]))

intro = card(h2("Introduction") +
    p("When you switch on a torch, the lamp lights almost instantly, even though the battery is some distance away. Something must be moving through the wires all the time the lamp is on. That something is <strong>charge</strong>: in a metal wire, a vast number of electrons drifting slowly through the copper, all pushed along together by the battery.") +
    p("The rate at which charge flows is the <strong>electric current</strong>. A phone charger may supply about 2 A, a kettle about 10 A, and a lightning stroke tens of thousands of amperes for a fraction of a second.") +
    p("In this lesson you will link current to the flow of charge, measure current with ammeters, describe conduction in metals, and compare direct and alternating current. Extended candidates will also use I = Q/t and meet conventional current."))

s1 = card(h2("1. Current is a Flow of Charge") +
    p("An <strong>electric current</strong> is a flow of electric charge. When charges are stationary there is no current; when they move round a circuit there is a current. The current is larger if more charge flows each second. It can be increased by:") +
    ul(["making each charged particle move faster;",
        "having more charged particles moving;",
        "having each particle carry more charge."]) +
    p("Current is measured in <strong>amperes</strong> (amps, A). Small currents are often given in milliamperes: 1 mA = 0.001 A.") +
    h3("Defining current (Supplement)") +
    p("Electric current is the <strong>charge passing a point per unit time</strong>:") +
    formula("I = Q/t", "I = current in A; Q = charge in C; t = time in s. So 1 A is a flow of 1 C per second, and Q = It.") +
    worked(1, p("A current of 2.4 A flows through a lamp. Calculate the charge that passes through the lamp in 4.0 minutes."),
           p("Convert the time: t = 4.0 &times; 60 = 240 s.") +
           p("Q = It = 2.4 &times; 240 = 576 C &asymp; <strong>580 C</strong>.") +
           p("Check: units A &times; s = C; about 2.4 coulombs pass every second.", "color:#4A5568;")) +
    worked(2, p("(a) 90 C of charge flows through a heater in 1.5 minutes. Calculate the current. (b) The charge on an electron is 1.6 &times; 10<sup>&minus;19</sup> C. Calculate the number of electrons passing a point each second for this current."),
           p("(a) t = 1.5 &times; 60 = 90 s; I = Q/t = 90 &divide; 90 = <strong>1.0 A</strong>.") +
           p("(b) Each second 1.0 C passes. Number of electrons = 1.0 &divide; 1.6 &times; 10<sup>&minus;19</sup> = <strong>6.25 &times; 10<sup>18</sup></strong> (about 6.3 &times; 10<sup>18</sup>).") +
           p("Check: the charge on one electron is tiny (0.000 000 000 000 000 000 16 C, better written in standard form), so a huge number is needed for even 1 A.", "color:#4A5568;")) +
    note("Take care", "Always convert times to <strong>seconds</strong> before using I = Q/t, and give charge in coulombs (C), not amps."))

s2 = card(h2("2. Measuring Current with Ammeters") +
    p("Current is measured with an <strong>ammeter</strong>, drawn as a circle containing the letter A. An ammeter is always connected in <strong>series</strong>: the circuit is broken and the ammeter is inserted so that all the current being measured flows through it. An ammeter has a very small resistance, so it hardly changes the current.") +
    fig("fig33-1-ammeters.png", 1, "(a) An ammeter connected in series with a lamp. (b) An analogue ammeter on its 0&ndash;1 A range reading 0.64 A. (c) A digital ammeter showing the same current.",
        "Panel a: a circuit with a cell, a lamp and an ammeter, all in one loop. Panel b: an analogue meter scale from 0.0 to 1.0 A with small divisions of 0.02 A; the red needle points to 0.64 A. Panel c: a digital meter displaying 0.64, with ranges 2 A and 200 mA and two terminals.", 760) +
    ul(["<strong>Analogue ammeters</strong> have a needle moving over a scale. Find the value of the smallest division before reading, and read with your eye directly above the needle to avoid a parallax error.",
        "<strong>Digital ammeters</strong> show the current as a number, often to two or three decimal places; they are easy to read but you must note the unit (A or mA).",
        "<strong>Ranges:</strong> many meters have several ranges, such as 0&ndash;100 mA, 0&ndash;1 A and 0&ndash;10 A. Start on the highest range to protect the meter, then switch to the lowest range that is still larger than the current, which gives the most precise reading."]) +
    worked(3, p("A current of about 0.35 A is to be measured. The ammeter has three ranges: 0&ndash;100 mA, 0&ndash;1 A and 0&ndash;10 A. (a) State which range to use and why. (b) On the 0&ndash;1 A range the scale has 50 divisions. State the value of one division."),
           p("(a) <strong>0&ndash;1 A</strong>: 0.35 A is too big for the 100 mA range (the meter could be damaged), and on the 10 A range the needle would hardly move, giving a less precise reading.") +
           p("(b) 1 A &divide; 50 = <strong>0.02 A</strong> per division.") +
           p("Check: the best range is the smallest one that the current does not exceed.", "color:#4A5568;")) +
    note("Take care", "Never connect an ammeter in parallel across a component: its low resistance would let a very large current flow through the meter."))

s3 = card(h2("3. Conduction in Metals and Conventional Current") +
    p("Metals conduct because they contain <strong>free electrons</strong> (Lesson 32). With no cell connected, these electrons move about randomly in all directions, so there is no overall flow. When a cell is connected, the electrons are repelled by the negative terminal and attracted to the positive terminal, so they all <strong>drift</strong> slowly around the circuit. This drift of free electrons through the metal is the current. Each electron moves slowly, but because the wire is full of free electrons, they all start moving together as soon as the circuit is complete.") +
    h3("Conventional current (Supplement)") +
    p("Before electrons were discovered, scientists chose the direction of current as the way a positive charge would move: out of the <strong>positive</strong> terminal, round the circuit, and back to the <strong>negative</strong> terminal. This is <strong>conventional current</strong>, and it is still used on circuit diagrams. The free electrons actually flow the other way, from <strong>negative to positive</strong>.") +
    fig("fig33-2-conventional-current.png", 2, "Conventional current (red) flows from the positive terminal of the cell round the circuit to the negative terminal; the free electrons (blue dashed) flow the opposite way.",
        "A rectangular circuit with a cell at the top (positive plate on the left) and a lamp at the bottom. Red solid arrows go anticlockwise: left along the top, down the left side, right along the bottom and up the right side. Blue dashed arrows go the opposite way round.", 600) +
    note("Take care", "&ldquo;Conventional current flows from + to &minus;; electrons flow from &minus; to +.&rdquo; Both describe the same current."))

s4 = card(h2("4. Direct Current and Alternating Current") +
    ul(["<strong>Direct current (d.c.):</strong> the charge flows in <strong>one direction only</strong>. Cells, batteries and solar cells give d.c., and phone chargers convert the mains to d.c.",
        "<strong>Alternating current (a.c.):</strong> the charge flows first one way and then the other, <strong>continually reversing</strong> direction. The mains supply is a.c., reversing 50 times a second (50 Hz) in most countries, including Kenya, the UK and India, and 60 Hz in some others, such as the USA."]) +
    p("A useful picture: d.c. is like a ball rolling steadily down a hill, always in the same direction; a.c. is like a ball bouncing up and down, always moving and transferring energy, but continually changing direction.") +
    fig("fig33-3-dc-and-ac.png", 3, "Voltage&ndash;time graphs for (a) a d.c. supply, constant at 9 V, and (b) an a.c. supply that reverses 50 times a second.",
        "Two graphs of voltage against time from 0 to 0.04 seconds. a: a horizontal blue line at 9 volts. b: an orange sine wave between plus 12 and minus 12 volts completing two full cycles in 0.04 seconds.", 760) +
    worked(4, p("Use Figure 33.3(b). (a) State the time for one complete cycle of the a.c. supply. (b) Explain what the negative part of the graph shows about the current."),
           p("(a) One cycle takes <strong>0.02 s</strong> (two cycles in 0.04 s), so the supply reverses direction twice in each 0.02 s; this is 50 cycles per second (50 Hz).") +
           p("(b) When the voltage is negative, the current flows in the <strong>opposite direction</strong> round the circuit.") +
           p("Check: 1 &divide; 0.02 s = 50 cycles each second.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Alternating&rdquo; refers to the <strong>direction</strong> of the current. An a.c. supply does not switch on and off; it keeps reversing."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Current is used up as it goes round a circuit, so less comes back to the battery.&rdquo;",
     "Charge is not used up: the <strong>same current</strong> flows all the way round a series circuit. It is <strong>energy</strong> that is transferred to the components."),
    ("&ldquo;Electrons leave the battery and race round the circuit at the speed of light.&rdquo;",
     "The free electrons already fill the wire. They all start to <strong>drift slowly</strong> together as soon as the circuit is complete, which is why the lamp lights at once.")])

apps = applications([
    ("Household mains", "Homes are supplied with a.c., which is easy to change to high or low voltages with transformers for efficient transmission."),
    ("Batteries and phones", "Batteries supply d.c.; chargers convert the a.c. mains into the low-voltage d.c. that charges a phone battery."),
    ("Electrical testing", "Electricians use digital multimeters with many ranges to measure currents from microamps to many amps."),
    ("Electric vehicles", "Car batteries store energy as d.c.; electronics convert it to a.c. to drive many modern electric motors.")])

summ = summary([
    "An electric current is a flow of charge; it is measured in amperes (A) with an ammeter connected in series.",
    "Analogue and digital ammeters have different ranges; use the lowest range that is larger than the current.",
    "In metals the current is a drift of free electrons through the lattice.",
    "Direct current (d.c.) flows in one direction only; alternating current (a.c.) continually reverses direction.",
    "Current is the charge passing a point per unit time: I = Q/t (Supplement).",
    "Conventional current flows from positive to negative; free electrons flow from negative to positive (Supplement)."])

prac = practice([
    (p("(a) Name the instrument used to measure electric current and state how it is connected in a circuit. &nbsp;(b) State the unit of current."),
     "(a) An ammeter, connected in series with the component. &nbsp;(b) The ampere (amp), A."),
    (p("State the difference between direct current and alternating current, and give <strong>one</strong> source of each."),
     "Direct current flows in one direction only, e.g. from a cell, battery or solar cell. Alternating current continually reverses direction, e.g. the mains supply or an a.c. generator."),
    (p("Describe, in terms of particles, how a metal wire conducts an electric current when it is connected to a cell."),
     "The metal contains free (delocalised) electrons. The cell pushes them along: they are repelled by the negative terminal and attracted to the positive terminal, so they drift through the wire, carrying charge round the circuit."),
    (p("(Supplement) (a) A current of 0.25 A flows in a torch for 2.0 hours. Calculate the charge that passes. (b) Calculate the time for 600 C to pass through a lamp when the current is 0.40 A."),
     "(a) t = 2.0 &times; 3600 = 7200 s; Q = It = 0.25 &times; 7200 = 1800 C. &nbsp;(b) t = Q/I = 600 &divide; 0.40 = 1500 s (25 minutes)."),
    (p("(Supplement) The current in a lamp is 0.80 A. The charge on an electron is 1.6 &times; 10<sup>&minus;19</sup> C.") +
     p("(a) Calculate the number of electrons passing through the lamp each second. &nbsp;(b) On a circuit diagram, the current is shown leaving the positive terminal of the cell. State the direction in which the electrons move, and explain why the two directions differ."),
     "(a) 0.80 C passes each second; number = 0.80 &divide; 1.6 &times; 10<sup>&minus;19</sup> = 5.0 &times; 10<sup>18</sup> electrons per second. &nbsp;(b) The electrons move from the negative terminal round the circuit to the positive terminal. Conventional current was defined as the direction of flow of positive charge (from + to &minus;) before it was known that the charge carriers in metals are negative electrons, which move the opposite way.")])

book = bookrefs([dict(section="Topic 4.2 <em>Electrical quantities</em>, 4.2.2 Electric current: current and charge, ammeters, conduction in metals, conventional current, d.c. and a.c.", pages="184&ndash;208")])
res = resources(book, "4.2.2", "29")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 34: Electromotive Force and Potential Difference",
                     "You will learn what e.m.f. and potential difference mean, measure them with voltmeters, and link them to the energy carried by each coulomb of charge.")]
HTML = lesson(N, "Electric Current", "Topic 4: Electricity and Magnetism &middot; Lesson 33", parts)
