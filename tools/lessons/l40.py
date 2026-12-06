import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 40
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 40.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.4", name="Electrical safety", page="32",
    core=[("State the hazards of:<br>(a) damaged insulation<br>(b) overheating cables<br>(c) damp conditions<br>(d) excess current from overloading of plugs, extension leads, single and multiple sockets when using a mains supply", ""),
          ("Know that a mains circuit consists of a live wire (line wire), a neutral wire and an earth wire and explain why a switch must be connected to the live wire for the circuit to be switched off safely", ""),
          ("Explain the use and operation of trip switches and fuses and choose appropriate fuse ratings and trip switch settings", ""),
          ("Explain why the outer casing of an electrical appliance must be either non-conducting (double-insulated) or earthed", ""),
          ("State that a fuse without an earth wire protects the circuit and the cabling for a double-insulated appliance", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("From Lessons 36 to 38 you need:") +
    ul(["power P = IV, so the current taken by an appliance is I = P/V",
        "the heating effect of a current: a larger current transfers energy faster in a resistance",
        "appliances on the mains are connected in parallel, so the currents add up"]))

intro = card(h2("Introduction") +
    p("We take it for granted that the appliances we plug in are safe, yet the mains supply (230 V in Kenya, the UK and many other countries) can easily kill. The two main dangers are <strong>electric shock</strong> (electrocution), when a current passes through the body, and <strong>fire</strong>, when wires and appliances overheat. Electrical faults are one of the major causes of house fires.") +
    p("Safety regulations, careful design and sensible use keep these risks small. Cables are insulated, appliances are earthed or double-insulated, and fuses and trip switches cut off the supply when something goes wrong.") +
    p("In this lesson you will state the main electrical hazards, learn the three wires of a mains circuit and why the switch goes in the live wire, explain how fuses, trip switches, earthing and double insulation work, and choose suitable fuse ratings."))

s1 = card(h2("1. Electrical Hazards") +
    table(["Hazard", "Why it is dangerous", "Safety precaution"], [
        ["damaged insulation", "the bare live wire can be touched, giving an electric shock; bare wires can also touch each other, causing a short circuit, sparks and fire", "do not use the appliance; replace the cable rather than taping it"],
        ["overheating cables", "a current that is too large for a cable (or a cable that is too thin or coiled up) makes it hot; the insulation can melt and start a fire", "use cables of the right thickness; unwind extension cables; switch off appliances that get hot"],
        ["damp conditions", "water (especially impure water) conducts, so current can pass through water and wet skin to a person, giving a shock", "keep appliances dry; never touch switches with wet hands; use sealed fittings and pull-cord switches in bathrooms"],
        ["excess current from overloading plugs, extension leads and sockets", "too many appliances on one socket or extension lead draw a total current larger than it is designed for; it overheats and can catch fire", "do not plug adapters into adapters; check the total power against the rating of the lead"]]) +
    p("Electricians also use tools with insulating plastic handles, and nobody should go near high-voltage overhead lines (for example by flying a kite near pylons).") +
    worked(1, p("A 13 A extension lead connected to 230 V mains is used for a 2.0 kW kettle, a 1.5 kW heater and a 0.90 kW toaster at the same time. (a) Calculate the total current. (b) State and explain the hazard."),
           p("(a) Total power = 2.0 + 1.5 + 0.90 = 4.4 kW = 4400 W. I = P/V = 4400 &divide; 230 = <strong>19 A</strong>.") +
           p("(b) This is more than the 13 A the lead is designed for, so the lead is <strong>overloaded</strong>: it will overheat and could melt its insulation and start a fire.") +
           p("Check: appliances on one lead are in parallel, so their currents add.", "color:#4A5568;")) +
    note("Take care", "In exam scenarios (a picture or a description), name the hazard <strong>and</strong> say what could happen: shock, overheating or fire."))

s2 = card(h2("2. The Mains Circuit") +
    p("A mains circuit consists of three wires, each inside its own insulation, all inside an outer plastic sheath:") +
    fig("fig40-1-three-core-cable.png", 1, "A three-core mains cable: live (brown), neutral (blue) and earth (green and yellow), each with its own insulation inside an outer sheath.",
        "A cable with a grey outer sheath cut back to show three insulated wires: brown labelled live (line), blue labelled neutral, and green with yellow stripes labelled earth. Copper ends stick out of each.", 640) +
    ul(["<strong>Live wire (line wire), brown:</strong> carries the alternating p.d. from the supply (230 V relative to earth). It is the dangerous wire.",
        "<strong>Neutral wire, blue:</strong> completes the circuit, returning the current; it is at about 0 V.",
        "<strong>Earth wire, green and yellow:</strong> a safety wire connected to the metal case of an appliance and to the ground. It normally carries no current."]) +
    h3("Why the switch is in the live wire") +
    p("Switches (and fuses) must be connected in the <strong>live</strong> wire. When the switch is off, the appliance is then completely disconnected from the high p.d. of the supply, and it is safe to touch its inner parts, for example to change a lamp. If the switch were in the neutral wire, switching off would stop the current, but the appliance would still be connected to the live wire at 230 V, so touching it could give a fatal shock.") +
    fig("fig40-3-switch-position.png", 2, "(a) With the switch in the live wire, switching off disconnects the lamp from the live supply. (b) With the switch in the neutral wire, the lamp is still connected to the live wire when switched off.",
        "Two circuits with a live wire L along the top and a neutral wire N along the bottom joined through a lamp on the right. In a, the switch is in the live wire, labelled safe. In b, the switch is in the neutral wire, labelled dangerous: the lamp is still connected to the live wire.", 760) +
    note("Take care", "Colours vary between countries and older buildings; always check the local convention. The colours shown follow the international (IEC) guidelines used in Europe and many other countries."))

s3 = card(h2("3. Fuses and Trip Switches") +
    h3("Fuses") +
    p("A <strong>fuse</strong> is a short, thin piece of wire, often inside a glass or ceramic cartridge, connected in the <strong>live</strong> wire. If the current becomes larger than the fuse&rsquo;s rating (because of a fault or an overload), the fuse wire heats up and <strong>melts</strong> (the fuse &lsquo;blows&rsquo;), breaking the circuit and cutting off the live supply. This protects the cable and the appliance from overheating and fire. A blown fuse must be replaced, after the fault has been found and repaired.") +
    p("<strong>Choosing a fuse rating:</strong> work out the normal current, I = P/V, then choose the fuse with the <strong>lowest rating that is greater than the normal current</strong>. If the rating is too low, the fuse blows during normal use; if it is too high, a dangerous fault current may flow without melting it, so the cable could overheat.") +
    worked(2, p("Fuses are available in 3 A, 5 A and 13 A ratings. Choose a fuse for each appliance on a 230 V supply: (a) a 60 W lamp (b) a 1.2 kW hair dryer (c) a 2.2 kW kettle."),
           p("(a) I = 60 &divide; 230 = 0.26 A: <strong>3 A</strong>.") +
           p("(b) I = 1200 &divide; 230 = 5.2 A: 5 A would blow in normal use, so <strong>13 A</strong>.") +
           p("(c) I = 2200 &divide; 230 = 9.6 A: <strong>13 A</strong>.") +
           p("Check: each fuse is the smallest rating above the normal current.", "color:#4A5568;")) +
    h3("Trip switches (circuit breakers)") +
    p("A <strong>trip switch</strong> (circuit breaker) does the same job as a fuse, but uses an electromagnet or a bimetallic strip to <strong>open a switch</strong> when the current exceeds its setting. A trip switch has two advantages: it acts much <strong>faster</strong> than a fuse, and it can simply be <strong>reset</strong> (switched back on) once the fault is cleared, instead of being replaced. Some trip switches (residual current devices) also compare the currents in the live and neutral wires and switch off within a fraction of a second if they differ, for example because some current is flowing to earth through a person.") +
    p("<strong>Choosing a trip switch setting:</strong> as for a fuse, the setting must be just above the normal maximum current of the circuit it protects.") +
    worked(3, p("A lighting circuit has ten 60 W lamps on a 230 V supply. Trip switches are available with settings of 6 A, 16 A and 32 A. Choose the setting."),
           p("Total power = 10 &times; 60 = 600 W. I = 600 &divide; 230 = 2.6 A.") +
           p("Choose <strong>6 A</strong>: the lowest setting above 2.6 A.") +
           p("Check: 16 A or 32 A would allow a large fault current to flow before tripping.", "color:#4A5568;")) +
    note("Take care", "A fuse or trip switch protects the <strong>wiring and the appliance</strong> by limiting the current; it does not by itself protect a person from a small shock current. Earthing and residual current devices give that protection."))

s4 = card(h2("4. Earthing and Double Insulation") +
    p("If a fault inside an appliance with a metal case made the live wire touch the case, the whole case would be at 230 V. Anyone touching it would get a shock as current passed through them to earth. So the outer casing must be either <strong>earthed</strong> or <strong>non-conducting (double-insulated)</strong>.") +
    h3("Earthing a metal case") +
    fig("fig40-2-earthing.png", 3, "An earthed metal appliance with a fault. The live wire touches the case; a large current flows through the low-resistance earth wire, the fuse melts and the live supply is cut off.",
        "A mains supply with live, neutral and earth wires. The live wire passes through a fuse to a heating element inside a grey metal case; the neutral returns from the element. The earth wire connects the metal case to the ground. A broken live wire touches the case, and a red dashed arrow shows a large current flowing to earth.", 760) +
    ul(["The earth wire connects the metal case to the ground through a very low-resistance path.",
        "If the live wire touches the case, a large current flows from the live wire through the case and the earth wire to the ground.",
        "This large current immediately <strong>blows the fuse</strong> (or trips the circuit breaker), disconnecting the live supply. The case is never left live, so it is safe to touch.",
        "Even before the fuse blows, the current takes the low-resistance earth path rather than passing through a person."]) +
    h3("Double insulation") +
    p("Many appliances, such as hair dryers, phone chargers, food mixers and televisions, have an outer case made of an insulator such as plastic. The internal wires are insulated and the case is insulated as well, so they are <strong>double-insulated</strong> and marked with a symbol of a square inside a square. Even if a live wire came loose inside, the case could not become live, so <strong>no earth wire is needed</strong> and the cable has only two cores, live and neutral.") +
    p("A double-insulated appliance still has a <strong>fuse</strong>. Without an earth wire, the fuse protects the circuit and the cabling: if a fault such as a short circuit makes the current too large, the fuse melts before the cable can overheat and start a fire.") +
    worked(4, p("A metal toaster develops a fault: the live wire touches its case. Explain what happens (a) if the case is earthed (b) if the earth wire has come loose."),
           p("(a) A large current flows through the case and the low-resistance earth wire to the ground. The fuse melts and cuts off the live supply, so the case is no longer live and nobody gets a shock.") +
           p("(b) The case stays at 230 V and nothing blows. The next person to touch the case completes a path to earth through their body and gets a dangerous, possibly fatal, electric shock.") +
           p("Check: the earth wire only works together with the fuse or trip switch.", "color:#4A5568;")) +
    note("Take care", "Earthing is needed for appliances with <strong>metal</strong> cases. A double-insulated appliance has an insulating case and needs no earth wire, but it still has a fuse."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The earth wire carries current all the time, like the live and neutral wires.&rdquo;",
     "The earth wire normally carries <strong>no current</strong>. It only carries current when a fault makes the case live, and then the large current blows the fuse."),
    ("&ldquo;A bigger fuse is safer because it will not blow so often.&rdquo;",
     "A fuse rated too high may let a dangerously large current flow without melting, so the cable can overheat and catch fire. Use the <strong>lowest rating above</strong> the normal current.")])

apps = applications([
    ("Home consumer units", "Modern houses have trip switches (circuit breakers and residual current devices) for each circuit instead of fuse wire."),
    ("Bathrooms", "Light switches in bathrooms are pull cords or are outside the room, and sockets are kept away from water."),
    ("Power tools and chargers", "Double-insulated plastic cases mean no earth wire is needed for drills, chargers and hair dryers."),
    ("Fuses in plugs", "In countries such as the UK and Kenya, plug-top fuses (3 A, 5 A or 13 A) protect the flexible cable of each appliance.")])

summ = summary([
    "Hazards: damaged insulation (shock, short circuit), overheating cables (fire), damp conditions (shock), overloading plugs, leads and sockets (overheating and fire).",
    "A mains circuit has a live (line) wire, a neutral wire and an earth wire; switches and fuses go in the live wire so that switching off disconnects the appliance from the high p.d.",
    "A fuse melts and a trip switch opens when the current is too large; choose the lowest rating or setting above the normal current (I = P/V). Trip switches act faster and can be reset.",
    "A metal case must be earthed: in a fault a large current flows to earth and blows the fuse. Otherwise the case must be non-conducting (double-insulated).",
    "A double-insulated appliance has no earth wire; its fuse protects the circuit and the cabling."])

prac = practice([
    (p("State <strong>two</strong> hazards of using mains electricity and, for each, explain the danger."),
     "Any two: damaged insulation (live wire exposed: electric shock, or short circuit and fire); overheating cables (insulation melts, fire); damp conditions (water conducts: shock); overloading sockets or extension leads (too large a current: overheating and fire)."),
    (p("(a) Name the three wires in a mains cable. (b) Explain why the switch for a light must be in the live wire."),
     "(a) Live (line), neutral and earth. &nbsp;(b) With the switch in the live wire, switching off disconnects the lamp from the high p.d. of the supply, so it is safe to touch (e.g. when changing the lamp). If the switch were in the neutral wire, the lamp would still be connected to the live wire when off and could give a shock."),
    (p("Explain how the earth wire and the fuse together protect a person if a fault makes the metal case of a washing machine live."),
     "The earth wire connects the case to the ground with a very low resistance. When the live wire touches the case, a large current flows through the earth wire to the ground. This current is much larger than the fuse rating, so the fuse wire heats up, melts and breaks the live connection. The case is no longer live, so a person touching it does not get a shock."),
    (p("Fuses of 3 A, 5 A and 13 A are available. Choose the most suitable fuse for (a) an 800 W microwave oven (b) a 2.0 kW iron, each on a 230 V supply. Show your working."),
     "(a) I = 800 &divide; 230 = 3.5 A, so 5 A. &nbsp;(b) I = 2000 &divide; 230 = 8.7 A, so 13 A."),
    (p("A plastic-cased hair dryer has a two-core cable with no earth wire.") +
     p("(a) Explain why it is safe without an earth wire. &nbsp;(b) State what the fuse in its plug protects. &nbsp;(c) Give <strong>two</strong> advantages of a trip switch compared with a fuse."),
     "(a) It is double-insulated: the wires are insulated and the outer case is made of an insulator, so the case cannot become live even if a wire comes loose. &nbsp;(b) The fuse protects the circuit and the cabling: it melts if the current becomes too large, preventing the cable overheating and causing a fire. &nbsp;(c) It switches off much faster; it can be reset instead of replaced (and some types detect a small leakage current to earth through a person).")])

book = bookrefs([dict(section="Topic 4.4 <em>Electrical safety</em>: hazards, mains wiring, fuses and trip switches, earthing and double insulation", pages="222&ndash;229")])
res = resources(book, "4.4", "32")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 41: Electromagnetic Induction",
                     "You will see how moving a magnet near a wire induces an e.m.f., and learn the factors that affect its size and direction.")]
HTML = lesson(N, "Electrical Safety", "Topic 4: Electricity and Magnetism &middot; Lesson 40", parts)
