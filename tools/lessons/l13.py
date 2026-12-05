import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 13
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 13.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.8", name="Pressure", page="18",
    core=[("Define pressure as force per unit area; recall and use the equation p = F/A", ""),
          ("Describe how pressure varies with force and area in the context of everyday examples", ""),
          ("Describe, qualitatively, how the pressure beneath the surface of a liquid changes with depth and density of the liquid", "")],
    ext=[("Recall and use the equation for the change in pressure beneath the surface of a liquid &Delta;p = &rho;g&Delta;h", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From earlier lessons you need:") +
    ul(["force in newtons and weight W = mg, with g = 9.8 N/kg (Lessons 3 and 5)",
        "area of a rectangle, and converting cm<sup>2</sup> to m<sup>2</sup> (1 cm<sup>2</sup> = 10<sup>&minus;4</sup> m<sup>2</sup>) (Lesson 1)",
        "density &rho; = m/V, in kg/m<sup>3</sup> (Lesson 4)"]))

intro = card(h2("Introduction") +
    p("Pressure is often confused with force. The two ideas are linked, and understanding how they are connected explains many things around us, from snowshoes and skis to drawing pins, sharp knives and the brakes on a mountain bike. Deep-sea divers and aircraft designers have to think about pressure all the time.") +
    p("It is easy to forget that the air around us also exerts a large pressure: there are many kilometres of air above us, pushing down on us. This is <strong>atmospheric pressure</strong>, about 100 000 Pa at sea level. We do not notice it because the air inside our bodies pushes outwards with the same pressure, so the two are balanced.") +
    p("In this lesson you will define pressure, use p = F/A, explain everyday examples of high and low pressure, and describe how the pressure in a liquid depends on depth and density. Extended candidates will also calculate pressure changes in liquids using &Delta;p = &rho;g&Delta;h."))

s1 = card(h2("1. Pressure Is Force per Unit Area") +
    p("Open a fizzy drink too quickly and it sprays everywhere; make a hole in the side of the bottle and the drink jets out sideways. The gas and liquid inside push outwards on every part of the bottle, in all directions. The larger the pressure, the larger the force on each part of the surface.") +
    p("<strong>Pressure</strong> is defined as the <strong>force per unit area</strong>: the force acting at right angles to a surface, divided by the area it acts on.") +
    formula("pressure = force &divide; area &nbsp;&nbsp;&nbsp; p = F/A",
            "F in newtons (N), A in square metres (m<sup>2</sup>), p in pascals (Pa). Rearranged: F = pA and A = F &divide; p.") +
    p("The unit of pressure is the N/m<sup>2</sup>, which is used so often that it has its own name, the <strong>pascal (Pa)</strong>: <strong>1 Pa = 1 N/m<sup>2</sup></strong>. Larger pressures are given in kilopascals (1 kPa = 1000 Pa) and megapascals (1 MPa = 10<sup>6</sup> Pa).") +
    fig("fig13-1-brick-pressure.png", 1, "The same brick, of weight 60 N, exerts a small pressure lying flat (large area) and a large pressure standing on its end (small area).",
        "Two panels. (a) A brick lying flat on the ground with a 60 newton downward arrow; many short blue arrows under it; area 0.020 square metres, pressure 3000 pascals; large area, small pressure. (b) The same brick standing on its end with a 60 newton arrow; a few longer blue arrows under it; area 0.0060 square metres, pressure 10 000 pascals; small area, large pressure.", 660) +
    worked(1, p("A fizzy drink produces a force of 25 N on the base of a bottle of area 0.005 m<sup>2</sup>. Calculate the pressure of the drink on the base."),
           p("p = F/A = 25 &divide; 0.005 = 5000 N/m<sup>2</sup> = <strong>5000 Pa</strong> (5.0 kPa).") +
           p("Check: a small area gives a pressure much larger than the force in newtons.", "color:#4A5568;")) +
    worked(2, p("The brick in Figure 13.1 has a weight of 60 N and measures 0.20 m &times; 0.10 m &times; 0.060 m. Calculate the pressure it exerts on the ground (a) lying on its largest face (b) standing on its smallest face."),
           p("(a) A = 0.20 &times; 0.10 = 0.020 m<sup>2</sup>; p = 60 &divide; 0.020 = <strong>3000 Pa</strong>.") +
           p("(b) A = 0.10 &times; 0.060 = 0.0060 m<sup>2</sup>; p = 60 &divide; 0.0060 = <strong>10 000 Pa</strong>.") +
           p("Check: the force is the same, so the smaller area gives the larger pressure.", "color:#4A5568;")) +
    worked(3, p("A hosepipe is connected to a tap with a water pressure of 20 N/cm<sup>2</sup>. The opening of the hosepipe has an area of 3.0 cm<sup>2</sup>. Calculate the force on the water leaving the end of the pipe."),
           p("F = pA = 20 &times; 3.0 = <strong>60 N</strong>.") +
           p("Here the pressure is in N/cm<sup>2</sup> and the area in cm<sup>2</sup>, so the cm<sup>2</sup> cancel and the answer is in newtons. In pascals the pressure is 20 &divide; 10<sup>&minus;4</sup> = 200 000 Pa, and 200 000 &times; 3.0 &times; 10<sup>&minus;4</sup> = 60 N, the same answer.", "color:#4A5568;")) +
    note("Take care", "If the area is in m<sup>2</sup>, the pressure is in N/m<sup>2</sup> (Pa). If the area is in cm<sup>2</sup>, the pressure is in N/cm<sup>2</sup>, which is <strong>not</strong> the pascal: 1 N/cm<sup>2</sup> = 10 000 Pa. Convert cm<sup>2</sup> to m<sup>2</sup> by dividing by 10 000."))

s2 = card(h2("2. Pressure in Everyday Life") +
    p("Since p = F/A, the pressure on a surface can be changed in two ways:") +
    ul(["<strong>To increase the pressure</strong>, increase the force or make the area smaller. A drawing pin has a very sharp point of tiny area, so a small push gives a pressure large enough to sink it into a board. Knives, saws, needles, nails and the studs on football boots all use a small area to give a large pressure.",
        "<strong>To decrease the pressure</strong>, decrease the force or make the area larger. Skis and snowshoes spread a person&rsquo;s weight over a large area, so the pressure is small and they do not sink into the snow. Wide tyres on tractors and diggers, wide straps on a heavy bag and foundations under a building work in the same way."]) +
    p("The digger on a building site uses both ideas. Its very large tyres give a large area, so even though the digger is heavy, the pressure on the ground is small and it does not sink into soft sand. Its bucket is moved by <strong>hydraulics</strong>: a liquid under high pressure pushes on a large piston, producing a very large force (F = pA).") +
    worked(4, p("An elephant of weight 50 000 N stands on four feet, each of area 0.10 m<sup>2</sup>. A woman of weight 600 N stands with all her weight on one shoe heel of area 1.0 cm<sup>2</sup>. Calculate the pressure each exerts on the ground and comment on your answers."),
           p("Elephant: A = 4 &times; 0.10 = 0.40 m<sup>2</sup>; p = 50 000 &divide; 0.40 = <strong>125 000 Pa</strong> (1.3 &times; 10<sup>5</sup> Pa).") +
           p("Woman: A = 1.0 cm<sup>2</sup> = 1.0 &times; 10<sup>&minus;4</sup> m<sup>2</sup>; p = 600 &divide; 1.0 &times; 10<sup>&minus;4</sup> = <strong>6 000 000 Pa</strong> (6.0 MPa).") +
           p("The woman&rsquo;s weight is much smaller, but the area of her heel is so small that her pressure is about 50 times the elephant&rsquo;s. This is why narrow heels can damage wooden floors.", "color:#4A5568;")) +
    note("Take care", "When you explain an example, use the physics: state whether the area is large or small and use p = F/A to say whether the pressure is small or large. &ldquo;The weight is spread out so it does not sink&rdquo; is true but does not show your understanding. Say instead: &ldquo;the skis have a large area, so for the same force (weight) the pressure on the snow is smaller.&rdquo;"))

s3 = card(h2("3. Pressure in Liquids") +
    p("Make three holes, one above the other, in the side of a tall bottle of water. The water jets out of every hole, sideways, so <strong>the pressure in a liquid acts in all directions</strong>. The jet from the lowest hole is the fastest (Figure 13.2), because the pressure is greatest there.") +
    fig("fig13-2-bottle-jets.png", 2, "Water jets from holes at different depths. The deeper the hole, the greater the pressure and the faster the jet.",
        "A tall container of water with the water surface near the top and three holes in its right-hand side at increasing depth, marked shallow (green), middle (orange) and deep (red). Each hole has a blue curved jet of water. Each jet is drawn for the same time after leaving the hole, and the deepest jet travels furthest. Text: the deepest hole has the fastest, longest jet: pressure increases with depth.", 640) +
    p("The pressure beneath the surface of a liquid is caused by the weight of the liquid above. So:") +
    ul(["<strong>The pressure increases with depth.</strong> The deeper you go, the greater the height (and weight) of the liquid above you. Divers feel the increase in pressure on their ears, and must equalise the pressure inside and outside their bodies to avoid injury.",
        "<strong>The pressure increases with the density of the liquid.</strong> At the same depth, a denser liquid has more weight above each square metre. Sea water is denser than fresh water, so a diver at a given depth feels a slightly greater pressure in the sea than in a lake.",
        "At a given depth, the pressure is the same in all directions and does not depend on the shape or width of the container."]) +
    p("This is why dams are built much thicker at the bottom than at the top, and why water tanks are placed high up (on hills or tall towers): the greater the height of water above a tap, the greater the pressure at the tap.") +
    note("Take care", "The pressure in a liquid depends on the <strong>depth</strong> below the surface, not on the total volume of liquid. A narrow tube of water 10 m deep exerts the same pressure at its base as a wide lake 10 m deep."))

s4 = card(h2("4. Calculating Pressure in a Liquid (Supplement)") +
    p("The change in pressure &Delta;p when you move down a depth &Delta;h in a liquid of density &rho; depends on the weight of the liquid above, so the gravitational field strength g is also a factor:") +
    formula("change in pressure = density &times; gravitational field strength &times; change in depth &nbsp;&nbsp;&nbsp; &Delta;p = &rho;g&Delta;h",
            "&Delta;p in Pa, &rho; in kg/m<sup>3</sup>, g in N/kg (9.8 N/kg on Earth), &Delta;h in m") +
    p("A graph of the pressure due to a liquid against depth is a straight line through the origin, because &Delta;p is proportional to &Delta;h. A denser liquid gives a steeper line (Figure 13.3).") +
    fig("fig13-3-pressure-depth-graph.png", 3, "Pressure due to the liquid against depth for water and oil. Both are straight lines through the origin; the denser liquid gives the steeper line.",
        "A graph of pressure due to the liquid in kilopascals (0 to 100) against depth in metres (0 to 10). A blue straight line through the origin for water, density 1000 kilograms per cubic metre, reaches 98 kilopascals at 10 metres, with a marked point at 5 metres and 49 kilopascals. A shallower orange line for oil, density 800 kilograms per cubic metre, reaches about 78 kilopascals at 10 metres.", 640) +
    worked(5, p("A diver swims 12 m below the surface of the sea. The density of sea water is 1030 kg/m<sup>3</sup> and atmospheric pressure is 1.0 &times; 10<sup>5</sup> Pa. Calculate (a) the pressure due to the water at this depth (b) the total pressure on the diver."),
           p("(a) &Delta;p = &rho;g&Delta;h = 1030 &times; 9.8 &times; 12 = 121 128 Pa &asymp; <strong>1.2 &times; 10<sup>5</sup> Pa</strong>.") +
           p("(b) Total pressure = atmospheric pressure + pressure due to the water = 1.0 &times; 10<sup>5</sup> + 1.21 &times; 10<sup>5</sup> &asymp; <strong>2.2 &times; 10<sup>5</sup> Pa</strong>.") +
           p("Check: every 10 m of water adds roughly one atmosphere (about 10<sup>5</sup> Pa), so at 12 m the total pressure is a little over twice atmospheric pressure.", "color:#4A5568;")) +
    worked(6, p("A submarine is at a depth of 1000 m in sea water of density 1030 kg/m<sup>3</sup>. Calculate the total pressure on its hull. (Atmospheric pressure = 1.0 &times; 10<sup>5</sup> Pa.)"),
           p("Pressure due to the water: &Delta;p = 1030 &times; 9.8 &times; 1000 = 1.0094 &times; 10<sup>7</sup> Pa.") +
           p("Total pressure = 1.0094 &times; 10<sup>7</sup> + 1.0 &times; 10<sup>5</sup> = 1.0194 &times; 10<sup>7</sup> Pa &asymp; <strong>1.0 &times; 10<sup>7</sup> Pa</strong> (about 10 MPa).") +
           p("Check: at this depth atmospheric pressure adds only about 1%; the hull must withstand about 100 times atmospheric pressure.", "color:#4A5568;")) +
    worked(7, p("Two points in a water tank are 2.5 m apart vertically. The density of water is 1000 kg/m<sup>3</sup>. Calculate the difference in pressure between them."),
           p("&Delta;p = &rho;g&Delta;h = 1000 &times; 9.8 &times; 2.5 = <strong>24 500 Pa</strong> (2.5 &times; 10<sup>4</sup> Pa).") +
           p("Check: the lower point has the greater pressure; the equation gives the change, so you do not need the depth of either point.", "color:#4A5568;")) +
    note("Take care", "&rho;g&Delta;h gives the pressure due to the liquid only. If a question asks for the <strong>total</strong> pressure at a depth below an open surface, add atmospheric pressure (about 1.0 &times; 10<sup>5</sup> Pa at sea level)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Pressure and force are the same thing: a heavier object always exerts a greater pressure.&rdquo;",
     "Pressure is force <strong>per unit area</strong>. A 600 N person on a narrow heel exerts a far greater pressure than a 50&nbsp;000 N elephant on its wide feet, because the area matters as much as the force."),
    ("&ldquo;The pressure at the bottom of a lake is larger than at the bottom of a narrow tube because the lake holds much more water.&rdquo;",
     "The pressure in a liquid depends only on the <strong>depth</strong> and the <strong>density</strong> of the liquid (&Delta;p = &rho;g&Delta;h), not on the amount of liquid or the shape of the container.")])

apps = applications([
    ("Snowshoes and skis", "A large area spreads the person&rsquo;s weight, so the pressure on the snow is small and they do not sink in."),
    ("Cutting tools and needles", "Sharp blades, saws, needles and syringes have a tiny area at the tip, so a modest force produces a very large pressure that cuts or pierces."),
    ("Dams and water towers", "Dams are thickest at the base, where the water pressure is greatest; water towers stand high so that the depth of water gives a large pressure at the taps."),
    ("Diving and submarines", "Divers equalise the pressure in their ears as they descend, and submarine hulls are built to withstand millions of pascals at depth.")])

summ = summary([
    "Pressure is force per unit area: <strong>p = F/A</strong>; the unit is the pascal, 1 Pa = 1 N/m<sup>2</sup>.",
    "For the same force, a smaller area gives a larger pressure (pins, knives, needles) and a larger area gives a smaller pressure (skis, wide tyres, snowshoes).",
    "Pressure in a liquid acts in all directions and increases with depth and with the density of the liquid.",
    "The pressure in a liquid does not depend on the shape of the container or the amount of liquid, only on depth and density.",
    "(Supplement) The change in pressure in a liquid is <strong>&Delta;p = &rho;g&Delta;h</strong>; for the total pressure below an open surface, add atmospheric pressure."])

terms = key_terms(1, [
    ["Scalar / vector", "A scalar has magnitude only (e.g. speed, mass, energy); a vector has magnitude and direction (e.g. velocity, force, acceleration)."],
    ["Resultant", "The single vector that has the same effect as two or more vectors acting together."],
    ["Speed / velocity", "Speed is distance travelled per unit time, v = s/t; velocity is speed in a given direction."],
    ["Acceleration", "The change in velocity per unit time, a = &Delta;v/&Delta;t, in m/s<sup>2</sup>."],
    ["Mass", "A measure of the quantity of matter in an object at rest relative to the observer, in kg."],
    ["Weight", "A gravitational force on an object that has mass, W = mg, in N."],
    ["Gravitational field strength", "The force per unit mass, g = W/m; 9.8 N/kg near the Earth&rsquo;s surface."],
    ["Density", "Mass per unit volume, &rho; = m/V, in kg/m<sup>3</sup> or g/cm<sup>3</sup>."],
    ["Resultant force", "The single force that has the same effect as all the forces on an object; F = ma."],
    ["Limit of proportionality", "The point beyond which the extension of a spring is no longer proportional to the load."],
    ["Moment", "The turning effect of a force: force &times; perpendicular distance from the pivot, in N m."],
    ["Equilibrium", "No resultant force and no resultant moment on an object."],
    ["Centre of gravity", "The point through which the weight of an object appears to act."],
    ["Momentum", "Mass &times; velocity, p = mv, in kg m/s (Supplement)."],
    ["Impulse", "Force &times; time, F&Delta;t = &Delta;(mv), in N s (Supplement)."],
    ["Conservation of energy", "Energy cannot be created or destroyed; it is only transferred between stores."],
    ["Work done", "The energy transferred when a force moves an object, W = Fd = &Delta;E, in J."],
    ["Efficiency", "Useful energy (or power) output &divide; total energy (or power) input (&times; 100%)."],
    ["Renewable resource", "An energy resource that is replaced naturally and will not run out (e.g. wind, solar, hydroelectric)."],
    ["Power", "Work done or energy transferred per unit time, P = W/t = &Delta;E/t, in W."],
    ["Pressure", "Force per unit area, p = F/A, in Pa (N/m<sup>2</sup>)."]])

prac = practice([
    (p("(a) Define pressure. &nbsp;(b) State the unit of pressure and give it in terms of newtons and metres."),
     "(a) The force per unit area. &nbsp;(b) pascal (Pa); 1 Pa = 1 N/m<sup>2</sup>"),
    (p("Explain, in terms of pressure, why (a) a drawing pin has a sharp point (b) a tractor working in a muddy field has very wide tyres."),
     "(a) The point has a very small area, so for the force from the thumb the pressure (p = F/A) is very large and the pin pierces the board. &nbsp;(b) The wide tyres have a large area, so for the weight of the tractor the pressure on the ground is small and it does not sink into the mud."),
    (p("A box of weight 240 N rests on a floor. Its base measures 0.40 m by 0.30 m. Calculate the pressure it exerts on the floor."),
     "A = 0.40 &times; 0.30 = 0.12 m<sup>2</sup>; p = 240 &divide; 0.12 = 2000 Pa (2.0 kPa)"),
    (p("Two identical tanks are filled to the same depth, one with fresh water and one with sea water.") +
     p("(a) State which tank has the greater pressure at its base and explain why. &nbsp;(b) Describe how the pressure at the base of the fresh-water tank changes if the depth of water is doubled."),
     "(a) The sea-water tank: sea water is denser, so at the same depth there is a greater weight of liquid above each unit area. &nbsp;(b) The pressure due to the water doubles, because the pressure increases with depth (it is proportional to the depth)."),
    (p("A swimming pool is 2.0 m deep. The density of water is 1000 kg/m<sup>3</sup> and atmospheric pressure is 1.0 &times; 10<sup>5</sup> Pa.") +
     p("(a) Calculate the pressure due to the water at the bottom of the pool. &nbsp;(b) Calculate the total pressure at the bottom of the pool. &nbsp;(c) A drain cover at the bottom has an area of 0.050 m<sup>2</sup>. Calculate the force on it due to the water alone."),
     "(a) &Delta;p = &rho;g&Delta;h = 1000 &times; 9.8 &times; 2.0 = 19 600 Pa (2.0 &times; 10<sup>4</sup> Pa) &nbsp;(b) 1.0 &times; 10<sup>5</sup> + 19 600 = 119 600 Pa &asymp; 1.2 &times; 10<sup>5</sup> Pa &nbsp;(c) F = pA = 19 600 &times; 0.050 = 980 N")])

book = bookrefs([dict(section="Topic 1.8 <em>Pressure</em>: pressure, everyday examples and pressure in liquids", pages="78&ndash;84")])
res = resources(book, "1.8", "18")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 1 Quiz, then Lesson 14: States of Matter",
                     "This completes Topic 1. Test yourself with the Topic 1 Quiz, then begin Topic 2, Thermal Physics, where you will compare the properties of solids, liquids and gases and the changes of state between them.")]
HTML = lesson(N, "Pressure", "Topic 1: Motion, Forces and Energy &middot; Lesson 13", parts)
