import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 41
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 41.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5.1", name="Electromagnetic induction", page="33",
    core=[("Know that a conductor moving across a magnetic field or a changing magnetic field linking with a conductor can induce an e.m.f. in the conductor", ""),
          ("Describe an experiment to demonstrate electromagnetic induction", ""),
          ("State the factors affecting the magnitude of an induced e.m.f.", "")],
    ext=[("Know that the direction of an induced e.m.f. opposes the change causing it", ""),
         ("State and use the relative directions of force, field and induced current", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 31, 33 and 34 you need:") +
    ul(["magnetic fields and field lines, from N to S outside a magnet",
        "e.m.f. is the work done per unit charge by a source, in volts; a current flows in a complete circuit",
        "a centre-zero meter shows the direction of a current as well as its size"]))

intro = card(h2("Introduction") +
    p("Drop a strong magnet down a copper pipe and something strange happens: the magnet falls very slowly, as if through syrup, even though copper is not a magnetic material. Electricity and magnetism are deeply linked, and it took scientists such as Faraday, Maxwell, Edison and Tesla over a century to work out how.") +
    p("In 1831 Michael Faraday discovered that moving a magnet near a coil of wire produces an e.m.f. in the coil. This is <strong>electromagnetic induction</strong> (&lsquo;to induce&rsquo; means to bring about). Almost all the electricity we use, from power stations, wind turbines and hydroelectric dams, is generated in this way.") +
    p("In this lesson you will learn when an e.m.f. is induced, describe an experiment to show it, and state what affects its size. Extended candidates will also find its direction, using Lenz&rsquo;s law and Fleming&rsquo;s right-hand rule."))

s1 = card(h2("1. Inducing an E.m.f.") +
    p("An e.m.f. is induced in a conductor whenever the magnetic field linking with it <strong>changes</strong>. This can happen in two ways:") +
    ul(["a <strong>conductor moves across a magnetic field</strong>, cutting through the field lines (for example a wire moved between the poles of a magnet);",
        "a <strong>changing magnetic field links with a conductor</strong>, for example a magnet moved into or out of a coil, or the field of an electromagnet switched on and off."]) +
    p("If the conductor is part of a complete circuit, the induced e.m.f. drives an <strong>induced current</strong>. No e.m.f. is induced if there is no relative movement and the field is steady.") +
    h3("Experiment to demonstrate electromagnetic induction") +
    ul(["Connect a coil of insulated wire (many turns) to a sensitive centre-zero meter (a galvanometer or milliammeter).",
        "Push the N pole of a bar magnet into the coil: the meter needle deflects, showing an induced current.",
        "Hold the magnet still inside the coil: the reading falls to zero.",
        "Pull the magnet out: the needle deflects the <strong>other way</strong>.",
        "Repeat faster, with a stronger magnet, or with a coil of more turns: the deflection is larger. Using the S pole reverses the deflections.",
        "A straight wire moved up and down between the poles of a horseshoe magnet shows the same effect, but more weakly."]) +
    fig("fig41-1-induction-experiment.png", 1, "Electromagnetic induction. (a) Pushing the N pole into the coil induces a current. (b) No current while the magnet is still. (c) Pulling it out induces a current in the opposite direction.",
        "Three panels, each with a bar magnet whose N pole faces a coil connected to a centre-zero meter. a: magnet moving towards the coil, needle deflected right. b: magnet still, needle central. c: magnet moving away, needle deflected left.", 760) +
    h3("Factors affecting the size of the induced e.m.f.") +
    p("The induced e.m.f. is larger when the magnetic field linking the conductor changes <strong>faster</strong>. It is increased by:") +
    ul(["moving the magnet or the conductor <strong>faster</strong> (greater speed);",
        "using a <strong>stronger magnet</strong> (stronger magnetic field);",
        "using a coil with <strong>more turns</strong> of wire (and a larger area);",
        "winding the coil on a soft iron core, which concentrates the field."]) +
    worked(1, p("A student pushes a magnet into a coil connected to a centre-zero meter. The needle moves 4 divisions to the right. Predict the reading when (a) the magnet is pushed in twice as fast (b) the magnet is held still in the coil (c) the magnet is pulled out at the original speed (d) a coil with half the number of turns is used, at the original speed."),
           p("(a) A larger deflection, about <strong>8 divisions to the right</strong> (faster change).") +
           p("(b) <strong>Zero</strong>: no relative motion, so no change in the field linking the coil.") +
           p("(c) About <strong>4 divisions to the left</strong>: the opposite change gives an e.m.f. in the opposite direction.") +
           p("(d) A smaller deflection, about <strong>2 divisions to the right</strong>.") +
           p("Check: only a <strong>change</strong> in the linking field induces an e.m.f.", "color:#4A5568;")) +
    note("Take care", "A magnet sitting still inside a coil induces <strong>nothing</strong>. There must be relative movement or a changing field."))

s2 = card(h2("2. The Direction of the Induced E.m.f. (Supplement)") +
    h3("Lenz&rsquo;s law: opposing the change") +
    p("The direction of an induced e.m.f. always <strong>opposes the change causing it</strong>. When the N pole of a magnet is pushed into a coil, the induced current makes the end of the coil facing the magnet a <strong>N pole</strong>, which repels the approaching magnet. When the magnet is pulled out, that end becomes a <strong>S pole</strong>, which attracts the magnet and opposes its removal.") +
    fig("fig41-2-lenz.png", 2, "Lenz&rsquo;s law. (a) As the N pole approaches, the induced current makes the near end of the coil a N pole, which repels it. (b) As it is pulled away, the near end becomes a S pole, which attracts it.",
        "Two panels with a bar magnet whose N pole faces a coil. a: the magnet moves towards the coil and the near end of the coil is labelled N. b: the magnet moves away and the near end is labelled S. Caption under each: the induced e.m.f. opposes the change.", 760) +
    p("This is why work must be done to push the magnet in and pull it out: the energy for the induced current comes from that work. It also explains the magnet in the copper pipe: as it falls, currents are induced in the pipe, and their magnetic field pushes up on the magnet, slowing its fall.") +
    h3("Fleming&rsquo;s right-hand rule") +
    p("For a straight wire moving across a magnetic field, the relative directions of the motion (force), field and induced current are given by <strong>Fleming&rsquo;s right-hand rule</strong>. Hold the thumb, first finger and second finger of your <strong>right</strong> hand at right angles to each other:") +
    ul(["the <strong>thuMb</strong> points in the direction of the <strong>Motion</strong> of the wire (relative to the field);",
        "the <strong>First finger</strong> points along the magnetic <strong>Field</strong> (N to S);",
        "the <strong>seCond finger</strong> then points in the direction of the induced <strong>Current</strong> (conventional current)."]) +
    fig("fig41-3-right-hand-rule.png", 3, "Fleming&rsquo;s right-hand rule: motion, field and induced current are at right angles. A dot shows current out of the page; a cross shows current into the page.",
        "Three perpendicular arrows from one point: green to the right labelled thumb, motion; blue upwards labelled first finger, field from N to S; red towards the viewer labelled second finger, induced current. On the right, a circle with a dot is labelled current out of the page and a circle with a cross is labelled current into the page.", 760) +
    worked(2, p("A wire, shown end-on, moves across a magnetic field. Find the direction of the induced current (into or out of the page) when (a) the field points up the page and the wire moves to the right (b) the field points to the right and the wire moves up the page."),
           p("(a) Thumb right, first finger up: the second finger points <strong>out of the page</strong>.") +
           p("(b) Thumb up, first finger right: the second finger points <strong>into the page</strong>.") +
           p("Check: reversing either the motion or the field reverses the current; reversing both leaves it unchanged.", "color:#4A5568;")) +
    note("Take care", "Use the <strong>right</strong> hand for induced current (generators). The left hand is for the force on a current-carrying conductor (motors, Lesson 44). You do not need to explain Lenz&rsquo;s law, but you should know that the induced e.m.f. opposes the change."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A magnet resting inside a coil induces a steady current.&rdquo;",
     "An e.m.f. is induced only while the magnetic field linking the coil is <strong>changing</strong>. A stationary magnet in a stationary coil induces nothing."),
    ("&ldquo;Electromagnetic induction creates energy from nothing.&rdquo;",
     "The induced current opposes the motion (Lenz&rsquo;s law), so <strong>work must be done</strong> to move the magnet or conductor. That work is the source of the electrical energy.")])

apps = applications([
    ("Power stations and wind turbines", "Turbines rotate magnets or coils in generators, inducing the e.m.f. that supplies the grid."),
    ("Bicycle dynamos", "A small magnet spun by the wheel inside a coil induces an e.m.f. to power the lights."),
    ("Microphones", "Sound vibrates a coil in a magnetic field (or a magnet in a coil), inducing a small e.m.f. that copies the sound wave."),
    ("Induction hobs and card readers", "Changing magnetic fields induce currents in the base of a pan to heat it, or read data from magnetic strips and coils.")])

summ = summary([
    "An e.m.f. is induced in a conductor when it moves across a magnetic field or when a changing magnetic field links with it.",
    "Moving a magnet into or out of a coil connected to a sensitive meter demonstrates induction; reversing the motion reverses the current.",
    "The induced e.m.f. is larger for faster movement, a stronger magnet and more turns on the coil.",
    "The direction of the induced e.m.f. opposes the change causing it (Lenz&rsquo;s law) (Supplement).",
    "Fleming&rsquo;s right-hand rule: thuMb = Motion, First finger = Field, seCond finger = induced Current (Supplement)."])

prac = practice([
    (p("State <strong>two</strong> ways of inducing an e.m.f. in a coil of wire using a bar magnet."),
     "Move the magnet into or out of the coil (or past it); move the coil towards or away from (or over) the magnet. In each case the magnetic field linking the coil changes."),
    (p("Describe an experiment to demonstrate electromagnetic induction. State what you would observe."),
     "Connect a coil to a sensitive centre-zero meter. Push a bar magnet into the coil: the needle deflects. Hold it still: the reading is zero. Pull it out: the needle deflects the opposite way. Moving it faster gives a larger deflection."),
    (p("State <strong>three</strong> changes that would increase the e.m.f. induced when a magnet is moved into a coil."),
     "Any three: move the magnet faster; use a stronger magnet; use a coil with more turns; (use a coil of larger area or with a soft iron core)."),
    (p("(Supplement) The N pole of a magnet is pushed into a coil. (a) State the pole produced at the end of the coil nearest the magnet. (b) Explain why work has to be done to push the magnet in. (c) Explain why a magnet dropped down a vertical copper pipe falls more slowly than one dropped down a plastic pipe."),
     "(a) A N pole. &nbsp;(b) The induced current produces a N pole that repels the approaching N pole (the induced e.m.f. opposes the change causing it), so a force must be applied against this repulsion; this work provides the electrical energy. &nbsp;(c) The falling magnet induces currents in the copper (a conductor); their magnetic field opposes the motion of the magnet, giving an upward force. Plastic is an insulator, so no currents are induced and the magnet falls freely."),
    (p("(Supplement) A horizontal wire runs east&ndash;west between the poles of a magnet. The magnetic field is vertically downwards and the wire is moved towards the north. Use Fleming&rsquo;s right-hand rule to find the direction of the induced current, and state the effect of moving the wire south instead."),
     "Thumb north (motion), first finger downwards (field): the second finger points west, so the induced current flows towards the west. Moving the wire south reverses the induced current, so it flows towards the east.")])

book = bookrefs([dict(section="Topic 4.5 <em>Electromagnetic effects</em>, 4.5.1 Electromagnetic induction: inducing an e.m.f., factors affecting its size, Lenz&rsquo;s law, Fleming&rsquo;s right-hand rule", pages="229&ndash;250")])
res = resources(book, "4.5.1", "33")

parts = [obj, intro, s1, s2, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 42: The a.c. Generator",
                     "You will see how a coil rotating in a magnetic field, with slip rings and brushes, produces an alternating e.m.f.")]
HTML = lesson(N, "Electromagnetic Induction", "Topic 4: Electricity and Magnetism &middot; Lesson 41", parts)
