import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 18
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 18.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.2.2", name="Specific heat capacity", page="20",
    core=[("Know that a rise in the temperature of an object increases its internal energy", "")],
    ext=[("Describe an increase in temperature of an object in terms of an increase in the average kinetic energies of all of the particles in the object", ""),
         ("Define specific heat capacity as the energy required per unit mass per unit temperature increase; recall and use the equation c = &Delta;E/(m&Delta;&theta;)", ""),
         ("Describe experiments to measure the specific heat capacity of a solid and a liquid", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 9, 12 and 15 you need:") +
    ul(["energy stores, including the internal (thermal) store, and energy measured in joules",
        "power as energy transferred per unit time: &Delta;E = Pt",
        "the particle model: particles of a hotter object move (or vibrate) faster"]))

intro = card(h2("Introduction") +
    p("A blacksmith heats an iron bar until it glows at around 500 &deg;C, hammers it into shape, then plunges it into a bucket of cool water to &ldquo;quench&rdquo; it. Energy flows from the iron to the water: the iron cools by hundreds of degrees, but the water warms by only a few degrees.") +
    p("Why do equal amounts of energy change the temperatures of different objects by such different amounts? The answer depends on the mass of each object and on the material it is made of. Water needs a lot of energy to warm up, which is why it is so good at absorbing energy from a fire or carrying energy around a central heating system.") +
    p("In this lesson you will link temperature to <strong>internal energy</strong>, use the <strong>specific heat capacity</strong> of a material to calculate energy changes, and describe how to measure specific heat capacity in the laboratory."))

s1 = card(h2("1. Temperature and Internal Energy") +
    p("The <strong>internal energy</strong> of an object is the total energy of all its particles: the kinetic energy of their motion and the potential energy stored in the forces between them. When you heat an object and its <strong>temperature rises, its internal energy increases</strong>. When it cools, its internal energy decreases.") +
    p("The internal energy stored by an object depends on:") +
    ul(["its <strong>mass</strong>: a bucket of warm water stores more energy than a cup of water at the same temperature;",
        "its <strong>temperature</strong>: the hotter the object, the more energy it stores;",
        "the <strong>material</strong> it is made from: some materials need much more energy than others to raise their temperature."]) +
    h3("Temperature and the motion of particles (Supplement)") +
    p("Temperature is linked to the motion of particles. When the temperature of an object rises, the <strong>average kinetic energy of all of the particles</strong> in the object increases: the particles of a solid vibrate faster, and the particles of a liquid or gas move around faster. A thermometer detects this increase in average kinetic energy as a higher temperature.") +
    p("The particles do not all have the same kinetic energy: at any moment some move faster and some slower. Temperature depends on the <strong>average</strong>, while internal energy depends on the <strong>total</strong>. A spark from a sparkler is at over 1000 &deg;C but has a tiny mass, so it has very little internal energy and does not burn your hand; a bath of water at 40 &deg;C has a much lower temperature but far more internal energy.") +
    note("Take care", "Temperature and internal energy are not the same thing. Temperature (in &deg;C) tells you the <strong>average</strong> kinetic energy of the particles; internal energy (in J) is the <strong>total</strong> energy of all the particles, so it also depends on how many particles there are (the mass)."))

s2 = card(h2("2. Specific Heat Capacity (Supplement)") +
    p("To compare materials fairly, we compare the energy needed to warm 1 kg of each by 1 &deg;C. This is the <strong>specific heat capacity</strong>, c.") +
    formula("Specific heat capacity is the energy required per unit mass per unit temperature increase.") +
    formula("c = &Delta;E &divide; (m&Delta;&theta;) &nbsp;&nbsp;&nbsp; or &nbsp;&nbsp;&nbsp; &Delta;E = mc&Delta;&theta;",
            "&Delta;E = energy transferred (J); m = mass (kg); &Delta;&theta; = change in temperature (&deg;C); c in J/(kg &deg;C)") +
    table(["Material", "Specific heat capacity / J/(kg &deg;C)"], [
        ["water", "4200"], ["ice", "2100"], ["aluminium", "900"], ["concrete", "about 800"],
        ["iron", "about 450"], ["copper", "390"], ["gold", "129"]]) +
    p("A material with a <strong>high</strong> specific heat capacity needs a lot of energy to warm up, and releases a lot of energy as it cools. Figure 18.1 shows how the temperature of 1 kg of three materials rises as energy is supplied: the same 20 kJ warms copper by about 51 &deg;C, aluminium by about 22 &deg;C, but water by less than 5 &deg;C.") +
    fig("fig18-1-temperature-rise-graph.png", 1, "Temperature rise of 1.0 kg of copper, aluminium and water as energy is supplied. The higher the specific heat capacity, the less steep the line.",
        "Graph of temperature rise in degrees Celsius against energy supplied in kilojoules from 0 to 40. Three straight lines through the origin: copper, c = 390, steepest, reaching 100 degrees at about 39 kJ; aluminium, c = 900, reaching about 44 degrees at 40 kJ; water, c = 4200, least steep, reaching about 9.5 degrees at 40 kJ.", 640) +
    worked(1, p("Gold has a specific heat capacity of 129 J/(kg &deg;C). Calculate the energy needed to warm a 2.0 g gold ring from 20 &deg;C to 25 &deg;C."),
           p("m = 2.0 g = 0.0020 kg; &Delta;&theta; = 25 &minus; 20 = 5 &deg;C.") +
           p("&Delta;E = mc&Delta;&theta; = 0.0020 &times; 129 &times; 5 = 1.29 J &asymp; <strong>1.3 J</strong>.") +
           p("Check: so little energy is needed that gold jewellery warms up quickly against your skin.", "color:#4A5568;")) +
    worked(2, p("An iron block of mass 500 g is heated electrically and is supplied with 4440 J of energy. Its temperature rises by 20.0 &deg;C. Calculate the specific heat capacity of iron."),
           p("m = 0.500 kg. c = &Delta;E &divide; (m&Delta;&theta;) = 4440 &divide; (0.500 &times; 20.0) = 4440 &divide; 10.0 = <strong>444 J/(kg &deg;C)</strong>.") +
           p("Check: 0.500 &times; 444 &times; 20.0 = 4440 J.", "color:#4A5568;")) +
    worked(3, p("(a) Calculate the energy needed to heat 1.5 kg of water in a kettle from 20 &deg;C to 100 &deg;C. (b) 2000 J of energy is supplied to a 0.25 kg aluminium block. Calculate its rise in temperature."),
           p("(a) &Delta;E = mc&Delta;&theta; = 1.5 &times; 4200 &times; 80 = 504 000 J &asymp; <strong>5.0 &times; 10<sup>5</sup> J</strong> (500 kJ).") +
           p("(b) &Delta;&theta; = &Delta;E &divide; (mc) = 2000 &divide; (0.25 &times; 900) = 8.89 &asymp; <strong>8.9 &deg;C</strong>.") +
           p("Check: water&rsquo;s high c means a full kettle needs about half a megajoule.", "color:#4A5568;")) +
    p("Because water has a particularly high specific heat capacity, it can store and carry a lot of energy. It is used in central heating radiators, in car cooling systems and in hot-water bottles. Large bodies of water also warm up and cool down slowly, so places near the sea have milder climates than places far inland.") +
    note("Take care", "Convert grams to kilograms before using &Delta;E = mc&Delta;&theta; (2.0 g = 0.0020 kg). &Delta;&theta; is the <strong>change</strong> in temperature (final &minus; initial), not the final temperature."))

s3 = card(h2("3. Measuring Specific Heat Capacity (Supplement)") +
    p("To find c you need to measure the energy supplied, the mass, and the temperature rise. Figure 18.2 shows the apparatus for a solid and for a liquid.") +
    fig("fig18-2-measuring-shc.png", 2, "Measuring the specific heat capacity of (a) a solid block and (b) a liquid. An electric heater supplies energy, measured by a joulemeter; a thermometer measures the temperature rise.",
        "Two set-ups inside insulation. (a) An aluminium block with two holes, one holding an electric heater connected to a joulemeter, the other holding a thermometer. (b) A beaker of water containing a heater connected to a joulemeter, a thermometer and a stirrer. Caption below: measure m with a balance, record theta before and after heating, c = delta E divided by m delta theta.", 680) +
    h3("Method for a solid (for example an aluminium block)") +
    ul(["Measure the mass m of the block on a balance.",
        "Put the heater and the thermometer in the holes in the block (a drop of oil in the thermometer hole improves thermal contact). Wrap the block in insulation.",
        "Record the starting temperature &theta;<sub>1</sub>. Switch on the heater for a measured time, for example 5 minutes.",
        "Switch off and record the <strong>highest</strong> temperature &theta;<sub>2</sub> reached (the temperature keeps rising for a short time after switching off).",
        "Find the energy supplied &Delta;E from the joulemeter, or from the heater&rsquo;s power and the time: &Delta;E = Pt.",
        "Calculate c = &Delta;E &divide; (m(&theta;<sub>2</sub> &minus; &theta;<sub>1</sub>))."]) +
    h3("Method for a liquid (for example water)") +
    p("Measure the mass of the liquid (the mass of the beaker with the liquid minus the mass of the empty beaker). Put the heater and thermometer in the liquid, insulate the beaker and fit a lid. Heat for a measured time, <strong>stirring</strong> so that the liquid is all at the same temperature, then record the temperature rise and the energy supplied and calculate c in the same way.") +
    worked(4, p("A 50 W heater is switched on for 300 s in a 1.0 kg aluminium block. The temperature rises from 20.0 &deg;C to 35.5 &deg;C. (a) Calculate the specific heat capacity of aluminium from these results. (b) The accepted value is 900 J/(kg &deg;C). Suggest why the experimental value is higher."),
           p("(a) &Delta;E = Pt = 50 &times; 300 = 15 000 J. &Delta;&theta; = 35.5 &minus; 20.0 = 15.5 &deg;C.") +
           p("c = 15 000 &divide; (1.0 &times; 15.5) = 968 &asymp; <strong>970 J/(kg &deg;C)</strong>.") +
           p("(b) Some energy from the heater is <strong>lost to the surroundings</strong> (and warms the heater and thermometer), so the temperature rise is smaller than it would be with no losses. A smaller &Delta;&theta; in the calculation gives a larger value of c.") +
           p("Check: better insulation and a lid reduce the losses and bring the result closer to 900.", "color:#4A5568;")) +
    worked(5, p("A student heats 0.20 kg of water. A joulemeter shows 21 000 J supplied, and the temperature rises from 18.0 &deg;C to 41.5 &deg;C. Calculate the specific heat capacity of water from these results."),
           p("&Delta;&theta; = 41.5 &minus; 18.0 = 23.5 &deg;C. c = 21 000 &divide; (0.20 &times; 23.5) = 4468 &asymp; <strong>4500 J/(kg &deg;C)</strong>.") +
           p("Check: slightly above 4200, as expected when energy is lost to the beaker and the air.", "color:#4A5568;")) +
    note("Take care", "Energy losses to the surroundings always make the measured value of c <strong>too high</strong>, not too low. To reduce them: insulate the block or beaker, use a lid, and stir a liquid so that the thermometer reads the average temperature."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Temperature and internal energy are the same thing, so a hotter object always has more energy.&rdquo;",
     "Temperature depends on the <strong>average</strong> kinetic energy of the particles. Internal energy is the <strong>total</strong> energy of all the particles, so it also depends on mass: a bath of warm water has far more internal energy than a red-hot spark."),
    ("&ldquo;A material with a high specific heat capacity heats up quickly.&rdquo;",
     "The opposite is true. A <strong>high</strong> specific heat capacity means that <strong>more energy</strong> is needed for each kilogram and each degree, so the material heats up (and cools down) <strong>slowly</strong>.")])

apps = applications([
    ("Central heating", "Hot water carries a lot of energy from a boiler to radiators, because each kilogram releases 4200 J for every degree it cools."),
    ("Engine cooling", "Water-based coolant absorbs energy from a car engine without a large rise in temperature, then releases it at the radiator."),
    ("Fire sprinklers", "Water sprayed on a fire absorbs a large amount of energy, lowering the temperature and slowing the spread of the fire."),
    ("Climate", "The sea warms and cools slowly, so coastal cities such as Mombasa or Lisbon have smaller temperature swings than places far inland.")])

summ = summary([
    "A rise in the temperature of an object increases its internal energy.",
    "A rise in temperature means an increase in the average kinetic energy of all of the particles in the object (Supplement).",
    "Specific heat capacity is the energy required per unit mass per unit temperature increase: <strong>c = &Delta;E/(m&Delta;&theta;)</strong>, in J/(kg &deg;C) (Supplement).",
    "Water has a high specific heat capacity, 4200 J/(kg &deg;C), so it stores and transfers a lot of energy for a small temperature change.",
    "To measure c: heat a known mass with a heater, measure &Delta;E (joulemeter or &Delta;E = Pt) and &Delta;&theta;, insulate to reduce losses, and stir a liquid (Supplement)."])

prac = practice([
    (p("State what happens to the internal energy of a cup of tea as it cools from 80 &deg;C to 30 &deg;C."),
     "The internal energy decreases (energy is transferred to the surroundings)."),
    (p("Water has a specific heat capacity of 4200 J/(kg &deg;C). Calculate the energy needed to heat 3.0 kg of water from 15 &deg;C to 75 &deg;C."),
     "&Delta;E = mc&Delta;&theta; = 3.0 &times; 4200 &times; 60 = 756 000 J &asymp; 7.6 &times; 10<sup>5</sup> J"),
    (p("A 0.80 kg copper block absorbs 9360 J of energy. The specific heat capacity of copper is 390 J/(kg &deg;C). Its starting temperature is 20 &deg;C.") +
     p("(a) Calculate the rise in temperature. &nbsp;(b) State the final temperature. &nbsp;(c) Describe what happens to the particles of copper as the block is heated."),
     "(a) &Delta;&theta; = 9360 &divide; (0.80 &times; 390) = 30 &deg;C &nbsp;(b) 50 &deg;C &nbsp;(c) The particles vibrate faster: their average kinetic energy increases."),
    (p("Describe an experiment to measure the specific heat capacity of a liquid. Include the measurements you would take, how you would calculate the result, and one way to make the result more accurate."),
     "Measure the mass of the liquid with a balance (beaker full minus empty). Place an electric heater and a thermometer in the liquid; record the starting temperature. Heat for a measured time, stirring, then record the highest temperature. Measure the energy supplied with a joulemeter (or &Delta;E = Pt). Calculate c = &Delta;E &divide; (m&Delta;&theta;). Accuracy: insulate the beaker and use a lid to reduce energy losses (or stir so that the temperature is uniform)."),
    (p("A blacksmith quenches a 0.40 kg iron bar at 500 &deg;C in 5.0 kg of water at 20 &deg;C. The specific heat capacity of iron is 450 J/(kg &deg;C) and of water is 4200 J/(kg &deg;C). Assume no energy is lost to the surroundings.") +
     p("(a) Calculate the final temperature of the iron and water. &nbsp;(b) Calculate the energy transferred from the iron to the water. &nbsp;(c) Suggest why the temperature of the water changes much less than the temperature of the iron."),
     "(a) Energy lost by iron = energy gained by water: 0.40 &times; 450 &times; (500 &minus; T) = 5.0 &times; 4200 &times; (T &minus; 20), so T = 24.1 &asymp; 24 &deg;C &nbsp;(b) 0.40 &times; 450 &times; (500 &minus; 24.1) = 8.6 &times; 10<sup>4</sup> J (86 kJ) &nbsp;(c) The water has a much larger mass and a much higher specific heat capacity, so the same energy causes a much smaller temperature change.")])

book = bookrefs([dict(section="Topic 2.2 <em>Thermal properties and temperature</em>, 2.2.2 Specific heat capacity: internal energy, specific heat capacity and its measurement", pages="100&ndash;114")])
res = resources(book, "2.2.2", "20")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 19: Melting, Boiling and Evaporation",
                     "You will see why the temperature stays constant while a substance melts or boils, describe condensation and solidification, and explain why evaporation causes cooling.")]
HTML = lesson(N, "Specific Heat Capacity", "Topic 2: Thermal Physics &middot; Lesson 18", parts)
