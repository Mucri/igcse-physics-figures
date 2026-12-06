import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 31
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 31.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.1", name="Simple phenomena of magnetism", page="28",
    core=[("Describe the forces between magnetic poles and between magnets and magnetic materials, including the use of the terms north pole (N pole), south pole (S pole), attraction and repulsion, magnetised and unmagnetised", ""),
          ("Describe induced magnetism", ""),
          ("State the differences between the properties of temporary magnets (made of soft iron) and the properties of permanent magnets (made of steel)", ""),
          ("State the difference between magnetic and non-magnetic materials", ""),
          ("Describe a magnetic field as a region in which a magnetic pole experiences a force", ""),
          ("Draw the pattern and direction of magnetic field lines around a bar magnet", ""),
          ("State that the direction of a magnetic field at a point is the direction of the force on the N pole of a magnet at that point", ""),
          ("Describe the plotting of magnetic field lines with a compass or iron filings and the use of a compass to determine the direction of the magnetic field", ""),
          ("Describe the uses of permanent magnets and electromagnets", "")],
    ext=[("Explain that magnetic forces are due to interactions between magnetic fields", ""),
         ("Know that the relative strength of a magnetic field is represented by the spacing of the magnetic field lines", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 5 and 24 you need:") +
    ul(["a force is a push or a pull, and forces can act at a distance (like weight)",
        "a field is a region in which a force acts on an object",
        "the idea of a non-contact force from gravity"]))

intro = card(h2("Introduction") +
    p("Hold two magnets close together and you can feel them push apart or snap together, even though they are not touching. Turn one round and the push becomes a pull. Why do magnets sometimes attract and sometimes repel? Why does a magnet pick up a steel paper clip but not an aluminium can? And how can a force act across empty space?") +
    p("Magnets are everywhere in modern technology: in loudspeakers, electric motors, credit-card readers, hospital MRI scanners and the cranes that lift scrap cars. High-speed <strong>maglev</strong> trains even use magnetic forces to float above the track and travel at over 500 km/h.") +
    p("In this lesson you will describe the forces between magnets and magnetic materials, explain induced magnetism, compare soft iron and steel, draw and plot magnetic fields, and compare permanent magnets with electromagnets."))

s1 = card(h2("1. Magnets and Magnetic Materials") +
    p("Every magnet has two <strong>poles</strong> at opposite ends, a <strong>north pole (N pole)</strong> and a <strong>south pole (S pole)</strong>, where the magnetic effect is strongest. A freely suspended magnet turns until its N pole points north (it is &lsquo;north-seeking&rsquo;). If you cut a magnet in half you do not get a separate N and S: you get two smaller magnets, each with its own N and S pole.") +
    formula("like poles repel; unlike poles attract", "N and N repel, S and S repel, N and S attract.") +
    h3("Magnetic and non-magnetic materials") +
    ul(["A <strong>magnetic material</strong> is attracted by a magnet and can be magnetised. The magnetic elements are <strong>iron</strong>, <strong>nickel</strong> and <strong>cobalt</strong>; <strong>steel</strong> (mostly iron) is magnetic too.",
        "A <strong>non-magnetic material</strong> is not attracted by a magnet and cannot be magnetised: for example plastic, wood, glass, copper, aluminium, brass, gold and silver.",
        "A magnet <strong>always attracts</strong> an unmagnetised magnetic material, whichever pole is used. Two magnets can <strong>attract or repel</strong>, depending on which poles face each other.",
        "A magnetic material that is behaving as a magnet is <strong>magnetised</strong>; one that is not is <strong>unmagnetised</strong> (demagnetised)."]) +
    worked(1, p("A student has three identical-looking metal bars, A, B and C. One is a magnet, one is unmagnetised iron and one is aluminium. She finds that end 1 of bar A attracts both ends of bar B, that bar C is not attracted to either bar, and that one end of bar A repels the N pole of a compass needle. Identify each bar and explain."),
           p("Bar C is <strong>aluminium</strong>: it is not attracted by anything, so it is non-magnetic.") +
           p("Bar A is the <strong>magnet</strong>: one of its ends <strong>repels</strong> the compass N pole, and only a magnet can repel another magnet.") +
           p("Bar B is <strong>unmagnetised iron</strong>: it is attracted by the magnet at both ends, as any magnetic material is, but it never repels.") +
           p("Check: attraction alone cannot prove something is a magnet; <strong>repulsion</strong> is the only sure test.", "color:#4A5568;")) +
    note("Take care", "Not all metals are magnetic. Aluminium, copper, brass and gold are metals but are non-magnetic. Learn the three magnetic elements: iron, nickel and cobalt."))

s2 = card(h2("2. Induced Magnetism: Soft Iron and Steel") +
    p("When a magnetic material is placed near or touching a magnet, it becomes a magnet itself. This is <strong>induced magnetism</strong>. The end of the material nearest the magnet becomes the <strong>opposite</strong> pole, so the two attract. That is why a magnet attracts magnetic materials whichever pole is used.") +
    fig("fig31-1-induced-and-electromagnet.png", 1, "(a) A magnet induces magnetism in iron nails, which then attract further nails. (b) An electromagnet: a coil carrying a current around a soft iron core.",
        "Panel a: a vertical bar magnet with its N pole at the bottom. An iron nail hangs from it with an induced S pole at the top and N pole at the bottom, and a second nail hangs from the first with S at the top and N at the bottom. Text: remove the magnet and soft iron nails lose their magnetism. Panel b: a soft iron core with a coil of orange insulated wire wound around it, connected to a battery and a switch.", 720) +
    ul(["A chain of iron nails or paper clips can hang from a magnet: each one is magnetised by induction and attracts the next. In the same way, nickel coins hanging from a horseshoe magnet each gain induced poles.",
        "When the magnet is removed, soft iron loses almost all of its magnetism, so the chain falls apart."]) +
    table(["Property", "Soft iron (temporary magnet)", "Steel (permanent magnet)"], [
        ["Ease of magnetising", "easy to magnetise", "harder to magnetise"],
        ["Keeping its magnetism", "loses its magnetism easily when the magnetising field is removed", "keeps its magnetism"],
        ["Typical uses", "cores of electromagnets, relays, transformers and electric door locks", "permanent magnets in loudspeakers, motors, fridge and cupboard door catches, compasses"]]) +
    p("Soft iron is a <strong>soft</strong> magnetic material (easy to magnetise and demagnetise). Steel is a <strong>hard</strong> magnetic material (hard to magnetise, but hard to demagnetise too).") +
    worked(2, p("Two identical-looking rods, one of soft iron and one of steel, are each stroked with a strong magnet and then dipped into a dish of steel paper clips. (a) Describe what happens with each rod. (b) Explain which rod is more suitable for the core of an electromagnet that lifts scrap metal."),
           p("(a) Both rods are magnetised by the magnet. The steel rod keeps its magnetism and picks up paper clips; the soft iron rod loses almost all its magnetism once the magnet is taken away, so it picks up few or no clips.") +
           p("(b) <strong>Soft iron</strong>: it becomes strongly magnetised when the current is switched on and loses its magnetism when the current is switched off, so the scrap is released. A steel core would stay magnetised and keep holding the scrap.") +
           p("Check: temporary = soft iron; permanent = steel.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Soft&rdquo; and &ldquo;hard&rdquo; describe magnetic behaviour, not how easy the metal is to bend or scratch."))

s3 = card(h2("3. Magnetic Fields") +
    p("A <strong>magnetic field</strong> is a region in which a magnetic pole experiences a force. We show a field with <strong>magnetic field lines</strong>:") +
    ul(["The <strong>direction</strong> of the magnetic field at a point is the direction of the force on the <strong>N pole</strong> of a magnet at that point. So field lines go <strong>from N to S</strong> outside a magnet.",
        "Field lines never cross, and they are closest together near the poles, where the field is strongest."]) +
    fig("fig31-2-bar-magnet-field.png", 2, "The magnetic field of a bar magnet, traced from computed field directions. The compasses line up along the field lines, their N ends (red) pointing along the field.",
        "A bar magnet with N on the left and S on the right. Blue curved field lines with arrows leave the N pole, loop round and enter the S pole; the lines are crowded near the poles and spread out further away. Six small plotting compasses around the magnet have their red tips pointing along the lines, away from N and towards S.", 700) +
    h3("Plotting a magnetic field") +
    ul(["<strong>Plotting compass:</strong> place the magnet on paper and draw round it. Put a small compass near the N pole and mark a dot at each end of its needle. Move the compass so that its tail is on the last dot and mark the new position of the tip. Repeat until you reach the S pole (or the edge of the paper), then join the dots with a smooth line and add an arrow showing the direction the compass N pole pointed. Start again at a different place near the N pole to draw more lines.",
        "<strong>Iron filings:</strong> place a sheet of paper over the magnet, sprinkle iron filings thinly and tap the paper gently. Each filing is magnetised by induction and lines up along the field, showing the <strong>pattern</strong> of the field (but not its direction).",
        "To find the <strong>direction</strong> of a field at a point, place a compass there: its N pole points in the direction of the field."]) +
    h3("Two magnets (Supplement)") +
    fig("fig31-3-attraction-repulsion.png", 3, "Field lines traced for two bar magnets. (a) Unlike poles facing: lines link the magnets and they attract. (b) Like poles facing: lines push apart, with a neutral point X between the magnets where the fields cancel.",
        "Panel a: two bar magnets end to end, the S pole of the left magnet facing the N pole of the right one; field lines run straight across the gap from the right magnet's N pole to the left magnet's S pole. Panel b: two bar magnets with their N poles facing; the field lines from each N pole curve away from each other and leave the gap upwards and downwards, leaving a neutral point X midway where there is no field.", 760) +
    ul(["Magnetic forces are due to <strong>interactions between magnetic fields</strong>. When unlike poles face, the fields combine so that field lines link the two magnets, and the magnets attract. When like poles face, the field lines from the two magnets push against each other and bend away, and the magnets repel.",
        "The relative <strong>strength</strong> of a magnetic field is shown by the <strong>spacing of the field lines</strong>: the closer the lines, the stronger the field. Near the poles the lines are crowded (strong field); far away they are widely spaced (weak field).",
        "At a <strong>neutral point</strong> the fields of the two magnets are equal and opposite and cancel, so there is no field and a compass placed there would not point in any particular direction."]) +
    worked(3, p("Look at Figure 31.2. (a) State where the field of the bar magnet is strongest, and explain how you can tell. (b) A compass is placed directly to the right of the S pole. State the direction in which its N pole points."),
           p("(a) At the <strong>poles</strong> (the ends of the magnet): the field lines are closest together there.") +
           p("(b) It points <strong>to the left</strong>, towards the S pole, because the field lines point into the S pole.") +
           p("Check: the field direction is the way a compass N pole points: away from N, towards S.", "color:#4A5568;")) +
    note("Take care", "When drawing field lines around a bar magnet, start and finish every line on the magnet, add arrows from N to S, never let lines cross, and draw them closer together near the poles."))

s4 = card(h2("4. Permanent Magnets and Electromagnets") +
    p("An <strong>electromagnet</strong> is a coil of insulated wire, usually wound around a soft iron core (Figure 31.1(b)). When a current flows, the coil and the core become a magnet; when the current is switched off, the soft iron loses its magnetism. You will study the field of a coil in Lesson 43.") +
    table(["Permanent magnet", "Electromagnet"], [
        ["magnetic field always present", "can be switched on and off"],
        ["strength fixed", "strength can be varied by changing the current (and the number of turns)"],
        ["poles cannot be swapped", "poles reversed by reversing the direction of the current"],
        ["no electrical supply needed", "needs a current, so uses energy"],
        ["uses: loudspeakers and headphones, electric guitar pickups, electric motors and generators, fridge and cupboard door catches, compasses, magnetic stirrers", "uses: scrapyard cranes, electric door locks, relays and circuit breakers, electric bells, MRI scanners, maglev trains"]]) +
    worked(4, p("Suggest, with a reason, whether a permanent magnet or an electromagnet is better for each use: (a) holding a fridge door shut (b) lifting cars in a scrapyard and dropping them in a crusher (c) an electronic door lock released by a security card."),
           p("(a) <strong>Permanent magnet</strong>: it must always hold the door, with no power supply.") +
           p("(b) <strong>Electromagnet</strong>: it can be switched on to lift a car and switched off to drop it, and a large current gives a very strong field.") +
           p("(c) <strong>Electromagnet</strong>: it can be switched off (or on) by the card reader&rsquo;s circuit to release the lock.") +
           p("Check: choose an electromagnet whenever the magnetism must be switched or controlled.", "color:#4A5568;")) +
    note("Take care", "The core of an electromagnet is <strong>soft iron</strong>, not steel, so that it loses its magnetism as soon as the current is switched off."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;All metals are attracted to magnets.&rdquo;",
     "Only magnetic materials, mainly <strong>iron, nickel, cobalt</strong> and steel, are attracted. Copper, aluminium, gold and brass are non-magnetic metals."),
    ("&ldquo;If an object is attracted to a magnet, it must be a magnet.&rdquo;",
     "A magnet attracts <strong>any</strong> magnetic material by induced magnetism. Only <strong>repulsion</strong> proves that an object is itself a magnet.")])

apps = applications([
    ("Recycling", "Electromagnets on cranes lift and sort iron and steel from other scrap, and release it when the current is switched off."),
    ("Sound", "Loudspeakers, headphones and electric guitar pickups all contain permanent magnets."),
    ("Medicine", "MRI scanners use very strong electromagnets to produce detailed images of soft tissue inside the body."),
    ("Transport", "Maglev trains use powerful magnets to lift the train above the track and push it forwards with no wheel friction.")])

summ = summary([
    "Every magnet has an N pole and an S pole; like poles repel, unlike poles attract.",
    "Magnetic materials (iron, nickel, cobalt, steel) are attracted by magnets; non-magnetic materials are not.",
    "A magnet induces magnetism in a nearby magnetic material, with the opposite pole nearest, so they attract.",
    "Soft iron is easy to magnetise and loses its magnetism easily (temporary magnets); steel keeps its magnetism (permanent magnets).",
    "A magnetic field is a region in which a magnetic pole experiences a force; its direction is the direction of the force on an N pole, from N to S outside a magnet.",
    "Field lines are plotted with a compass (pattern and direction) or iron filings (pattern only); closer lines mean a stronger field (Supplement).",
    "Magnetic forces are due to interactions between magnetic fields (Supplement).",
    "Permanent magnets give a constant field; electromagnets can be switched on and off, varied and reversed."])

prac = practice([
    (p("(a) Name <strong>three</strong> magnetic elements. &nbsp;(b) State what happens when the N pole of one magnet is brought near (i) the N pole (ii) the S pole of another magnet."),
     "(a) Iron, nickel and cobalt. &nbsp;(b)(i) They repel. (ii) They attract."),
    (p("Describe how to use a plotting compass to draw the magnetic field lines around a bar magnet. Include how you show the direction of the field."),
     "Place the magnet on paper and draw round it. Put the compass near the N pole and mark the positions of both ends of the needle with dots. Move the compass so its tail is on the second dot and mark where the tip now points. Repeat until the S pole (or the edge of the paper) is reached, then join the dots with a smooth curve. Add an arrow in the direction the compass N pole pointed (from N towards S). Repeat from other starting points."),
    (p("A steel paper clip hangs from the N pole of a magnet, and a second paper clip hangs from the bottom of the first. (a) Explain why the first clip is attracted to the magnet. (b) State the pole induced at the bottom of the first clip. (c) State and explain what happens when the magnet is removed if the clips are made of soft iron instead of steel."),
     "(a) The magnet induces magnetism in the clip, with an S pole at the end nearest the magnet&rsquo;s N pole; unlike poles attract. &nbsp;(b) N pole. &nbsp;(c) Soft iron clips lose their magnetism when the magnet is removed (soft iron is a temporary magnet), so the second clip falls off. (Steel clips would keep some magnetism and might stay together.)"),
    (p("A student tests an electromagnet by counting the paper clips it can lift for different currents.") +
     table(["Current / A", "0.5", "1.0", "1.5", "2.0"], [["Number of paper clips", "3", "6", "9", "11"]]) +
     p("(a) Describe the relationship shown. &nbsp;(b) Suggest <strong>two</strong> advantages of an electromagnet over a permanent magnet for lifting scrap iron. &nbsp;(c) State what happens to the poles of the electromagnet if the current is reversed."),
     "(a) The number of clips lifted increases as the current increases; up to 1.5 A it is proportional (3 clips per 0.5 A), but it increases less from 1.5 A to 2.0 A. &nbsp;(b) It can be switched off to release the scrap; its strength can be adjusted by changing the current (and it can be made very strong). &nbsp;(c) The N and S poles are swapped (reversed)."),
    (p("Two bar magnets are placed in a line with their N poles facing each other, a short distance apart.") +
     p("(a) Sketch or describe the field pattern between the magnets. &nbsp;(b) Explain, in terms of magnetic fields, why the magnets repel. &nbsp;(c) State how the field-line diagram shows where the field is strongest."),
     "(a) Field lines leave each N pole and curve away from each other, turning sideways and leaving the gap upwards and downwards; there is a neutral point midway between the poles where there are no field lines. &nbsp;(b) Magnetic forces are due to interactions between the fields: the fields of the two N poles push against each other (their lines bend away and do not join up), so the magnets repel. &nbsp;(c) The field is strongest where the lines are closest together (near the poles); widely spaced lines show a weak field.")])

book = bookrefs([dict(section="Topic 4.1 <em>Simple phenomena of magnetism</em>: poles, magnetic materials, induced magnetism, soft iron and steel, magnetic fields and field lines, permanent magnets and electromagnets", pages="176&ndash;183")])
res = resources(book, "4.1", "28")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 32: Electric Charge",
                     "You will learn about positive and negative charges, charging by friction, electric fields and how to detect charge.")]
HTML = lesson(N, "Simple Phenomena of Magnetism", "Topic 4: Electricity and Magnetism &middot; Lesson 31", parts)
