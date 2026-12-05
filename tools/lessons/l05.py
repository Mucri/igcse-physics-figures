import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 5
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 5.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.5.1", name="Effects of forces", page="14&ndash;15",
    core=[("Know that forces may produce changes in the size and shape of an object", ""),
          ("Sketch, plot and interpret load&ndash;extension graphs for an elastic solid and describe the associated experimental procedures", ""),
          ("Determine the resultant of two or more forces acting along the same straight line", ""),
          ("Know that an object either remains at rest or continues in a straight line at constant speed unless acted on by a resultant force", ""),
          ("State that a resultant force may change the velocity of an object by changing its direction of motion or its speed", ""),
          ("Describe solid friction as the force between two surfaces that may impede motion and produce heating", ""),
          ("Know that friction (drag) acts on an object moving through a liquid", ""),
          ("Know that friction (drag) acts on an object moving through a gas (e.g. air resistance)", "")],
    ext=[("Define the spring constant as force per unit extension; recall and use the equation k = F/x", ""),
         ("Define and use the term &lsquo;limit of proportionality&rsquo; for a load&ndash;extension graph and identify this point on the graph (an understanding of the elastic limit is not required)", ""),
         ("Recall and use the equation F = ma and know that the force and the acceleration are in the same direction", ""),
         ("Describe, qualitatively, motion in a circular path due to a force perpendicular to the motion as: (a) speed increases if force increases, with mass and radius constant (b) radius decreases if force increases, with mass and speed constant (c) an increased mass requires an increased force to keep speed and radius constant", "The equation for circular motion is not required.")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 1&ndash;3 you need:") +
    ul(["that force is a vector measured in newtons (N), and that weight W = mg is a force",
        "speed, velocity and acceleration, and the idea of terminal velocity from Lesson 2",
        "plotting points and drawing a best-fit line on a graph, and finding a gradient"]))

intro = card(h2("Introduction") +
    p("How did ancient civilisations build the pyramids, and how do engineers today raise skyscrapers? No person is strong enough to lift a steel beam or a huge block of stone. The answer is an understanding of <strong>forces</strong>: once we knew how to increase a push or a pull, we could build machines, levers, pulleys and engines to do the work for us.") +
    p("A force is a push or a pull, measured in <strong>newtons (N)</strong>. The pull of gravity on an apple is about 1 N, which gives a feel for the size of a newton. Forces can stretch and squash objects, start them moving, stop them, speed them up, slow them down and change their direction.") +
    p("In this lesson you will see how forces change the shape and the motion of objects, investigate how a spring stretches, find resultant forces and learn about friction and drag. Extended candidates also use k = F/x and F = ma and describe motion in a circle."))

s1 = card(h2("1. Forces Change Size and Shape") +
    p("A force can change the <strong>size</strong> and <strong>shape</strong> of an object: a stretched spring gets longer, a squashed ball gets flatter, a bent ruler changes shape. An <strong>elastic</strong> solid, such as a spring or a rubber band, returns to its original shape when the force is removed.") +
    h3("Investigating how a spring stretches") +
    p("The <strong>load</strong> is the force stretching the spring (the weight of the masses hung on it). The <strong>extension</strong> is the increase in length:") +
    formula("extension = stretched length &minus; original (unstretched) length") +
    fig("fig5-1-spring-apparatus.png", 1, "Apparatus for a load&ndash;extension experiment. A pointer on the bottom of the spring is read against a vertical metre rule.",
        "A clamp stand holds a spring from its arm. Slotted masses hang from the bottom of the spring. A red pointer at the bottom of the spring points to a vertical metre rule beside it. Heading: extension = stretched length minus original length.", 560) +
    ul(["Clamp the spring and a vertical metre rule to a stand. Fix a pointer to the bottom of the spring and read the <strong>original length</strong> (or the pointer position) with no load, with your eye level with the pointer.",
        "Add one 100 g mass (a load of about 1 N) and read the new length. Repeat, adding one mass at a time, up to about 6 or 7 masses.",
        "Calculate each extension, record load and extension in a table, then remove the masses one at a time to check that the spring returns to its original length.",
        "Plot a graph of <strong>extension (y-axis) against load (x-axis)</strong> and draw a best-fit line."]) +
    fig("fig5-2-extension-load-graph.png", 2, "Extension&ndash;load graph for a spring. Up to the limit of proportionality the graph is a straight line through the origin; after it the graph curves.",
        "Graph of extension in centimetres against load in newtons. Points at 1 N intervals lie on a straight line through the origin: 2 cm per newton, with 4 N giving 8 cm marked by dashed lines. At 6 N and 12 cm a red dot marks the limit of proportionality, after which the line curves upwards.", 640) +
    p("For a spring the first part of the graph is a straight line through the origin: the extension is <strong>directly proportional</strong> to the load (doubling the load doubles the extension). This is known as Hooke&rsquo;s law, after the 17th-century scientist Robert Hooke.") +
    worked(1, p("Use Figure 5.2 to find (a) the extension for a load of 3.0 N (b) the load that gives an extension of 10 cm."),
           p("(a) Read up from 3.0 N to the line and across: <strong>6.0 cm</strong>.") +
           p("(b) Read across from 10 cm to the line and down: <strong>5.0 N</strong>.") +
           p("Check: the line has 2 cm of extension per newton, and both points fit this.", "color:#4A5568;")) +
    note("Take care", "Extension is the <strong>increase</strong> in length, not the total length. A spring 5.0 cm long that stretches to 11.0 cm has an extension of 6.0 cm."))

s2 = card(h2("2. Spring Constant and Limit of Proportionality (Supplement)") +
    p("The <strong>spring constant</strong> k is the force per unit extension. A stiff spring has a large k (a large force is needed for each centimetre of stretch).") +
    formula("spring constant = force &divide; extension &nbsp;&nbsp;&nbsp; k = F &divide; x",
            "Units: N/m (or N/cm for small extensions). Rearranged: F = kx and x = F &divide; k.") +
    worked(2, p("Calculate the spring constant of the spring in Figure 5.2, in N/cm and in N/m."),
           p("From the straight part of the graph: F = 4.0 N gives x = 8.0 cm.") +
           p("k = F &divide; x = 4.0 &divide; 8.0 = <strong>0.50 N/cm</strong>. Since 8.0 cm = 0.080 m, k = 4.0 &divide; 0.080 = <strong>50 N/m</strong>.") +
           p("Check: 1 N/cm = 100 N/m, so 0.50 N/cm = 50 N/m.", "color:#4A5568;")) +
    p("If the load keeps increasing, the graph eventually stops being a straight line. The point where the line begins to curve is the <strong>limit of proportionality</strong> (6 N in Figure 5.2). Beyond this point the extension is no longer proportional to the load and k = F/x no longer applies. Engineers make sure the loads on bridge cables and lift ropes stay well below this limit.") +
    note("Take care", "Use only the straight-line part of the graph to calculate k, and convert the extension to metres if the answer must be in N/m."))

s3 = card(h2("3. Resultant Force, Friction and Drag") +
    p("When several forces act along the same straight line, they can be replaced by one <strong>resultant force</strong>. Forces in the same direction add; forces in opposite directions subtract, and the resultant acts in the direction of the larger force.") +
    fig("fig5-3-resultant-along-a-line.png", 3, "A 5 N force to the left and a 3 N force to the right act on a ball. The resultant is 2 N to the left.",
        "A grey ball with a blue arrow of 5 N pointing left and a red arrow of 3 N pointing right. Below: resultant = 5 N minus 3 N = 2 N to the left, with a green arrow of 2 N pointing left.", 600) +
    worked(3, p("(a) Find the resultant force on the ball in Figure 5.3. (b) Find the resultant if the 5 N force is reversed so that both forces act to the right."),
           p("(a) Opposite directions: 5 &minus; 3 = <strong>2 N to the left</strong>.") +
           p("(b) Same direction: 5 + 3 = <strong>8 N to the right</strong>.") +
           p("Check: a resultant always needs a direction as well as a size.", "color:#4A5568;")) +
    h3("Balanced and unbalanced forces") +
    p("An object <strong>remains at rest, or continues in a straight line at constant speed, unless it is acted on by a resultant force</strong>. If the forces are balanced (resultant zero), a stationary object stays still and a moving object keeps the same velocity: a car cruising at a steady 25 m/s has a driving force exactly equal to the resistive forces.") +
    p("A resultant force changes the <strong>velocity</strong> of an object, either by changing its <strong>speed</strong> (speeding up or slowing down) or by changing its <strong>direction of motion</strong>. A planet orbiting the Sun has a resultant force (gravity) towards the Sun, which keeps changing its direction.") +
    table(["Forces on the object", "Resultant force", "What happens"], [
        ["balanced", "zero", "stays at rest, or keeps moving in a straight line at constant speed"],
        ["unbalanced, along the motion", "not zero", "speeds up or slows down"],
        ["unbalanced, at an angle to the motion", "not zero", "changes direction (and possibly speed)"]]) +
    h3("Friction and drag") +
    p("<strong>Solid friction</strong> is the force between two surfaces that may impede (oppose) motion and produce heating. Rub your hands together and they get warm. Friction is useful in brakes and tyres but wastes energy in machines.") +
    p("<strong>Drag</strong> is friction on an object moving through a fluid. Drag acts on an object moving through a <strong>liquid</strong> (a swimmer or a ship in water) and through a <strong>gas</strong>; drag in air is called <strong>air resistance</strong>. Drag increases as the speed increases, which is why a falling ball reaches a terminal velocity when air resistance becomes equal to its weight.") +
    note("Take care", "Constant speed does <strong>not</strong> need a resultant force. A moving object needs a resultant force only to speed up, slow down or change direction."))

s4 = card(h2("4. Force, Mass and Acceleration; Circular Motion (Supplement)") +
    p("A resultant force makes an object accelerate. The bigger the force, the bigger the acceleration; the bigger the mass, the smaller the acceleration. Pushing harder on the pedals of a bicycle makes it accelerate faster, but a heavy bag on the bicycle makes it accelerate more slowly.") +
    formula("resultant force = mass &times; acceleration &nbsp;&nbsp;&nbsp; F = ma",
            "F in N, m in kg, a in m/s<sup>2</sup>. The force and the acceleration are in the <strong>same direction</strong>.") +
    worked(4, p("A resultant force of 1.0 N acts on a toy car of mass 500 g. Calculate its acceleration."),
           p("m = 500 g = 0.50 kg. a = F &divide; m = 1.0 &divide; 0.50 = <strong>2.0 m/s<sup>2</sup></strong>, in the direction of the force.") +
           p("Check: always convert grams to kilograms before using F = ma.", "color:#4A5568;")) +
    worked(5, p("A roller-coaster car must accelerate at 1.5 m/s<sup>2</sup> to get over the next hill. The resultant force available is 4.0 kN. Calculate the maximum mass of the car and passengers."),
           p("F = 4.0 kN = 4000 N. m = F &divide; a = 4000 &divide; 1.5 = 2666.7 &asymp; <strong>2700 kg</strong>.") +
           p("Check: a greater mass would give an acceleration below 1.5 m/s<sup>2</sup>.", "color:#4A5568;")) +
    worked(6, p("A car of mass 1200 kg has a driving force of 3000 N and resistive forces of 600 N. Calculate its acceleration."),
           p("Resultant force = 3000 &minus; 600 = 2400 N forwards.") +
           p("a = F &divide; m = 2400 &divide; 1200 = <strong>2.0 m/s<sup>2</sup></strong> forwards.") +
           p("Check: use the <strong>resultant</strong> force in F = ma, not just the driving force.", "color:#4A5568;")) +
    h3("Motion in a circle") +
    p("A hammer thrower spins round, pulling hard on the cable to keep the heavy hammer moving in a circle. To move in a circle at steady speed, an object needs a force <strong>perpendicular to its motion, directed towards the centre</strong> of the circle (Figure 5.4). The force keeps changing the direction of the velocity. For the Earth orbiting the Sun this force is gravity; if it disappeared, the Earth would carry on in a straight line.") +
    fig("fig5-4-circular-motion.png", 4, "An object moving in a circle. Its velocity is along the circle (a tangent); the force on it is at right angles to the velocity, towards the centre.",
        "A dashed circle with a dot at the centre. Two orange objects on the circle each have a green velocity arrow along the circle and a red force arrow pointing towards the centre. Text: the force is at right angles to the motion, towards the centre.", 560) +
    ul(["<strong>Speed increases if the force increases</strong>, with mass and radius constant.",
        "<strong>Radius decreases if the force increases</strong>, with mass and speed constant.",
        "<strong>An increased mass requires an increased force</strong> to keep speed and radius constant."]) +
    note("Take care", "The force on an object moving in a circle points towards the centre, not outwards. If the force is removed the object moves off along a straight line (a tangent), not outwards along a radius."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A moving object needs a resultant force to keep it moving at a constant speed.&rdquo;",
     "With no resultant force an object <strong>continues at constant speed in a straight line</strong>. A force is needed only to change its speed or direction; a car at steady speed has its driving force balanced by friction and air resistance."),
    ("&ldquo;Extension means the length of the stretched spring.&rdquo;",
     "Extension is the <strong>increase</strong> in length: stretched length minus original length. Using the total length gives a graph that does not pass through the origin.")])

apps = applications([
    ("Bridges and lifts", "Engineers choose cables whose limit of proportionality is far above the largest load, so the cables always stretch predictably and spring back."),
    ("Vehicle design", "Car makers reduce drag with smooth, streamlined bodies, so less driving force is needed to balance air resistance at motorway speeds and less fuel is used."),
    ("Weighing with springs", "Newton meters and luggage scales use a spring: because extension is proportional to load, the scale can be marked evenly in newtons."),
    ("Satellites", "Communication satellites stay in circular orbits because gravity provides the force towards the centre of the Earth that keeps changing their direction.")])

summ = summary([
    "Forces can change the size and shape of an object, and its speed and direction of motion.",
    "Load&ndash;extension graph: extension (stretched length &minus; original length) against load; for a spring, a straight line through the origin at first.",
    "Forces along one line: add if in the same direction, subtract if opposite; the resultant acts in the direction of the larger force.",
    "With no resultant force an object stays at rest or moves in a straight line at constant speed; a resultant force changes its speed or its direction.",
    "Friction opposes motion between surfaces and produces heating; drag acts on objects moving through liquids and gases (air resistance).",
    "<strong>(S)</strong> k = F/x (N/m); the limit of proportionality is where the graph stops being straight; F = ma, with force and acceleration in the same direction.",
    "<strong>(S)</strong> Circular motion needs a force perpendicular to the motion: more force gives more speed (same m, r) or a smaller radius (same m, v); more mass needs more force."])

prac = practice([
    (p("(a) State two changes that a force can make to an object at rest. &nbsp;(b) State two ways in which a resultant force can change the velocity of a moving object."),
     "(a) Any two: change its shape; change its size; make it start to move. &nbsp;(b) Change its speed; change its direction of motion."),
    (p("A boat&rsquo;s engine provides a forward force of 1500 N. The drag from the water is 900 N.") +
     p("(a) Calculate the resultant force on the boat and state its direction. &nbsp;(b) As the boat speeds up the drag increases to 1500 N. Describe the motion of the boat now, and explain why."),
     "(a) 1500 &minus; 900 = 600 N forwards. &nbsp;(b) It moves at constant speed in a straight line, because the forces are balanced (resultant force zero), so there is no acceleration."),
    (p("A spring is 5.0 cm long with no load. With a load of 3.0 N it is 11.0 cm long.") +
     p("(a) Describe how you would take readings to plot a load&ndash;extension graph for this spring. &nbsp;(b) Calculate the extension for the 3.0 N load. &nbsp;(c) Assuming the limit of proportionality is not passed, calculate the extension for a 2.0 N load."),
     "(a) Clamp the spring next to a vertical metre rule; record the unloaded length; add masses one at a time, reading the length each time at eye level with a pointer; extension = length &minus; original length; plot extension against load. &nbsp;(b) 11.0 &minus; 5.0 = 6.0 cm &nbsp;(c) 2.0 N &times; (6.0 cm &divide; 3.0 N) = 4.0 cm"),
    (p("A car of mass 900 kg has a driving force of 2400 N. Friction and air resistance total 600 N.") +
     p("(a) Calculate the acceleration of the car. &nbsp;(b) The spring in a car seat has a spring constant of 1.5 &times; 10<sup>4</sup> N/m. Calculate its compression when a force of 450 N acts on it."),
     "(a) F = 2400 &minus; 600 = 1800 N; a = 1800 &divide; 900 = 2.0 m/s<sup>2</sup> forwards &nbsp;(b) x = F &divide; k = 450 &divide; 15 000 = 0.030 m (3.0 cm)"),
    (p("A car drives round a circular roundabout at constant speed.") +
     p("(a) State the direction of the resultant force on the car. &nbsp;(b) The driver goes round the same roundabout at a higher speed. State and explain what happens to the force needed. &nbsp;(c) Suggest what happens to the car if the road is icy and friction is almost zero."),
     "(a) Towards the centre of the roundabout (perpendicular to the motion). &nbsp;(b) A larger force is needed: for the same mass and radius, a greater speed needs a greater force. &nbsp;(c) There is too little force towards the centre, so the car cannot keep turning; it carries on in a straight line (along a tangent) and skids off the circle.")])

book = bookrefs([dict(section="Topic 1.5 <em>Forces</em>, 1.5.1 Effects of forces: load and extension, resultant force, friction and drag, force, mass and acceleration, circular motion", pages="33&ndash;54")])
res = resources(book, "1.5.1", "14&ndash;15")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 6: Turning Effect of Forces",
                     "You will calculate moments, apply the principle of moments to balance beams, and learn when an object is in equilibrium.")]
HTML = lesson(N, "Effects of Forces", "Topic 1: Motion, Forces and Energy &middot; Lesson 5", parts)
