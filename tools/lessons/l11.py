import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 11
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 11.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.7.3", name="Energy resources", page="18",
    core=[("Describe how useful energy may be obtained, or electrical power generated, from: (a) chemical energy stored in fossil fuels (b) chemical energy stored in biofuels (c) water, including the energy stored in waves, in tides and in water behind hydroelectric dams (d) geothermal resources (e) nuclear fuel (f) light from the Sun to generate electrical power (solar cells) (g) infrared and other electromagnetic waves from the Sun to heat water (solar panels) and be the source of wind energy",
           "including references to a boiler, turbine and generator where they are used"),
          ("Describe advantages and disadvantages of each method in terms of renewability, availability, reliability, scale and environmental impact", ""),
          ("Understand, qualitatively, the concept of efficiency of energy transfer", "")],
    ext=[("Know that radiation from the Sun is the main source of energy for all our energy resources except geothermal, nuclear and tidal", ""),
         ("Know that energy is released by nuclear fusion in the Sun", ""),
         ("Know that research is being carried out to investigate how energy released by nuclear fusion can be used to produce electrical energy on a large scale", ""),
         ("Define efficiency as: (a) (%) efficiency = (useful energy output) &divide; (total energy input) (&times; 100%) (b) (%) efficiency = (useful power output) &divide; (total power input) (&times; 100%); recall and use these equations", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 9 and 10 you need:") +
    ul(["the energy stores (chemical, nuclear, kinetic, gravitational potential, internal) and how energy is transferred between them",
        "conservation of energy, wasted (dissipated) energy and Sankey diagrams",
        "work done = energy transferred"]))

intro = card(h2("Introduction") +
    p("Where does the energy you use every day come from? Most of it reaches you as electricity, generated in power stations from a wide range of <strong>energy resources</strong>: fuels, moving water, wind, sunlight, hot rocks and nuclear fuel. Burning fossil fuels has powered the world for two centuries, but it releases carbon dioxide and cannot go on for ever.") +
    p("Every resource has advantages and disadvantages. We compare them by asking whether they are <strong>renewable</strong> (replaced naturally as fast as we use them), whether they are <strong>available</strong> where they are needed, whether they are <strong>reliable</strong> (available whenever needed), what <strong>scale</strong> of power they can provide, and what their <strong>environmental impact</strong> is.") +
    p("In this lesson you will describe how each resource is used, compare them, and meet the idea of <strong>efficiency</strong>. Extended candidates also trace the energy back to the Sun and calculate efficiencies."))

s1 = card(h2("1. Thermal Power Stations: Fossil Fuels, Biofuels, Nuclear and Geothermal") +
    p("Most electricity is generated in <strong>thermal power stations</strong> (Figure 11.1). Energy heats water in a <strong>boiler</strong> to make high-pressure steam; the steam turns a <strong>turbine</strong>; the turbine turns a <strong>generator</strong>, which produces electricity. The steam is cooled back into water in a condenser and returned to the boiler.") +
    fig("fig11-1-thermal-power-station.png", 1, "A thermal power station: boiler &rarr; steam &rarr; turbine &rarr; generator. Below each stage is the energy store or transfer involved.",
        "Four boxes joined by arrows: boiler (fuel burns or reactor heats water), high-pressure steam, turbine spins, generator (electricity to the grid). Under them: chemical or nuclear, internal (thermal), kinetic, electrical work. A dashed condenser box turns steam back to water, which returns to the boiler.", 660) +
    ul(["<strong>Fossil fuels</strong> (coal, oil, natural gas): burning releases energy from the chemical store to heat the water. Gas burns more cleanly than coal, but every fossil fuel releases carbon dioxide, a greenhouse gas, and coal and oil also release gases that cause acid rain. Fossil fuels are <strong>non-renewable</strong>: they formed over millions of years and will run out.",
        "<strong>Biofuels</strong> (wood, ethanol made from sugar cane or maize, biogas from waste): also burned to release energy from their chemical store. They are <strong>renewable</strong> because new plants can be grown, and the plants absorb carbon dioxide as they grow, but growing them uses large areas of land that could grow food.",
        "<strong>Nuclear fuel</strong> (uranium): in a reactor, nuclear fission releases energy from the nuclear store to heat water. No carbon dioxide is produced and 1 kg of fuel stores an enormous amount of energy, but uranium is non-renewable, the radioactive waste is hard to store safely, accidents are rare but very serious, and stations are expensive to build and to decommission.",
        "<strong>Geothermal</strong>: in volcanic regions (such as Iceland, Kenya and Japan) cold water is pumped down to hot rocks and returns as steam to drive turbines, or hot water is piped straight to homes for heating. It is renewable, reliable and clean, but only available in a few places."]) +
    worked(1, p("Describe the energy transfers in a coal-fired power station, from the fuel to the homes it supplies."),
           p("Chemical store of the coal &rarr; (burning, heating) &rarr; internal store of the water and steam &rarr; kinetic store of the moving steam and the turbine &rarr; (mechanical work on the generator) &rarr; electrical work done by the current in the cables to homes.") +
           p("Check: at every stage some energy is wasted, mostly by heating the surroundings.", "color:#4A5568;")) +
    note("Take care", "In exam answers name the <strong>boiler</strong>, <strong>turbine</strong> and <strong>generator</strong> and say what each does. The turbine does not make electricity: it turns the generator, which does."))

s2 = card(h2("2. Water, Wind and the Sun") +
    h3("Energy from water") +
    ul(["<strong>Hydroelectric</strong> (Figure 11.2): a dam holds water high up in a reservoir. Water in the gravitational potential store falls through pipes, gaining kinetic energy, and turns turbines and generators. It is renewable (rain refills the reservoir), reliable and can be switched on quickly, but building the dam floods land, destroying habitats and homes, and changes the river downstream.",
        "<strong>Tidal</strong>: a barrage (dam) across an estuary traps sea water at high tide; the water flows out through turbines as the tide falls. Tides are renewable and very predictable, but only a few coastlines have a large enough tidal range, and barrages affect marine habitats.",
        "<strong>Waves</strong>: the up-and-down motion of waves drives turbines and generators. Renewable and clean, but each device produces little power and the output depends on the weather."]) +
    fig("fig11-2-hydroelectric-dam.png", 2, "A hydroelectric power station. Water stored high in the reservoir falls through a pipe and turns a turbine connected to a generator.",
        "Cross-section of a dam. On the left a large reservoir of water labelled water stored high up, gravitational potential store. A grey dam wall has a dark pipe running through it down to a green turbine and generator at the base, from which water flows out into the river below. An orange bracket shows the height difference between the reservoir surface and the river.", 640) +
    h3("Energy from the Sun and wind") +
    ul(["<strong>Solar cells</strong> (photovoltaic cells) use <strong>light</strong> from the Sun to generate electricity directly, with no turbine or generator. They have no running costs and produce no pollution while working, but give no output at night, less in cloudy weather, and many panels are needed for a large output.",
        "<strong>Solar panels</strong> (solar heaters) are black surfaces that absorb <strong>infrared and other electromagnetic waves</strong> from the Sun to heat water for homes. Simple and cheap to run, but they work best in sunny places.",
        "<strong>Wind</strong>: the Sun heats the Earth&rsquo;s surface unevenly, causing winds. Moving air turns the blades of a wind turbine connected to a generator. Wind is renewable and free, with no carbon dioxide produced in use, but it is unreliable (no wind, no power), many turbines are needed, spread over large areas, and some people object to their noise and appearance."]) +
    table(["Resource", "Renewable?", "Reliable?", "Main environmental impact"], [
        ["fossil fuels", "no", "yes", "carbon dioxide (global warming), acid rain"],
        ["biofuels", "yes", "yes", "land use; some carbon dioxide released"],
        ["nuclear", "no", "yes", "radioactive waste; risk of accidents"],
        ["geothermal", "yes", "yes", "very small; only in some places"],
        ["hydroelectric", "yes", "yes", "flooding of land and habitats"],
        ["tidal", "yes", "yes (predictable)", "damage to estuary habitats"],
        ["waves", "yes", "no", "small; affects coastline"],
        ["wind", "yes", "no", "noise, appearance, land use"],
        ["solar cells / panels", "yes", "no (not at night)", "land use; making the cells"]]) +
    worked(2, p("A small island needs a reliable electricity supply. Suggest why it should not rely only on wind turbines, and suggest a second resource to use with them."),
           p("Wind is not <strong>reliable</strong>: on calm days the turbines produce little or no electricity.") +
           p("A second resource that is available on demand, such as a hydroelectric, tidal or biofuel power station (or batteries charged on windy days), would keep the supply going.") +
           p("Check: answers should use the comparison words: renewability, availability, reliability, scale, environmental impact.", "color:#4A5568;")) +
    note("Take care", "Do not confuse <strong>solar cells</strong> (light &rarr; electricity) with <strong>solar panels</strong> (infrared &rarr; heating water)."))

s3 = card(h2("3. Efficiency") +
    p("No device transfers all its input energy into the form we want. A bouncing ball never bounces back to its starting height, because at each bounce some energy is transferred to the internal store of the ball and floor and some is carried away by sound. A filament lamp heats up far more than it lights up; an LED lamp gives the same light while wasting much less energy, so it is more <strong>efficient</strong>.") +
    p("The <strong>efficiency</strong> of a device is the proportion of the input energy that is transferred usefully. A highly efficient device wastes little energy; an inefficient one wastes a lot. Wasted energy is usually dissipated to the surroundings by heating and cannot be used again. No device can have an efficiency greater than 100%.") +
    h3("Calculating efficiency (Supplement)") +
    formula("efficiency = useful energy output &divide; total energy input (&times; 100%)") +
    formula("efficiency = useful power output &divide; total power input (&times; 100%)") +
    worked(3, p("Moving air transfers 4.0 MJ of energy to a wind turbine every minute. The turbine generates 1.2 MJ of electrical energy in that time. Calculate its efficiency."),
           p("efficiency = 1.2 &divide; 4.0 &times; 100% = <strong>30%</strong> (or 0.30).") +
           p("Check: both energies are in MJ, so the units cancel; the answer is less than 100%.", "color:#4A5568;")) +
    worked(4, p("A solar cell panel is 20% efficient. Sunlight delivers 800 W to it. Calculate the useful electrical power output and the power wasted."),
           p("Useful power = 0.20 &times; 800 = <strong>160 W</strong>. Wasted power = 800 &minus; 160 = <strong>640 W</strong>.") +
           p("Check: 160 &divide; 800 &times; 100% = 20%.", "color:#4A5568;")) +
    note("Take care", "Efficiency has no unit: give it as a percentage (with the % sign) or as a decimal. An efficiency above 100% means a mistake, usually the input and output swapped."))

s4 = card(h2("4. The Sun and Nuclear Fusion (Supplement)") +
    p("<strong>Radiation from the Sun is the main source of energy for all our energy resources except geothermal, nuclear and tidal</strong> (Figure 11.3). Plants use sunlight to grow, so the chemical energy in biofuels, and in fossil fuels formed from plants and animals that lived millions of years ago, came from the Sun. The Sun heats the atmosphere unevenly, causing winds, which make waves; it evaporates water, which falls as rain and fills reservoirs.") +
    fig("fig11-3-energy-from-the-sun.png", 3, "Most energy resources get their energy from the Sun. Nuclear fuel, geothermal energy and tides do not.",
        "Diagram. The Sun (nuclear fusion) at the top has arrows to six boxes: fossil fuels (ancient plants), biofuels (plants today), wind (Sun heats air), waves (made by wind), solar (light, infrared), hydro (rain cycle). Below, under the heading not from the Sun, three grey boxes: nuclear fuel (energy in nuclei), geothermal (hot rocks inside Earth), tidal (Moon's gravity).", 660) +
    ul(["<strong>Nuclear</strong>: energy stored in the nuclei of uranium atoms.",
        "<strong>Geothermal</strong>: internal energy of hot rocks deep inside the Earth.",
        "<strong>Tidal</strong>: tides are caused mainly by the gravitational pull of the Moon on the oceans."]) +
    p("The Sun releases its energy by <strong>nuclear fusion</strong>: in its very hot core, light nuclei such as hydrogen join (fuse) to form heavier nuclei such as helium, releasing large amounts of energy. Scientists in many countries are <strong>researching how to use nuclear fusion to generate electricity on a large scale</strong>; fusion would use fuel obtained from water and produce little long-lived radioactive waste, but controlling the extremely high temperatures needed is very difficult.") +
    worked(5, p("A power station has an efficiency of 38%. It supplies 950 MW of electrical power. Calculate the total power input from the fuel and the power wasted."),
           p("total input = useful output &divide; efficiency = 950 &divide; 0.38 = <strong>2500 MW</strong>.") +
           p("Wasted = 2500 &minus; 950 = <strong>1550 MW</strong>, mostly as heating of the surroundings and cooling water.") +
           p("Check: 950 &divide; 2500 &times; 100% = 38%.", "color:#4A5568;")) +
    note("Take care", "Fission (in nuclear power stations) <strong>splits</strong> heavy nuclei; fusion (in the Sun) <strong>joins</strong> light nuclei. Do not mix them up."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Renewable resources are always reliable.&rdquo;",
     "Renewable means the resource is replaced naturally. Wind, waves and sunlight are renewable but <strong>unreliable</strong>: they depend on the weather and the time of day."),
    ("&ldquo;A turbine produces electricity.&rdquo;",
     "The turbine only spins. It turns a <strong>generator</strong>, and the generator produces the electricity.")])

apps = applications([
    ("Geothermal power in Kenya", "Power stations in Kenya&rsquo;s Rift Valley use steam from hot rocks underground to generate a large share of the country&rsquo;s electricity, reliably and without burning fuel."),
    ("Solar home systems", "In regions far from the electricity grid, rooftop solar cells charge batteries that power lights and phones at night."),
    ("Hydroelectric dams", "Large dams in many countries provide reliable electricity that can be increased within minutes when demand rises."),
    ("LED lighting", "Replacing filament lamps with LEDs, which are far more efficient, cuts the electricity a school or home needs for lighting.")])

summ = summary([
    "Thermal power stations (fossil fuels, biofuels, nuclear, geothermal): energy heats water in a boiler &rarr; steam turns a turbine &rarr; turbine turns a generator.",
    "Hydroelectric, tidal and wave power use moving water to turn turbines; wind turbines use moving air; solar cells turn light into electricity; solar panels use infrared to heat water.",
    "Compare resources by renewability, availability, reliability, scale and environmental impact.",
    "Efficiency is the proportion of input energy that is transferred usefully; the rest is wasted, usually by heating the surroundings.",
    "<strong>(S)</strong> The Sun is the main source of our energy resources except geothermal, nuclear and tidal; the Sun releases energy by nuclear fusion, and research aims to use fusion for large-scale electricity.",
    "<strong>(S)</strong> efficiency = useful energy (or power) output &divide; total energy (or power) input &times; 100%."])

prac = practice([
    (p("(a) State two renewable and two non-renewable energy resources. &nbsp;(b) State what is meant by a renewable energy resource."),
     "(a) Renewable: any two of wind, waves, tides, hydroelectric, solar, geothermal, biofuels. Non-renewable: any two of coal, oil, natural gas, nuclear fuel (uranium). &nbsp;(b) One that is replaced naturally as fast as it is used (it will not run out)."),
    (p("Describe how electricity is generated in a gas-fired power station. Refer to the boiler, the turbine and the generator."),
     "The gas is burned and the energy released heats water in the boiler to make high-pressure steam. The steam turns the turbine. The turbine turns the generator, which generates electricity."),
    (p("A town is choosing between a tidal barrage and a large field of solar cells.") +
     p("(a) Give one advantage of each. &nbsp;(b) Give one disadvantage of each. &nbsp;(c) Explain why solar cells cannot be the only source of electricity for the town."),
     "(a) Tidal: renewable, reliable and predictable, no CO<sub>2</sub>. Solar: renewable, no fuel cost, no pollution in use (any one each). &nbsp;(b) Tidal: damages estuary habitats, only suitable coastlines, expensive to build. Solar: no output at night, low output when cloudy, large area needed (any one each). &nbsp;(c) They produce no electricity at night and little on cloudy days, so they are not reliable."),
    (p("(a) Name the three energy resources that do not get their energy from the Sun. &nbsp;(b) Explain how the energy stored in coal originally came from the Sun. &nbsp;(c) Name the process that releases energy in the Sun."),
     "(a) Geothermal, nuclear, tidal. &nbsp;(b) Coal formed from plants that lived millions of years ago; the plants used energy from sunlight to grow (photosynthesis), storing it as chemical energy. &nbsp;(c) Nuclear fusion."),
    (p("(a) An electric motor is supplied with 1500 J of energy and does 1200 J of useful work. Calculate its efficiency. &nbsp;(b) A power station has an efficiency of 38% and an output of 950 MW. Calculate the power wasted."),
     "(a) 1200 &divide; 1500 &times; 100% = 80% &nbsp;(b) input = 950 &divide; 0.38 = 2500 MW; wasted = 2500 &minus; 950 = 1550 MW (1600 MW to 2 s.f.)")])

book = bookrefs([dict(section="Topic 1.7 <em>Energy, work and power</em>, 1.7.3 Energy resources: power stations, renewable resources, efficiency, energy from the Sun", pages="60&ndash;77")])
res = resources(book, "1.7.3", "18")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 12: Power",
                     "You will define power as the rate of doing work or transferring energy, and use P = W/t and P = &Delta;E/t.")]
HTML = lesson(N, "Energy Resources", "Topic 1: Motion, Forces and Energy &middot; Lesson 11", parts)
