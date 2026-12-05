import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 8
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 8.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.6", name="Momentum", page="16",
    core=[],
    ext=[("Define momentum as mass &times; velocity; recall and use the equation p = mv", ""),
         ("Define impulse as force &times; time for which force acts; recall and use the equation impulse = F&Delta;t = &Delta;(mv)", ""),
         ("Apply the principle of the conservation of momentum to solve simple problems in one dimension", ""),
         ("Define resultant force as the change in momentum per unit time; recall and use the equation F = &Delta;p/&Delta;t", "")],
    extra_note="All of subtopic 1.6 is Supplement content, for Extended candidates only.")],
    p("From Lessons 1, 2 and 5 you need:") +
    ul(["that velocity is a vector, so a direction must be chosen as positive and the opposite direction is negative",
        "acceleration a = &Delta;v/&Delta;t and the equation F = ma",
        "converting grams to kilograms and rearranging simple equations"]))

intro = card(h2("Introduction (Supplement)") +
    p("Thousands of satellites orbit the Earth at high speed, taking pictures, guiding navigation and carrying communications. Because they are massive and fast, they are very hard to move to a new position: they have a lot of <strong>momentum</strong>. Engineers who steer them must understand momentum.") +
    p("Car designers face the opposite problem: how to stop a fast, heavy car safely in a crash. Crash tests with dummies show which parts of the car can absorb the impact. Understanding the link between force and momentum has led to <strong>seatbelts</strong>, <strong>airbags</strong> and <strong>crumple zones</strong>, which have saved millions of lives.") +
    p("In this lesson, all of which is for Extended candidates, you will calculate momentum and impulse, use the conservation of momentum in collisions, and use F = &Delta;p/&Delta;t to explain how safety features work."))

s1 = card(h2("1. Momentum") +
    p("A fully loaded supermarket trolley is hard to start moving and, once it is moving, hard to stop or turn. It is harder to stop if it is moving <strong>fast</strong> (large velocity) or is <strong>heavily loaded</strong> (large mass). The quantity that combines the two is <strong>momentum</strong>.") +
    formula("momentum = mass &times; velocity &nbsp;&nbsp;&nbsp; p = mv",
            "p in kg m/s, m in kg, v in m/s. Momentum is a vector: it has the same direction as the velocity.") +
    worked(1, p("A trolley of mass 40 kg moves at 1.5 m/s. Calculate its momentum."),
           p("p = mv = 40 &times; 1.5 = <strong>60 kg m/s</strong> in the direction of motion.") +
           p("Check: the unit is the unit of mass times the unit of velocity, kg m/s.", "color:#4A5568;")) +
    p("Because momentum is a vector, choose one direction as positive. An object moving the other way has <strong>negative</strong> momentum: a 4 kg ball moving right at 5 m/s has p = +20 kg m/s, and an identical ball moving left at 5 m/s has p = &minus;20 kg m/s. Their total momentum is zero.") +
    note("Take care", "Do not confuse p = mv with kinetic energy, &frac12;mv<sup>2</sup>. Both use mass and velocity, but momentum is a vector in kg m/s and kinetic energy is a scalar in joules."))

s2 = card(h2("2. Conservation of Momentum") +
    p("When objects collide or push apart, momentum is passed from one to another, but the <strong>total</strong> momentum stays the same, as long as no external (outside) force acts. This is the <strong>principle of the conservation of momentum</strong>:") +
    formula("total momentum before = total momentum after", "for a collision or explosion with no external resultant force") +
    fig("fig8-1-collision-before-after.png", 1, "A 4 kg ball at 5 m/s hits a stationary 1 kg ball. The total momentum is 20 kg m/s before and after the collision.",
        "Before: a green 4 kilogram ball moving right at 5 metres per second towards a yellow 1 kilogram ball at rest; total momentum 20 kilogram metres per second. After: the green ball moves right at 3.5 metres per second and the yellow ball moves right at 6 metres per second; total momentum 14 + 6 = 20 kilogram metres per second.", 640) +
    worked(2, p("In Figure 8.1, the yellow ball moves off to the right at 6 m/s after the collision. Calculate the velocity of the green ball after the collision."),
           p("Total momentum before = 4 &times; 5 + 1 &times; 0 = 20 kg m/s.") +
           p("After: 4v + 1 &times; 6 = 20, so 4v = 14 and v = <strong>3.5 m/s to the right</strong>.") +
           p("Check: 4 &times; 3.5 + 1 &times; 6 = 14 + 6 = 20 kg m/s.", "color:#4A5568;")) +
    worked(3, p("A bullet of mass 20 g is fired at 200 m/s into a stationary block of wood of mass 200 g and stays inside it. Calculate the velocity of the block and bullet just after the impact."),
           p("Convert to kg: 0.020 kg and 0.200 kg. Momentum before = 0.020 &times; 200 + 0 = 4.0 kg m/s.") +
           p("After, they move together with mass 0.220 kg: 0.220 v = 4.0, so v = 4.0 &divide; 0.220 = 18.2 &asymp; <strong>18 m/s</strong>.") +
           p("Check: the combined mass is 11 times the bullet&rsquo;s mass, so the speed is 11 times smaller: 200 &divide; 11 = 18 m/s.", "color:#4A5568;")) +
    worked(4, p("Trolley A (2.0 kg) moves to the right at 3.0 m/s. Trolley B (3.0 kg) moves to the left at 2.0 m/s. They collide and stick together. Find their velocity after the collision."),
           p("Take right as positive. Total momentum before = 2.0 &times; 3.0 + 3.0 &times; (&minus;2.0) = 6.0 &minus; 6.0 = 0.") +
           p("After: (2.0 + 3.0) v = 0, so v = <strong>0 m/s</strong>: the trolleys stop.") +
           p("Check: equal and opposite momenta cancel, so the total stays zero.", "color:#4A5568;")) +
    note("Take care", "Always state which direction is positive, and give a negative sign to any velocity in the opposite direction. Forgetting the sign is the most common error in collision questions."))

s3 = card(h2("3. Impulse") +
    p("A tennis player changes the momentum of the ball by hitting it with a force for a very short time. The product of the force and the time for which it acts is the <strong>impulse</strong>, and it equals the change in momentum it produces.") +
    formula("impulse = F&Delta;t = &Delta;(mv) = mv &minus; mu",
            "Unit: N s, which is the same as kg m/s. u = initial velocity, v = final velocity.") +
    worked(5, p("A 0.40 kg football rolls at 2.0 m/s. A player kicks it in the same direction and it moves off at 10 m/s. (a) Calculate the impulse of the kick. (b) The foot is in contact with the ball for 0.016 s. Calculate the average force on the ball."),
           p("(a) impulse = mv &minus; mu = 0.40 &times; 10 &minus; 0.40 &times; 2.0 = 4.0 &minus; 0.80 = <strong>3.2 N s</strong>.") +
           p("(b) F = impulse &divide; &Delta;t = 3.2 &divide; 0.016 = <strong>200 N</strong>.") +
           p("Check: the same impulse could come from a small force for a long time or a large force for a short time.", "color:#4A5568;")) +
    note("Take care", "If an object bounces back, its velocity changes sign. A ball arriving at +20 m/s and leaving at &minus;30 m/s has a change in velocity of 50 m/s, not 10 m/s."))

s4 = card(h2("4. Force and Rate of Change of Momentum") +
    p("Dividing the impulse equation by &Delta;t gives a new definition of force: the <strong>resultant force</strong> on an object is the <strong>change in momentum per unit time</strong>.") +
    formula("resultant force = change in momentum &divide; time taken &nbsp;&nbsp;&nbsp; F = &Delta;p &divide; &Delta;t",
            "For a constant mass this is the same as F = ma, because &Delta;p/&Delta;t = m&Delta;v/&Delta;t = ma.") +
    p("For a given change in momentum, a <strong>longer</strong> time means a <strong>smaller</strong> force. In a crash, the car and the people in it must lose all their momentum. <strong>Crumple zones</strong> crush slowly, <strong>airbags</strong> and <strong>seatbelts</strong> stretch or squash, so the stopping time increases and the force on the passengers decreases (Figure 8.2).") +
    fig("fig8-2-impulse-stopping-time.png", 2, "Average force against time for a 1200 kg car stopping from 15 m/s. Both rectangles have the same area (the impulse, 18 000 N s), but the longer stopping time gives a much smaller force.",
        "Force in kilonewtons against time in seconds. A tall narrow red rectangle reaches 180 kN and lasts 0.10 s, labelled no crumple zone. A low wide green rectangle reaches 30 kN and lasts 0.60 s, labelled crumple zone plus airbag. Caption text: both areas = impulse = 18 000 N s.", 640) +
    worked(6, p("A car of mass 1200 kg travelling at 15 m/s crashes and stops. Calculate the average force on the car if it stops in (a) 0.10 s (b) 0.60 s."),
           p("&Delta;p = 1200 &times; 15 &minus; 0 = 18 000 kg m/s.") +
           p("(a) F = 18 000 &divide; 0.10 = <strong>180 000 N</strong> (180 kN). &nbsp;(b) F = 18 000 &divide; 0.60 = <strong>30 000 N</strong> (30 kN).") +
           p("Check: six times the stopping time gives one-sixth of the force.", "color:#4A5568;")) +
    p("The same idea explains why you bend your knees when you land from a jump, why goalkeepers draw their hands back as they catch a ball, and why playgrounds have soft surfaces.") +
    note("Take care", "Safety features do <strong>not</strong> reduce the change in momentum, which is fixed by the mass and speed. They increase the <strong>time</strong> over which it happens, so the force is smaller."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;In a collision the momentum of each object stays the same.&rdquo;",
     "Each object&rsquo;s momentum changes. It is the <strong>total</strong> momentum of all the objects that is conserved, provided no external force acts."),
    ("&ldquo;An airbag works by reducing the passenger&rsquo;s change in momentum.&rdquo;",
     "The passenger must still lose all their momentum. The airbag increases the <strong>time</strong> taken, so F = &Delta;p/&Delta;t is smaller.")])

apps = applications([
    ("Car safety", "Crumple zones, airbags and seatbelts all increase the time over which passengers stop, reducing the force on them in a crash."),
    ("Rockets and recoil", "A rocket pushes exhaust gas backwards and gains equal forward momentum; a gun recoils backwards when it fires a bullet forwards."),
    ("Sport", "Cricketers and goalkeepers move their hands back as they catch, increasing the stopping time and reducing the force on their hands."),
    ("Satellites", "Engineers fire small thrusters for a measured time to give a satellite exactly the impulse needed to change its orbit.")])

summ = summary([
    "<strong>(S)</strong> Momentum p = mv (kg m/s) is a vector in the direction of the velocity.",
    "<strong>(S)</strong> Impulse = F&Delta;t = &Delta;(mv) (N s), the change in momentum.",
    "<strong>(S)</strong> Conservation of momentum: with no external force, total momentum before = total momentum after a collision or explosion; take one direction as positive.",
    "<strong>(S)</strong> Resultant force is the change in momentum per unit time: F = &Delta;p/&Delta;t.",
    "<strong>(S)</strong> Increasing the time for a given change in momentum reduces the force: crumple zones, airbags, seatbelts, bending your knees."])

prac = practice([
    (p("(a) Define momentum. &nbsp;(b) Calculate the momentum of a lorry of mass 12 000 kg travelling at 20 m/s."),
     "(a) Mass &times; velocity. &nbsp;(b) 12 000 &times; 20 = 240 000 kg m/s (2.4 &times; 10<sup>5</sup> kg m/s)"),
    (p("Trolley A of mass 1.5 kg moves at 4.0 m/s towards a stationary trolley B of mass 0.50 kg. They collide and stick together.") +
     p("(a) State the principle of the conservation of momentum. &nbsp;(b) Calculate the velocity of the trolleys after the collision."),
     "(a) The total momentum before a collision equals the total momentum after it, provided no external force acts. &nbsp;(b) 1.5 &times; 4.0 = 6.0 kg m/s = 2.0v, v = 3.0 m/s in A&rsquo;s original direction"),
    (p("A tennis ball of mass 0.058 kg arrives at a racket at 20 m/s and leaves in the opposite direction at 30 m/s. The ball is in contact with the racket for 0.0050 s.") +
     p("(a) Calculate the impulse on the ball. &nbsp;(b) Calculate the average force on the ball."),
     "(a) &Delta;p = 0.058 &times; (30 &minus; (&minus;20)) = 0.058 &times; 50 = 2.9 N s &nbsp;(b) F = 2.9 &divide; 0.0050 = 580 N"),
    (p("In a crash, a passenger of mass 70 kg moving at 14 m/s is brought to rest by an airbag in 0.20 s.") +
     p("(a) Calculate the average force on the passenger. &nbsp;(b) Without the airbag the passenger would stop in 0.020 s against the dashboard. Calculate the force in this case. &nbsp;(c) Explain, using the idea of momentum, why the airbag reduces injuries."),
     "(a) 70 &times; 14 &divide; 0.20 = 4900 N &nbsp;(b) 980 &divide; 0.020 = 49 000 N &nbsp;(c) The change in momentum (980 kg m/s) is the same, but the airbag increases the time over which it happens, so the rate of change of momentum, which is the force, is smaller."),
    (p("A rifle of mass 2.0 kg, initially at rest, fires a bullet of mass 0.010 kg at 400 m/s.") +
     p("(a) State the total momentum of the rifle and bullet before firing. &nbsp;(b) Calculate the recoil velocity of the rifle. &nbsp;(c) Suggest why the rifle is held firmly against the shoulder."),
     "(a) Zero. &nbsp;(b) 0.010 &times; 400 + 2.0v = 0, v = &minus;2.0 m/s (2.0 m/s backwards) &nbsp;(c) The rifle and the person then move together as a much larger mass, so the recoil velocity is much smaller (and the shoulder stops it gradually).")])

book = bookrefs([dict(section="Topic 1.6 <em>Momentum</em>: momentum, conservation of momentum, impulse and force", pages="55&ndash;59")])
res = resources(book, "1.6", "16")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 9: Energy",
                     "You will meet the stores of energy and how energy is transferred, and calculate kinetic and gravitational potential energy.")]
HTML = lesson(N, "Momentum", "Topic 1: Motion, Forces and Energy &middot; Lesson 8", parts)
