import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 9
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 9.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.7.1", name="Energy", page="17",
    core=[("State that energy may be stored as kinetic, gravitational potential, chemical, elastic (strain), nuclear, electrostatic and internal (thermal)", ""),
          ("Describe how energy is transferred between stores during events and processes, including examples of transfer by forces (mechanical work done), electrical currents (electrical work done), heating, and by electromagnetic, sound and other waves", ""),
          ("Know the principle of the conservation of energy and apply this principle to simple examples including the interpretation of simple flow diagrams", "")],
    ext=[("Recall and use the equation for kinetic energy E<sub>k</sub> = &frac12;mv<sup>2</sup>", ""),
         ("Recall and use the equation for the change in gravitational potential energy &Delta;E<sub>p</sub> = mg&Delta;h", ""),
         ("Know the principle of the conservation of energy and apply this principle to complex examples involving multiple stages, including the interpretation of Sankey diagrams", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From earlier lessons you need:") +
    ul(["the prefixes k (&times; 10<sup>3</sup>) and M (&times; 10<sup>6</sup>), and squaring and square-rooting numbers",
        "weight W = mg with g = 9.8 N/kg, and speed in m/s",
        "that forces can make objects speed up, slow down and change shape"]))

intro = card(h2("Introduction") +
    p("Five hundred years ago the energy people used came mostly from firewood and from food for people and animals. Today homes, transport and technology use far more energy per person, and much of it still comes from burning fossil fuels, which damages the planet. To change our energy supply we first need a clear way of describing what energy is and where it goes.") +
    p("We talk about energy all the time (&ldquo;I&rsquo;ve run out of energy&rdquo;, &ldquo;the battery is flat&rdquo;) but we cannot see or touch it. Physicists describe energy as being held in <strong>stores</strong> and moved between them by <strong>transfers</strong>. Energy is measured in <strong>joules (J)</strong>; a typical chocolate bar stores about 700 kJ of chemical energy.") +
    p("In this lesson you will name the energy stores, describe how energy is transferred, and use the principle of conservation of energy with flow diagrams. Extended candidates also calculate kinetic and gravitational potential energy and interpret Sankey diagrams."))

s1 = card(h2("1. Energy Stores and Transfers") +
    p("Energy may be stored as:") +
    table(["Energy store", "Example"], [
        ["kinetic", "any moving object: a car, a falling stone, wind"],
        ["gravitational potential", "an object raised above the ground: water behind a dam"],
        ["chemical", "fuels, food and batteries"],
        ["elastic (strain)", "a stretched spring, a bent bow, a squashed ball"],
        ["nuclear", "the nuclei of atoms: uranium fuel, the Sun"],
        ["electrostatic", "charges that attract or repel: a charged balloon, a thundercloud"],
        ["internal (thermal)", "the particles of any hot or cold object: hot water in a kettle"]]) +
    p("Energy is transferred from one store to another during events and processes. There are four ways of transferring it:") +
    table(["Transfer", "How it happens"], [
        ["by forces (mechanical work done)", "a force moves something: lifting a box, pushing a car, a turbine turning"],
        ["by electrical currents (electrical work done)", "a current in a circuit: a kettle, a motor, a phone charger"],
        ["by heating", "from a hotter object to a cooler one: a gas flame heating a pan"],
        ["by waves", "electromagnetic waves (light, infrared), sound and other waves"]]) +
    p("Example: a car driving up a hill. The chemical store of the petrol is transferred, by the engine doing mechanical work, to the kinetic store of the car, and then to its gravitational potential store as it climbs.") +
    worked(1, p("Describe the energy transfers when (a) a ball is thrown up into the air (b) the Sun warms the sand on a beach (c) a gas cooker is used to boil an egg."),
           p("(a) The ball&rsquo;s kinetic store decreases and its gravitational potential store increases as it rises (energy transferred by the force of gravity doing work).") +
           p("(b) Energy from the nuclear store of the Sun is transferred by electromagnetic waves (light and infrared) to the sand, increasing its internal (thermal) store.") +
           p("(c) Energy in the chemical store of the gas is transferred by heating to the water and the egg, increasing their internal store.") +
           p("Check: heating and waves are <strong>transfers</strong>, not stores.", "color:#4A5568;")) +
    worked(2, p("A house far from a town uses a wind turbine to light a lamp. Describe the energy transfers."),
           p("Kinetic store of the moving air &rarr; (mechanical work done by the wind on the blades) &rarr; kinetic store of the turning blades and generator &rarr; (electrical work done by the current) &rarr; light waves from the lamp, plus some heating of the lamp and the surroundings.") +
           p("Check: ask three questions: what is the store before? what is it after? how did the energy get there?", "color:#4A5568;")) +
    note("Take care", "Do not write &ldquo;light energy&rdquo; or &ldquo;heat energy&rdquo; as stores. Light and heating are ways of <strong>transferring</strong> energy; the stores are the seven in the first table."))

s2 = card(h2("2. Conservation of Energy and Flow Diagrams") +
    p("In every one of these examples, no energy is lost; it simply moves from store to store. This is the <strong>principle of the conservation of energy</strong>:") +
    formula("Energy cannot be created or destroyed. It can only be transferred from one store to another.",
            "The total energy before an event equals the total energy after it.") +
    p("A <strong>flow diagram</strong> shows the stores and transfers in order (Figure 9.1).") +
    fig("fig9-1-flow-diagram.png", 1, "A flow diagram for a stone dropped from a cliff. When it hits the ground, its kinetic energy is transferred to internal energy and sound.",
        "Flow diagram: gravitational potential store, arrow labelled falls, kinetic store of the falling stone; from there two arrows labelled hits go to internal (thermal) store of stone and ground, and to sound waves spread out. Text: total energy stays the same at every stage.", 640) +
    p("Not all of the energy ends up where we want it. Energy transferred to the surroundings, usually by heating and sound, spreads out (is <strong>dissipated</strong>) and becomes very hard to use again. We call it <strong>wasted</strong> energy, but it has not been destroyed.") +
    worked(3, p("A filament lamp is supplied with 60 J of energy by an electric current each second. It gives out 6 J as light. Use the conservation of energy to find the energy transferred to the internal store of the lamp and its surroundings each second."),
           p("Energy in = energy out, so 60 = 6 + E, giving E = <strong>54 J</strong> each second.") +
           p("Check: most of the energy heats the lamp, which is why filament lamps get hot.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Energy is used up&rdquo; is wrong. Energy is never used up: it is transferred, and some ends up dissipated in the surroundings."))

s3 = card(h2("3. Kinetic and Gravitational Potential Energy (Supplement)") +
    p("The energy in the <strong>kinetic store</strong> of a moving object depends on its mass and, even more, on its speed:") +
    formula("kinetic energy = &frac12; &times; mass &times; (speed)<sup>2</sup> &nbsp;&nbsp;&nbsp; E<sub>k</sub> = &frac12;mv<sup>2</sup>",
            "E<sub>k</sub> in J, m in kg, v in m/s. Doubling the speed makes E<sub>k</sub> four times larger.") +
    p("Lifting an object increases its <strong>gravitational potential</strong> store. The change depends on the mass, the gravitational field strength and the change in height:") +
    formula("change in gravitational potential energy &nbsp;&nbsp;&nbsp; &Delta;E<sub>p</sub> = mg&Delta;h",
            "&Delta;E<sub>p</sub> in J, m in kg, g = 9.8 N/kg, &Delta;h in m.") +
    worked(4, p("Calculate (a) the kinetic energy of a car of mass 1200 kg travelling at 20 m/s (b) the gain in gravitational potential energy of a 60 kg climber who climbs 150 m."),
           p("(a) E<sub>k</sub> = &frac12; &times; 1200 &times; 20<sup>2</sup> = 240 000 J = <strong>240 kJ</strong>.") +
           p("(b) &Delta;E<sub>p</sub> = 60 &times; 9.8 &times; 150 = 88 200 J &asymp; <strong>88 kJ</strong>.") +
           p("Check: square the speed before multiplying by &frac12;m; using prefixes (kJ, MJ) avoids miscounting zeros.", "color:#4A5568;")) +
    h3("Going up or going down") +
    p("If air resistance can be ignored, a falling object&rsquo;s loss of gravitational potential energy equals its gain in kinetic energy (Figure 9.2), so mg&Delta;h = &frac12;mv<sup>2</sup>.") +
    fig("fig9-2-falling-ball-energy.png", 2, "A 0.50 kg ball dropped from 20 m with no air resistance. At every height its gravitational potential energy and kinetic energy add up to 98 J.",
        "Bar chart of energy in joules at three heights for a falling 0.50 kg ball. At 20 m: gravitational potential 98 J, kinetic 0 J. At 10 m: 49 J and 49 J. At 0 m: 0 J and 98 J. Text: at every height GPE + KE = 98 J.", 640) +
    worked(5, p("The ball in Figure 9.2 is dropped from 20 m. Calculate its speed just before it hits the ground."),
           p("Loss of E<sub>p</sub> = 0.50 &times; 9.8 &times; 20 = 98 J = gain in E<sub>k</sub>.") +
           p("&frac12; &times; 0.50 &times; v<sup>2</sup> = 98, so v<sup>2</sup> = 392 and v = <strong>19.8 m/s</strong> (about 20 m/s).") +
           p("Check: the mass cancels (mg&Delta;h = &frac12;mv<sup>2</sup> gives v<sup>2</sup> = 2g&Delta;h), so any object dropped from 20 m without air resistance reaches 19.8 m/s.", "color:#4A5568;")) +
    note("Take care", "Use the <strong>change</strong> in height in &Delta;E<sub>p</sub> = mg&Delta;h, and remember to take the square root at the end when you find a speed."))

s4 = card(h2("4. Multi-stage Problems and Sankey Diagrams (Supplement)") +
    p("Conservation of energy applies to processes with several stages. Keep track of every store at each stage.") +
    worked(6, p("A roller-coaster car of mass 500 kg passes over the top of a hill 30 m high at 2.0 m/s and runs down to a point 10 m high. Ignoring friction, calculate its speed there."),
           p("Fall in height &Delta;h = 30 &minus; 10 = 20 m. Energy at the top: E<sub>k</sub> = &frac12; &times; 500 &times; 2.0<sup>2</sup> = 1000 J.") +
           p("Gain in E<sub>k</sub> = loss in E<sub>p</sub> = 500 &times; 9.8 &times; 20 = 98 000 J. New E<sub>k</sub> = 1000 + 98 000 = 99 000 J.") +
           p("&frac12; &times; 500 &times; v<sup>2</sup> = 99 000, v<sup>2</sup> = 396, v = <strong>19.9 m/s</strong>.") +
           p("Check: the answer is a little more than 19.8 m/s (the speed for a 20 m drop from rest), because the car was already moving.", "color:#4A5568;")) +
    p("A <strong>Sankey diagram</strong> shows where the energy goes. The width of each arrow is proportional to the amount of energy, so the input arrow is as wide as all the output arrows together. In a petrol engine (Figure 9.3), only 40 J of every 100 J of chemical energy becomes useful kinetic energy; the other 60 J heats the engine and the air.") +
    fig("fig9-3-sankey-engine.png", 3, "Sankey diagram for a petrol engine. Arrow widths are to scale: the 100 J input splits into 40 J of useful kinetic energy and 60 J of wasted internal energy.",
        "Sankey diagram. A wide blue block labelled 100 J chemical splits into a green arrow pointing right, labelled 40 J kinetic (useful), and a wider red arrow turning downwards, labelled 60 J internal energy, wasted, heats the engine and the air.", 640) +
    worked(7, p("Use Figure 9.3 to find the wasted energy when the engine is supplied with 2500 J of chemical energy."),
           p("Wasted fraction = 60 &divide; 100 = 0.60.") +
           p("Wasted energy = 0.60 &times; 2500 = <strong>1500 J</strong> (so 1000 J is useful).") +
           p("Check: useful + wasted = 1000 + 1500 = 2500 J, as conservation of energy requires.", "color:#4A5568;")) +
    note("Take care", "In a Sankey diagram the useful output usually goes straight on and the wasted output bends away. Always check that the outputs add up to the input."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Energy is used up when a car brakes to a stop.&rdquo;",
     "The car&rsquo;s kinetic energy is <strong>transferred</strong>, mainly to the internal store of the brakes and surroundings. The total amount of energy is unchanged; it has been dissipated."),
    ("&ldquo;Doubling the speed of a car doubles its kinetic energy.&rdquo;",
     "E<sub>k</sub> = &frac12;mv<sup>2</sup> depends on the <strong>square</strong> of the speed, so doubling the speed makes the kinetic energy <strong>four</strong> times larger. This is why stopping distances rise so steeply with speed.")])

apps = applications([
    ("Hydroelectric storage", "Pumped-storage stations pump water uphill when electricity is cheap (storing gravitational potential energy) and let it fall through turbines when demand is high."),
    ("Regenerative braking", "Electric cars and trains use their motors as generators when braking, transferring kinetic energy back to the battery instead of wasting it all as heat."),
    ("Roller-coasters", "Designers use mg&Delta;h = &frac12;mv<sup>2</sup> to work out how fast the cars will be at the bottom of each drop and how high the next hill can be."),
    ("Engine design", "Engineers draw Sankey diagrams to see where energy is wasted in an engine or a power station and to find ways of making it more efficient.")])

summ = summary([
    "Energy stores: kinetic, gravitational potential, chemical, elastic (strain), nuclear, electrostatic, internal (thermal).",
    "Energy is transferred by forces (mechanical work), electrical currents (electrical work), heating, and electromagnetic, sound and other waves.",
    "Conservation of energy: energy cannot be created or destroyed, only transferred between stores; wasted energy is dissipated into the surroundings.",
    "Flow diagrams show the order of stores and transfers in a process.",
    "<strong>(S)</strong> E<sub>k</sub> = &frac12;mv<sup>2</sup> and &Delta;E<sub>p</sub> = mg&Delta;h; with no friction, loss of E<sub>p</sub> = gain of E<sub>k</sub>.",
    "<strong>(S)</strong> In a Sankey diagram arrow widths show amounts of energy; the outputs add up to the input."])

prac = practice([
    (p("State four different stores of energy and give an example of each."),
     "Any four, e.g. kinetic: a moving car; gravitational potential: water in a high reservoir; chemical: food or fuel; elastic: a stretched spring; nuclear: uranium; electrostatic: a charged balloon; internal: hot water."),
    (p("Describe the energy transfers that take place when (a) a battery-powered torch is switched on (b) an electric kettle boils water."),
     "(a) Chemical store of the battery &rarr; electrical work done by the current &rarr; light waves from the bulb (useful) and heating of the torch and surroundings (wasted). &nbsp;(b) Electrical work done by the current &rarr; heating &rarr; internal store of the water (and some to the kettle and air, and sound)."),
    (p("An electric motor is supplied with 500 J of energy. It lifts a load, giving it 320 J of gravitational potential energy, and the rest is transferred to the surroundings by heating and sound.") +
     p("(a) State the principle of the conservation of energy. &nbsp;(b) Calculate the energy transferred to the surroundings."),
     "(a) Energy cannot be created or destroyed, only transferred from one store to another. &nbsp;(b) 500 &minus; 320 = 180 J"),
    (p("(a) Calculate the kinetic energy of a cricket ball of mass 0.15 kg moving at 30 m/s. &nbsp;(b) A 2.0 kg trolley has 100 J of kinetic energy. Calculate its speed."),
     "(a) &frac12; &times; 0.15 &times; 30<sup>2</sup> = 67.5 &asymp; 68 J &nbsp;(b) v<sup>2</sup> = 2 &times; 100 &divide; 2.0 = 100, v = 10 m/s"),
    (p("A skateboarder of mass 50 kg starts from rest at the top of a ramp 3.2 m high.") +
     p("(a) Calculate the decrease in her gravitational potential energy as she reaches the bottom. &nbsp;(b) Assuming no energy is dissipated, calculate her speed at the bottom. &nbsp;(c) Her actual speed at the bottom is 7.0 m/s. Calculate the energy dissipated, and suggest where it has gone."),
     "(a) 50 &times; 9.8 &times; 3.2 = 1568 &asymp; 1600 J &nbsp;(b) v = &radic;(2 &times; 9.8 &times; 3.2) = 7.9 m/s &nbsp;(c) E<sub>k</sub> = &frac12; &times; 50 &times; 7.0<sup>2</sup> = 1225 J; dissipated = 1568 &minus; 1225 = 343 &asymp; 340 J, transferred by friction and air resistance to the internal store of the wheels, ramp and air (and as sound).")])

book = bookrefs([dict(section="Topic 1.7 <em>Energy, work and power</em>, 1.7.1 Energy: energy stores and transfers, conservation of energy, kinetic and gravitational potential energy, Sankey diagrams", pages="60&ndash;77")])
res = resources(book, "1.7.1", "17")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 10: Work",
                     "You will see that work done equals energy transferred and calculate it with W = Fd.")]
HTML = lesson(N, "Energy", "Topic 1: Motion, Forces and Energy &middot; Lesson 9", parts)
