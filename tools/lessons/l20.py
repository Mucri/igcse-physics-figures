import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 20
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 20.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.3.1", name="Conduction", page="22",
    core=[("Describe experiments to demonstrate the properties of good thermal conductors and bad thermal conductors (thermal insulators)", "")],
    ext=[("Describe thermal conduction in all solids in terms of atomic or molecular lattice vibrations and also in terms of the movement of free (delocalised) electrons in metallic conductors", ""),
         ("Describe, in terms of particles, why thermal conduction is bad in gases and most liquids", ""),
         ("Know that there are many solids that conduct thermal energy better than thermal insulators but do so less well than good thermal conductors", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 14, 15 and 18 you need:") +
    ul(["the particle model: in a solid the particles are close together and vibrate about fixed positions; in liquids and gases they move about",
        "temperature as a measure of the average kinetic energy of the particles, and internal energy",
        "thermal energy always flows from a hotter region to a colder region"]))

intro = card(h2("Introduction") +
    p("Leave a metal spoon in a pan of boiling soup and the handle soon becomes too hot to hold. Leave a wooden spoon in the same pan for several minutes and its handle stays cool. Energy has been transferred from the hot end of the metal spoon to the cool end, but hardly at all along the wooden spoon.") +
    p("This process is <strong>thermal conduction</strong>: energy is passed through a material from a hotter part to a colder part, without the material itself moving. It continues until all parts are at the same temperature. Conduction is the main way energy is transferred through <strong>solids</strong>, where the particles are packed closely together.") +
    p("In this lesson you will sort materials into good conductors and insulators, describe experiments that compare them, and (for Extended candidates) explain conduction in terms of lattice vibrations and free electrons, and why liquids and gases conduct so badly."))

s1 = card(h2("1. Good Conductors and Thermal Insulators") +
    p("<strong>Good thermal conductors</strong> transfer energy quickly. Nearly all are <strong>metals</strong>: copper, aluminium, silver and gold are the best. This is why pans, radiators and the bases of irons are made of metal.") +
    p("<strong>Bad thermal conductors</strong> are called <strong>thermal insulators</strong>. They transfer energy only slowly. Examples are plastics, wood, glass, rubber, wool, expanded polystyrene, and above all <strong>air</strong> and other gases. Insulators are used to <strong>reduce</strong> unwanted energy transfer: pan handles, oven gloves, wall and loft insulation, clothing.") +
    p("Materials are compared by their <strong>thermal conductivity</strong>: the higher the conductivity, the faster energy is conducted through the material. Solids cover a huge range, and many lie <strong>between</strong> the two extremes (see Section 3).") +
    table(["Material", "Approximate thermal conductivity / W per m per K", "Type"], [
        ["copper", "400", "good conductor (metal)"],
        ["aluminium", "240", "good conductor (metal)"],
        ["steel", "50", "good conductor (metal)"],
        ["glass", "1", "in between"],
        ["brick", "0.7", "in between / poor"],
        ["water", "0.6", "poor (liquid)"],
        ["wood", "0.15", "insulator"],
        ["expanded polystyrene", "0.03", "insulator (mostly trapped air)"],
        ["air", "0.025", "very good insulator (gas)"]]) +
    p("You do not need to learn these numbers, but notice that copper conducts more than ten thousand times better than air. Many good insulators, such as wool, fibreglass and expanded polystyrene, work because they <strong>trap air</strong> in small pockets.") +
    worked(1, p("A table gives these thermal conductivities in W per m per K: silver 430, cork 0.04, iron 80, concrete 1.0, nylon 0.25. The question says: a <em>good conductor</em> has a conductivity above 10, and a <em>thermal insulator</em> has a conductivity below 0.5. Sort the materials.") ,
           p("Good conductors (above 10): <strong>silver, iron</strong>.") +
           p("Thermal insulators (below 0.5): <strong>cork, nylon</strong>.") +
           p("Neither: <strong>concrete</strong> (1.0) conducts better than the insulators but much less well than the metals.") +
           p("Check: always use the rule the question gives you for each category, not your own idea of what &ldquo;good&rdquo; means.", "color:#4A5568;")) +
    note("Take care", "A material that is a good thermal conductor is not &ldquo;cold&rdquo;. A metal bench feels colder than a wooden one at the same temperature because the metal conducts energy away from your hand much faster."))

s2 = card(h2("2. Experiments to Compare Conductors") +
    p("Most experiments heat one part of a material and measure how quickly the temperature rises somewhere else. The faster the rise, the better the conductor.") +
    h3("Rods with wax and pins") +
    ul(["Take rods of different materials (for example copper, aluminium, steel and glass) of the <strong>same length and thickness</strong>.",
        "Fix a drawing pin with a small blob of wax at equal distances along each rod (or coat each rod with a thin layer of wax).",
        "Heat one end of all the rods <strong>equally</strong>, for example by fixing them to the same metal block or putting the ends in the same hot water.",
        "When the wax near a pin melts, the pin falls. Time when each pin falls, or count how many have fallen after the same time.",
        "The pins fall first, and furthest along, on the <strong>best conductor</strong>."]) +
    fig("fig20-1-comparing-conductors.png", 1, "Comparing conductors. All four rods are heated equally at one end. After the same time, copper has lost all five pins and glass none.",
        "Four horizontal rods, copper, aluminium, steel and glass, fixed to the same heated block above a flame. Each rod had five pins stuck on with wax. After the same time: copper 5 fallen, aluminium 3 fallen, steel 1 fallen, glass 0 fallen. Heading: most pins have fallen from the best conductor.", 680) +
    p("For a <strong>fair test</strong> the rods must have the same length and thickness, the pins must be at the same distances with the same amount of wax, and the ends must be heated in the same way.") +
    worked(2, p("In a rods-and-pins experiment, the pin 10 cm from the heated end falls after these times: copper 45 s, aluminium 70 s, brass 110 s, steel 240 s. (a) Put the metals in order, best conductor first. (b) How many times longer did the steel pin take than the copper pin?"),
           p("(a) The shortest time means the fastest energy transfer: <strong>copper, aluminium, brass, steel</strong>.") +
           p("(b) 240 &divide; 45 = 5.33&hellip; &asymp; <strong>5.3 times</strong> as long.") +
           p("Check: a better conductor gives a <em>shorter</em> time, so the order of times is the reverse of the order of conductivity.", "color:#4A5568;")) +
    h3("Water is a poor conductor") +
    p("Put a small piece of ice at the bottom of a test tube of cold water and hold it down with a piece of metal gauze (ice floats). Heat the tube near the <strong>top</strong>. The water at the top boils, but the ice at the bottom does not melt for a long time: very little energy is conducted down through the water.") +
    fig("fig20-2-water-poor-conductor.png", 2, "Water boils at the top of the tube while the ice at the bottom stays frozen: water is a poor thermal conductor.",
        "A test tube of water heated by a Bunsen flame near the top. Bubbles show the water boiling at the top. At the bottom, a piece of ice held down by metal gauze is still solid.", 560) +
    p("Other simple tests: wrap paper tightly round a rod that is half wood and half brass and pass it through a flame; the paper over the wood scorches, but the brass conducts energy away so quickly that the paper over it does not. Or heat one face of a brick (or another slab) and use a thermometer to record how long the far face takes to warm up.") +
    note("Take care", "In the ice experiment the tube is heated at the <strong>top</strong>. Hot water is less dense and stays at the top, so no convection current carries energy down to the ice: the test shows conduction only (convection is Lesson 21)."))

s3 = card(h2("3. Explaining Conduction (Supplement)") +
    h3("Lattice vibrations: all solids") +
    p("In a solid the atoms (or molecules) are held in fixed positions in a <strong>lattice</strong>, but they vibrate about these positions. The higher the temperature, the more vigorously they vibrate. When one end is heated, the atoms there vibrate more. Because the atoms are bonded to their neighbours, the bigger vibrations are passed on to the next atoms, then the next, and the temperature rises along the solid. This <strong>lattice vibration</strong> happens in <strong>all</strong> solids, but it is slow, because the energy is passed from atom to atom in turn. It is the only method in most non-metals, so they are poor conductors.") +
    h3("Free electrons: metals") +
    p("Metals also contain <strong>free (delocalised) electrons</strong> that are not tied to any one atom and move about throughout the metal. Electrons in the hot region gain kinetic energy and move quickly into colder parts, where they collide with the ions and make them vibrate more. This carries energy far faster than lattice vibrations alone, which is why metals are much better conductors. (The same free electrons make metals good <strong>electrical</strong> conductors.)") +
    fig("fig20-3-conduction-mechanisms.png", 3, "(a) In a non-metal, energy is passed along only by lattice vibrations. (b) In a metal, free electrons also carry energy quickly from the hot end to the cold end.",
        "Two grids of atoms with a hot end on the left and a cold end on the right. Dashed rings around the atoms show vibration, largest at the hot end and none at the cold end. Panel (a) non-metal: lattice vibrations only, energy passed atom to atom slowly, thin energy arrow. Panel (b) metal: the same grid with rows of blue free electrons moving to the right along arrows, and a thick energy arrow labelled faster.", 680) +
    h3("Why liquids and gases conduct badly") +
    ul(["In a <strong>gas</strong> the particles are very far apart and collide only rarely, so energy is hardly passed on by collisions between them. Gases are the worst conductors.",
        "In a <strong>liquid</strong> the particles are close, but slightly further apart than in a solid and not held in a fixed lattice. They move about, so energetic particles do not stay in place to pass vibrations along, and conduction is limited. Most liquids are poor conductors (mercury and other liquid metals are exceptions because they have free electrons)."]) +
    h3("Solids in between") +
    p("Many solids, such as glass, brick, concrete and stone, conduct thermal energy <strong>better than thermal insulators</strong> (like wood, plastic foam or air) <strong>but less well than good conductors</strong> (metals). They have no free electrons, so they rely on lattice vibrations, but their tightly bonded lattices pass vibrations along better than very poor conductors do.") +
    worked(3, p("A metal door handle and a wooden door are both at 15 &deg;C. Explain, in terms of particles, why the handle feels colder when you touch it."),
           p("Your hand is warmer (about 33 &deg;C) than both, so energy is conducted from your hand into each material.") +
           p("The metal contains <strong>free electrons</strong> that carry energy quickly away from the point of contact, as well as lattice vibrations. Wood has only lattice vibrations, so energy is conducted away slowly and the wood surface soon warms up to near skin temperature.") +
           p("Energy leaves your hand much <strong>faster</strong> into the metal, so it feels colder, even though both are at the same temperature.") +
           p("Check: your skin senses the rate of energy loss, not the temperature of the object.", "color:#4A5568;")) +
    note("Take care", "Do not say the particles &ldquo;get bigger&rdquo; or that &ldquo;heat particles&rdquo; travel along the rod. The atoms vibrate more, and in metals the free electrons move faster; the energy is passed on, not a substance."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Metal objects are colder than wooden objects in the same room.&rdquo;",
     "Objects left in the same room reach the <strong>same temperature</strong>. Metal only <strong>feels</strong> colder because it is a good conductor and transfers energy away from your warm hand faster."),
    ("&ldquo;Insulators keep things warm because they give out heat, or they stop the cold getting in.&rdquo;",
     "Insulators do not produce energy, and &ldquo;cold&rdquo; does not flow. Insulators simply <strong>slow down</strong> the transfer of thermal energy from the hotter place to the colder place, in either direction: a cool box keeps drinks cold for the same reason a jacket keeps you warm.")])

apps = applications([
    ("Cooking pans", "Pans are made of aluminium, copper or steel so energy is conducted quickly to the food; their handles are wood or plastic so they stay cool enough to hold."),
    ("Building insulation", "Fibreglass in lofts, foam in cavity walls and double glazing all use trapped air or gas, a very poor conductor, to slow energy loss from homes."),
    ("Heat sinks", "Computer processors and LED lamps are fixed to copper or aluminium heat sinks that conduct energy quickly away from the hot chip."),
    ("Clothing and animals", "Woollen clothes, down jackets, feathers and fur trap layers of air close to the body, reducing conduction of energy to the cold surroundings.")])

summ = summary([
    "Thermal conduction transfers energy through a material from hotter to colder parts without the material moving; it is the main transfer in solids.",
    "Good thermal conductors (mainly metals) transfer energy quickly; thermal insulators (plastics, wood, wool, air) transfer it slowly.",
    "Compare conductors by heating one end of equal rods and timing how quickly wax melts or pins fall further along; the water and ice tube shows water is a poor conductor.",
    "<strong>Supplement:</strong> in all solids energy is passed on by lattice vibrations; metals also have free (delocalised) electrons that carry energy quickly.",
    "<strong>Supplement:</strong> gases conduct very badly because their particles are far apart; liquids conduct badly because their particles are further apart and not in a fixed lattice.",
    "<strong>Supplement:</strong> many solids (glass, brick, concrete) conduct better than insulators but less well than good conductors."])

prac = practice([
    (p("From this list, state the <strong>two</strong> best thermal conductors and the <strong>two</strong> best thermal insulators: copper, expanded polystyrene, glass, aluminium, air."),
     "Best conductors: copper and aluminium. Best insulators: air and expanded polystyrene (glass is in between)."),
    (p("Describe an experiment to show which of three rods, made of copper, steel and glass, is the best thermal conductor. Include how you would make it a fair test."),
     "Fix pins with wax (or a wax coating) at equal distances along rods of the same length and thickness. Heat one end of each rod equally, e.g. attached to the same block over a flame or in the same hot water. Time how long the pins take to fall (or see how many fall in the same time). The rod whose pins fall first and furthest along, copper, is the best conductor. Fair test: same length and thickness, same distances and amount of wax, same heating."),
    (p("A saucepan has a copper base and a plastic handle.") +
     p("(a) Explain why copper is used for the base. &nbsp;(b) Explain why the handle is plastic. &nbsp;(c) Suggest why a pan handle with small air holes in it stays even cooler."),
     "(a) Copper is a very good thermal conductor, so energy is transferred quickly from the hob to the food. &nbsp;(b) Plastic is a thermal insulator: little energy is conducted to the handle, so it stays cool enough to hold. &nbsp;(c) Air is an even poorer conductor than plastic, so trapped air reduces conduction along the handle further."),
    (p("<strong>(Extended)</strong> Explain, in terms of particles, why metals are much better thermal conductors than non-metals such as glass."),
     "In all solids, atoms vibrate more at the heated end and pass the vibrations on to neighbouring atoms (lattice vibrations), but this is slow. Metals also contain free (delocalised) electrons. These gain kinetic energy at the hot end, move quickly through the metal and collide with ions further along, making them vibrate more. This transfers energy much faster, so metals conduct better."),
    (p("<strong>(Extended)</strong> A student puts ice at the bottom of a test tube of water, holds it down with metal gauze and heats the tube near the top. The water at the top boils but the ice does not melt.") +
     p("(a) Explain, in terms of particles, why water is a poor thermal conductor. &nbsp;(b) Explain why the ice must be held down. &nbsp;(c) Suggest why the tube is heated at the top and not at the bottom."),
     "(a) Water particles are further apart than in a solid and are not held in a fixed lattice; they move about, so vibrations are not passed along efficiently from particle to particle. &nbsp;(b) Ice is less dense than water, so it would float up to the hot region at the top and melt there. &nbsp;(c) Hot water is less dense and stays at the top, so no convection current carries energy down to the ice; only conduction (which is slow) can reach it. Heating at the bottom would set up convection currents.")])

book = bookrefs([dict(section="Topic 2.3 <em>Transfer of thermal energy</em>, 2.3.1 Conduction: good and bad thermal conductors, experiments, lattice vibrations and free electrons, liquids and gases", pages="115&ndash;126")])
res = resources(book, "2.3.1", "22")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 21: Convection",
                     "You will see why liquids and gases transfer energy by moving, explain convection currents with density changes, and describe experiments that show them.")]
HTML = lesson(N, "Conduction", "Topic 2: Thermal Physics &middot; Lesson 20", parts)
