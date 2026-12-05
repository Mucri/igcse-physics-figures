import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 19
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 19.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.2.3", name="Melting, boiling and evaporation", page="20",
    core=[("Describe melting and boiling in terms of energy input without a change in temperature", ""),
          ("Know the melting and boiling temperatures for water at standard atmospheric pressure", ""),
          ("Describe condensation and solidification in terms of particles", ""),
          ("Describe evaporation in terms of the escape of more-energetic particles from the surface of a liquid", ""),
          ("Know that evaporation causes cooling of a liquid", "")],
    ext=[("Describe the differences between boiling and evaporation", ""),
         ("Describe how temperature, surface area and air movement over a surface affect evaporation", ""),
         ("Explain the cooling of an object in contact with an evaporating liquid", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 14, 15 and 18 you need:") +
    ul(["the names of the changes of state between solid, liquid and gas",
        "the arrangement, separation and motion of particles in each state, and the forces between them",
        "that temperature depends on the average kinetic energy of the particles, and that heating increases internal energy"]))

intro = card(h2("Introduction") +
    p("Fire sprinklers in a building do more than wet the flames. The water spray absorbs a huge amount of energy from the fire as it warms up and then turns into steam, which cools the burning material and slows the fire. Changing water from a liquid into a gas takes far more energy than warming it.") +
    p("When a pan of water boils, bubbles of steam form at the bottom, where it is heated, and rise through the water. Yet however hard you heat it, the boiling water stays at 100 &deg;C. Puddles dry up on a cool day without boiling, and you feel cold when you step out of a swimming pool on a windy day.") +
    p("In this lesson you will describe melting, boiling, condensation and solidification, explain why the temperature stays constant during a change of state, and explain evaporation and why it causes cooling."))

s1 = card(h2("1. Melting and Boiling") +
    p("When a substance is heated, its internal energy increases. Usually its temperature rises, but at certain temperatures it <strong>changes state</strong> instead:") +
    ul(["<strong>Melting</strong> is the change from solid to liquid. It happens at a fixed temperature, the <strong>melting point</strong>.",
        "<strong>Boiling</strong> is the change from liquid to gas. It happens at a fixed temperature, the <strong>boiling point</strong>, and bubbles of gas form <strong>throughout</strong> the liquid."]) +
    p("At <strong>standard atmospheric pressure</strong>, pure water <strong>melts at 0 &deg;C</strong> and <strong>boils at 100 &deg;C</strong>. Other substances have their own melting and boiling points:") +
    table(["Substance", "Melting point / &deg;C", "Boiling point / &deg;C"], [
        ["pure water", "0", "100"], ["mercury", "&minus;39", "357"], ["bromine", "&minus;7.2", "58.8"],
        ["oxygen", "&minus;219", "&minus;183"], ["gold", "1064", "about 2860"]]) +
    p("Figure 19.1 is a <strong>heating curve</strong>: the temperature of 1.0 kg of ice, heated at a steady rate from &minus;20 &deg;C. The temperature rises until the ice reaches 0 &deg;C, then stays <strong>constant while the ice melts</strong>. When it has all melted, the water warms up to 100 &deg;C, and then the temperature stays <strong>constant while the water boils</strong>.") +
    fig("fig19-1-heating-curve.png", 1, "Heating curve for 1.0 kg of ice heated by a steady 2.0 kW heater. The flat parts show melting at 0 &deg;C and boiling at 100 &deg;C.",
        "Graph of temperature in degrees Celsius against time in minutes. The line rises steeply from minus 20 to 0 degrees in about 0.35 minutes (ice warms), stays flat at 0 degrees until about 3.1 minutes (melting, solid plus liquid), rises to 100 degrees at about 6.6 minutes (water warms), stays flat at 100 degrees until about 25.5 minutes (boiling, liquid plus gas), then rises to 120 degrees (steam).", 680) +
    p("Why does the temperature stop rising? During melting and boiling, the energy supplied does not make the particles move faster on average. Instead it is used to <strong>overcome the forces (bonds) between the particles</strong>, changing their arrangement: in melting the particles break free from their fixed positions; in boiling they escape from each other completely and move far apart. The internal energy increases even though the temperature does not.") +
    worked(1, p("Use Figure 19.1. (a) State the temperature at which the ice melts. (b) Estimate how long the ice takes to melt completely. (c) Explain why the temperature is constant from about 6.6 minutes to 25.5 minutes."),
           p("(a) <strong>0 &deg;C</strong>.") +
           p("(b) Melting starts at about 0.35 min and ends at about 3.1 min: about <strong>2.8 minutes</strong>.") +
           p("(c) The water is <strong>boiling</strong>. The energy supplied is used to separate the particles completely (overcome the forces between them) and turn the liquid into gas, not to increase their average kinetic energy, so the temperature stays at 100 &deg;C.") +
           p("Check: boiling takes much longer than melting, because separating the particles completely needs much more energy than freeing them from fixed positions.", "color:#4A5568;")) +
    note("Take care", "Turning up the heater makes water boil <strong>faster</strong>, not hotter. While it boils at standard atmospheric pressure, pure water stays at 100 &deg;C until it has all turned to steam."))

s2 = card(h2("2. Condensation and Solidification") +
    p("The changes of state also happen in reverse as a substance cools and loses internal energy:") +
    ul(["<strong>Condensation</strong> is the change from gas to liquid, at the boiling point. The gas particles slow down, move much <strong>closer together</strong> and attractive forces form between them, but they can still move past each other.",
        "<strong>Solidification</strong> (freezing) is the change from liquid to solid, at the melting point. The particles lose energy and the forces between them become strong enough to hold them in <strong>fixed positions</strong> in a regular arrangement, where they can only vibrate."]) +
    p("During condensation and solidification the substance gives out energy to its surroundings while its <strong>temperature stays constant</strong>. Figure 19.2 shows a <strong>cooling curve</strong> for stearic acid, a waxy substance often used in the laboratory: the flat part shows it solidifying at its melting point, 69 &deg;C.") +
    fig("fig19-2-cooling-curve.png", 2, "Cooling curve for stearic acid. The temperature stays at 69 &deg;C while the liquid solidifies.",
        "Graph of temperature in degrees Celsius against time in minutes from 0 to 16. The curve falls from 90 degrees to 69 degrees in 2 minutes (liquid cools), stays flat at 69 degrees from 2 to 8 minutes (solidifying, liquid plus solid), then curves down towards about 34 degrees at 16 minutes (solid cools).", 640) +
    worked(2, p("A student melts some stearic acid in a boiling tube, then lets it cool in air, reading the thermometer every 30 s. Use Figure 19.2. (a) State the melting point of stearic acid. (b) Describe what happens to the particles between 2 and 8 minutes."),
           p("(a) <strong>69 &deg;C</strong>: the temperature of the plateau. (The melting point and the freezing point of a pure substance are the same temperature.)") +
           p("(b) The stearic acid is <strong>solidifying</strong>. The particles lose energy and the forces between them pull them into <strong>fixed positions</strong> in a regular arrangement; energy is given out to the surroundings, so the temperature stays constant until all the liquid has become solid.") +
           p("Check: the cooling curve is flat at the same temperature at which a heating curve of stearic acid would be flat.", "color:#4A5568;")) +
    note("Take care", "Condensation and solidification <strong>release</strong> energy to the surroundings; melting and boiling <strong>absorb</strong> energy. In all four, the temperature of a pure substance stays constant while the change of state happens."))

s3 = card(h2("3. Evaporation and Cooling") +
    p("A liquid can also turn into a gas below its boiling point, by <strong>evaporation</strong>. Puddles dry after rain and wet washing dries on a line, even though the water is far below 100 &deg;C.") +
    p("The particles in a liquid move at a range of speeds. Most are held in the liquid by the forces between particles, but a few have much more kinetic energy than average. If one of these <strong>more-energetic particles</strong> is near the <strong>surface</strong> and moving upwards, it can escape the attractions of the other particles and leave the liquid (Figure 19.3).") +
    fig("fig19-3-evaporation.png", 3, "Evaporation: the most energetic particles near the surface escape. The slower particles left behind have a lower average kinetic energy, so the liquid cools.",
        "A dish of liquid with many blue particles moving in random directions. Two red particles above the surface have escaped, shown by red arrows leaving the surface. Labels: fast, more energetic, particles near the surface escape; slower particles are left behind, average kinetic energy falls, so the liquid cools. An orange arrow labelled air flow carries vapour away.", 660) +
    p("Because the fastest particles leave, the particles left behind have a <strong>lower average kinetic energy</strong>. Temperature depends on the average kinetic energy, so <strong>evaporation causes cooling</strong> of the liquid.") +
    worked(3, p("Explain, in terms of particles, why a cup of tea left uncovered cools faster than the same cup with a lid on."),
           p("Without a lid, the <strong>more-energetic particles</strong> escape from the surface of the tea (evaporation). The particles that remain have a <strong>lower average kinetic energy</strong>, so the temperature of the tea falls.") +
           p("With a lid, escaped particles cannot leave and many return to the liquid, so there is much less evaporation and less cooling.") +
           p("Check: the tea also loses energy by conduction, convection and radiation, which you will meet in Lessons 20 to 22.", "color:#4A5568;")) +
    note("Take care", "Evaporation happens at <strong>any temperature</strong>, not only near the boiling point. It is the escape of the <strong>more-energetic</strong> particles, not of all particles, that makes the remaining liquid cooler."))

s4 = card(h2("4. Boiling, Evaporation and Cooling Effects (Supplement)") +
    h3("Differences between boiling and evaporation") +
    table(["", "Evaporation", "Boiling"], [
        ["Temperature", "Happens at any temperature", "Happens only at the boiling point"],
        ["Where", "Only at the surface of the liquid", "Throughout the liquid (bubbles of gas form inside it)"],
        ["Temperature of the liquid", "The liquid cools unless energy is supplied", "Stays constant while energy is supplied"],
        ["Rate", "Usually slow", "Fast"]]) +
    h3("Factors that affect the rate of evaporation") +
    ul(["<strong>Temperature</strong>: a warmer liquid has particles with a higher average kinetic energy, so more of them have enough energy to escape. Washing dries faster on a hot day.",
        "<strong>Surface area</strong>: only particles near the surface can escape, so a larger surface area means more particles at the surface and faster evaporation. A puddle spread thinly dries faster than the same water in a deep bucket. Measurements show that the rate is proportional to the surface area.",
        "<strong>Air movement</strong> over the surface: escaped particles build up in the air just above the liquid, and some return to it. A breeze carries them away, so fewer return and evaporation is faster. Washing dries faster on a windy day."]) +
    worked(4, p("Water in a dish with a surface area of 20 cm<sup>2</sup> loses 3.0 g by evaporation in 2 hours. The same water is poured into a tray with a surface area of 50 cm<sup>2</sup>, in the same room. Assuming the rate of evaporation is proportional to the surface area, calculate the mass lost in 2 hours."),
           p("The area is 50 &divide; 20 = 2.5 times larger, so the rate is 2.5 times larger.") +
           p("Mass lost = 2.5 &times; 3.0 = <strong>7.5 g</strong>.") +
           p("Check: temperature and air movement must be the same for a fair comparison.", "color:#4A5568;")) +
    h3("Cooling an object in contact with an evaporating liquid") +
    p("When a liquid evaporates from the surface of an object, the liquid cools, so it becomes colder than the object. Energy then flows from the <strong>object to the liquid</strong>, so the <strong>object cools</strong> too. Examples:") +
    ul(["<strong>Sweating</strong>: sweat evaporating from your skin takes energy from your body, which helps to keep your body temperature constant.",
        "Stepping out of a swimming pool on a windy day feels cold, because the breeze increases evaporation from your wet skin.",
        "Alcohol or hand sanitiser feels cold on your skin, because it evaporates quickly.",
        "A <strong>clay-pot cooler</strong>: food sits in a pot inside a larger pot, with wet sand between them. Water evaporating from the outer pot cools the food without electricity; this is used in hot, dry regions such as northern Nigeria and Sudan."]) +
    note("Take care", "In explanations of evaporative cooling, give both steps: (1) the more-energetic particles escape, so the <strong>liquid</strong> cools; (2) energy then flows from the warmer <strong>object</strong> to the cooler liquid, so the object cools."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Turning up the heat under a pan of boiling water makes the water hotter than 100 &deg;C.&rdquo;",
     "While pure water boils at standard atmospheric pressure, its temperature <strong>stays at 100 &deg;C</strong>. Extra energy makes it boil away faster, by separating more particles each second."),
    ("&ldquo;Evaporation and boiling are the same thing.&rdquo;",
     "Evaporation happens at <strong>any temperature</strong>, only at the <strong>surface</strong>, and cools the liquid. Boiling happens only at the <strong>boiling point</strong>, <strong>throughout</strong> the liquid, with bubbles of gas forming inside it.")])

apps = applications([
    ("Fire sprinklers", "Water from sprinklers absorbs energy as it warms and turns to steam, cooling the fire; the steam also helps to keep oxygen away from the flames."),
    ("Keeping cool", "Sweating, and fans that blow air over damp skin, use evaporation to remove energy from the body."),
    ("Clay-pot coolers", "Evaporation of water from wet sand between two clay pots keeps vegetables fresh for days without electricity."),
    ("Refrigerators", "A refrigerant liquid evaporates inside the fridge, taking energy from the food compartment, and condenses outside, releasing it into the room.")])

summ = summary([
    "Melting (solid to liquid) and boiling (liquid to gas) happen at fixed temperatures; pure water melts at 0 &deg;C and boils at 100 &deg;C at standard atmospheric pressure.",
    "During any change of state the temperature stays constant: the energy changes the forces and arrangement of the particles, not their average kinetic energy.",
    "Condensation: gas particles slow down and come close together; solidification: liquid particles settle into fixed positions. Both release energy.",
    "Evaporation is the escape of more-energetic particles from the surface of a liquid; it causes the liquid to cool.",
    "Evaporation happens at any temperature at the surface; boiling happens at the boiling point throughout the liquid. Evaporation is faster at a higher temperature, with a larger surface area and with more air movement; an object in contact with an evaporating liquid is cooled (Supplement)."])

prac = practice([
    (p("State the melting point and the boiling point of pure water at standard atmospheric pressure."),
     "Melting point 0 &deg;C; boiling point 100 &deg;C."),
    (p("Use the table of melting and boiling points in Section 1. State whether each substance is a solid, a liquid or a gas at the temperature given: (a) mercury at &minus;50 &deg;C (b) bromine at 70 &deg;C (c) oxygen at &minus;200 &deg;C (d) gold at 1500 &deg;C."),
     "(a) solid (below &minus;39 &deg;C) &nbsp;(b) gas (above 58.8 &deg;C) &nbsp;(c) liquid (between &minus;219 &deg;C and &minus;183 &deg;C) &nbsp;(d) liquid (between 1064 &deg;C and about 2860 &deg;C)"),
    (p("Describe, in terms of particles, what happens when steam condenses into water."),
     "The gas particles lose energy and slow down; they move much closer together and attractive forces form between them, so they stay close together in a liquid, but can still move past each other. Energy is released and the temperature stays at 100 &deg;C during the change."),
    (p("Explain, in terms of particles, why a liquid cools as it evaporates."),
     "The particles have a range of speeds. The more-energetic (faster) particles near the surface escape from the liquid. The particles left behind have a lower average kinetic energy, and temperature depends on the average kinetic energy, so the temperature of the liquid falls."),
    (p("Two identical towels are soaked in water and hung up to dry. Towel A is folded in half and hung indoors on a still day. Towel B is spread out and hung outdoors in the sun on a windy day.") +
     p("(a) State and explain three reasons why towel B dries faster. &nbsp;(b) A runner pours water over her head on a hot day. Explain how this cools her."),
     "(a) Higher temperature (in the sun): more particles have enough energy to escape. Larger surface area (spread out): more particles are at the surface. Air movement (wind): escaped particles are carried away, so fewer return to the towel. &nbsp;(b) The more-energetic water particles evaporate from her skin, so the remaining water cools below her skin temperature; energy then flows from her skin to the cooler water, so she cools down.")])

book = bookrefs([dict(section="Topic 2.2 <em>Thermal properties and temperature</em>, 2.2.3 Melting, boiling and evaporation", pages="100&ndash;114")])
res = resources(book, "2.2.3", "20")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 20: Conduction",
                     "You will start Topic 2.3, the transfer of thermal energy, by finding out why metals are good thermal conductors and how conduction happens in solids, liquids and gases.")]
HTML = lesson(N, "Melting, Boiling and Evaporation", "Topic 2: Thermal Physics &middot; Lesson 19", parts)
