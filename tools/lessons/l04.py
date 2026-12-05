import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 4
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 4.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.4", name="Density", page="14",
    core=[("Define density as mass per unit volume; recall and use the equation &rho; = m/V", ""),
          ("Describe how to determine the density of a liquid, of a regularly shaped solid and of an irregularly shaped solid which sinks in a liquid (volume by displacement), including appropriate calculations", ""),
          ("Determine whether an object floats based on density data", "")],
    ext=[("Determine whether one liquid will float on another liquid based on density data given that the liquids do not mix", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 1 and 3 you need:") +
    ul(["reading a measuring cylinder at the bottom of the meniscus, and the displacement method for the volume of a stone",
        "units of volume: 1 cm<sup>3</sup> = 1 ml, 1 litre = 1000 cm<sup>3</sup>, 1 m<sup>3</sup> = 1 000 000 cm<sup>3</sup>",
        "mass as the quantity of matter in an object, measured on a balance in g or kg"]))

intro = card(h2("Introduction") +
    p("Legend says that a king asked the Greek scientist Archimedes to find out whether his new gold crown was pure gold, or whether the goldsmith had mixed in a cheaper metal and kept some of the gold. Archimedes realised how to find the volume of an irregular object when he saw the water level rise as he got into his bath, and he is said to have run through the streets shouting &ldquo;Eureka!&rdquo; (&ldquo;I have found it!&rdquo;).") +
    p("His method used <strong>density</strong>. A gold bar the size of a brick has a mass of about 20 kg, while a brick has a mass of about 3.5 kg: gold has a lot of matter packed into a small space. Density matters well beyond crowns: hot air rises because it is less dense than the cold air around it, driving the weather, and low-density, strong materials such as carbon fibre are used for aircraft, bicycles and badminton rackets.") +
    p("In this lesson you will calculate density, describe how to measure the density of liquids and solids, and use density data to decide what floats."))

s1 = card(h2("1. Density and &rho; = m/V") +
    p("<strong>Density</strong> is the mass per unit volume of a substance. Its symbol is &rho; (the Greek letter rho).") +
    formula("density = mass &divide; volume &nbsp;&nbsp;&nbsp; &rho; = m &divide; V",
            "Units: g/cm<sup>3</sup> (mass in g, volume in cm<sup>3</sup>) or kg/m<sup>3</sup> (mass in kg, volume in m<sup>3</sup>). 1 g/cm<sup>3</sup> = 1000 kg/m<sup>3</sup>.") +
    p("The unit of your answer follows the units you use: if the mass is in grams and the lengths are in centimetres, the density comes out in g/cm<sup>3</sup>.") +
    table(["Material", "Typical density / g/cm<sup>3</sup>", "Typical density / kg/m<sup>3</sup>"], [
        ["gold", "19.3", "19 300"],
        ["copper", "8.9", "8900"],
        ["iron / steel", "7.9", "7900"],
        ["aluminium", "2.7", "2700"],
        ["water", "1.00", "1000"],
        ["cooking oil", "0.92", "920"],
        ["air", "0.0012", "1.2"]]) +
    p("Most metals have a high density; polystyrene and air have very low densities. Water has a density of 1.0 g/cm<sup>3</sup>, so 1 cm<sup>3</sup> (1 ml) of water has a mass of 1 g and 1 litre has a mass of 1 kg.") +
    worked(1, p("A rectangular metal block measures 5 cm &times; 5 cm &times; 4 cm and has a mass of 300 g (Figure 4.1). Calculate its density."),
           p("Volume V = 5 &times; 5 &times; 4 = 100 cm<sup>3</sup>.") +
           p("&rho; = m &divide; V = 300 &divide; 100 = <strong>3.0 g/cm<sup>3</sup></strong> (= 3000 kg/m<sup>3</sup>).") +
           p("Check: 3.0 g/cm<sup>3</sup> is close to aluminium (2.7 g/cm<sup>3</sup>), a sensible value for a light metal.", "color:#4A5568;")) +
    fig("fig4-1-rectangular-block.png", 1, "A regularly shaped block: its volume is length &times; width &times; height.",
        "A grey rectangular block drawn in perspective with edges labelled 5 cm, 5 cm and 4 cm and the text mass 300 g. Above it: V = 5 times 5 times 4 = 100 cubic centimetres.", 560) +
    note("Take care", "Do not mix units. If the mass is in kg and the volume in cm<sup>3</sup>, convert one of them first. To change g/cm<sup>3</sup> to kg/m<sup>3</sup>, multiply by 1000."))

s2 = card(h2("2. Measuring Density") +
    p("In every method you measure a <strong>mass</strong> on a balance and a <strong>volume</strong>, then calculate &rho; = m/V.") +
    h3("A regularly shaped solid") +
    ul(["Measure the mass of the solid on a balance.",
        "Measure its length, width and height with a ruler (or calipers), and calculate the volume (for a cuboid, V = l &times; w &times; h).",
        "Calculate &rho; = m/V."]) +
    h3("A liquid") +
    ul(["Measure the mass of an empty measuring cylinder on a balance.",
        "Pour in some liquid and read its volume at the bottom of the meniscus.",
        "Measure the mass of the cylinder and liquid. The mass of the liquid is the difference between the two readings.",
        "Calculate &rho; = m/V."]) +
    worked(2, p("An empty measuring cylinder has a mass of 85.0 g. When 50.0 cm<sup>3</sup> of a liquid is added, the total mass is 124.5 g. Calculate the density of the liquid."),
           p("Mass of liquid = 124.5 &minus; 85.0 = 39.5 g.") +
           p("&rho; = 39.5 &divide; 50.0 = <strong>0.79 g/cm<sup>3</sup></strong>.") +
           p("Check: the liquid is less dense than water, so it would float on water if the two did not mix.", "color:#4A5568;")) +
    h3("An irregularly shaped solid that sinks (volume by displacement)") +
    ul(["Measure the mass of the solid on a balance.",
        "Partly fill a measuring cylinder with water and read the volume.",
        "Lower the solid gently into the water on a thread until it is completely covered, and read the new volume.",
        "Volume of the solid = new reading &minus; first reading. Calculate &rho; = m/V."]) +
    fig("fig4-2-displacement-method.png", 2, "Finding the volume of a stone by displacement: the water level rises from 30 cm<sup>3</sup> to 50 cm<sup>3</sup>, so the volume of the stone is 20 cm<sup>3</sup>.",
        "Two measuring cylinders scaled 0 to 80 cubic centimetres. The first holds water up to 30. The second has a grey stone at the bottom and the water is up to 50. Text: volume of stone = 50 minus 30 = 20 cubic centimetres.", 600) +
    p("For a solid too large for a measuring cylinder, use a <strong>displacement (eureka) can</strong>: fill it to the spout, lower the object in and collect the water that overflows in a measuring cylinder. The volume of water collected equals the volume of the object.") +
    worked(3, p("A stone of mass 54 g is lowered into the measuring cylinder in Figure 4.2. Calculate the density of the stone in g/cm<sup>3</sup> and in kg/m<sup>3</sup>."),
           p("V = 50 &minus; 30 = 20 cm<sup>3</sup>.") +
           p("&rho; = 54 &divide; 20 = <strong>2.7 g/cm<sup>3</sup></strong> = 2.7 &times; 1000 = <strong>2700 kg/m<sup>3</sup></strong>.") +
           p("Check: typical rocks have densities of 2&ndash;3 g/cm<sup>3</sup>.", "color:#4A5568;")) +
    note("Take care", "Lower the solid gently so that no water splashes out, make sure it is fully under the water, and remove any air bubbles stuck to it: all of these would make the volume reading wrong."))

s3 = card(h2("3. Floating and Sinking") +
    p("An object floats in a liquid if its (average) density is <strong>less</strong> than the density of the liquid, and sinks if its density is <strong>greater</strong>. In water (1.0 g/cm<sup>3</sup>):") +
    ul(["average density greater than 1.0 g/cm<sup>3</sup>: the object <strong>sinks</strong> (iron, stone, glass);",
        "average density less than 1.0 g/cm<sup>3</sup>: the object <strong>floats</strong> (most wood, ice at 0.92 g/cm<sup>3</sup>, polystyrene)."]) +
    p("A steel ship floats because it contains a lot of air: its <strong>average</strong> density (total mass &divide; total volume, including the air inside the hull) is less than that of water.") +
    worked(4, p("A diver&rsquo;s buoyancy control device (BCD) is a jacket with air pockets that can be inflated. The BCD has a mass of 3.5 kg and a volume of 2700 cm<sup>3</sup> with no air in it. The water has a density of 1.0 g/cm<sup>3</sup>. Calculate the volume of air that must be added to make the BCD float. Ignore the mass of the air."),
           p("To float, the BCD&rsquo;s density must be less than 1.0 g/cm<sup>3</sup>. Mass = 3500 g, so the volume that gives exactly 1.0 g/cm<sup>3</sup> is V = m &divide; &rho; = 3500 &divide; 1.0 = 3500 cm<sup>3</sup>.") +
           p("Air needed = 3500 &minus; 2700 = <strong>800 cm<sup>3</sup></strong> (just over 800 cm<sup>3</sup>, so that the density is less than 1.0 g/cm<sup>3</sup>).") +
           p("Check: with 801 cm<sup>3</sup> of air, &rho; = 3500 &divide; 3501 = 0.9997 g/cm<sup>3</sup>, just below 1.0, so it floats.", "color:#4A5568;")) +
    h3("One liquid on another (Supplement)") +
    p("The same rule applies to liquids that <strong>do not mix</strong>, such as oil and water. The less dense liquid floats on top of the denser one, so the liquids settle in layers with the least dense at the top (Figure 4.3). An object placed in the container sinks until it reaches a liquid denser than itself, and floats there.") +
    fig("fig4-3-floating-layers.png", 3, "Oil, water and mercury do not mix, so they form layers in order of density. Wood floats on the oil, a plastic bead (0.95 g/cm<sup>3</sup>) sinks through the oil but floats on the water, and steel floats on the mercury.",
        "A tall container with three layers: oil 0.92 grams per cubic centimetre on top, water 1.00 in the middle and mercury 13.6 at the bottom. A wooden block (0.70) floats at the top of the oil, a green plastic bead (0.95) rests at the oil-water boundary and a steel ball (7.9) rests at the water-mercury boundary.", 600) +
    worked(5, p("Liquid A has a mass of 46 g for every 50 cm<sup>3</sup>; liquid B has a mass of 63 g for every 50 cm<sup>3</sup>. The liquids do not mix. Determine which liquid floats on the other."),
           p("&rho;<sub>A</sub> = 46 &divide; 50 = 0.92 g/cm<sup>3</sup>; &rho;<sub>B</sub> = 63 &divide; 50 = 1.26 g/cm<sup>3</sup>.") +
           p("A is less dense, so <strong>liquid A floats on liquid B</strong>.") +
           p("Check: always compare densities, not masses or volumes alone.", "color:#4A5568;")) +
    note("Take care", "The liquid rule only works for liquids that do <strong>not mix</strong>. Liquids that mix, such as alcohol and water, form a single solution instead of layers."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Heavy objects sink and light objects float.&rdquo;",
     "Floating depends on <strong>density</strong>, not mass. A huge steel ship floats because its average density is less than that of water; a small steel nail sinks because steel is denser than water."),
    ("&ldquo;Cutting a block of wood in half halves its density.&rdquo;",
     "Cutting halves both the mass and the volume, so &rho; = m/V is unchanged. Density is a property of the <strong>material</strong>, not of the size of the piece.")])

apps = applications([
    ("Shipbuilding", "Ships are designed so that the hull encloses enough air to keep the average density below that of sea water, even when the ship is fully loaded."),
    ("Diving", "Divers adjust the air in their buoyancy jackets to make their average density equal to the water&rsquo;s, so they neither rise nor sink."),
    ("Testing metals", "Jewellers and assay offices check the purity of gold by measuring its density: gold mixed with a cheaper metal has a lower density than 19.3 g/cm<sup>3</sup>."),
    ("Oil spills", "Crude oil is less dense than sea water and does not mix with it, so a spill floats as a layer that can be contained with floating booms and skimmed off.")])

summ = summary([
    "Density is mass per unit volume: <strong>&rho; = m/V</strong>, in g/cm<sup>3</sup> or kg/m<sup>3</sup> (1 g/cm<sup>3</sup> = 1000 kg/m<sup>3</sup>).",
    "Regular solid: mass on a balance; volume from measured dimensions.",
    "Liquid: mass of liquid = (cylinder + liquid) &minus; (empty cylinder); volume from the measuring cylinder.",
    "Irregular solid that sinks: mass on a balance; volume by displacement (rise in water level, or overflow from a displacement can).",
    "An object floats if its average density is less than that of the liquid and sinks if it is greater.",
    "<strong>(S)</strong> Of two liquids that do not mix, the less dense liquid floats on the denser one."])

prac = practice([
    (p("(a) Define density. &nbsp;(b) State two units in which density can be measured."),
     "(a) Mass per unit volume. &nbsp;(b) g/cm<sup>3</sup> and kg/m<sup>3</sup>"),
    (p("An aluminium block measures 2.0 cm &times; 3.0 cm &times; 5.0 cm and has a mass of 81 g. Calculate its density in g/cm<sup>3</sup> and in kg/m<sup>3</sup>."),
     "V = 30 cm<sup>3</sup>; &rho; = 81 &divide; 30 = 2.7 g/cm<sup>3</sup> = 2700 kg/m<sup>3</sup>"),
    (p("A student wants to find the density of a small metal ornament with an irregular shape.") +
     p("(a) Describe how she should find its volume. &nbsp;(b) The ornament has a mass of 156 g and the water level rises from 40.0 cm<sup>3</sup> to 60.0 cm<sup>3</sup>. Calculate the density. &nbsp;(c) Use the table in Section 1 to suggest what metal it is made of."),
     "(a) Partly fill a measuring cylinder with water and read the volume; lower the ornament in on a thread until it is fully covered; read the new volume; volume = difference. &nbsp;(b) V = 20.0 cm<sup>3</sup>; &rho; = 156 &divide; 20.0 = 7.8 g/cm<sup>3</sup> &nbsp;(c) iron / steel (7.9 g/cm<sup>3</sup>)"),
    (p("A block of wood has a mass of 360 g and a volume of 480 cm<sup>3</sup>.") +
     p("(a) Calculate its density. &nbsp;(b) State and explain whether it floats in water (density 1.0 g/cm<sup>3</sup>). &nbsp;(c) The block is cut in half. State the density of each half."),
     "(a) 360 &divide; 480 = 0.75 g/cm<sup>3</sup> &nbsp;(b) It floats, because its density is less than that of water. &nbsp;(c) 0.75 g/cm<sup>3</sup> (density does not depend on size)"),
    (p("Two liquids, P and Q, do not mix. 50 cm<sup>3</sup> of P has a mass of 40 g; 50 cm<sup>3</sup> of Q has a mass of 60 g. Both are poured into the same beaker.") +
     p("(a) Determine which liquid forms the top layer. &nbsp;(b) A plastic bead of density 1.05 g/cm<sup>3</sup> is dropped into the beaker. Suggest where it comes to rest, and explain your answer."),
     "(a) &rho;<sub>P</sub> = 0.80 g/cm<sup>3</sup>, &rho;<sub>Q</sub> = 1.20 g/cm<sup>3</sup>; P is less dense, so P is the top layer. &nbsp;(b) At the boundary between P and Q: it sinks through P (1.05 &gt; 0.80) but floats on Q (1.05 &lt; 1.20).")])

book = bookrefs([dict(section="Topic 1.4 <em>Density</em>: measuring density, floating and sinking", pages="29&ndash;32")])
res = resources(book, "1.4", "14")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 5: Effects of Forces",
                     "You will see how forces change the shape and motion of objects, plot load&ndash;extension graphs and use F = ma.")]
HTML = lesson(N, "Density", "Topic 1: Motion, Forces and Energy &middot; Lesson 4", parts)
