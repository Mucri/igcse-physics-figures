import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 32
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 32.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.2.1", name="Electric charge", page="29",
    core=[("State that there are positive and negative charges", ""),
          ("State that positive charges repel other positive charges, negative charges repel other negative charges, but positive charges attract negative charges", ""),
          ("Describe simple experiments to show the production of electrostatic charges by friction and to show the detection of electrostatic charges", ""),
          ("Explain that charging of solids by friction involves only a transfer of negative charge (electrons)", ""),
          ("Describe an experiment to distinguish between electrical conductors and insulators", ""),
          ("Recall and use a simple electron model to explain the difference between electrical conductors and insulators and give typical examples", "")],
    ext=[("State that charge is measured in coulombs", ""),
         ("Describe an electric field as a region in which an electric charge experiences a force", ""),
         ("State that the direction of an electric field at a point is the direction of the force on a positive charge at that point", ""),
         ("Describe simple electric field patterns, including the direction of the field:<br>(a) around a point charge<br>(b) around a charged conducting sphere<br>(c) between two oppositely charged parallel conducting plates (end effects will not be examined)", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 20 and 31 you need:") +
    ul(["atoms contain a positive nucleus and negative electrons; in metals some electrons are free to move",
        "the idea of a field as a region in which a force acts (magnetic fields, Lesson 31)",
        "standard form, e.g. 1.6 &times; 10<sup>&minus;19</sup>"]))

intro = card(h2("Introduction") +
    p("Today&rsquo;s smartphones can do things that whole rooms of computers could not do a generation ago. The secret is our ability to make ever smaller electronic components, built in some of the cleanest factories on Earth. Yet every one of them depends on the same simple thing: controlling the movement of tiny charged particles called <strong>electrons</strong>.") +
    p("You have probably seen charge at work already: a balloon rubbed on your hair sticks to the wall, your hair stands on end, or you feel a small shock when you touch a door handle after walking on a carpet. This is <strong>static electricity</strong>, charge that builds up on an object instead of flowing.") +
    p("In this lesson you will learn about positive and negative charge, how objects become charged by friction, how charge is detected, what makes a material a conductor or an insulator, and (for Extended candidates) the unit of charge and the shapes of electric fields."))

s1 = card(h2("1. Positive and Negative Charge") +
    p("There are two kinds of electric charge: <strong>positive</strong> and <strong>negative</strong>. Charges exert forces on each other:") +
    formula("like charges repel; unlike charges attract", "+ and + repel, &minus; and &minus; repel, + and &minus; attract.") +
    ul(["Atoms contain positive protons (in the nucleus) and negative electrons. Most everyday objects have equal amounts of positive and negative charge, so they are <strong>neutral</strong> (no overall charge).",
        "An object becomes <strong>negatively</strong> charged by <strong>gaining electrons</strong>.",
        "An object becomes <strong>positively</strong> charged by <strong>losing electrons</strong>. (The positive charges in the nuclei do not move.)",
        "Charge is measured in <strong>coulombs (C)</strong> (Supplement). The charge on one electron is &minus;1.6 &times; 10<sup>&minus;19</sup> C, so a charge of one coulomb is carried by about 6 &times; 10<sup>18</sup> electrons."]) +
    worked(1, p("(Supplement) A polythene rod is rubbed with a woollen cloth and gains 5.0 &times; 10<sup>10</sup> electrons. The charge on an electron is &minus;1.6 &times; 10<sup>&minus;19</sup> C. (a) Calculate the charge on the rod. (b) State the charge on the cloth, assuming it started neutral."),
           p("(a) Q = number of electrons &times; charge on each = 5.0 &times; 10<sup>10</sup> &times; (&minus;1.6 &times; 10<sup>&minus;19</sup>) = <strong>&minus;8.0 &times; 10<sup>&minus;9</sup> C</strong> (&minus;8.0 nC).") +
           p("(b) The cloth lost the same electrons, so its charge is <strong>+8.0 &times; 10<sup>&minus;9</sup> C</strong>.") +
           p("Check: charge is not created, only moved, so the total charge of rod and cloth is still zero.", "color:#4A5568;")) +
    note("Take care", "Never say that &ldquo;positive charges move&rdquo; when a solid is charged. A positively charged solid has <strong>lost electrons</strong>; only electrons move."))

s2 = card(h2("2. Charging by Friction and Detecting Charge") +
    p("When two different insulators are rubbed together, friction transfers <strong>electrons</strong> from one surface to the other. Charging of solids by friction involves <strong>only a transfer of negative charge (electrons)</strong>:") +
    ul(["Rub a polythene rod with a dry cloth: electrons move from the cloth to the rod. The rod becomes <strong>negative</strong> and the cloth becomes equally <strong>positive</strong>.",
        "Rub an acetate (cellulose acetate) rod with a cloth: electrons move from the rod to the cloth, so the rod becomes <strong>positive</strong>.",
        "Rub a balloon on a woollen jumper: the balloon gains electrons (negative) and the jumper loses them (positive), so they attract. Two balloons rubbed the same way both become negative and repel."]) +
    fig("fig32-1-charging-and-detecting.png", 1, "(a) Rubbing transfers electrons from the cloth to a polythene rod. (b) A charged rod repels a hanging rod with the same charge. (c) A gold-leaf electroscope: the leaves spread apart when the electroscope is charged.",
        "Panel a: a polythene rod covered in minus signs above a cloth with plus signs; a blue arrow labelled e minus shows electrons moving from the cloth to the rod. Panel b: a negatively charged rod hanging from a thread swings away from a second negatively charged rod brought near it. Panel c: a gold-leaf electroscope, a metal cap on a metal stem inside a glass-fronted case, with two gold leaves at the bottom spread apart; minus signs on the cap and leaves.", 760) +
    h3("Detecting electrostatic charge") +
    ul(["<strong>Small pieces of paper:</strong> a charged rod held just above tiny pieces of paper (from a hole punch) picks them up. Any charged object attracts small uncharged objects.",
        "<strong>Suspended rod:</strong> hang a charged rod in a paper stirrup from a thread. Bring another charged rod near one end. If the hanging rod turns <strong>away</strong>, the two charges are the <strong>same</strong>; if it turns towards, they are opposite (or the second object is uncharged). Repulsion is the sure test for charge.",
        "<strong>Gold-leaf electroscope:</strong> touch the metal cap with a charged object. Charge spreads over the cap, stem and leaves; parts with like charges repel, so the leaves spread apart (in a single-leaf electroscope the leaf rises away from the stem). The bigger the charge, the further they spread."]) +
    h3("Why a charged balloon sticks to a wall") +
    p("Bring a negatively charged balloon near a neutral wall. The balloon&rsquo;s negative charge repels electrons in the surface of the wall slightly away, leaving the surface nearest the balloon slightly positive. Unlike charges attract, and because the positive surface charge is closer than the displaced negative charge, the attraction wins and the balloon sticks. A charged rod bends a thin stream of water from a tap in the same way.") +
    worked(2, p("A charged polythene rod is held near small pieces of paper, which jump up and stick to it. (a) Explain why the uncharged paper is attracted. (b) Suggest why some pieces fall off again after a few seconds."),
           p("(a) The negative rod repels electrons in the paper away from the near side, leaving the near side slightly positive. The positive side is attracted to the rod more strongly than the further negative side is repelled, so the paper is pulled up.") +
           p("(b) Some electrons pass from the rod to the touching paper, which becomes negatively charged itself. Like charges repel, so it falls (or jumps) off.") +
           p("Check: attraction of an uncharged object does not prove that it is charged.", "color:#4A5568;")) +
    note("Take care", "In explanations always say <strong>which way the electrons move</strong>: &ldquo;electrons are transferred from the cloth to the rod, so the rod gains electrons and becomes negative.&rdquo;"))

s3 = card(h2("3. Conductors and Insulators") +
    ul(["An electrical <strong>conductor</strong> lets charge flow through it easily. Examples: metals such as copper, aluminium, silver and gold, and graphite (carbon).",
        "An electrical <strong>insulator</strong> does not let charge flow. Examples: plastics such as polythene and PVC, rubber, glass, wood, nylon, dry air, ceramics."]) +
    h3("Simple electron model") +
    p("In a <strong>metal</strong>, some electrons are not tied to any one atom. These <strong>free (delocalised) electrons</strong> can move through the lattice of positive ions, carrying charge, so metals are good conductors. In an <strong>insulator</strong>, every electron is held tightly by its own atom, so there are no free electrons to carry charge. Charge rubbed onto an insulator stays where it is put, which is why insulators can be charged by friction; charge on a metal held in your hand flows away through you.") +
    fig("fig32-2-conductors-insulators.png", 2, "(a) A circuit to test whether a material is a conductor or an insulator. (b) In a metal, free electrons move between the positive ions; in an insulator, every electron is bound to an atom.",
        "Panel a: a circuit with a cell and a lamp, with a gap closed by a test sample held between two clips. Green text: lamp lights means conductor. Red text: lamp stays off means insulator. Panel b: two boxes of atoms. The metal box has red positive ions with blue free electrons scattered between them. The insulator box has grey atoms each with one blue electron attached.", 760) +
    h3("Experiment to distinguish conductors from insulators") +
    ul(["Set up a series circuit containing a cell (or battery), a lamp (or an ammeter) and two crocodile clips with a gap between them.",
        "Connect each test material across the gap in turn, for example a copper wire, a pencil lead, a plastic ruler, a wooden stick, a glass rod and an iron nail.",
        "If the lamp lights (or the ammeter shows a current), the material is a <strong>conductor</strong>; if not, it is an <strong>insulator</strong>.",
        "Check the circuit first by touching the clips together: the lamp should light."]) +
    worked(3, p("A student tests five materials in the circuit of Figure 32.2(a): aluminium foil, a PVC strip, graphite from a pencil, a glass rod and a steel paper clip. State which make the lamp light, and use the electron model to explain why the PVC strip does not."),
           p("The lamp lights with <strong>aluminium foil, graphite and the steel paper clip</strong> (conductors). It stays off with the PVC strip and the glass rod (insulators).") +
           p("PVC has no free electrons: all of its electrons are held by their own atoms, so no charge can flow through it and there is no current.") +
           p("Check: graphite is a non-metal that conducts, because it also has free electrons.", "color:#4A5568;")) +
    note("Take care", "Insulators are not useless in circuits: the plastic covering on wires and plugs keeps the current in the copper and protects people from shocks."))

s4 = card(h2("4. Electric Fields (Supplement)") +
    p("An <strong>electric field</strong> is a region in which an electric charge experiences a force. The <strong>direction</strong> of an electric field at a point is the direction of the force on a <strong>positive</strong> charge at that point. Electric fields are drawn with field lines, like magnetic fields:") +
    ul(["<strong>Point charge:</strong> the field lines are radial (straight lines spreading out from the charge). They point <strong>away from a positive</strong> charge and <strong>towards a negative</strong> charge. The lines get further apart with distance, showing that the field gets weaker.",
        "<strong>Charged conducting sphere:</strong> the charge spreads over the outer surface, and outside the sphere the field is radial, exactly like that of a point charge at its centre. There is no field inside the conductor.",
        "<strong>Two oppositely charged parallel plates:</strong> between the plates the field lines are straight, parallel and equally spaced, going from the positive plate to the negative plate. The field is <strong>uniform</strong>: the same strength and direction everywhere between the plates (the curved edges, end effects, are not examined)."]) +
    fig("fig32-3-electric-fields.png", 3, "Electric field patterns: (a) radial field away from a positive point charge, (b) radial field towards a negative point charge, (c) radial field outside a positively charged conducting sphere, (d) uniform field between oppositely charged parallel plates.",
        "Four diagrams with orange field lines and arrows. a: lines radiating outwards from a red positive charge. b: lines pointing inwards to a blue negative charge. c: a sphere with plus signs on its surface and lines radiating outwards from it, with no lines inside. d: a red positive plate above a blue negative plate with straight, parallel, evenly spaced lines pointing down from the positive plate to the negative plate.", 760) +
    worked(4, p("Two parallel metal plates are connected to a power supply: the top plate is positive and the bottom plate is negative. (a) State the direction of the electric field between the plates. (b) State the direction of the force on (i) a positive ion (ii) an electron placed between the plates. (c) Describe how the force on the electron changes as it moves across the gap."),
           p("(a) <strong>Downwards</strong>, from the positive plate to the negative plate.") +
           p("(b)(i) Downwards, in the direction of the field. (ii) <strong>Upwards</strong>, towards the positive plate: a negative charge feels a force <strong>opposite</strong> to the field direction.") +
           p("(c) It does <strong>not change</strong>: the field between the plates is uniform, so the force is the same everywhere.") +
           p("Check: field lines are defined by the force on a <strong>positive</strong> charge.", "color:#4A5568;")) +
    note("Take care", "Draw electric field lines starting on positive charges and ending on negative charges, with arrows, never crossing, and touching a conductor&rsquo;s surface at right angles."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;When a rod becomes positively charged, positive charges have moved onto it.&rdquo;",
     "Only <strong>electrons</strong> move when solids are charged by friction. A positively charged rod has <strong>lost</strong> electrons."),
    ("&ldquo;Rubbing creates charge.&rdquo;",
     "Rubbing only <strong>separates</strong> charge: the electrons gained by one object are lost by the other, so the total charge stays zero.")])

apps = applications([
    ("Photocopiers and laser printers", "A charged drum attracts toner powder to the parts that will be printed, and the toner is then transferred to the paper."),
    ("Spray painting", "Paint droplets are given a charge so that they repel each other into a fine spray and are attracted evenly onto an oppositely charged car body."),
    ("Dust precipitators", "Smoke particles in factory chimneys are charged and then attracted to oppositely charged plates, removing pollution before it escapes."),
    ("Safety when refuelling", "Aircraft and fuel tankers are earthed while refuelling so that charge from friction cannot build up and cause a spark.")])

summ = summary([
    "There are positive and negative charges; like charges repel and unlike charges attract.",
    "Charging by friction transfers only electrons: the object that gains electrons becomes negative, the one that loses them becomes positive.",
    "Charge can be detected by attracting small pieces of paper, by repulsion of a suspended charged rod, or with a gold-leaf electroscope.",
    "Conductors (metals, graphite) contain free electrons that can move; insulators (plastics, rubber, glass, wood) have none. A simple lamp-and-cell circuit sorts them.",
    "Charge is measured in coulombs; an electron carries &minus;1.6 &times; 10<sup>&minus;19</sup> C (Supplement).",
    "An electric field is a region in which a charge experiences a force; its direction is that of the force on a positive charge. Fields are radial around point charges and charged spheres, and uniform between parallel plates (Supplement)."])

prac = practice([
    (p("(a) State what happens when two negatively charged balloons are brought close together. &nbsp;(b) State the particle transferred when an object is charged by friction."),
     "(a) They repel (like charges repel). &nbsp;(b) Electrons."),
    (p("A cellulose acetate rod becomes positively charged when it is rubbed with a cloth. Explain how this happens, and state the charge on the cloth."),
     "Friction transfers electrons from the rod to the cloth. The rod loses electrons, so it has more positive than negative charge and becomes positive. The cloth gains the same number of electrons and becomes equally negatively charged."),
    (p("Describe an experiment to find out whether a material is an electrical conductor or an insulator, and use the simple electron model to explain the result for a copper wire."),
     "Connect a cell, a lamp (or ammeter) and two crocodile clips in series; first touch the clips together to check the lamp lights. Clip each sample between the clips: if the lamp lights (or there is a current), it is a conductor; if not, an insulator. Copper makes the lamp light because it contains free (delocalised) electrons that can move through the metal and carry charge."),
    (p("(Supplement) The charge on an electron is &minus;1.6 &times; 10<sup>&minus;19</sup> C. (a) Calculate the charge on a sphere that has gained 2.5 &times; 10<sup>12</sup> extra electrons. (b) A different object has a charge of &minus;3.2 nC (&minus;3.2 &times; 10<sup>&minus;9</sup> C). Calculate the number of extra electrons on it."),
     "(a) Q = 2.5 &times; 10<sup>12</sup> &times; (&minus;1.6 &times; 10<sup>&minus;19</sup>) = &minus;4.0 &times; 10<sup>&minus;7</sup> C. &nbsp;(b) Number = 3.2 &times; 10<sup>&minus;9</sup> &divide; 1.6 &times; 10<sup>&minus;19</sup> = 2.0 &times; 10<sup>10</sup> electrons."),
    (p("(Supplement) (a) Define the direction of an electric field. (b) Describe the electric field around a small negatively charged sphere. (c) An electron is released between two parallel plates, the left plate positive and the right plate negative. State and explain the direction in which it accelerates, and whether the force on it changes as it moves."),
     "(a) The direction of the force on a positive charge at that point. &nbsp;(b) Radial field lines pointing inwards towards the sphere from all directions, getting further apart (weaker) with distance; like a point charge at the centre. &nbsp;(c) Towards the left (positive) plate: the field points from left to right, and a negative charge experiences a force opposite to the field. The field between parallel plates is uniform, so the force on the electron stays the same as it moves.")])

book = bookrefs([dict(section="Topic 4.2 <em>Electrical quantities</em>, 4.2.1 Electric charge: positive and negative charge, charging by friction, detecting charge, conductors and insulators, electric fields", pages="184&ndash;208")])
res = resources(book, "4.2.1", "29")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 33: Electric Current",
                     "You will learn that current is a flow of charge, measure it with ammeters, and compare direct and alternating current.")]
HTML = lesson(N, "Electric Charge", "Topic 4: Electricity and Magnetism &middot; Lesson 32", parts)
