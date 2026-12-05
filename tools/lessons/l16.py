import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 16
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 16.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.1.3", name="Gases and the absolute scale of temperature", page="20",
    core=[("Describe qualitatively, in terms of particles, the effect on the pressure of a fixed mass of gas of: (a) a change of temperature at constant volume (b) a change of volume at constant temperature", ""),
          ("Convert temperatures between kelvin and degrees Celsius; recall and use the equation T (in K) = &theta; (in &deg;C) + 273", "")],
    ext=[("Recall and use the equation pV = constant for a fixed mass of gas at constant temperature, including a graphical representation of this relationship", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 13 and 15 you need:") +
    ul(["gas pressure is caused by gas particles colliding with the walls of their container (Lesson 15)",
        "the higher the temperature, the faster the particles move; absolute zero is &minus;273 &deg;C (Lesson 15)",
        "pressure = force &divide; area, measured in pascals (Pa) or kilopascals (kPa) (Lesson 13)"]))

intro = card(h2("Introduction") +
    p("Put a blown-up balloon into liquid nitrogen at &minus;196 &deg;C and it shrivels up; lift it out and, as it warms back to room temperature, it slowly inflates to its original size. Pump up a bicycle tyre and it gets harder; leave a sealed can in the hot sun and the pressure inside can rise until the can bursts.") +
    p("All of these are explained by the motion of gas particles. In this lesson you will describe how the pressure of a <strong>fixed mass of gas</strong> changes when its temperature or its volume changes, and meet the <strong>kelvin scale</strong> of temperature, which starts at absolute zero. Extended candidates will use the equation <strong>pV = constant</strong> and its graphs."))

s1 = card(h2("1. Changing the Temperature at Constant Volume") +
    p("Imagine a fixed mass of gas trapped in a rigid container, so its volume cannot change. When the gas is heated, its particles gain kinetic energy and move <strong>faster</strong>. As a result:") +
    ul(["they hit the walls of the container <strong>more often</strong> (more collisions per second), and",
        "each collision is <strong>harder</strong>, exerting a larger force on the wall."]) +
    p("Both effects increase the total force on the walls, so the <strong>pressure increases</strong>. Cooling the gas has the opposite effect: the particles slow down, collide less often and less hard, and the pressure decreases.") +
    p("Figure 16.1 shows the results of an experiment in which a fixed mass of air at constant volume was heated from 0 &deg;C to 100 &deg;C. The pressure increases steadily with temperature (a straight-line graph). If the line is <strong>extrapolated</strong> (extended) backwards, it reaches zero pressure at about <strong>&minus;273 &deg;C</strong>: the temperature at which the particles would have the least kinetic energy and would no longer push on the walls. This is absolute zero.") +
    fig("fig16-1-pressure-temperature.png", 1, "Pressure against temperature for a fixed mass of gas at constant volume. The measured points lie on a straight line which, extended backwards, reaches zero pressure at &minus;273 &deg;C.",
        "A graph of pressure in kilopascals (0 to 160) against temperature in degrees Celsius (minus 300 to 120). Red measured points from 0 to 100 degrees Celsius lie on a straight blue line rising from 100 kPa at 0 degrees to about 137 kPa at 100 degrees. A dashed blue line extends the straight line backwards to an orange dot at zero pressure at minus 273 degrees Celsius, labelled absolute zero.", 700) +
    p("The same idea explains the balloon in liquid nitrogen. Inside a flexible balloon, cooling the air makes its particles slow down and hit the rubber less often and less hard, so the air takes up a much smaller volume. As it warms, the particles speed up again and push the rubber back out.") +
    worked(1, p("A sealed aerosol can is left in a hot car. Describe and explain, in terms of particles, what happens to the pressure of the gas in the can."),
           p("The temperature of the gas rises, so its particles move <strong>faster</strong>.") +
           p("They collide with the walls of the can <strong>more often</strong> and with <strong>greater force</strong>, so the total force on the walls increases.") +
           p("The volume of the can is fixed, so the pressure <strong>increases</strong>. If it rises too far, the can may burst: this is why aerosol cans carry the warning &ldquo;do not expose to high temperatures&rdquo;.") +
           p("Check: a full answer mentions both the faster particles and the more frequent, harder collisions with the walls.", "color:#4A5568;")) +
    note("Take care", "Heating a gas does not make its particles bigger, and it does not create more particles. The number of particles stays the same (a fixed mass); they simply move faster."))

s2 = card(h2("2. Changing the Volume at Constant Temperature") +
    p("Now keep the temperature constant and change the volume. If the volume of a fixed mass of gas is <strong>decreased</strong>, the same number of particles is squeezed into a smaller space. They move at the same average speed (the temperature has not changed), but they have <strong>less distance to travel</strong> between the walls, so they hit the walls <strong>more often</strong>. More collisions per second on each part of the wall means a larger force on it, so the <strong>pressure increases</strong>.") +
    p("If the volume is <strong>increased</strong>, the particles hit the walls less often and the pressure decreases.") +
    p("You can feel this with a plastic syringe. Pull the plunger right out, seal the nozzle with your finger and push the plunger in: it gets harder and harder to push as the trapped air is compressed, because its pressure is increasing. Let go and the plunger springs back out. Push the plunger in <strong>slowly</strong>, so that the gas stays at the same temperature as the surroundings.") +
    p("The left-hand graph in Figure 16.2 shows typical results: as the volume decreases, the pressure increases, and the graph is a curve. Describe a graph by stating the <strong>relationship</strong> between the variables, for example &ldquo;as the volume decreases, the pressure increases; halving the volume doubles the pressure&rdquo;, not just &ldquo;the line curves down&rdquo;.") +
    worked(2, p("A diver breathes out a bubble of air deep under the sea. The bubble rises towards the surface, where the water pressure on it is lower. Assume the temperature of the air stays the same. Describe what happens to the bubble and explain the link between its pressure and volume."),
           p("As the bubble rises, the pressure acting on it decreases, so the air in the bubble <strong>expands</strong>: its volume increases.") +
           p("When the volume is larger, the air particles have further to travel between collisions with the surface of the bubble, so they hit it less often, and the pressure of the air inside falls to match the lower pressure outside.") +
           p("Check: at constant temperature, a larger volume goes with a lower pressure and a smaller volume with a higher pressure.", "color:#4A5568;")) +
    note("Take care", "When the volume changes at constant temperature, the particles do <strong>not</strong> speed up or slow down. The pressure changes only because the <strong>rate</strong> of collisions with the walls changes."))

s3 = card(h2("3. The Kelvin Scale of Temperature") +
    p("Absolute zero, &minus;273 &deg;C, is the lowest possible temperature. Scientists use it as the zero of an <strong>absolute temperature scale</strong>, the <strong>kelvin scale</strong>. Its unit is the <strong>kelvin (K)</strong>; note that we write 300 K, not 300 &deg;K.") +
    ul(["absolute zero is <strong>0 K</strong>",
        "the melting point of pure ice is <strong>273 K</strong>",
        "the boiling point of pure water is <strong>373 K</strong>",
        "a temperature <strong>change</strong> of 1 K is the same as a change of 1 &deg;C"]) +
    formula("T (in K) = &theta; (in &deg;C) + 273", "To convert &deg;C to K, add 273. To convert K to &deg;C, subtract 273.") +
    fig("fig16-3-temperature-scales.png", 3, "The Celsius and kelvin scales side by side. The size of one degree is the same on both scales; only the zero is different.",
        "Two vertical thermometer outlines, Celsius on the left and kelvin on the right, joined by dashed lines at four temperatures: water boils, 100 degrees Celsius and 373 K; room temperature, 20 degrees Celsius and 293 K; ice melts, 0 degrees Celsius and 273 K; absolute zero, minus 273 degrees Celsius and 0 K. Below: T in K = theta in degrees Celsius + 273.", 600) +
    worked(3, p("(a) Convert 50 &deg;C to kelvin. (b) Convert 150 K to degrees Celsius. (c) Liquid nitrogen boils at &minus;196 &deg;C. State this temperature in kelvin."),
           p("(a) T = 50 + 273 = <strong>323 K</strong>.") +
           p("(b) &theta; = 150 &minus; 273 = <strong>&minus;123 &deg;C</strong>.") +
           p("(c) T = &minus;196 + 273 = <strong>77 K</strong>.") +
           p("Check: any temperature below 0 &deg;C is less than 273 K, and no temperature in kelvin can be negative.", "color:#4A5568;")) +
    note("Take care", "A temperature <strong>difference</strong> is the same in kelvin and in &deg;C: warming from 20 &deg;C to 50 &deg;C is a rise of 30 K, not 303 K. Add 273 only when converting an actual temperature."))

s4 = card(h2("4. The Equation pV = constant (Supplement)") +
    p("Careful experiments show that for a <strong>fixed mass of gas at constant temperature</strong>, the pressure multiplied by the volume always gives the same value:") +
    formula("pressure &times; volume = constant &nbsp;&nbsp;&nbsp; pV = constant",
            "For a change from state 1 to state 2 at constant temperature: p<sub>1</sub>V<sub>1</sub> = p<sub>2</sub>V<sub>2</sub>") +
    p("This means that if the volume is halved, the pressure doubles; if the volume is made three times larger, the pressure falls to one-third. The relationship holds only if the temperature stays constant during the compression or expansion, and the mass of gas does not change (no leaks).") +
    fig("fig16-2-pressure-volume.png", 2, "(a) A graph of p against V at constant temperature is a curve: pV has the same value at every point. (b) A graph of p against 1/V is a straight line through the origin, showing that p is inversely proportional to V.",
        "Two graphs. Left: pressure in kilopascals (0 to 400) against volume in cubic centimetres (0 to 60). A blue curve falls steeply then levels off, passing through red points at (10, 400), (20, 200), (40, 100) and (50, 80); label: p times V = 4000 for every point. Right: pressure against 1 over V in per cubic centimetre (0 to 0.1). A straight blue line through the origin passes through red points at (0.02, 80), (0.025, 100), (0.05, 200) and (0.1, 400). Captions: (a) p against V, a curve; (b) p against 1 over V, straight line through the origin.", 720) +
    p("Because pV = constant, p = constant &divide; V = constant &times; (1/V). So a graph of <strong>p against 1/V</strong> is a <strong>straight line through the origin</strong> (Figure 16.2(b)): the pressure is inversely proportional to the volume. Plotting p against 1/V is the best way to test experimental results, because a straight line is much easier to recognise than a particular curve.") +
    worked(4, p("A gas syringe contains 0.04 m<sup>3</sup> of gas at a pressure of 100 kPa. The gas is compressed at constant temperature to a volume of 0.01 m<sup>3</sup>. Calculate the new pressure."),
           p("pV = constant: constant = 100 &times; 0.04 = 4.0 (kPa m<sup>3</sup>).") +
           p("New pressure p = constant &divide; V = 4.0 &divide; 0.01 = <strong>400 kPa</strong>.") +
           p("Check: the volume has been divided by 4, so the pressure is multiplied by 4: 100 &times; 4 = 400 kPa.", "color:#4A5568;")) +
    worked(5, p("A fixed mass of air at 100 kPa occupies 60 cm<sup>3</sup>. It is compressed slowly, at constant temperature, until its pressure is 250 kPa. Calculate its new volume."),
           p("p<sub>1</sub>V<sub>1</sub> = p<sub>2</sub>V<sub>2</sub>, so V<sub>2</sub> = p<sub>1</sub>V<sub>1</sub> &divide; p<sub>2</sub> = 100 &times; 60 &divide; 250 = <strong>24 cm<sup>3</sup></strong>.") +
           p("Check: the pressure has increased, so the volume must have decreased: 250 &times; 24 = 6000 = 100 &times; 60.", "color:#4A5568;")) +
    note("Take care", "Use the same units for p on both sides and the same units for V on both sides (kPa with kPa, cm<sup>3</sup> with cm<sup>3</sup>); there is no need to convert to Pa and m<sup>3</sup>. Never use pV = constant when the temperature changes."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;When a gas is compressed at constant temperature, its particles move faster, so the pressure rises.&rdquo;",
     "At constant temperature the particles keep the same average speed. The pressure rises because the particles have less distance to travel, so they hit the walls <strong>more often</strong> (more collisions per second)."),
    ("&ldquo;To convert a temperature rise from &deg;C to K, add 273.&rdquo;",
     "Add 273 only to an actual <strong>temperature</strong>. A temperature <strong>change</strong> is the same number on both scales: a rise of 15 &deg;C is a rise of 15 K.")])

apps = applications([
    ("Tyres and pumps", "A bicycle pump pushes air into the tyre; more air particles in the same volume collide more often with the walls, so the tyre becomes harder (higher pressure)."),
    ("Diving and decompression", "Divers are trained to breathe out as they rise: the air in their lungs expands as the water pressure falls, just as pV = constant predicts."),
    ("Aerosols and gas cylinders", "Cans and cylinders are labelled &ldquo;keep away from heat&rdquo;, because heating gas at constant volume raises its pressure and could burst the container."),
    ("Low-temperature science", "Laboratories quote very low temperatures in kelvin: liquid nitrogen boils at 77 K, liquid helium at about 4 K, and superconducting magnets in hospital MRI scanners work at these temperatures.")])

summ = summary([
    "For a fixed mass of gas at <strong>constant volume</strong>, a higher temperature makes the particles move faster, so they hit the walls more often and harder: the pressure increases.",
    "For a fixed mass of gas at <strong>constant temperature</strong>, a smaller volume means the particles hit the walls more often: the pressure increases.",
    "The kelvin scale starts at absolute zero: 0 K = &minus;273 &deg;C. <strong>T (in K) = &theta; (in &deg;C) + 273</strong>; ice melts at 273 K and water boils at 373 K.",
    "A temperature change of 1 K equals a change of 1 &deg;C.",
    "Supplement: for a fixed mass of gas at constant temperature, <strong>pV = constant</strong> (p<sub>1</sub>V<sub>1</sub> = p<sub>2</sub>V<sub>2</sub>).",
    "Supplement: a graph of p against V is a curve; a graph of p against 1/V is a straight line through the origin."])

prac = practice([
    (p("(a) Convert 27 &deg;C to kelvin. &nbsp;(b) Convert 77 K to degrees Celsius. &nbsp;(c) The temperature of some water rises from 20 &deg;C to 65 &deg;C. State the rise in temperature in kelvin."),
     "(a) 27 + 273 = 300 K &nbsp;(b) 77 &minus; 273 = &minus;196 &deg;C &nbsp;(c) 45 K (a change is the same on both scales)"),
    (p("A steel gas cylinder is left in strong sunshine and its temperature rises. The volume of the cylinder does not change. State and explain, in terms of particles, what happens to the pressure of the gas inside."),
     "The pressure increases. The gas particles gain kinetic energy and move faster, so they collide with the walls more often and with more force; the total force on the walls (and so the force per unit area) increases."),
    (p("The nozzle of a syringe containing air is sealed. The plunger is pushed in slowly so that the temperature of the air stays constant.") +
     p("(a) State what happens to the pressure of the air. &nbsp;(b) Explain your answer in terms of the motion of the air particles."),
     "(a) It increases. &nbsp;(b) The same number of particles, moving at the same average speed, are in a smaller volume, so they travel a shorter distance between collisions and hit the walls more often (more collisions per second), giving a greater force on the walls."),
    (p("A fixed mass of gas has a pressure of 120 kPa and a volume of 250 cm<sup>3</sup>. It is compressed at constant temperature to a volume of 150 cm<sup>3</sup>. Calculate its new pressure."),
     "p<sub>2</sub> = p<sub>1</sub>V<sub>1</sub> &divide; V<sub>2</sub> = 120 &times; 250 &divide; 150 = 200 kPa"),
    (p("A student measures the pressure p of a fixed mass of air for different volumes V at constant temperature.") +
     table(["V / cm<sup>3</sup>", "20", "25", "40", "50"], [["p / kPa", "300", "240", "150", "120"]]) +
     p("(a) Show that the results obey pV = constant. &nbsp;(b) Describe the graph obtained if p is plotted against 1/V. &nbsp;(c) Calculate the volume of the air when its pressure is 400 kPa. &nbsp;(d) Suggest why the student pushed the plunger in slowly."),
     "(a) pV = 20 &times; 300 = 25 &times; 240 = 40 &times; 150 = 50 &times; 120 = 6000 (kPa cm<sup>3</sup>) for every reading. &nbsp;(b) A straight line through the origin. &nbsp;(c) V = 6000 &divide; 400 = 15 cm<sup>3</sup> &nbsp;(d) Compressing the gas quickly warms it; pushing slowly keeps the temperature constant, which pV = constant requires.")])

book = bookrefs([dict(section="Topic 2.1 <em>Kinetic particle model of matter</em>, 2.1.3 Gases and the absolute scale of temperature: pressure, temperature and volume of a gas, the kelvin scale, pV = constant", pages="86&ndash;99")])
res = resources(book, "2.1.3", "20")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 17: Thermal Expansion of Solids, Liquids and Gases",
                     "You will see how solids, liquids and gases expand when heated, explain the differences using particles, and meet everyday applications and consequences of thermal expansion.")]
HTML = lesson(N, "Gases and the Absolute Scale of Temperature", "Topic 2: Thermal Physics &middot; Lesson 16", parts)
