import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 10
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 10.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.7.2", name="Work", page="18",
    core=[("Understand that mechanical or electrical work done is equal to the energy transferred", ""),
          ("Recall and use the equation for mechanical working W = Fd = &Delta;E", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("From Lessons 3, 5 and 9 you need:") +
    ul(["weight W = mg (g = 9.8 N/kg), and forces measured in newtons",
        "energy stores and the four ways of transferring energy, including mechanical and electrical work done",
        "the principle of the conservation of energy"]))

intro = card(h2("Introduction") +
    p("Climbing a long flight of stairs is hard work, and in physics it really is <strong>work</strong>: you are transferring energy from the chemical store of your muscles to your gravitational potential store as you push yourself upwards against your weight.") +
    p("In everyday language &ldquo;work&rdquo; means any effort, even sitting at a desk. In physics it has an exact meaning: <strong>work is done when a force moves an object</strong>, and the work done is equal to the energy transferred. This gives us a way to measure energy transfers using forces and distances.") +
    p("In this lesson you will use W = Fd = &Delta;E for mechanical work, see when a force does no work, and link electrical work to energy transfer."))

s1 = card(h2("1. Work Done Is Energy Transferred") +
    p("Whenever energy is transferred by a force or by an electric current, <strong>work is done</strong>. The work done is equal to the energy transferred:") +
    formula("work done = energy transferred &nbsp;&nbsp;&nbsp; W = &Delta;E", "Both are measured in joules (J). 1 J of work is done when a force of 1 N moves through 1 m.") +
    ul(["<strong>Mechanical work</strong> is done when a force moves an object: lifting a bag, pulling a sled, a car engine pushing the car forward, the wind turning a turbine.",
        "<strong>Electrical work</strong> is done when an electric current transfers energy: a current in a kettle element heats the water; a current in a motor makes it turn."]) +
    p("For mechanical work, the work done depends on the size of the force and the distance moved <strong>in the direction of the force</strong>:") +
    formula("work done = force &times; distance moved in the direction of the force &nbsp;&nbsp;&nbsp; W = Fd = &Delta;E",
            "W in J, F in N, d in m. Rearranged: F = W &divide; d and d = W &divide; F.") +
    fig("fig10-1-work-done-situations.png", 1, "(a) A force moving an object along does work. (b) Lifting an object does work against gravity. (c) Holding an object still does no work, because it does not move.",
        "Three panels. (a) A block on the ground pulled by a red 500 newton force to the right, with a blue arrow showing distance 20 m: work done = F d. (b) A box lifted from the ground to a higher position by an upward force F = m g, with a blue arrow d up: work done = m g times height. (c) A box held still with an upward force F and the words no movement: no work done, d = 0.", 660) +
    worked(1, p("An athlete in training pulls a heavy sled 20 m along the ground. The rope pulls on the sled with a force of 500 N in the direction it moves. Calculate the work done."),
           p("W = Fd = 500 &times; 20 = 10 000 J = <strong>10 kJ</strong>.") +
           p("Check: she does more work if the force is larger (a heavier sled) or the distance is longer.", "color:#4A5568;")) +
    note("Take care", "Use the distance moved <strong>in the direction of the force</strong>. Holding a heavy box above your head is tiring, but no work is done on the box because it does not move in the direction of the force."))

s2 = card(h2("2. Work Against Gravity and Friction") +
    p("To lift an object at a steady speed you must push up with a force equal to its weight, mg. The distance in the direction of this force is the vertical height risen, so:") +
    formula("work done lifting = weight &times; vertical height = mgh",
            "This is equal to the gain in the object&rsquo;s gravitational potential energy.") +
    worked(2, p("A 12 kg box is lifted at a steady speed onto a shelf 1.5 m above the floor. Calculate (a) the force needed (b) the work done (c) the energy transferred to the box."),
           p("(a) F = mg = 12 &times; 9.8 = 117.6 &asymp; <strong>118 N</strong>.") +
           p("(b) W = Fd = 117.6 &times; 1.5 = 176.4 &asymp; <strong>176 J</strong>.") +
           p("(c) W = &Delta;E, so <strong>176 J</strong> is transferred to the box&rsquo;s gravitational potential store.") +
           p("Check: work done = energy transferred, so (b) and (c) must be equal.", "color:#4A5568;")) +
    fig("fig10-2-climbing-stairs.png", 2, "Climbing stairs. The work done against gravity uses the vertical height climbed, not the distance along the stairs.",
        "A staircase of eight steps. A red arrow labelled F = m g points upwards. An orange bracket beside the stairs marks the vertical height, equal to the number of steps times the height of one step. Heading: work done against gravity = m g times vertical height.", 620) +
    worked(3, p("A student of mass 55 kg walks up 20 steps, each 0.18 m high. Calculate the work she does against gravity."),
           p("Vertical height = 20 &times; 0.18 = 3.6 m. Force = her weight = 55 &times; 9.8 = 539 N.") +
           p("W = Fd = 539 &times; 3.6 = 1940 J &asymp; <strong>1900 J</strong> (1.9 kJ).") +
           p("Check: you can measure this yourself: count the steps, measure one step, and use your own mass.", "color:#4A5568;")) +
    p("When you push an object along at a steady speed against friction, the force you apply does work, but the object does not gain kinetic energy. The energy is transferred by friction to the <strong>internal (thermal) store</strong> of the object, the floor and the air: they get slightly warmer.") +
    worked(4, p("A worker pushes a crate 8.0 m across a floor at a steady speed with a horizontal force of 120 N. (a) Calculate the work done. (b) State where the energy goes."),
           p("(a) W = Fd = 120 &times; 8.0 = <strong>960 J</strong>.") +
           p("(b) The speed is constant, so the kinetic energy does not change: the 960 J is transferred by friction to the <strong>internal store</strong> of the crate and floor (heating), with a little as sound.") +
           p("Check: conservation of energy: all 960 J must go somewhere.", "color:#4A5568;")) +
    note("Take care", "For lifting, use the <strong>vertical</strong> height; for pushing along a floor, use the distance along the floor. The distance must always be the one in the direction of the force."))

s3 = card(h2("3. Electrical Work and Using W = Fd = &Delta;E") +
    p("Electrical work is done whenever a current transfers energy. If an electric kettle transfers 180 000 J to the water, the current has done 180 kJ of electrical work. In the same way, an electric motor that lifts a load does electrical work on the motor, which then does mechanical work on the load. In every case the work done equals the energy transferred.") +
    worked(5, p("An electric crane motor does 45 kJ of work lifting a load with a steady upward force of 3000 N. Calculate how far the load is raised."),
           p("W = 45 kJ = 45 000 J. d = W &divide; F = 45 000 &divide; 3000 = <strong>15 m</strong>.") +
           p("Check: 3000 &times; 15 = 45 000 J.", "color:#4A5568;")) +
    worked(6, p("A car&rsquo;s brakes apply a steady force of 6000 N and stop the car in 25 m. Calculate the work done by the brakes and state what happens to the car&rsquo;s kinetic energy."),
           p("W = Fd = 6000 &times; 25 = 150 000 J = <strong>150 kJ</strong>.") +
           p("The car loses 150 kJ of kinetic energy, transferred mainly to the internal store of the brakes, which become hot.") +
           p("Check: the work done by the braking force equals the kinetic energy removed from the car.", "color:#4A5568;")) +
    note("Take care", "Convert kJ to J (and km to m) before dividing. 45 kJ &divide; 3000 N is 45 000 &divide; 3000 = 15 m, not 0.015 m."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Holding a heavy weight still is doing a lot of work, because it is tiring.&rdquo;",
     "In physics, work is done only when a force <strong>moves</strong> an object in the direction of the force. If the weight does not move, d = 0 and W = Fd = 0. (Your muscles get tired because they are constantly tensing, which heats your body.)"),
    ("&ldquo;Work and energy are different things, so they need different units.&rdquo;",
     "Work done <strong>is</strong> energy transferred, so both are measured in joules. 1 J = 1 N &times; 1 m.")])

apps = applications([
    ("Lifts and cranes", "Engineers calculate the work needed to raise a lift and its passengers (weight &times; height) to choose a motor and estimate the energy it will use."),
    ("Fitness", "Gym machines and fitness apps estimate the work done in lifting weights or climbing stairs from force &times; distance."),
    ("Braking", "The work done by a car&rsquo;s brakes equals the kinetic energy removed; brakes are designed to absorb this energy as heat without overheating."),
    ("Construction", "Builders use ramps, pulleys and cranes to lift heavy loads; the work against gravity is the same, but the machines change the force needed.")])

summ = summary([
    "Mechanical or electrical work done is equal to the energy transferred.",
    "<strong>W = Fd = &Delta;E</strong>: work (J) = force (N) &times; distance moved in the direction of the force (m).",
    "No work is done if the object does not move in the direction of the force.",
    "Work done lifting an object = weight &times; vertical height = gain in gravitational potential energy.",
    "Work done against friction is transferred to the internal (thermal) store of the surfaces and surroundings."])

prac = practice([
    (p("(a) State what is meant by work done. &nbsp;(b) State the unit of work."),
     "(a) The energy transferred when a force moves an object (force &times; distance moved in the direction of the force). &nbsp;(b) joule (J)"),
    (p("A shopper pushes a trolley 12 m along an aisle with a horizontal force of 250 N. Calculate the work done."),
     "W = 250 &times; 12 = 3000 J (3.0 kJ)"),
    (p("A weightlifter lifts a bar of weight 1200 N from the floor to a height of 2.0 m, then holds it still above his head for 3.0 s.") +
     p("(a) Calculate the work done in lifting the bar. &nbsp;(b) State the work done on the bar while it is held still, and explain your answer."),
     "(a) 1200 &times; 2.0 = 2400 J &nbsp;(b) Zero: the bar does not move, so the distance moved in the direction of the force is zero."),
    (p("A crane does 8000 J of work lifting a load of weight 400 N at a steady speed.") +
     p("(a) Calculate the height through which the load is lifted. &nbsp;(b) State the gain in gravitational potential energy of the load."),
     "(a) d = 8000 &divide; 400 = 20 m &nbsp;(b) 8000 J (work done = energy transferred)"),
    (p("A cyclist stops pedalling and the bike slows down and stops on a level road. The average resistive force on the cyclist and bike is 40 N and they travel 60 m before stopping.") +
     p("(a) Calculate the work done by the resistive force. &nbsp;(b) State the kinetic energy that the cyclist and bike had when she stopped pedalling. &nbsp;(c) Describe what has happened to this energy."),
     "(a) 40 &times; 60 = 2400 J &nbsp;(b) 2400 J &nbsp;(c) It has been transferred by friction and air resistance to the internal (thermal) store of the tyres, road and air, which warm slightly; it is dissipated.")])

book = bookrefs([dict(section="Topic 1.7 <em>Energy, work and power</em>, 1.7.2 Work: work done and energy transferred", pages="60&ndash;77")])
res = resources(book, "1.7.2", "18")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 11: Energy Resources",
                     "You will see how electricity is generated from fuels, water, wind, the Sun, geothermal and nuclear energy, and compare their advantages and disadvantages.")]
HTML = lesson(N, "Work", "Topic 1: Motion, Forces and Energy &middot; Lesson 10", parts)
