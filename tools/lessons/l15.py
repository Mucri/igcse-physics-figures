import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 15
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 15.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.1.2", name="Particle model", page="19",
    core=[("Describe the particle structure of solids, liquids and gases in terms of the arrangement, separation and motion of the particles and represent these states using simple particle diagrams", ""),
          ("Describe the relationship between the motion of particles and temperature, including the idea that there is a lowest possible temperature (&minus;273&deg;C), known as absolute zero, where the particles have least kinetic energy", ""),
          ("Describe the pressure and the changes in pressure of a gas in terms of the motion of its particles and their collisions with a surface", ""),
          ("Know that the random motion of microscopic particles in a suspension is evidence for the kinetic particle model of matter", ""),
          ("Describe and explain this motion (sometimes known as Brownian motion) in terms of random collisions between the microscopic particles in a suspension and the particles of the gas or liquid", "")],
    ext=[("Know that the forces and distances between particles (atoms, molecules, ions and electrons) and the motion of the particles affects the properties of solids, liquids and gases", ""),
         ("Describe the pressure and the changes in pressure of a gas in terms of the forces exerted by particles colliding with surfaces, creating a force per unit area", ""),
         ("Know that microscopic particles may be moved by collisions with light fast-moving molecules and correctly use the terms atoms or molecules as distinct from microscopic particles", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 8, 9, 13 and 14 you need:") +
    ul(["the properties of solids, liquids and gases and the names of the changes of state (Lesson 14)",
        "kinetic energy: a moving object has energy in its kinetic store, and faster means more kinetic energy (Lesson 9)",
        "pressure = force &divide; area, p = F/A, in pascals (Lesson 13)",
        "momentum p = mv (Lesson 8, for the Supplement part of Section 4)"]))

intro = card(h2("Introduction") +
    p("Drop an ice cube into a glass and it may crack the glass; pour water into the same glass and it splashes and flows back together. Ice and water are made of exactly the same water molecules, so why do they behave so differently?") +
    p("Scientists explain the properties of matter with the <strong>kinetic particle model</strong>. All matter is made of incredibly small particles (atoms or molecules) that are always moving (&ldquo;kinetic&rdquo; means to do with motion). The properties of a material depend on how the particles are <strong>arranged</strong>, how far apart they are (their <strong>separation</strong>), how they <strong>move</strong>, and the <strong>forces</strong> between them.") +
    p("In this lesson you will draw particle diagrams for the three states, link particle motion to temperature and absolute zero, explain gas pressure, and meet the key evidence that particles exist: <strong>Brownian motion</strong>."))

s1 = card(h2("1. Particles in Solids, Liquids and Gases") +
    p("Figure 15.1 shows simple <strong>particle diagrams</strong> for the three states. Each circle stands for one particle. The diagrams are highly simplified (real arrangements are three-dimensional and more complicated), but they show the key ideas: a regular pattern in a solid and large spaces between the particles of a gas.") +
    fig("fig15-1-particle-diagrams.png", 1, "Particle diagrams. Solid: regular pattern, touching, vibrating. Liquid: irregular, touching, moving past each other. Gas: irregular, far apart, moving quickly and randomly.",
        "Three boxes. Solid: thirty blue circles in neat touching rows and columns, with small red curved marks beside two of them showing vibration; labels regular pattern, touching; vibrate about fixed positions. Liquid: about twenty circles touching each other in an irregular jumble in the bottom of the box; labels irregular, touching; move past each other. Gas: seven circles spread far apart across the box, each with an orange arrow pointing in a different direction; labels irregular, far apart; move fast, randomly.", 720) +
    table(["", "Solid", "Liquid", "Gas"], [
        ["Arrangement", "regular pattern (a lattice)", "irregular", "irregular, random"],
        ["Separation", "very close together, touching", "close together, touching", "far apart (about 10 particle diameters on average)"],
        ["Motion", "vibrate about fixed positions", "move around and slide past each other", "move quickly in random directions"]]) +
    p("This model explains the properties from Lesson 14:") +
    ul(["A <strong>solid</strong> keeps its shape because each particle is held in its fixed position by its neighbours. The particles vibrate more as the temperature rises, but they cannot move away from their positions, so a solid does not flow.",
        "A <strong>liquid</strong> flows and takes the shape of its container because its particles can move past one another. It is hard to compress because the particles are already touching.",
        "A <strong>gas</strong> fills its container because its particles move quickly in all directions until they hit a wall. It is easy to compress because there is plenty of empty space between the particles. Its density is low because the particles are so far apart."]) +
    h3("Forces between particles (Supplement)") +
    p("The properties of each state depend on the <strong>forces and distances</strong> between the particles (atoms, molecules, ions and electrons) as well as on their <strong>motion</strong>:") +
    ul(["In a <strong>solid</strong>, strong attractive forces hold the particles in fixed positions. If you try to squash a solid, the particles are pushed slightly closer and the forces between them become <strong>repulsive</strong>, pushing back and keeping them the same distance apart: this is why solids are so hard to compress.",
        "In a <strong>liquid</strong>, the particles are just as close, so liquids are hard to compress for the same reason, but the attractive forces are weaker than in a solid, so the particles are not locked into fixed positions and can move past each other.",
        "In a <strong>gas</strong>, the particles are far apart and the forces between them are almost zero (very weak), so they do not attract each other and move freely. They can be squashed closer together without any repulsive forces preventing it."]) +
    worked(1, p("Use the particle model to explain why (a) a gas is easy to compress (b) a liquid can be poured but a solid cannot."),
           p("(a) The particles of a gas are <strong>far apart</strong> with large spaces between them, so they can be pushed closer together and the volume decreases.") +
           p("(b) The particles of a liquid are not held in fixed positions and can <strong>slide past each other</strong>, so the liquid flows. The particles of a solid are held in fixed positions (they only vibrate), so the solid cannot flow.") +
           p("Check: every explanation uses arrangement, separation or motion of the particles.", "color:#4A5568;")) +
    note("Take care", "In a particle diagram of a liquid, the particles must <strong>touch</strong> (as in a solid) but be <strong>irregular</strong>. Drawing liquid particles widely spaced is a common mistake: it would make liquids easy to compress."))

s2 = card(h2("2. Particle Motion and Temperature") +
    p("When a substance is heated, its particles gain kinetic energy and move faster. In a solid they vibrate faster about their positions; in a liquid or gas they travel faster. The relationship works both ways: <strong>the higher the temperature, the faster the particles move</strong>, and the faster the particles move, the higher the temperature.") +
    p("In a gas, not every particle moves at the same speed. At any temperature some move faster than average and some more slowly: there is a <strong>range of speeds</strong>. The temperature is linked to the <strong>average (mean) kinetic energy</strong> of the particles: the hotter the gas, the higher the mean speed. The particles move in every possible direction, with no special direction, so their motion is <strong>random</strong>.") +
    h3("Cooling and absolute zero") +
    ul(["As a <strong>gas</strong> cools, its particles slow down. Eventually they move slowly enough and come close enough for attractive forces to hold them together: the gas condenses into a <strong>liquid</strong>.",
        "As a <strong>liquid</strong> cools, its particles slow down further until they lose enough energy to be held in a fixed structure: the liquid freezes into a <strong>solid</strong>.",
        "As a <strong>solid</strong> cools, its particles vibrate less and less."]) +
    p("If the cooling could continue, the particles would eventually have the <strong>least possible kinetic energy</strong>. Nothing can be colder than this. This lowest possible temperature is called <strong>absolute zero</strong>, and it is <strong>&minus;273 &deg;C</strong>. In Lesson 16 you will see that it is the zero of the kelvin scale of temperature.") +
    worked(2, p("Steam at 120 &deg;C is cooled until it becomes ice at &minus;10 &deg;C. Describe how the motion and arrangement of the water molecules change."),
           p("<strong>Steam (gas)</strong>: molecules far apart, moving fast and randomly. As it cools they slow down.") +
           p("At 100 &deg;C the gas <strong>condenses</strong>: the molecules come close together (touching) but are still irregular and moving past each other in the liquid.") +
           p("At 0 &deg;C the liquid <strong>freezes</strong>: the molecules become fixed in a regular pattern, and they then just <strong>vibrate</strong>, less and less as the ice cools to &minus;10 &deg;C.") +
           p("Check: the molecules themselves never change; only their arrangement, separation and motion do.", "color:#4A5568;")) +
    note("Take care", "At absolute zero the particles have the <strong>least</strong> kinetic energy possible, so we say the particles have &ldquo;least kinetic energy&rdquo;. Do not write that temperature measures the speed of one particle: it depends on the <strong>average</strong> kinetic energy of all of them."))

s3 = card(h2("3. Gas Pressure") +
    p("When you blow up a balloon, the air inside pushes the rubber outwards. How can tiny, invisible particles exert a force?") +
    p("The particles of a gas move very fast: air molecules travel at about <strong>500 m/s</strong> at room temperature, and one cubic metre of air contains about <strong>2.5 &times; 10<sup>25</sup></strong> molecules. In a container, they constantly <strong>collide with the walls</strong> and bounce off. Each collision exerts a tiny force on the wall. Billions of collisions every second, spread over the walls, add up to a steady force: this is the <strong>gas pressure</strong> (Figure 15.2).") +
    fig("fig15-2-gas-pressure.png", 2, "Gas pressure. Each particle that hits a wall and bounces off exerts a force on it; the total force on the wall divided by its area is the pressure.",
        "A closed rectangular container holding blue gas particles, each with a short orange arrow in a random direction. One red particle at the right-hand wall has a red arrow coming in towards the wall and another going away from it after bouncing. A green arrow outside the wall points outwards, labelled force on the wall at each collision. Text: pressure = total force divided by area of the wall.", 680) +
    p("Anything that makes the collisions with the walls <strong>more frequent</strong> or <strong>harder</strong> increases the pressure:") +
    ul(["<strong>Adding more gas</strong> (pumping up a tyre or blowing into a balloon): more particles, so more collisions with the walls every second, so a larger pressure.",
        "<strong>Heating the gas</strong>: the particles move faster, so they hit the walls more often <strong>and</strong> with more force. This is how a hot-air balloon is inflated, and why tyre pressure rises on a hot day.",
        "<strong>Squashing the gas into a smaller volume</strong>: the particles have less distance to travel between the walls, so they hit the walls more often (Lesson 16)."]) +
    h3("Force per unit area (Supplement)") +
    p("Each particle that bounces off a wall changes its momentum, so the wall exerts a force on the particle and the particle exerts an equal and opposite force on the wall. The <strong>total force</strong> from all the collisions acts over the area of the wall, and the gas pressure is the <strong>force per unit area</strong>:") +
    formula("pressure = force &divide; area &nbsp;&nbsp;&nbsp; p = F/A", "p in pascals (Pa), F in newtons (N), A in m<sup>2</sup>. 1 Pa = 1 N/m<sup>2</sup>.") +
    worked(3, p("The gas in a cylinder exerts a total force of 2000 N on a wall of area 0.020 m<sup>2</sup>. (a) Calculate the gas pressure. (b) The gas is heated at constant volume. Explain, in terms of particles, why the pressure increases."),
           p("(a) p = F &divide; A = 2000 &divide; 0.020 = 100 000 Pa = <strong>1.0 &times; 10<sup>5</sup> Pa</strong> (about atmospheric pressure).") +
           p("(b) The particles move faster, so they collide with the walls <strong>more often</strong> and each collision exerts a <strong>larger force</strong>. The total force on the wall increases while the area stays the same, so the force per unit area (the pressure) increases.") +
           p("Check: 1.0 &times; 10<sup>5</sup> Pa &times; 0.020 m<sup>2</sup> = 2000 N.", "color:#4A5568;")) +
    note("Take care", "Gas pressure is caused by particles colliding with the <strong>walls</strong> of the container, not by particles colliding with each other. Say &ldquo;more collisions <strong>per second</strong>&rdquo; (a higher rate), not just &ldquo;more collisions&rdquo;."))

s4 = card(h2("4. Brownian Motion: Evidence for Particles") +
    p("Molecules are far too small to see, so how do we know they exist? In 1827 the botanist <strong>Robert Brown</strong> looked through a microscope at tiny particles from pollen grains floating in water. He saw them moving about in a jerky, random way, even though the water was still. He could not explain it, but he recorded it carefully, and this random motion became known as <strong>Brownian motion</strong>.") +
    p("The explanation came much later, once the particle model was developed: the pollen particles are being hit by the rapidly moving, but far smaller, <strong>water molecules</strong>. At any instant, more molecules hit one side of a pollen particle than the other, so it is knocked one way, then another, at random.") +
    h3("The smoke cell") +
    p("You can see the same effect in air with a <strong>smoke cell</strong>. Smoke from a piece of cardboard that has been lit and blown out is trapped in a small glass cell, which is lit from the side and viewed through a microscope. The smoke particles show up as tiny bright specks that move in a <strong>jerky, zig-zag, random</strong> way (Figure 15.3). The air molecules that hit them cannot be seen at all.") +
    fig("fig15-3-brownian-motion.png", 3, "Brownian motion. The path of one smoke particle seen through a microscope: a series of short straight moves in random directions, caused by uneven collisions with air molecules.",
        "A circular microscope field of view containing an orange zig-zag path made of about forty short straight segments in random directions, from a green start dot near the bottom to a red end dot near the top. Text beside it: jerky, zig-zag, random path: the particle is hit unevenly by fast-moving air molecules that are too small to see.", 680) +
    p("Brownian motion is evidence for the <strong>kinetic particle model</strong>: it shows that the gas or liquid is made of particles too small to see that are <strong>moving quickly and randomly</strong>. If the water or air is warmed, its molecules move faster, so the microscopic particles are knocked about more vigorously.") +
    h3("Microscopic particles and molecules (Supplement)") +
    p("Use the words carefully. Pollen, smoke and carbon particles are <strong>microscopic particles</strong>: too small to see with the naked eye but visible under a microscope. <strong>Atoms and molecules</strong> are much smaller and cannot be seen even with a powerful optical microscope, so they should not be called microscopic particles.") +
    p("How can a light air molecule move a smoke particle thousands of times more massive? A small object moving very fast can have a momentum similar to that of a larger object moving slowly. The air molecules are <strong>light but fast-moving</strong>, so each collision gives the smoke particle a small push; the uneven pushes from huge numbers of collisions move it slowly and randomly.") +
    worked(4, p("An air molecule of mass 4.8 &times; 10<sup>&minus;26</sup> kg moves at 500 m/s. (a) Calculate its momentum. (b) A smoke particle has a mass of 5.0 &times; 10<sup>&minus;16</sup> kg. Calculate the speed at which the smoke particle would have the same momentum, and comment on your answer."),
           p("(a) p = mv = 4.8 &times; 10<sup>&minus;26</sup> &times; 500 = <strong>2.4 &times; 10<sup>&minus;23</sup> kg m/s</strong>.") +
           p("(b) v = p &divide; m = 2.4 &times; 10<sup>&minus;23</sup> &divide; 5.0 &times; 10<sup>&minus;16</sup> = <strong>4.8 &times; 10<sup>&minus;8</sup> m/s</strong>.") +
           p("The smoke particle is about 10<sup>10</sup> times more massive, so one collision can only change its velocity very slightly. Its visible movement comes from the combined effect of huge numbers of uneven collisions from fast-moving molecules.") +
           p("Check: 5.0 &times; 10<sup>&minus;16</sup> &times; 4.8 &times; 10<sup>&minus;8</sup> = 2.4 &times; 10<sup>&minus;23</sup> kg m/s.", "color:#4A5568;")) +
    note("Take care", "In Brownian motion you see the <strong>smoke or pollen particles</strong> moving, not the air or water molecules. Explain the motion as &ldquo;random collisions with fast-moving air (or water) molecules&rdquo;."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The particles in a solid are completely still.&rdquo;",
     "The particles in a solid <strong>vibrate</strong> about fixed positions, more strongly as the temperature rises. They would have the least possible kinetic energy only at absolute zero, &minus;273 &deg;C."),
    ("&ldquo;In Brownian motion we can see the air molecules moving.&rdquo;",
     "Air molecules are far too small to be seen, even with a microscope. We see the much larger <strong>smoke particles</strong> being knocked about at random by collisions with the invisible, fast-moving air molecules.")])

apps = applications([
    ("Tyre pressure", "Drivers check tyre pressure when the tyres are cold: after a long drive the air inside is hotter, its molecules move faster and hit the walls harder and more often, so the pressure reading is higher."),
    ("Hot-air balloons", "Heating the air inside the envelope makes its particles move faster; the balloon expands and the warmer, less dense air inside makes it rise."),
    ("Aerosol warnings", "Spray cans warn &ldquo;do not heat&rdquo;: heating the gas inside increases the speed of its particles and so the pressure, which could burst the can."),
    ("Cryogenics", "Scientists cool materials to within a fraction of a degree of absolute zero to study superconductors and to run quantum computers, where particle motion is almost at its minimum.")])

summ = summary([
    "Solids: particles in a regular pattern, touching, vibrating about fixed positions. Liquids: irregular, touching, moving past each other. Gases: irregular, far apart, moving quickly and randomly.",
    "Supplement: the forces and distances between particles and their motion decide the properties of each state; strong forces in solids, weaker in liquids, almost none in gases.",
    "The higher the temperature, the faster the particles move (the greater their average kinetic energy). At absolute zero, &minus;273 &deg;C, the particles have the least kinetic energy.",
    "Gas pressure is caused by gas particles colliding with the walls of the container. More collisions per second, or harder collisions, mean a higher pressure.",
    "Supplement: the collisions exert forces on the walls; pressure is the force per unit area, p = F/A.",
    "Brownian motion, the random jerky motion of microscopic particles (smoke, pollen) in a gas or liquid, is evidence for the kinetic particle model. It is caused by random collisions with the fast-moving particles of the gas or liquid; Supplement: light, fast-moving molecules can move much more massive microscopic particles."])

prac = practice([
    (p("Describe the arrangement, separation and motion of the particles in a liquid."),
     "Arrangement: irregular (no pattern). Separation: close together, touching. Motion: the particles move around and slide past one another."),
    (p("(a) Describe what happens to the motion of the particles of a gas when the gas is cooled. &nbsp;(b) State the temperature called absolute zero, and describe the particles at this temperature."),
     "(a) The particles slow down (their average kinetic energy decreases). &nbsp;(b) &minus;273 &deg;C; the particles have the least possible kinetic energy."),
    (p("A student looks at a smoke cell through a microscope and sees bright specks of smoke.") +
     p("(a) Describe the motion of the specks. &nbsp;(b) Explain what causes this motion. &nbsp;(c) Suggest what would happen to the motion if the air in the cell were warmer."),
     "(a) Jerky, zig-zag, random movement. &nbsp;(b) The smoke particles are hit by fast-moving air molecules (too small to see) in random directions; unequal numbers of collisions on different sides push them first one way, then another. &nbsp;(c) The air molecules move faster, so the specks move more rapidly / more vigorously."),
    (p("The air in a car tyre has a pressure of 2.4 &times; 10<sup>5</sup> Pa. A circular patch of the tyre wall has an area of 0.0050 m<sup>2</sup>.") +
     p("(a) Calculate the force the air exerts on this patch. &nbsp;(b) More air is pumped into the tyre. Explain, in terms of particles, why the pressure increases."),
     "(a) F = pA = 2.4 &times; 10<sup>5</sup> &times; 0.0050 = 1200 N (1.2 kN) &nbsp;(b) There are more air particles in the tyre, so more collisions with the walls per second, so a larger total force on the walls and a larger force per unit area (pressure)."),
    (p("A pollen grain in water moves about randomly when viewed through a microscope. A water molecule has a mass of 3.0 &times; 10<sup>&minus;26</sup> kg and moves at 640 m/s.") +
     p("(a) Calculate the momentum of the water molecule. &nbsp;(b) A student says the pollen grain is &ldquo;a molecule that we can see under the microscope&rdquo;. Explain why this is wrong. &nbsp;(c) Explain how molecules much lighter than the pollen grain can make it move."),
     "(a) p = mv = 3.0 &times; 10<sup>&minus;26</sup> &times; 640 = 1.9 &times; 10<sup>&minus;23</sup> kg m/s &nbsp;(b) The pollen grain is a microscopic particle; molecules (and atoms) are far smaller and cannot be seen even with a microscope. &nbsp;(c) The water molecules are light but move very fast, so each has some momentum and gives the grain a small push when it collides; huge numbers of random, uneven collisions from different sides move the grain in a random, jerky way.")])

book = bookrefs([dict(section="Topic 2.1 <em>Kinetic particle model of matter</em>, 2.1.2 Particle model: particle structure, temperature and particle motion, gas pressure, Brownian motion", pages="86&ndash;99")])
res = resources(book, "2.1.2", "19")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 16: Gases and the Absolute Scale of Temperature",
                     "You will explain how the pressure of a gas changes with temperature and volume, convert between degrees Celsius and kelvin, and (Extended) use pV = constant.")]
HTML = lesson(N, "Particle Model", "Topic 2: Thermal Physics &middot; Lesson 15", parts)
