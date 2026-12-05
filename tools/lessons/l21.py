import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 21
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 21.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.3.2", name="Convection", page="22",
    core=[("Know that convection is an important method of thermal energy transfer in liquids and gases", ""),
          ("Explain convection in liquids and gases in terms of density changes and describe experiments to illustrate convection", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("From Lessons 4, 15, 17 and 20 you need:") +
    ul(["density &rho; = m/V, and that a less dense fluid floats on (rises through) a denser one",
        "the particle model of liquids and gases: the particles move about freely",
        "most substances expand when heated, so the same mass takes up a larger volume",
        "liquids and gases are poor thermal conductors"]))

intro = card(h2("Introduction") +
    p("Hold your hand above a candle flame (not too close!) and you feel hot air rising, yet beside the flame at the same distance you feel very little. Liquids and gases are poor conductors (Lesson 20), so how does a radiator warm a whole room, or a kettle element heat all the water above it?") +
    p("The answer is <strong>convection</strong>: the heated fluid itself <strong>moves</strong>, carrying its energy with it. Warm fluid rises, cool fluid sinks, and a circulating <strong>convection current</strong> spreads energy through the whole liquid or gas. Convection drives everything from the water in a pan to sea breezes, ocean currents and hurricanes.") +
    p("In this lesson you will explain convection using density changes, describe experiments that show convection currents in water and in air, and apply the idea to everyday situations."))

s1 = card(h2("1. Convection and Density") +
    p("<strong>Convection</strong> is the transfer of thermal energy by the movement of the fluid itself. It is an important method of thermal energy transfer in <strong>liquids and gases</strong> (fluids). It cannot happen in solids, because the particles of a solid are held in fixed positions and cannot flow from place to place.") +
    p("How a convection current forms when a fluid is heated from below:") +
    ul(["The fluid near the heat source is heated. Its particles move faster and, on average, further apart, so the fluid <strong>expands</strong>.",
        "The same mass now takes up a larger volume, so its <strong>density decreases</strong> (&rho; = m/V).",
        "The warmer, less dense fluid <strong>rises</strong> through the cooler, denser fluid around it, just as a less dense object floats.",
        "Cooler, denser fluid <strong>sinks</strong> to take its place and is heated in turn.",
        "At the top, the warm fluid spreads out, cools, contracts, becomes denser again and sinks.",
        "The result is a continuous circulation, a <strong>convection current</strong>, which carries energy through the whole fluid."]) +
    formula("heated fluid expands &rarr; density decreases &rarr; rises; &nbsp;cooled fluid contracts &rarr; density increases &rarr; sinks",
            "Convection depends on density differences, so it needs gravity and a fluid that can flow.") +
    worked(1, p("The air in a room has a mass of 60 kg and a volume of 50 m<sup>3</sup>. A heater warms some of the air, and that 60 kg would expand to fill 52 m<sup>3</sup>. (a) Calculate the density of the air before and after heating. (b) Explain what the warm air does."),
           p("(a) Before: &rho; = m/V = 60 &divide; 50 = <strong>1.2 kg/m<sup>3</sup></strong>. After: &rho; = 60 &divide; 52 = 1.153&hellip; &asymp; <strong>1.15 kg/m<sup>3</sup></strong>.") +
           p("(b) The warm air is less dense than the cooler air around it, so it <strong>rises</strong> towards the ceiling. Cooler, denser air sinks to replace it, setting up a convection current.") +
           p("Check: the mass is unchanged; only the volume grows, so the density must fall.", "color:#4A5568;")) +
    note("Take care", "Do not write &ldquo;heat rises&rdquo;. Heat (thermal energy) is not a substance; it is the <strong>warm fluid</strong> that rises because it is less dense. And the particles do not get bigger: they move further apart."))

s2 = card(h2("2. Experiments to Show Convection") +
    h3("Convection in water") +
    ul(["Fill a large beaker with cold water and let it settle.",
        "Using a straw or tweezers, carefully drop a single crystal of potassium manganate(VII) (potassium permanganate) to the bottom, against one side.",
        "Heat the beaker gently with a small flame directly under the crystal.",
        "Streams of purple dye rise from the crystal above the flame, spread across the top of the water, sink down the far side and return along the bottom: the dye traces the convection current."]) +
    fig("fig21-1-convection-in-water.png", 1, "A convection current in water, traced by purple dye from a crystal at the bottom above the flame.",
        "A beaker of water on a tripod gauze heated by a flame under its bottom left corner, where a purple crystal sits. A purple loop of arrows goes up the left side, right along the top, down the right side and left along the bottom. Left label: hot water expands, less dense, rises. Right label: water cools, becomes denser, sinks.", 600) +
    h3("Convection in air") +
    ul(["Use a box with a glass front and two chimneys. Stand a lit candle under one chimney.",
        "Hold smouldering paper or a smoking taper over the <strong>other</strong> chimney.",
        "The smoke is drawn <strong>down</strong> that chimney, across the box, and <strong>up</strong> the chimney above the candle.",
        "The candle heats the air above it; this air expands, becomes less dense and rises up its chimney. Cooler, denser air (carrying the smoke) is drawn in through the other chimney to replace it."]) +
    fig("fig21-2-smoke-chimneys.png", 2, "Smoke shows the convection current in air: it sinks down the cold chimney and rises up the chimney above the candle.",
        "A box with two open chimneys. A candle burns under the left chimney. Smouldering paper is held over the right chimney. A dashed grey arrow shows the smoke going down the right chimney, along the bottom of the box to the candle and up the left chimney. Labels: cool air and smoke sink; hot air and smoke rise.", 600) +
    p("Other ways to see convection: watch the shimmering air above a hot road or radiator, or hang a paper spiral above a heater and watch it turn in the rising warm air.") +
    worked(2, p("In the beaker experiment, a student puts the crystal in the centre of the beaker and heats the centre of the base. Describe the movement of the purple dye."),
           p("The heated water above the centre becomes less dense and rises straight up the middle, carrying the dye.") +
           p("At the surface it spreads out towards <strong>both</strong> sides, cools, becomes denser and sinks down <strong>both</strong> sides of the beaker, then moves back along the bottom to the centre.") +
           p("So there are <strong>two</strong> circulating loops, one on each side of the centre.") +
           p("Check: hot fluid always rises above the heat source; cooled fluid sinks wherever it is furthest from it.", "color:#4A5568;")) +
    note("Take care", "In descriptions of experiments, name what you see (the purple streams, the smoke) <strong>and</strong> explain it with density: heated fluid expands, becomes less dense and rises; cooler, denser fluid sinks to replace it."))

s3 = card(h2("3. Convection Around Us") +
    p("Convection is responsible for most large-scale movement in air and water, from small draughts in a room to winds, ocean currents and hurricanes.") +
    h3("Sea breezes and land breezes") +
    p("During the day the land warms up faster than the sea. Air above the land is heated, expands, becomes less dense and rises; cooler air from over the sea moves in to replace it. This onshore wind is a <strong>sea breeze</strong>. At night the land cools faster than the sea, so the air above the warmer sea rises and air flows out from the land: a <strong>land breeze</strong>.") +
    fig("fig21-3-sea-and-land-breezes.png", 3, "(a) By day, warm air rises over the land and a sea breeze blows onto the shore. (b) At night, warm air rises over the sea and a land breeze blows out to sea.",
        "Two panels showing land on the left and sea on the right with a circulating loop of air above. (a) Day, with a sun: warm air rises over the land, cool air sinks over the sea, and the bottom of the loop, labelled sea breeze, moves from sea to land. (b) Night, with a moon: warm air rises over the sea, cool air sinks over the land, and the bottom of the loop, labelled land breeze, moves from land to sea.", 700) +
    h3("Where to put heaters and coolers") +
    ul(["A kettle&rsquo;s heating element is at the <strong>bottom</strong>: heated water rises and the convection current heats all the water.",
        "A room heater is placed <strong>low down</strong>: warm air rises from it and circulates around the room.",
        "The cooling unit of a fridge, and an air conditioner, is placed near the <strong>top</strong>: cooled air becomes denser and sinks, and warmer air rises to be cooled.",
        "Ice floats on water because it is less dense; in the same way, warm water and warm air float on top of cooler, denser layers."]) +
    worked(3, p("A hot-air balloon has a volume of 2800 m<sup>3</sup>. The air outside has a density of 1.20 kg/m<sup>3</sup>. The burner heats the air inside to a density of 0.95 kg/m<sup>3</sup>. (a) Calculate the mass of air inside the balloon before and after heating. (b) State the mass of air pushed out of the balloon by heating. (c) Explain why the balloon rises."),
           p("(a) Before: m = &rho;V = 1.20 &times; 2800 = <strong>3360 kg</strong>. After: m = 0.95 &times; 2800 = <strong>2660 kg</strong>.") +
           p("(b) 3360 &minus; 2660 = <strong>700 kg</strong> of air has been pushed out as the heated air expanded.") +
           p("(c) The hot air inside is less dense than the cooler air outside, so the balloon full of hot air rises through the denser air around it, just as warm air rises in a convection current, as long as the mass of the balloon, basket and passengers is less than about 700 kg.") +
           p("Check: rearranging &rho; = m/V gives m = &rho;V; the volume stays the same because the balloon&rsquo;s size is fixed.", "color:#4A5568;")) +
    note("Take care", "Convection needs the fluid to be free to move. Trapping air in small pockets (fibreglass, foam, feathers) stops convection currents, which is why trapped air is such a good insulator."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Heat rises.&rdquo;",
     "Thermal energy can be transferred in any direction (conduction and radiation go downwards too). In convection it is the <strong>warmer, less dense fluid</strong> that rises, carrying energy with it, while cooler, denser fluid sinks."),
    ("&ldquo;When a fluid is heated its particles get bigger, so it expands.&rdquo;",
     "The particles stay the same size. They move faster and, on average, <strong>further apart</strong>, so the same mass takes up more volume and the density falls.")])

apps = applications([
    ("Home heating", "Radiators and convector heaters warm the air next to them; the warm air rises and a convection current carries energy around the whole room."),
    ("Kettles and hot-water tanks", "Heating elements sit at the bottom so heated water rises; hot water is drawn off from the top of a hot-water tank."),
    ("Weather and gliding", "Sea breezes, thunderstorms and hurricanes are driven by convection. Glider pilots and birds circle in rising warm air (thermals) to gain height."),
    ("Refrigerators", "The cooling unit is at the top: cooled air sinks and warmer air rises to it, so a convection current cools the whole compartment.")])

summ = summary([
    "Convection is the transfer of thermal energy by the movement of a fluid; it is an important method of transfer in liquids and gases, but cannot happen in solids.",
    "Heated fluid expands, its density decreases and it rises; cooler, denser fluid sinks to replace it, forming a convection current.",
    "A crystal of potassium manganate(VII) in heated water, or smoke in a box with two chimneys over a candle, shows convection currents.",
    "Sea breezes (day) and land breezes (night) are convection currents caused by land and sea warming and cooling at different rates.",
    "Heaters are placed low and coolers high so that convection currents circulate the fluid."])

prac = practice([
    (p("State the <strong>two</strong> states of matter in which convection can occur, and explain why it cannot occur in a solid."),
     "Liquids and gases. In a solid the particles are held in fixed positions and cannot flow from place to place, so the material cannot move to carry energy."),
    (p("Explain, in terms of density, how a heater placed near the floor warms the air throughout a room."),
     "Air next to the heater is heated and expands, so its density decreases. The less dense warm air rises towards the ceiling. Cooler, denser air sinks to take its place near the heater and is heated in turn. A convection current circulates the air, carrying energy around the room."),
    (p("Describe an experiment to show a convection current in water. State what you would see."),
     "Place a crystal of potassium manganate(VII) at the bottom of a beaker of cold water, against one side. Heat gently with a small flame directly under the crystal. Purple streams rise above the flame, spread across the top, sink down the other side and return along the bottom, showing the circulating convection current."),
    (p("1.0 kg of water has a volume of 1.002 &times; 10<sup>&minus;3</sup> m<sup>3</sup> at 20 &deg;C and 1.029 &times; 10<sup>&minus;3</sup> m<sup>3</sup> at 80 &deg;C.") +
     p("(a) Calculate the density of the water at each temperature. &nbsp;(b) Use your answers to explain why hot water collects at the top of a hot-water tank."),
     "(a) At 20 &deg;C: &rho; = 1.0 &divide; (1.002 &times; 10<sup>&minus;3</sup>) = 998 kg/m<sup>3</sup>. At 80 &deg;C: &rho; = 1.0 &divide; (1.029 &times; 10<sup>&minus;3</sup>) = 972 kg/m<sup>3</sup>. &nbsp;(b) Hot water is less dense than cold water, so it rises above (floats on) the colder, denser water and collects at the top of the tank."),
    (p("On a sunny day at the coast, a gentle wind blows from the sea onto the land. At night the wind direction reverses.") +
     p("(a) Explain why the wind blows from the sea during the day. &nbsp;(b) Suggest why the wind reverses at night."),
     "(a) The land warms up faster than the sea in sunlight. Air above the land is heated, expands, becomes less dense and rises. Cooler, denser air from over the sea moves in to replace it, forming a sea breeze (part of a convection current). &nbsp;(b) At night the land cools faster than the sea, so the sea is warmer. Air above the sea is heated, becomes less dense and rises, and cooler air flows from the land out to sea: a land breeze.")])

book = bookrefs([dict(section="Topic 2.3 <em>Transfer of thermal energy</em>, 2.3.2 Convection: convection in fluids, convection currents and density, experiments, sea breezes", pages="115&ndash;126")])
res = resources(book, "2.3.2", "22")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 22: Radiation",
                     "You will learn how energy travels as infrared radiation, even through a vacuum, and how surface colour and texture affect emission and absorption.")]
HTML = lesson(N, "Convection", "Topic 2: Thermal Physics &middot; Lesson 21", parts)
