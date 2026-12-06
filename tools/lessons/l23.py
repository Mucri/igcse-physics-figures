import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 23
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 23.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.3.4", name="Consequences of thermal energy transfer", page="23",
    core=[("Explain some of the basic everyday applications and consequences of conduction, convection and radiation, including:<br>(a) heating objects such as kitchen pans<br>(b) heating a room by convection", "")],
    ext=[("Explain some of the complex applications and consequences of conduction, convection and radiation where more than one type of thermal energy transfer is significant, including:<br>(a) a fire burning wood or coal<br>(b) a radiator in a car", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 18, 20, 21 and 22 you need:") +
    ul(["conduction: metals are good thermal conductors; still air, plastics and wood are thermal insulators",
        "convection: heated fluid expands, becomes less dense and rises; cooler, denser fluid sinks",
        "radiation: infrared radiation needs no medium; matt black surfaces are good emitters and absorbers, shiny surfaces are poor ones",
        "E = mc&Delta;T and P = E/t"]))

intro = card(h2("Introduction") +
    p("Every time you cook, heat a room, pour a drink from a flask or drive a car, you rely on conduction, convection and radiation, either to move energy where it is wanted or to stop it going where it is not. Engineers who design pans, buildings, flasks and engines ask the same three questions: where does the energy need to go, which processes carry it, and how can each process be helped or hindered?") +
    p("Sometimes one process dominates, as when a metal pan conducts energy into food or a heater warms a room by convection. In more complex situations, such as an open fire or a car&rsquo;s cooling system, two or three processes all matter at the same time.") +
    p("In this lesson you will explain basic everyday applications (Core), see how to <strong>reduce</strong> unwanted energy transfer in a vacuum flask and in buildings, and analyse a fire and a car radiator where several processes act together (Supplement). The lesson ends with the Key Terms for the whole of Topic 2."))

s1 = card(h2("1. Everyday Applications: Pans and Room Heating") +
    h3("Heating objects such as kitchen pans") +
    ul(["Pans are made of metals such as <strong>aluminium</strong>, <strong>copper</strong> or stainless steel because metals are good thermal conductors: energy is conducted quickly from the hot plate or flame through the base into the food.",
        "Some pans have a thick copper or aluminium base to spread the energy evenly, so the food does not burn in one spot.",
        "Handles are made of <strong>wood or plastic</strong>, which are thermal insulators, so they stay cool enough to hold.",
        "Inside the pan, the liquid at the bottom is heated, becomes less dense and rises, so <strong>convection</strong> currents carry energy through soup or water. A lid stops warm, moist air escaping, reducing energy loss by convection and evaporation."]) +
    worked(1, p("A cook heats 1.2 kg of water in an aluminium pan from 20 &deg;C to 100 &deg;C. Energy is transferred to the water at a rate of 1500 W. The specific heat capacity of water is 4200 J/(kg &deg;C). (a) Calculate the energy needed. (b) Calculate the time taken. (c) Suggest why the actual time is longer."),
           p("(a) E = mc&Delta;T = 1.2 &times; 4200 &times; (100 &minus; 20) = 403 200 J &asymp; <strong>4.0 &times; 10<sup>5</sup> J</strong>.") +
           p("(b) t = E/P = 403 200 &divide; 1500 = 268.8 s &asymp; <strong>270 s</strong> (about 4.5 minutes).") +
           p("(c) Some energy also heats the pan itself, and energy is lost to the surroundings by convection of the air above the pan, by radiation from its sides, and by evaporation of water, so the water receives energy at a lower rate.") +
           p("Check: 1500 J every second for about 270 s gives about 400 000 J.", "color:#4A5568;")) +
    h3("Heating a room by convection") +
    p("Rooms are usually heated using radiators or convector heaters, placed low down, often under a window. Air close to the heater is heated by conduction from its hot surface. It expands, becomes less dense and rises. Colder, denser air moves in to take its place, and this air is in turn heated, expands and rises. A <strong>convection current</strong> is set up and thermal energy is transferred throughout the room.") +
    note("Take care", "A &ldquo;radiator&rdquo; in a room transfers most of its energy to the room by <strong>convection</strong>, not radiation, despite its name. In an answer, describe the convection current: heated air expands, becomes less dense and rises; cooler, denser air sinks to replace it."))

s2 = card(h2("2. Reducing Thermal Energy Transfer") +
    p("Keeping food hot or cold, or keeping a building at a comfortable temperature, means controlling unwanted energy transfer by <strong>all three</strong> processes. Conserving energy saves money and reduces fuel use.") +
    h3("The vacuum flask") +
    fig("fig23-1-vacuum-flask.png", 1, "The parts of a vacuum flask. Each part reduces conduction, convection or radiation.",
        "Cross-section of a vacuum flask: a double-walled glass container holding hot or cold liquid, with a vacuum between the two glass walls and silvered glass surfaces facing the vacuum. A plastic stopper closes the top. The glass container sits on an insulating support inside a protective case.", 640) +
    table(["Feature", "Reduces", "How"], [
        ["vacuum between the glass walls", "conduction and convection", "there are no particles in a vacuum to pass energy on or to move"],
        ["silvered surfaces facing the vacuum", "radiation", "poor emitters, and good reflectors that send radiation back"],
        ["glass walls, joined only at the neck", "conduction", "glass is a poor conductor, and the path at the neck is long and thin"],
        ["plastic stopper", "conduction, convection and evaporation", "a poor conductor that stops warm air or vapour escaping"],
        ["insulating supports", "conduction", "only a small area of insulator touches the case"]]) +
    p("The same design keeps a cold drink cold: energy from the warm surroundings has the same difficulty getting in.") +
    h3("Temperature control in buildings") +
    p("In cold weather we want to reduce energy losses from a building; in hot weather we want to reduce the energy gained and increase cooling. Figure 23.2 shows where a typical uninsulated house loses its energy.") +
    fig("fig23-2-house-losses.png", 2, "Typical percentages of the energy lost from a house without insulation.",
        "A bar chart of the percentage of energy lost from a house: walls 35 percent, roof 25 percent, draughts 15 percent, floor 15 percent, windows 10 percent.", 620) +
    ul(["<strong>Walls:</strong> brick and wood are poor conductors (metal would be a bad choice); thicker walls help. A <strong>cavity wall</strong> filled with foam or fibre traps air, reducing conduction and stopping convection in the cavity.",
        "<strong>Floors:</strong> thick carpets and underlay are poor conductors that trap air.",
        "<strong>Windows:</strong> glass is thin, so a single pane conducts a lot. <strong>Double glazing</strong> traps a layer of air or low-pressure gas between two panes, reducing conduction; the gap is narrow enough to limit convection.",
        "<strong>Roof:</strong> hot air rises by convection. <strong>Loft insulation</strong> such as glass fibre or wool traps air, stopping convection currents and conducting very little.",
        "<strong>Draughts:</strong> draught excluders around doors and windows stop warm air escaping by convection.",
        "<strong>Radiation:</strong> light-coloured outside walls and roofs reflect sunlight, so the building heats up more slowly in hot climates. There, buildings are also designed for good air flow, increasing cooling by convection so that less air-conditioning is needed."]) +
    worked(2, p("On a cold day an uninsulated house loses energy at a rate of 8.0 kW, shared as in Figure 23.2. (a) Calculate the rate of energy loss through the roof and through the walls. (b) Loft insulation reduces the loss through the roof by three-quarters. Calculate the new total rate of energy loss and the percentage saved."),
           p("(a) Roof: 25% of 8.0 kW = 0.25 &times; 8.0 = <strong>2.0 kW</strong>. Walls: 0.35 &times; 8.0 = <strong>2.8 kW</strong>.") +
           p("(b) Saving = 0.75 &times; 2.0 = 1.5 kW. New total = 8.0 &minus; 1.5 = <strong>6.5 kW</strong>. Percentage saved = 1.5 &divide; 8.0 &times; 100 = 18.75% &asymp; <strong>19%</strong>.") +
           p("Check: the other losses (walls 2.8, draughts 1.2, floor 1.2, windows 0.8 kW) add to 6.0 kW; plus 0.5 kW still lost through the roof gives 6.5 kW.", "color:#4A5568;")) +
    note("Take care", "Most insulating materials work by <strong>trapping air</strong>. Air is a very poor conductor, and when it is trapped in small pockets it cannot form convection currents. Say which process each feature reduces."))

s3 = card(h2("3. Several Processes at Once (Supplement)") +
    h3("A fire burning wood or coal") +
    ul(["<strong>Radiation:</strong> the glowing coals or burning wood are very hot, so they emit a large amount of infrared radiation. This travels in straight lines through the air and warms people and objects in front of the fire; you feel it on your face even though the air around you is cool.",
        "<strong>Convection:</strong> the hot gases and smoke from the fire expand, become less dense and rise up the chimney. Cooler air is drawn in at the bottom of the fire to replace them, bringing fresh oxygen that keeps the fuel burning. In an open fireplace most of the energy is carried <strong>up the chimney</strong> by convection and is lost from the room.",
        "<strong>Conduction:</strong> energy is conducted through the metal grate and the bricks around the fireplace; the hot bricks then warm the room slowly, even after the fire has died down.",
        "A closed stove made of iron improves on an open fire: its hot metal surfaces conduct energy outwards, then radiate it and set up convection currents in the room air, and a controlled air supply means less warm air is lost up the flue."]) +
    h3("A radiator in a car") +
    fig("fig23-3-car-cooling.png", 3, "A car engine cooling system. Hot water from the engine is pumped through the radiator, where energy is transferred to the air flowing through it.",
        "A hot engine block on the left. A red pipe carries hot water from the top of the engine to the top of a radiator made of thin pipes and metal fins. A blue pipe with a pump carries cooler water from the bottom of the radiator back to the engine. Green arrows on the right show cool air, helped by a fan, flowing through the radiator; grey arrows show warm air leaving it.", 680) +
    ul(["Burning fuel in the engine releases a large amount of energy; without cooling the engine would quickly overheat and fail.",
        "The engine is mostly metal, so energy is <strong>conducted</strong> from the cylinders where the fuel burns to the outer surfaces and into the water (coolant) flowing through channels around them.",
        "A pump carries the hot water to the <strong>radiator</strong>: a set of thin metal pipes joined to metal fins with a very large surface area. Energy is conducted through the thin metal walls into the fins.",
        "Air flowing through the radiator as the car moves (and pushed by a <strong>fan</strong> when the car is slow or stopped) is heated by the fins and carried away: forced <strong>convection</strong>. The fins also emit infrared <strong>radiation</strong>; their large surface area increases the rate of every one of these transfers.",
        "The cooled water returns to the engine and the cycle continues. Similar liquid-cooling systems, with fans blowing air over a finned cooler, are used for powerful computer graphics processors."]) +
    worked(3, p("In a car cooling system, water flows through the radiator at 0.40 kg/s. It enters at 95 &deg;C and leaves at 85 &deg;C. The specific heat capacity of the coolant is 3800 J/(kg &deg;C). (a) Calculate the rate at which energy is transferred from the coolant in the radiator. (b) Suggest why the engine may overheat in a traffic jam if the fan fails."),
           p("(a) Each second, 0.40 kg of coolant cools by 10 &deg;C. Energy per second = mc&Delta;T = 0.40 &times; 3800 &times; 10 = 15 200 J, so the rate is <strong>15 200 W &asymp; 15 kW</strong>.") +
           p("(b) In a traffic jam the car is not moving, so little air flows through the radiator. Without the fan, the warm air around the fins is not replaced by cool air, so energy is transferred away far more slowly than the engine produces it, and the temperature rises.") +
           p("Check: watts are joules per second, so the mass flowing per second gives the power directly.", "color:#4A5568;")) +
    note("Take care", "For a &ldquo;complex&rdquo; application, name <strong>each</strong> process, say <strong>where</strong> it happens and in <strong>which direction</strong> energy moves (for example: conduction from engine to coolant; convection carrying energy from the fins to the air; radiation from the hot fins)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A room radiator heats the room mainly by radiation.&rdquo;",
     "Most of the energy from a room radiator is carried around the room by <strong>convection</strong>: the air next to it is heated, becomes less dense and rises, setting up a convection current."),
    ("&ldquo;Insulation such as a blanket or loft fibre adds heat, or stops cold getting in.&rdquo;",
     "Insulation adds no energy. It <strong>reduces the rate</strong> at which energy is transferred from the warmer place to the colder place, mainly by trapping air so that conduction is slow and convection cannot happen.")])

apps = applications([
    ("Cooking", "Copper- or aluminium-based pans conduct energy quickly into food; plastic or wooden handles insulate the cook&rsquo;s hand."),
    ("Food and drink", "Vacuum flasks and insulated lunch boxes keep hot food hot and cold drinks cold by reducing conduction, convection and radiation."),
    ("Energy-efficient homes", "Cavity-wall and loft insulation, double glazing and draught excluders cut heating bills; light-coloured walls and good air flow keep homes cool in hot climates."),
    ("Cooling machines", "Car radiators, motorbike engine fins and computer processor coolers use large metal surface areas and moving air to remove energy quickly.")])

summ = summary([
    "Pans are made of metals (good conductors) with wooden or plastic handles (insulators); convection spreads energy through the food or liquid.",
    "A room heater warms the air next to it; the air expands, becomes less dense and rises, setting up a convection current around the room.",
    "A vacuum flask reduces conduction and convection with a vacuum, radiation with silvered surfaces, and convection and evaporation with a stopper.",
    "Buildings lose energy through walls, roof, floors, windows and draughts; insulation that traps air, double glazing and draught-proofing reduce these losses.",
    "A fire warms the room mainly by radiation, while convection carries hot gases up the chimney and draws in fresh air; conduction warms the grate and bricks.",
    "A car radiator removes energy from the engine by conduction into the coolant and through the metal, then to the air by forced convection and radiation from fins with a large surface area."])

terms = key_terms(2, [
    ["Solid / liquid / gas", "Solid: fixed shape and volume. Liquid: fixed volume, takes the shape of its container. Gas: no fixed shape or volume; fills its container."],
    ["Melting / boiling / condensation / solidification", "Changes of state: solid to liquid, liquid to gas (throughout the liquid, at the boiling point), gas to liquid, and liquid to solid."],
    ["Evaporation", "Escape of the more energetic particles from the surface of a liquid at any temperature, which cools the liquid that remains."],
    ["Brownian motion", "The random movement of microscopic particles (such as smoke) caused by collisions with fast-moving, invisible gas or liquid molecules."],
    ["Gas pressure", "Caused by gas particles colliding with the walls of the container; the force per unit area on the walls."],
    ["Absolute zero", "The lowest possible temperature, 0 K or &minus;273 &deg;C, at which the particles have the least possible kinetic energy."],
    ["Kelvin scale", "Temperature T in K = &theta; in &deg;C + 273."],
    ["Boyle&rsquo;s law", "For a fixed mass of gas at constant temperature, pV = constant (Supplement)."],
    ["Thermal expansion", "The increase in size of a solid, liquid or gas when its temperature rises; gases expand most and solids least."],
    ["Internal energy", "The total energy of the particles of an object; it increases when the temperature rises."],
    ["Specific heat capacity", "The energy required per unit mass per unit temperature increase, c = &Delta;E/(m&Delta;&theta;), in J/(kg &deg;C) (Supplement)."],
    ["Melting point / boiling point", "The temperature at which a pure substance melts or boils; it stays constant while the change of state happens."],
    ["Thermal conduction", "Transfer of energy through a material without the material moving, by particle vibrations and, in metals, free electrons."],
    ["Thermal insulator", "A bad thermal conductor, such as plastic, wood, glass, wool or trapped air."],
    ["Convection", "Transfer of energy by the movement of a fluid, caused by density changes when parts of the fluid are heated or cooled."],
    ["Thermal radiation", "Infrared radiation emitted by all objects; it needs no medium and can travel through a vacuum."],
    ["Good emitter / absorber", "Matt black surfaces are the best emitters and absorbers of infrared radiation; shiny silver surfaces are the worst and are good reflectors."]])

prac = practice([
    (p("A saucepan has a copper base and a plastic handle. State why each material is used."),
     "Copper is a good thermal conductor, so energy is conducted quickly from the cooker through the base into the food. Plastic is a thermal insulator (poor conductor), so the handle stays cool enough to hold."),
    (p("An electric heater is placed near the floor on one side of a cold room. Explain how the air on the far side of the room is warmed."),
     "Air next to the heater is heated, expands and becomes less dense, so it rises to the ceiling and spreads across the room. Cooler, denser air sinks on the far side and moves along the floor towards the heater, where it is heated in turn. This convection current carries energy throughout the room."),
    (p("Explain how <strong>each</strong> of these features of a vacuum flask keeps a hot drink hot: (a) the vacuum between the glass walls (b) the silvered surfaces (c) the stopper."),
     "(a) A vacuum has no particles, so no energy can be transferred across it by conduction or convection. &nbsp;(b) Silvered surfaces are poor emitters of infrared radiation and reflect radiation back towards the drink, reducing energy transfer by radiation. &nbsp;(c) The stopper is a poor conductor and stops hot air and vapour escaping, reducing convection and evaporation from the top."),
    (p("0.80 kg of water at 15 &deg;C is heated to 100 &deg;C in a pan on a 1.8 kW electric hot plate. Only 70% of the energy supplied by the hot plate reaches the water. The specific heat capacity of water is 4200 J/(kg &deg;C).") +
     p("(a) Calculate the energy needed to heat the water. &nbsp;(b) Calculate the time taken. &nbsp;(c) State <strong>two</strong> ways the rest of the energy is transferred to the surroundings."),
     "(a) E = mc&Delta;T = 0.80 &times; 4200 &times; 85 = 285 600 J &asymp; 2.9 &times; 10<sup>5</sup> J. &nbsp;(b) Useful power = 0.70 &times; 1800 = 1260 W; t = 285 600 &divide; 1260 = 227 s &asymp; 230 s (about 3.8 minutes). &nbsp;(c) Any two of: heating the pan and the hot plate; convection of air heated by the pan and hot plate; infrared radiation from the hot surfaces; conduction to the surface the hot plate stands on; evaporation of water."),
    (p("A car engine is cooled by water pumped through a radiator at the front of the car.") +
     p("(a) Describe how energy is transferred from the burning fuel to the air outside the car, naming the process at each stage. &nbsp;(b) Explain why the radiator has many thin metal fins. &nbsp;(c) Suggest why an open coal fire is a poor way to heat a room, even though the fire is very hot."),
     "(a) Energy is conducted through the metal of the engine to the water in the channels around the cylinders; the pump carries the hot water to the radiator; energy is conducted through the thin metal pipes into the fins; air flowing past (helped by the fan) is heated and carries the energy away by convection, and the hot fins also emit infrared radiation. &nbsp;(b) Metal is a good conductor, and the many thin fins give a very large surface area, which increases the rate of energy transfer to the air by convection and by radiation. &nbsp;(c) Most of the energy is carried up the chimney by convection in the hot gases and smoke, and cold air is drawn into the room to replace them; only the radiation emitted towards the room warms it.")])

book = bookrefs([dict(section="Topic 2.3 <em>Transfer of thermal energy</em>, 2.3.4 Consequences of thermal energy transfer: kitchen pans, room heating, the vacuum flask, house insulation, fires and car radiators", pages="115&ndash;126")])
res = resources(book, "2.3.4", "23")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 2 Quiz, then Lesson 24: General Properties of Waves",
                     "This completes Topic 2. Test yourself with the Topic 2 Quiz, then begin Topic 3, Waves, where you will learn how waves transfer energy without transferring matter, and meet wavelength, frequency and the wave equation.")]
HTML = lesson(N, "Consequences of Thermal Energy Transfer", "Topic 2: Thermal Physics &middot; Lesson 23", parts)
