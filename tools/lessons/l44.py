import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 44
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 44.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5.4", name="Force on a current-carrying conductor", page="34",
    core=[("Describe an experiment to show that a force acts on a current-carrying conductor in a magnetic field, including the effect of reversing:<br>(a) the current<br>(b) the direction of the field", "")],
    ext=[("Recall and use the relative directions of force, magnetic field and current", ""),
         ("Determine the direction of the force on beams of charged particles in a magnetic field", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 31, 41 and 43 you need:") +
    ul(["a current produces a magnetic field around it; magnetic fields interact to give forces",
        "field lines go from N to S; a dot means current out of the page and a cross into the page",
        "conventional current flows from + to &minus;; electrons flow the other way"]))

intro = card(h2("Introduction") +
    p("A current-carrying wire has its own magnetic field (Lesson 43). Put the wire in the field of a magnet and the two fields interact, so the wire feels a <strong>force</strong> and can move. This &lsquo;motor effect&rsquo; is the reverse of electromagnetic induction: there, motion produced a current; here, a current produces motion.") +
    p("The motor effect drives every electric motor, from the vibration motor in a phone to the motors in drones, washing machines, lifts and electric cars. It also steers beams of charged particles, for example in particle accelerators and in old cathode-ray television tubes.") +
    p("In this lesson you will describe an experiment to show the force, see what reverses it, and (for Extended candidates) use Fleming&rsquo;s left-hand rule to find the direction of the force on wires and on beams of charged particles."))

s1 = card(h2("1. Showing the Force on a Current-carrying Wire") +
    ul(["Place a short horizontal copper wire (or a light aluminium rod resting on two brass rails) between the poles of a strong horseshoe (U-shaped) magnet, so that the wire is at right angles to the field.",
        "Connect the wire to a low-voltage d.c. supply through a switch (and a resistor to limit the current).",
        "Close the switch: the wire jumps (or the rod rolls) at right angles to <strong>both</strong> the field and the current.",
        "<strong>Reverse the current</strong> (swap the supply connections): the wire moves in the <strong>opposite</strong> direction.",
        "<strong>Reverse the field</strong> (turn the magnet over so the poles swap): again the wire moves in the opposite direction.",
        "Reverse both: the force is in the original direction."]) +
    fig("fig44-1-force-on-wire.png", 1, "A wire, seen end-on, between the poles of a magnet. (a) With the current into the page the force is downwards. (b) Reversing the current reverses the force.",
        "Two diagrams with a red N pole on the left and a blue S pole on the right, with dashed field lines from left to right. In a, the wire in the middle shows a cross (current into the page) and a red arrow F points down. In b, the wire shows a dot (current out of the page) and the arrow F points up.", 760) +
    p("The force is larger if the <strong>current</strong> is larger, the <strong>magnetic field</strong> is stronger, or a greater <strong>length</strong> of wire (or more wires, as in a coil) is in the field. If the wire is <strong>parallel</strong> to the field there is <strong>no force</strong>.") +
    worked(1, p("In the experiment above the rod rolls towards the magnet. Predict the direction it moves when (a) the current is reversed (b) the magnet is turned over (c) both are reversed (d) the current is doubled."),
           p("(a) <strong>Away</strong> from the magnet. (b) <strong>Away</strong>. (c) <strong>Towards</strong> the magnet (two reversals cancel). (d) Towards the magnet, with a <strong>larger</strong> force, so it accelerates faster.") +
           p("Check: reversing one of current or field reverses the force; reversing both does not.", "color:#4A5568;")) +
    note("Take care", "The force acts at right angles to both the current and the field, not along the field lines."))

s2 = card(h2("2. Fleming&rsquo;s Left-hand Rule (Supplement)") +
    p("The relative directions of force, field and current are given by <strong>Fleming&rsquo;s left-hand rule</strong>. Hold the thumb, first finger and second finger of your <strong>left</strong> hand at right angles to each other:") +
    ul(["<strong>First finger</strong> along the <strong>Field</strong> (N to S);",
        "<strong>seCond finger</strong> along the (conventional) <strong>Current</strong> (+ to &minus;);",
        "<strong>thuMb</strong> gives the direction of the force, and so the <strong>Motion</strong>."]) +
    fig("fig44-2-left-hand-rule.png", 2, "Fleming&rsquo;s left-hand rule: field, current and force are at right angles to each other.",
        "Three perpendicular arrows from one point: blue to the right labelled first finger, field from N to S; orange towards the viewer labelled second finger, current from plus to minus; red upwards labelled thumb, force or motion.", 680) +
    p("You will always be given two of the three directions. Turn your left hand until the first two fingers line up with what you know, then read off the third.") +
    worked(2, p("Use the left-hand rule to find the direction of the force in each case. (a) Field from left to right across the page, current into the page. (b) Field down the page, current from left to right."),
           p("(a) First finger right, second finger into the page: the thumb points <strong>down</strong> the page, as in Figure 44.1(a).") +
           p("(b) First finger down, second finger right: the thumb points <strong>into the page</strong>.") +
           p("Check: reversing either the field or the current reverses the force.", "color:#4A5568;")) +
    note("Take care", "<strong>Left</strong> hand for motors (force on a current). <strong>Right</strong> hand for generators (induced current, Lesson 41)."))

s3 = card(h2("3. Forces on Beams of Charged Particles (Supplement)") +
    p("A current is a flow of charge, so any moving charged particle in a magnetic field feels a force (unless it moves parallel to the field). Use the left-hand rule with the <strong>current direction</strong>:") +
    ul(["for a beam of <strong>positive</strong> particles (such as protons or alpha particles), the current is in the <strong>same direction</strong> as their motion;",
        "for a beam of <strong>negative</strong> particles (such as electrons or beta particles), the current is in the <strong>opposite direction</strong> to their motion.",
        "The force is at right angles to the motion, so the beam is deflected into a curved path. Positive and negative particles moving the same way are deflected in opposite directions."]) +
    fig("fig44-3-charged-beams.png", 3, "Beams of charged particles enter a magnetic field directed into the page, moving to the right. Positive particles are deflected upwards and negative particles downwards.",
        "A rectangle filled with grey crosses showing a magnetic field into the page. Two beams enter from the left moving right. The red beam of positive particles curves upwards; the blue beam of negative particles curves downwards.", 700) +
    worked(3, p("In Figure 44.3 the magnetic field is into the page and the particles move to the right. Use the left-hand rule to explain the deflections."),
           p("<strong>Positive:</strong> current to the right (same as motion). First finger into the page, second finger right: the thumb points <strong>up</strong>.") +
           p("<strong>Negative:</strong> current to the <strong>left</strong> (opposite to the motion). First finger into the page, second finger left: the thumb points <strong>down</strong>.") +
           p("Check: opposite charges moving the same way are always deflected in opposite directions.", "color:#4A5568;")) +
    note("Take care", "For electrons, point your second finger <strong>opposite</strong> to the direction the electrons are moving before you read the force from your thumb."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A current-carrying wire in a magnetic field is pushed along the field lines, towards the S pole.&rdquo;",
     "The force is at <strong>right angles</strong> to both the field and the current. A wire parallel to the field feels no force at all."),
    ("&ldquo;Electrons in a magnetic field are deflected the same way as positive particles moving in the same direction.&rdquo;",
     "Electrons are negative, so their current is <strong>opposite</strong> to their motion, and they are deflected the <strong>opposite</strong> way.")])

apps = applications([
    ("Electric motors", "The force on current-carrying coils in a magnetic field turns motors in fans, drills, washing machines, drones and electric cars."),
    ("Loudspeakers", "The force on the coil in the magnet&rsquo;s field pushes the cone in and out (Lesson 43)."),
    ("Particle accelerators", "Large electromagnets bend beams of protons and electrons into circles in research laboratories such as CERN."),
    ("Mass spectrometers", "Ions are deflected by a magnetic field by different amounts, which lets scientists identify the substances in a sample.")])

summ = summary([
    "A current-carrying conductor at an angle to a magnetic field experiences a force (the motor effect).",
    "A wire between the poles of a magnet moves when the current is switched on; reversing the current or the field reverses the force.",
    "The force is larger for a larger current, a stronger field and a longer length of wire in the field; there is no force if the wire is parallel to the field.",
    "Fleming&rsquo;s left-hand rule: First finger = Field, seCond finger = Current, thuMb = Motion (force) (Supplement).",
    "Beams of charged particles are deflected by a magnetic field; negative particles are deflected the opposite way to positive particles moving the same way (Supplement)."])

prac = practice([
    (p("Describe an experiment to show that a force acts on a current-carrying wire in a magnetic field. Include what you would observe."),
     "Place a short wire (or a light metal rod on two metal rails) between the poles of a horseshoe magnet, at right angles to the field, and connect it to a d.c. supply through a switch. When the current is switched on, the wire moves (jumps or rolls) at right angles to the field and the current."),
    (p("In the experiment in Question 1 the wire moves upwards. State the direction of movement when (a) the current is reversed (b) the magnet is reversed (c) both are reversed."),
     "(a) Downwards. &nbsp;(b) Downwards. &nbsp;(c) Upwards."),
    (p("State <strong>three</strong> ways of increasing the force on a current-carrying wire in a magnetic field."),
     "Increase the current; use a stronger magnet (stronger field); increase the length of wire in the field (for example by using a coil with more turns)."),
    (p("(Supplement) A horizontal wire carries a current towards the north. A magnetic field acts vertically downwards. Use Fleming&rsquo;s left-hand rule to find the direction of the force on the wire."),
     "First finger down (field), second finger north (current): the thumb points to the west. The force is towards the west."),
    (p("(Supplement) A beam of electrons travels horizontally from left to right across the page through a magnetic field directed out of the page.") +
     p("(a) State the direction of the conventional current. &nbsp;(b) Determine the direction of the force on the electrons. &nbsp;(c) Describe how the path of a beam of positive ions moving the same way would differ."),
     "(a) From right to left (opposite to the electrons&rsquo; motion). &nbsp;(b) First finger out of the page, second finger to the left: the thumb points up, so the electrons are deflected upwards (towards the top of the page). &nbsp;(c) The positive ions would be deflected downwards, the opposite way, because their current is in the same direction as their motion.")])

book = bookrefs([dict(section="Topic 4.5 <em>Electromagnetic effects</em>, 4.5.4 Force on a current-carrying conductor: the motor effect, Fleming&rsquo;s left-hand rule, charged particles in magnetic fields", pages="229&ndash;250")])
res = resources(book, "4.5.4", "34")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 45: The d.c. Motor",
                     "You will see how forces on a current-carrying coil make it turn, and how a split-ring commutator keeps it turning.")]
HTML = lesson(N, "Force on a Current-carrying Conductor", "Topic 4: Electricity and Magnetism &middot; Lesson 44", parts)
