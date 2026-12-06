import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 43
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 43.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5.3", name="Magnetic effect of a current", page="33",
    core=[("Describe the pattern and direction of the magnetic field due to currents in straight wires and in solenoids", ""),
          ("Describe an experiment to identify the pattern of the magnetic field (including direction) due to currents in straight wires and in solenoids", ""),
          ("Describe how the magnetic effect of a current is used in relays and loudspeakers and give examples of their application", "")],
    ext=[("State the qualitative variation of the strength of the magnetic field around straight wires and solenoids", ""),
         ("Describe the effect on the magnetic field around straight wires and solenoids of changing the magnitude and direction of the current", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 31, 33 and 37 you need:") +
    ul(["magnetic field lines, plotting compasses and iron filings; field lines closer together mean a stronger field",
        "electromagnets (a coil with a soft iron core) and the relay symbol",
        "conventional current flows from + to &minus;; a dot means current out of the page, a cross into the page"]))

intro = card(h2("Introduction") +
    p("In 1820 Hans Christian &Oslash;rsted noticed that a compass needle moved whenever he switched on a current in a nearby wire. It was the first evidence that electricity and magnetism are linked: <strong>every electric current produces a magnetic field</strong>.") +
    p("This magnetic effect of a current is used everywhere: in electromagnets that lift scrap metal, in electric door locks, school bells and car starter motors, in relays that let a tiny current switch a huge one, and in the loudspeakers and headphones that turn electrical signals into sound.") +
    p("In this lesson you will describe the shape and direction of the fields around a straight wire and a solenoid, how to plot them, and how relays and loudspeakers work. Extended candidates will also describe how the strength of the field varies and how it depends on the current."))

s1 = card(h2("1. The Field of a Straight Wire") +
    p("The magnetic field around a long straight wire carrying a current is a set of <strong>concentric circles</strong> centred on the wire, in planes at right angles to it.") +
    fig("fig43-1-straight-wire.png", 1, "The magnetic field around a straight wire: (a) anticlockwise for a current out of the page; (b) clockwise for a current into the page.",
        "Two diagrams, each a wire seen end-on with four blue concentric circles around it, spaced further apart further out. a: the wire shows a dot (current out of the page) and the arrows go anticlockwise. b: the wire shows a cross (current into the page) and the arrows go clockwise.", 760) +
    ul(["<strong>Direction:</strong> use the <strong>right-hand grip rule</strong>. Grip the wire with your right hand with the thumb pointing along the (conventional) current: your curled fingers show the direction of the field lines. A current out of the page gives an anticlockwise field; into the page, clockwise.",
        "<strong>Reversing the current</strong> reverses the direction of the field.",
        "<strong>Strength (Supplement):</strong> the field is strongest close to the wire and gets <strong>weaker with distance</strong> from it, so the circles are drawn further apart further out. A <strong>larger current</strong> gives a <strong>stronger</strong> field."]) +
    h3("Experiment to plot the field of a straight wire") +
    ul(["Pass a long vertical wire through a hole in a horizontal sheet of card and connect it to a d.c. supply (a few amperes).",
        "<strong>Pattern:</strong> sprinkle iron filings on the card and tap it gently: they form circles around the wire.",
        "<strong>Direction:</strong> place small plotting compasses at several points on the card; each N pole points along the field. Mark the directions and draw arrows on the circles.",
        "Reverse the current: the compasses all turn round, showing that the field has reversed. Switch off between readings so the wire does not overheat."]) +
    note("Take care", "Use your <strong>right</strong> hand for the grip rule, and the <strong>conventional</strong> current direction (from + to &minus;)."))

s2 = card(h2("2. The Field of a Solenoid") +
    p("A <strong>solenoid</strong> is a long coil of wire. When a current flows, the fields of all the turns add together:") +
    fig("fig43-2-solenoid.png", 2, "The magnetic field of a solenoid (cross-section: current out of the page along the top, into the page along the bottom). Inside the field is strong and uniform; outside it is like that of a bar magnet.",
        "A row of wires with dots along the top and crosses along the bottom, showing a solenoid in cross-section. Straight, parallel, evenly spaced field lines run along the inside from left to right. Outside, curved lines leave the right-hand end, labelled N, and loop round to enter the left-hand end, labelled S, like the field of a bar magnet.", 760) +
    ul(["<strong>Outside</strong> the solenoid, the field pattern is like that of a <strong>bar magnet</strong>, with a N pole at one end and a S pole at the other.",
        "<strong>Inside</strong>, the field lines are straight, parallel and close together: the field is <strong>strong and uniform</strong>.",
        "<strong>Direction:</strong> grip the solenoid with your right hand with the fingers curling the way the current flows round the turns: your thumb points to the <strong>N pole</strong>. (Equivalently, looking at an end, a current flowing anticlockwise makes that end a N pole; clockwise makes it a S pole.)",
        "Reversing the current swaps the N and S poles."]) +
    h3("Strength and the current (Supplement)") +
    ul(["The field is strongest <strong>inside</strong> the solenoid (lines closest together) and weaker outside, getting weaker with distance from the ends.",
        "Increasing the <strong>current</strong> or the <strong>number of turns</strong> makes the field stronger; a <strong>soft iron core</strong> inside makes it very much stronger.",
        "An <strong>alternating current</strong> makes the field reverse direction every half cycle, so the poles keep swapping. This is used in transformers (Lesson 46)."]) +
    p("The field of a solenoid is plotted in the same way as for a straight wire: iron filings on a card through which the solenoid passes show the pattern, and plotting compasses show the direction at each point.") +
    worked(1, p("A solenoid lies along a bench. Looking at its left-hand end, the current flows clockwise round the turns. (a) State the pole at the left-hand end. (b) State the direction of the field inside the solenoid. (c) State two ways of making the field stronger."),
           p("(a) Clockwise when viewed from that end: a <strong>S pole</strong>.") +
           p("(b) The right-hand end is N; inside a solenoid the field goes from the S end to the N end, so it points <strong>from left to right</strong>.") +
           p("(c) Any two: increase the current; add more turns; insert a soft iron core.") +
           p("Check: outside the solenoid the field goes from N to S, as for a bar magnet; inside it completes the loop from S to N.", "color:#4A5568;")) +
    note("Take care", "When you draw a solenoid&rsquo;s field, make the lines inside straight, parallel and equally spaced, and continue them outside in loops from the N end to the S end."))

s3 = card(h2("3. Relays and Loudspeakers") +
    fig("fig43-3-relay-loudspeaker.png", 3, "(a) A relay: a small current in the coil magnetises the core, which attracts the iron armature and closes the contacts in a separate circuit. (b) A loudspeaker: an alternating current in a coil attached to the cone, in the field of a permanent magnet, makes the cone vibrate.",
        "Panel a: a coil wound on a soft iron core in an input circuit with a cell. Above it a pivoted iron armature can be pulled down to push two contacts together, completing an output circuit with a battery and a lamp. Panel b: a loudspeaker with a permanent magnet, a coil on the central pole joined to a paper cone, and a double arrow showing the cone moving in and out.", 760) +
    h3("The relay") +
    ul(["A <strong>relay</strong> is a switch operated by an electromagnet. A small current in the input circuit flows through the relay coil, which magnetises its soft iron core.",
        "The core attracts a pivoted iron armature, which pushes two contacts together and completes the <strong>output circuit</strong>. When the input current stops, the core loses its magnetism and a spring opens the contacts.",
        "Uses: a small, safe current (for example from a sensor circuit, a car&rsquo;s ignition switch or a computer) can switch on a <strong>large current</strong> or a mains circuit, such as a car&rsquo;s starter motor, a heater, a pump or street lights. The person or sensor circuit is kept electrically separate from the dangerous high-current circuit."]) +
    h3("The loudspeaker") +
    ul(["A coil of wire is fixed to a paper or plastic cone and sits in the strong magnetic field of a permanent magnet.",
        "An <strong>alternating current</strong> from an amplifier flows in the coil. The coil&rsquo;s magnetic field interacts with the field of the permanent magnet, so the coil is pushed one way and then the other as the current reverses.",
        "The cone vibrates in and out at the frequency of the a.c., producing compressions and rarefactions in the air: a sound wave. A larger current gives larger vibrations (louder sound); a higher frequency gives a higher pitch.",
        "Uses: loudspeakers in phones, radios, televisions and public-address systems; headphones and earphones work in the same way."]) +
    p("Other electromagnet applications include scrapyard cranes, electric door locks, electric bells and the starter motor switch of a car. In every case, a current produces a magnetic field that attracts an iron part, which then does something useful.") +
    worked(2, p("A security door lock uses a relay. The card reader sends a current of 20 mA through the relay coil; the lock&rsquo;s electromagnet needs 2.0 A from a 24 V supply. Explain why a relay is used and describe what happens when a valid card is presented."),
           p("The card reader can only supply a small current, but the lock needs a much larger current; the relay lets the small current switch the large one, keeping the two circuits separate.") +
           p("When a valid card is presented, 20 mA flows in the relay coil; its core is magnetised, attracts the armature and closes the contacts, so 2.0 A flows in the lock circuit and operates the lock.") +
           p("Check: the input and output circuits are joined only magnetically, not electrically.", "color:#4A5568;")) +
    note("Take care", "In explanations of devices, follow the chain: current flows &rarr; coil becomes an electromagnet &rarr; iron is attracted (or the coil is pushed) &rarr; the action (contacts close, bell rings, cone moves)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The magnetic field around a wire runs along the wire, from one end to the other.&rdquo;",
     "The field lines are <strong>circles around</strong> the wire, at right angles to it. Their direction is given by the right-hand grip rule."),
    ("&ldquo;A solenoid&rsquo;s field is strongest at the ends, like a bar magnet&rsquo;s poles.&rdquo;",
     "The field of a solenoid is strongest and most uniform <strong>inside</strong> the coil, where the field lines are closest together.")])

apps = applications([
    ("Car starter motors", "Turning the ignition key sends a small current through a relay (solenoid switch) that connects the very large current to the starter motor."),
    ("Sound systems", "Loudspeakers and headphones convert alternating currents into sound using a coil in a magnetic field."),
    ("Scrap metal and recycling", "Huge electromagnets lift iron and steel and drop them when the current is switched off."),
    ("Medical imaging", "MRI scanners use very large solenoids (with superconducting coils) to produce strong, uniform fields.")])

summ = summary([
    "A current produces a magnetic field. Around a straight wire the field lines are concentric circles; the right-hand grip rule gives their direction.",
    "A solenoid&rsquo;s field is like a bar magnet&rsquo;s outside and strong and uniform inside; reversing the current reverses the field.",
    "Iron filings show the pattern of the field and plotting compasses show its direction.",
    "Relays let a small current switch a large one; loudspeakers use an alternating current in a coil in a magnet&rsquo;s field to vibrate a cone.",
    "Supplement: the field around a wire weakens with distance; the field is strongest inside a solenoid. A larger current gives a stronger field (and more turns or an iron core for a solenoid); reversing the current reverses the field."])

prac = practice([
    (p("Describe the magnetic field pattern around a long straight wire carrying a current, and state how to find its direction."),
     "Concentric circles centred on the wire, in planes at right angles to it. Direction: right-hand grip rule: grip the wire with the right thumb along the conventional current; the fingers curl in the direction of the field (or use plotting compasses)."),
    (p("Describe an experiment to show the pattern and direction of the magnetic field around a solenoid."),
     "Pass the solenoid through a horizontal card (or place card through it) and connect it to a d.c. supply. Sprinkle iron filings and tap the card: they show the pattern (like a bar magnet outside, parallel lines inside). Place plotting compasses around and inside the solenoid; their N poles show the direction of the field at each point. Mark and draw arrows; reverse the current to see the direction reverse."),
    (p("Explain how a relay allows a small current to switch on a large electric motor."),
     "The small current flows through the relay coil, making its soft iron core an electromagnet. The core attracts a pivoted iron armature, which closes a pair of contacts in the separate motor circuit, so the large current flows through the motor. When the small current stops, the core loses its magnetism and the contacts open."),
    (p("Describe how a loudspeaker produces sound from an alternating current."),
     "The a.c. flows through a coil attached to the cone, in the field of a permanent magnet. The coil&rsquo;s magnetic field interacts with the magnet&rsquo;s field, pushing the coil one way and then the other as the current reverses. The cone vibrates at the frequency of the a.c., producing sound waves in the air."),
    (p("(Supplement) (a) State how the strength of the magnetic field around a straight wire changes with distance from the wire. (b) Describe the effect on the field of a solenoid of (i) doubling the current (ii) reversing the current (iii) replacing the d.c. with an a.c. supply."),
     "(a) It gets weaker with increasing distance from the wire. &nbsp;(b)(i) The field becomes stronger (the same pattern, but the field lines would be drawn closer together). (ii) The field reverses direction: the N and S poles swap. (iii) The field keeps reversing direction every half cycle, so the poles swap repeatedly at the frequency of the supply.")])

book = bookrefs([dict(section="Topic 4.5 <em>Electromagnetic effects</em>, 4.5.3 Magnetic effect of a current: fields of wires and solenoids, the right-hand grip rule, relays, loudspeakers and electromagnets", pages="229&ndash;250")])
res = resources(book, "4.5.3", "33")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 44: Force on a Current-carrying Conductor",
                     "You will see that a current-carrying wire in a magnetic field feels a force, and use Fleming&rsquo;s left-hand rule to find its direction.")]
HTML = lesson(N, "Magnetic Effect of a Current", "Topic 4: Electricity and Magnetism &middot; Lesson 43", parts)
