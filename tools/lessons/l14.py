import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 14
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 14.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.1.1", name="States of matter", page="19",
    core=[("Know the distinguishing properties of solids, liquids and gases", ""),
          ("Know the terms for the changes in state between solids, liquids and gases (gas to solid and solid to gas transfers are not required)", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("This is the first lesson of Topic 2. From Topic 1 you need:") +
    ul(["density = mass &divide; volume (&rho; = m/V), from Lesson 4",
        "temperatures measured in degrees Celsius (&deg;C) with a thermometer",
        "the idea that energy can be transferred to or from an object by heating (Lesson 9)"]))

intro = card(h2("Introduction") +
    p("What is everything made of? More than 2500 years ago the Greek thinker <strong>Thales of Miletus</strong> noticed that everything around him was either a solid, a liquid or a gas, and that water could change between all three: ice melts into water, and a puddle slowly disappears into the air. He suggested that everything in the Universe was made of water in different arrangements.") +
    p("Thales never tested his idea with experiments, and we now know that everything is not made of water. But his key insight survives: the same substance can exist in different <strong>states</strong>, and it behaves differently in each one. All the materials of the Universe are called <strong>matter</strong>.") +
    p("In this lesson you will learn the properties that distinguish solids, liquids and gases, and the correct names for the changes of state between them. In Lesson 15 you will explain these properties using particles."))

s1 = card(h2("1. Solids, Liquids and Gases") +
    p("Most matter around us is in one of three <strong>states</strong>: solid, liquid or gas. Each state has its own distinguishing properties (Figure 14.1).") +
    ul(["<strong>Solids</strong> have a fixed shape and a fixed volume. Their shape can be changed only when forces act on them (squashing, stretching or bending). They are usually dense compared with gases, and they are very difficult to compress.",
        "<strong>Liquids</strong> have a fixed volume but no fixed shape. They flow and can be poured from one container to another; in a container they flow to the bottom and take the shape of the lower part of it. Like solids, they are very difficult to compress.",
        "<strong>Gases</strong> have no fixed shape and no fixed volume. They flow even more easily than liquids, but instead of settling at the bottom they spread out to fill the whole container. Gases are easy to compress: their volume can be decreased a lot. Their density is very low."]) +
    fig("fig14-1-three-states.png", 1, "A solid keeps its own shape; a liquid flows to the bottom of its container; a gas spreads out to fill the whole of a closed container.",
        "Three containers. Left: a grey block sitting in an open container, labelled solid, fixed shape and volume, hard to compress. Middle: blue liquid filling the bottom part of an open container with a flat surface, labelled liquid, flows to the bottom, fixed volume, hard to compress. Right: a closed container with a lid, with orange dots spread evenly through the whole space, labelled gas, fills the whole container, easy to compress.", 700) +
    table(["Property", "Solid", "Liquid", "Gas"], [
        ["Shape", "fixed", "takes the shape of the container (lower part)", "fills the whole container"],
        ["Volume", "fixed", "fixed", "not fixed: expands to fill the container"],
        ["Flow", "does not flow", "flows", "flows very easily"],
        ["Compressibility", "very hard to compress", "very hard to compress", "easy to compress"],
        ["Density", "high", "high (usually a little lower than the solid)", "very low"]]) +
    p("Many simple substances can exist in all three states at different temperatures. Water is solid ice below 0 &deg;C, liquid water between 0 &deg;C and 100 &deg;C, and a gas (water vapour or steam) when it boils at 100 &deg;C. The states behave very differently: an ice cube dropped into a glass may crack the glass, but liquid water simply splashes and flows back together, even though both are made of exactly the same water molecules.") +
    worked(1, p("Two plastic syringes are sealed at the nozzle. Syringe A is full of air; syringe B is completely full of water with no air bubbles. A student pushes hard on each plunger. Describe and explain what happens."),
           p("<strong>Syringe A</strong>: the plunger moves in a long way, because a gas is easy to compress: its volume decreases.") +
           p("<strong>Syringe B</strong>: the plunger hardly moves at all, because a liquid is very difficult to compress.") +
           p("Check: you can try this with a sealed plastic bottle: an empty one (full of air) squashes easily even with the lid on; one completely full of water does not.", "color:#4A5568;")) +
    worked(2, p("1.0 cm<sup>3</sup> of liquid water at 100 &deg;C turns into about 1700 cm<sup>3</sup> of steam at the same temperature. The mass stays 1.0 g. Calculate the density of (a) the liquid water (b) the steam, in g/cm<sup>3</sup>, and comment on your answers."),
           p("(a) &rho; = m &divide; V = 1.0 &divide; 1.0 = <strong>1.0 g/cm<sup>3</sup></strong>.") +
           p("(b) &rho; = 1.0 &divide; 1700 = 0.000 59 g/cm<sup>3</sup> = <strong>5.9 &times; 10<sup>&minus;4</sup> g/cm<sup>3</sup></strong>.") +
           p("The same mass of water takes up about 1700 times more space as a gas, so the gas is about 1700 times less dense. This is why gases have very low densities.") +
           p("Check: the mass does not change when the state changes; only the volume (and so the density) does.", "color:#4A5568;")) +
    note("Take care", "&ldquo;A liquid takes the shape of its container&rdquo; is only half the story: it has a <strong>fixed volume</strong> and settles at the bottom. Only a <strong>gas</strong> fills the whole container."))

s2 = card(h2("2. Changes of State") +
    p("When a substance is heated or cooled enough, it can change from one state to another. Each change has its own name (Figure 14.2):") +
    table(["Change", "Name", "Energy"], [
        ["solid &rarr; liquid", "<strong>melting</strong>", "energy supplied (heating)"],
        ["liquid &rarr; solid", "<strong>freezing</strong> (solidifying)", "energy removed (cooling)"],
        ["liquid &rarr; gas", "<strong>boiling</strong> (throughout the liquid) or <strong>evaporation</strong> (from the surface only)", "energy supplied"],
        ["gas &rarr; liquid", "<strong>condensation</strong> (condensing)", "energy removed"]]) +
    fig("fig14-2-changes-of-state.png", 2, "The changes of state between solids, liquids and gases. Red arrows need energy to be supplied; blue arrows need energy to be removed.",
        "Three dark boxes: solid at bottom left, liquid at the top, gas at bottom right. A red arrow from solid to liquid is labelled melting; a blue arrow from liquid to solid is labelled freezing (solidifying). A red arrow from liquid to gas is labelled boiling or evaporation; a blue arrow from gas to liquid is labelled condensation. Key: red arrow, energy supplied (heating); blue arrow, energy removed (cooling).", 680) +
    p("The temperature at which a solid melts is its <strong>melting point</strong>. A liquid freezes at the same temperature, so this is also its <strong>freezing point</strong>. Similarly, a liquid boils at its <strong>boiling point</strong>, and the gas condenses back to a liquid at the same temperature. For a <strong>pure</strong> substance these changes happen at fixed temperatures: pure water melts at 0 &deg;C and boils at 100 &deg;C (at normal atmospheric pressure).") +
    p("<strong>Evaporation</strong> is different from boiling: it happens only at the surface of a liquid and at any temperature, which is why a puddle dries up on a warm day without boiling. You will study evaporation in detail in Lesson 19.") +
    table(["Substance", "Melting point / &deg;C", "Boiling point / &deg;C"], [
        ["oxygen", "&minus;219", "&minus;183"],
        ["ethanol", "&minus;114", "78"],
        ["mercury", "&minus;39", "357"],
        ["water", "0", "100"],
        ["iron", "1538", "2862"]]) +
    worked(3, p("Use the table to state whether ethanol is a solid, a liquid or a gas at (a) &minus;120 &deg;C (b) 20 &deg;C (c) 90 &deg;C. Name the change of state when ethanol vapour is cooled from 90 &deg;C to 20 &deg;C."),
           p("(a) &minus;120 &deg;C is below the melting point (&minus;114 &deg;C): <strong>solid</strong>.") +
           p("(b) 20 &deg;C is between &minus;114 &deg;C and 78 &deg;C: <strong>liquid</strong>.") +
           p("(c) 90 &deg;C is above the boiling point (78 &deg;C): <strong>gas</strong>.") +
           p("Cooling from 90 &deg;C to 20 &deg;C passes through 78 &deg;C, so the vapour turns into a liquid: <strong>condensation</strong>.") +
           p("Check: below the melting point &rarr; solid; between the two points &rarr; liquid; above the boiling point &rarr; gas.", "color:#4A5568;")) +
    note("Take care", "At IGCSE you need only the four changes between neighbouring states. Changes directly from gas to solid or from solid to gas are not required. Do not write &ldquo;evaporating&rdquo; for a gas turning into a liquid: that is <strong>condensing</strong>."))

s3 = card(h2("3. Materials That Are Hard to Classify") +
    p("Not every material fits neatly into one state. <strong>Jelly</strong> keeps its shape for a while, like a solid, but it is not rigid and wobbles when touched. A <strong>sponge</strong> is a solid, but it contains many pockets of air, so the whole sponge can be squashed easily even though its solid part cannot. Toothpaste, sand and foam are other examples of materials with properties between those of two states, or made of parts in different states.") +
    p("When a substance changes state, the substance itself does not change. As an ice cube melts, its water molecules stay exactly the same; they simply behave differently because the forces holding them together have changed. In the next lesson you will use this <strong>particle model</strong> to explain every property in the table in Section 1.") +
    worked(4, p("A student says: &ldquo;Sand can be poured from a bucket, so sand is a liquid.&rdquo; Explain why the student is wrong."),
           p("Each grain of sand is a <strong>solid</strong>: it has a fixed shape and volume and cannot be compressed. Sand only seems to flow because the many tiny grains slide over one another. A pile of sand also does not settle with a flat, level surface as a liquid does.") +
           p("Check: look at the properties of a single piece of the material, not of a heap of pieces.", "color:#4A5568;")) +
    note("Take care", "Classify a material by its <strong>properties</strong> (shape, volume, flow, compressibility), not by how it looks. A gas may be invisible, but a room that looks empty is full of a mixture of gases."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;When ice melts, it turns into a different substance.&rdquo;",
     "Ice, liquid water and steam are all the <strong>same substance</strong> made of the same water molecules. A change of state changes how the particles are arranged and move, not what they are."),
    ("&ldquo;Liquids are easy to compress because they can change shape.&rdquo;",
     "Changing shape and changing volume are different. A liquid changes shape easily by flowing, but its <strong>volume</strong> hardly changes when it is squashed: liquids are very difficult to compress. Only gases are easy to compress.")])

apps = applications([
    ("Hydraulic brakes", "Car brakes use a liquid (brake fluid) because liquids are almost impossible to compress: pushing the pedal moves the fluid, which pushes the brake pads straight away."),
    ("Gas cylinders", "Gases are easy to compress, so a large volume of gas, such as oxygen for hospitals or air for divers, can be stored in a small, strong cylinder."),
    ("Metal casting", "Metals are melted, poured into a mould as a liquid that flows into every corner, then left to freeze (solidify) into a solid with a fixed shape."),
    ("Rain and the water cycle", "Water evaporates from oceans, the vapour condenses into droplets in clouds, falls as rain, and may freeze into ice or snow in cold regions.")])

summ = summary([
    "Matter exists in three states: solid, liquid and gas.",
    "Solids have a fixed shape and volume, do not flow and are very hard to compress.",
    "Liquids have a fixed volume but flow to take the shape of the bottom of their container; they are very hard to compress.",
    "Gases have no fixed shape or volume, fill their container, flow easily, are easy to compress and have a very low density.",
    "Changes of state: <strong>melting</strong> (solid &rarr; liquid), <strong>freezing</strong> or solidifying (liquid &rarr; solid), <strong>boiling</strong> or <strong>evaporation</strong> (liquid &rarr; gas) and <strong>condensation</strong> (gas &rarr; liquid).",
    "A pure substance melts and freezes at the same temperature, and boils and condenses at the same temperature; pure water melts at 0 &deg;C and boils at 100 &deg;C."])

prac = practice([
    (p("State <strong>two</strong> properties of a gas that are different from the properties of a liquid."),
     "Any two: a gas fills the whole container (a liquid settles at the bottom); a gas has no fixed volume (a liquid has a fixed volume); a gas is easy to compress (a liquid is very hard to compress); a gas has a much lower density."),
    (p("State the name of each change of state.") +
     p("(a) Butter turns into a liquid in a hot pan. &nbsp;(b) Droplets of water form on the outside of a cold can of drink. &nbsp;(c) Molten wax turns solid as a candle cools."),
     "(a) melting &nbsp;(b) condensation &nbsp;(c) freezing (solidifying)"),
    (p("The melting point of mercury is &minus;39 &deg;C and its boiling point is 357 &deg;C.") +
     p("(a) State whether mercury is a solid, liquid or gas at (i) 25 &deg;C (ii) &minus;50 &deg;C (iii) 400 &deg;C. &nbsp;(b) State the freezing point of mercury."),
     "(a) (i) liquid (ii) solid (iii) gas &nbsp;(b) &minus;39 &deg;C (the freezing point equals the melting point)"),
    (p("1 cm<sup>3</sup> of water turns into about 1700 cm<sup>3</sup> of steam when it boils. A pan boils away 250 cm<sup>3</sup> of water.") +
     p("(a) Calculate the volume of steam produced, in m<sup>3</sup> (1 m<sup>3</sup> = 1 000 000 cm<sup>3</sup>). &nbsp;(b) Explain why the density of the steam is much lower than the density of the water."),
     "(a) 250 &times; 1700 = 425 000 cm<sup>3</sup> = 0.43 m<sup>3</sup> (0.425 m<sup>3</sup>) &nbsp;(b) The mass is the same but the volume is about 1700 times larger, so the density (mass &divide; volume) is about 1700 times smaller."),
    (p("A plastic bottle with its lid screwed on can be squashed easily when it is empty, but not when it is completely full of water.") +
     p("(a) Explain this observation in terms of the properties of liquids and gases. &nbsp;(b) Suggest why a bottle full of water with a large air bubble at the top can be squashed a little."),
     "(a) The empty bottle is full of air, a gas, which is easy to compress, so its volume can be decreased. Water is a liquid, which is very difficult to compress, so the volume (and the bottle) hardly changes. &nbsp;(b) The air bubble is a gas: it is compressed into a smaller volume, while the water&rsquo;s volume stays the same.")])

book = bookrefs([dict(section="Topic 2.1 <em>Kinetic particle model of matter</em>, 2.1.1 States of matter: properties of solids, liquids and gases, changes of state", pages="86&ndash;99")])
res = resources(book, "2.1.1", "19")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 15: Particle Model",
                     "You will explain the properties of solids, liquids and gases using particles, link particle motion to temperature and absolute zero, explain gas pressure, and see the evidence of Brownian motion.")]
HTML = lesson(N, "States of Matter", "Topic 2: Thermal Physics &middot; Lesson 14", parts)
