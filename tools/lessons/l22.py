import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 22
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 22.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.3.3", name="Radiation", page="22&ndash;23",
    core=[("Know that thermal radiation is infrared radiation and that all objects emit this radiation", ""),
          ("Know that thermal energy transfer by thermal radiation does not require a medium", ""),
          ("Describe the effect of surface colour (black or white) and texture (dull or shiny) on the emission, absorption and reflection of infrared radiation", "")],
    ext=[("Know that for an object to be at a constant temperature it needs to transfer energy away from the object at the same rate that it receives energy", ""),
         ("Know what happens to an object if the rate at which it receives energy is less or more than the rate at which it transfers energy away from the object", ""),
         ("Know how the temperature of the Earth is affected by factors controlling the balance between incoming radiation and radiation emitted from the Earth&rsquo;s surface", ""),
         ("Describe experiments to distinguish between good and bad emitters of infrared radiation", ""),
         ("Describe experiments to distinguish between good and bad absorbers of infrared radiation", ""),
         ("Describe how the rate of emission of radiation depends on the surface temperature and surface area of an object", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 15, 18, 20 and 21 you need:") +
    ul(["temperature as a measure of the average kinetic energy of the particles, and internal energy",
        "the energy needed to change temperature, E = mc&Delta;T",
        "conduction and convection both need particles (a medium) to carry the energy",
        "power as the rate of energy transfer, P = E/t, measured in watts"]))

intro = card(h2("Introduction") +
    p("Stand in sunshine on a cool morning and your face warms at once, even though the Sun is about 150 million kilometres away and almost all of the space in between is empty. Conduction and convection need particles, so neither can carry energy across a vacuum. The energy reaches you as <strong>thermal radiation</strong>.") +
    p("A thermal (infrared) camera makes this radiation visible: it shows warm people and animals glowing brightly against cooler surroundings, because every object gives off infrared radiation and hotter objects give off more.") +
    p("In this lesson you will learn what thermal radiation is, how surface colour and texture affect emission, absorption and reflection, and how to test surfaces by experiment. Extended candidates will also study energy balance, the temperature of the Earth, and how temperature and surface area affect the rate of emission."))

s1 = card(h2("1. Thermal Radiation is Infrared Radiation") +
    p("<strong>Thermal radiation</strong> is <strong>infrared radiation</strong>, part of the electromagnetic spectrum (you will meet the full spectrum in Topic 3). <strong>All objects emit infrared radiation</strong>, whatever their temperature: hot coals, your body, ice cubes and the walls of the room. The hotter the object, the more infrared radiation it emits each second.") +
    ul(["When an object <strong>emits</strong> (gives off) infrared radiation it loses energy: its particles slow slightly, its internal energy decreases and, unless it receives energy from elsewhere, its temperature falls.",
        "When an object <strong>absorbs</strong> infrared radiation it gains energy: its particles speed up, its internal energy increases and its temperature rises.",
        "Some infrared radiation that strikes a surface is <strong>reflected</strong> instead of absorbed, just as light is reflected by a mirror."]) +
    h3("Radiation does not need a medium") +
    p("Like visible light, infrared radiation is an electromagnetic wave, so it can travel through a <strong>vacuum</strong>. This is how energy reaches the Earth from the Sun: you see the light that has crossed empty space, and you feel the infrared radiation that made the same journey as it warms your skin. Radiation is the <strong>only</strong> one of the three methods of thermal energy transfer that does not require a medium.") +
    table(["Method", "Needs a medium?", "Main materials"], [
        ["Conduction", "yes: particles pass energy on", "solids, especially metals"],
        ["Convection", "yes: the fluid itself moves", "liquids and gases"],
        ["Radiation", "<strong>no</strong>: infrared waves", "can cross a vacuum; also passes through air"]]) +
    worked(1, p("A thermal camera shows a cat on a sofa. The cat appears bright and the sofa dark. (a) State what the camera detects. (b) Explain why the cat appears brighter than the sofa. (c) Explain why the camera still shows the sofa."),
           p("(a) The camera detects <strong>infrared radiation</strong> emitted by objects.") +
           p("(b) The cat is warmer than the sofa, and a hotter object emits more infrared radiation each second, so more reaches the camera from the cat.") +
           p("(c) All objects emit infrared radiation, including the cooler sofa; it just emits less, so it appears darker.") +
           p("Check: the camera does not need any light, because it detects the radiation the objects give off themselves.", "color:#4A5568;")) +
    note("Take care", "Do not say that only hot objects emit radiation. <strong>Every</strong> object emits infrared radiation. Whether its temperature rises or falls depends on whether it absorbs more or less than it emits (Section 3)."))

s2 = card(h2("2. Surface Colour and Texture") +
    p("Surfaces at the same temperature do not all emit infrared radiation at the same rate, and they do not all absorb it equally. Two features of a surface matter: its <strong>colour</strong> (black or white) and its <strong>texture</strong> (dull or shiny).") +
    table(["Surface", "As an emitter", "As an absorber", "As a reflector"], [
        ["matt black", "best", "best", "worst"],
        ["white", "poorer", "poorer", "better"],
        ["shiny silver", "worst", "worst", "best"]]) +
    ul(["<strong>Colour:</strong> black surfaces are good absorbers and good emitters of infrared radiation. White and silvered surfaces are poor absorbers and poor emitters; they reflect most of the radiation that strikes them.",
        "<strong>Texture:</strong> a shiny surface is very smooth, which makes it reflective like a mirror, so it absorbs less. Dull (matt) surfaces are better absorbers <strong>and</strong> better emitters than shiny ones.",
        "A <strong>good absorber is also a good emitter</strong>: dull black is best at both, shiny silver is worst at both."]) +
    p("You can feel these effects. On a sunny day black clothes make you much hotter than light-coloured clothes, which reflect more of the Sun&rsquo;s radiation. In a toaster, white bread first reflects some of the infrared radiation; as it browns it absorbs more and cooks faster, which is why toast burns so quickly at the end. A black object also <strong>cools</strong> faster than a light-coloured one by emitting radiation more quickly.") +
    worked(2, p("Two identical cars are parked in strong sunshine for two hours. One is painted matt black; the other is painted shiny white. (a) State which car becomes hotter inside. (b) Explain your answer. (c) After sunset, state which car cools faster, and why."),
           p("(a) The <strong>matt black</strong> car.") +
           p("(b) Matt black is a good absorber of infrared radiation; shiny white reflects most of the radiation and absorbs less. So the black car gains energy faster and its temperature rises more.") +
           p("(c) The black car cools faster: a good absorber is also a good emitter, so the black surface emits infrared radiation at a greater rate.") +
           p("Check: darker, duller surfaces change temperature faster in both directions.", "color:#4A5568;")) +
    note("Take care", "Darker surfaces change temperature more rapidly than lighter ones: they heat up faster by <strong>absorbing</strong> radiation and cool down faster by <strong>emitting</strong> it. Name the process (absorb, emit or reflect) in every answer."))

s3 = card(h2("3. Energy Balance and the Temperature of the Earth (Supplement)") +
    p("An object at room temperature is still emitting infrared radiation, but it is also absorbing radiation from its surroundings at the same rate. Its internal energy does not change overall, so its temperature stays the same.") +
    ul(["For an object to stay at a <strong>constant temperature</strong>, it must transfer energy away at the <strong>same rate</strong> as it receives energy.",
        "If it receives energy at a <strong>greater</strong> rate than it transfers energy away, its internal energy increases and its <strong>temperature rises</strong>.",
        "If it receives energy at a <strong>smaller</strong> rate than it transfers energy away, its internal energy decreases and its <strong>temperature falls</strong>."]) +
    p("A rising temperature usually restores the balance: a hotter object emits more radiation, so it heats up until the rate of energy loss equals the rate of energy gain, and then its temperature stays constant at a new, higher value.") +
    worked(3, p("A 0.50 kg aluminium block in sunlight receives energy at 120 W and transfers energy away at 90 W. The specific heat capacity of aluminium is 900 J/(kg &deg;C). (a) State what happens to the temperature of the block. (b) Calculate the time taken for its temperature to rise by 2.0 &deg;C at these rates. (c) Explain why its temperature eventually stops rising."),
           p("(a) It receives energy faster than it loses it, so its temperature <strong>rises</strong>.") +
           p("(b) Net rate of gain = 120 &minus; 90 = 30 W. Energy needed: E = mc&Delta;T = 0.50 &times; 900 &times; 2.0 = 900 J. Time t = E/P = 900 &divide; 30 = <strong>30 s</strong>.") +
           p("(c) As the block gets hotter it emits more radiation (and loses more by conduction and convection). When it transfers energy away at 120 W, the same rate as it receives energy, its temperature stays constant.") +
           p("Check: 30 J every second for 30 s gives 900 J, the energy needed.", "color:#4A5568;")) +
    h3("The temperature of the Earth") +
    p("The same idea applies to the whole planet. The Earth absorbs radiation from the Sun and emits infrared radiation from its surface into space. Its average temperature depends on the <strong>balance</strong> between incoming radiation and the radiation emitted from its surface:") +
    ul(["Half of the Earth is in daylight at any moment. The day side absorbs more radiation than it emits and warms up; the night side receives no sunlight, emits more than it absorbs and cools. Averaged over the whole globe and a whole year, absorption and emission have been close to balanced.",
        "Some of the infrared radiation emitted by the surface is absorbed by gases in the atmosphere, such as <strong>carbon dioxide</strong> and water vapour, and re-emitted, much of it back towards the surface. So less energy escapes to space.",
        "Over the past two centuries, burning fossil fuels has increased the carbon dioxide in the atmosphere. More radiation is returned to the surface, so the Earth receives energy faster than it transfers energy away to space, and its average temperature rises: <strong>global warming</strong>, which leads to climate change.",
        "Other factors also change the balance: the amount of ice and cloud (white surfaces reflect sunlight back to space), forests and oceans, and the output of the Sun."]) +
    note("Take care", "&ldquo;Constant temperature&rdquo; does not mean an object has stopped emitting radiation. It means the rate at which it <strong>receives</strong> energy equals the rate at which it <strong>transfers energy away</strong>."))

s4 = card(h2("4. Testing Emitters and Absorbers (Supplement)") +
    h3("Good and bad emitters: Leslie&rsquo;s cube") +
    ul(["A Leslie&rsquo;s cube is a hollow metal cube whose four vertical faces have different surfaces, for example matt black, shiny black, matt white and shiny silver.",
        "Fill it with very hot water, so that all four faces are at the <strong>same temperature</strong>.",
        "Place an infrared detector (or a thermometer with a blackened bulb) at the <strong>same distance</strong> from each face in turn and record the reading.",
        "The highest reading comes from the <strong>matt black</strong> face and the lowest from the <strong>shiny silver</strong> face: matt black is the best emitter and shiny silver the worst."]) +
    fig("fig22-1-leslies-cube.png", 1, "A Leslie&rsquo;s cube filled with hot water: the detector, at the same distance from each face, gives the highest reading for matt black and the lowest for shiny silver.",
        "Left: top view of a square cube of hot water with four faces labelled matt black (right side, facing the detector), shiny black, matt white and shiny silver. A wavy red infrared arrow goes from the matt black face to an infrared detector at the same distance. Right: a bar chart of detector readings, tallest for matt black, then shiny black, matt white, and shortest for shiny silver.", 700) +
    p("A simpler version uses two identical cans, one painted matt black and one shiny silver, filled with the same volume of hot water at the same starting temperature. Record the temperature of each every minute. The black can cools faster (Figure 22.3), but the difference is small when the water is only a little above room temperature, because the rate of cooling depends on the temperature difference.") +
    h3("Good and bad absorbers") +
    ul(["Place a matt black metal plate and a shiny silver metal plate at <strong>equal distances</strong> on either side of a radiant heater, so that each receives the same radiation.",
        "Fix a drawing pin to the back of each plate with a small blob of wax.",
        "Switch on the heater and time how long each pin takes to fall.",
        "The wax on the <strong>matt black</strong> plate melts first and its pin falls first: matt black is the better absorber. Shiny silver reflects most of the radiation, so its wax melts much later."]) +
    fig("fig22-2-absorbers.png", 2, "Matt black and shiny silver plates at equal distances from a radiant heater: the pin on the black plate falls first.",
        "A red radiant heater in the centre with wavy infrared arrows going left to a matt black plate and right to a shiny silver plate. Each plate has a yellow blob of wax holding a drawing pin on its far side. Under the black plate: pin drops first. Under the silver plate: pin stays longer.", 680) +
    p("Alternatively, put the same volume of cold water in a black can and a silver can at equal distances from the heater and record the temperature rise of each in the same time: the water in the black can warms faster.") +
    h3("Rate of emission: surface temperature and surface area") +
    ul(["<strong>Surface temperature:</strong> the higher the surface temperature of an object, the greater the rate at which it emits radiation. A thermal camera shows a cup glowing more brightly when hot tea is poured into it.",
        "<strong>Surface area:</strong> the larger the surface area, the greater the rate of emission (and of absorption). A steel paperclip and a steel radiator at 50 &deg;C have the same temperature, but you feel far more radiation from the radiator because its surface area is much larger.",
        "Small animals huddle together to reduce their total exposed surface area, so they lose energy more slowly; they also absorb some of the radiation emitted by each other."]) +
    fig("fig22-3-cooling-curves.png", 3, "Cooling curves for a matt black can and a shiny silver can, each holding the same volume of water at 80 &deg;C at the start.",
        "A graph of temperature in degrees Celsius against time in minutes from 0 to 20. Both curves start at 80 degrees and fall less steeply with time towards the dashed room temperature line at 20 degrees. The matt black can falls faster, reaching about 38 degrees at 20 minutes; the shiny silver can reaches about 47 degrees.", 640) +
    worked(4, p("Use Figure 22.3. (a) Read the temperature of each can after 10 minutes. (b) Calculate the average rate of cooling of each can over the first 10 minutes. (c) Explain the difference."),
           p("(a) Matt black: about <strong>53 &deg;C</strong>. Shiny silver: about <strong>60 &deg;C</strong>.") +
           p("(b) Black: (80 &minus; 53) &divide; 10 = <strong>2.7 &deg;C/min</strong>. Silver: (80 &minus; 60) &divide; 10 = <strong>2.0 &deg;C/min</strong>.") +
           p("(c) Both cans start at the same temperature with the same surface area, so the only difference is the surface. Matt black is a better emitter of infrared radiation, so the black can transfers energy away faster and cools faster.") +
           p("Check: both curves get less steep as the water approaches room temperature, because the rate of emission falls as the surface temperature falls.", "color:#4A5568;")) +
    worked(5, p("A steel radiator has a surface area of 1.2 m<sup>2</sup>. At 50 &deg;C it emits infrared radiation at 300 W. A steel paperclip with the same surface finish, also at 50 &deg;C, has a surface area of 3.0 cm<sup>2</sup>. Assuming the rate of emission is proportional to surface area, calculate the rate at which the paperclip emits radiation."),
           p("Convert the area: 3.0 cm<sup>2</sup> = 3.0 &times; 10<sup>&minus;4</sup> m<sup>2</sup>.") +
           p("Ratio of areas = 1.2 &divide; (3.0 &times; 10<sup>&minus;4</sup>) = 4000, so the paperclip emits 4000 times less.") +
           p("Rate = 300 &divide; 4000 = <strong>0.075 W</strong>.") +
           p("Check: 1 m<sup>2</sup> = 10<sup>4</sup> cm<sup>2</sup>; same temperature and same surface, so only the area changes the rate.", "color:#4A5568;")) +
    note("Take care", "In a fair test of surfaces keep everything else the same: the same starting temperature, the same volume of water, the same size and shape of container, and the same distance from the heater or detector. Change only the surface."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Cold objects do not give off any radiation; only hot objects radiate.&rdquo;",
     "<strong>All</strong> objects emit infrared radiation, even ice. Hotter objects emit more each second. An object stays at a constant temperature when it absorbs and emits energy at the same rate."),
    ("&ldquo;Shiny surfaces are good emitters because they reflect radiation so well.&rdquo;",
     "A good reflector is a <strong>poor absorber and a poor emitter</strong>. Shiny silver surfaces emit the least radiation; matt black surfaces absorb and emit the most.")])

apps = applications([
    ("Thermal imaging", "Infrared cameras find people in smoke or darkness, spot energy leaks from buildings and check for overheating electrical parts, because warmer objects emit more radiation."),
    ("Solar water heaters", "Panels on roofs have matt black pipes and plates that absorb as much of the Sun&rsquo;s radiation as possible to heat the water inside."),
    ("Emergency blankets", "Shiny foil blankets used by marathon runners and rescue teams are poor emitters, so a casualty loses less energy by radiation."),
    ("White buildings in hot climates", "Light-coloured walls and roofs reflect most of the Sun&rsquo;s radiation, keeping homes cooler and reducing the need for air-conditioning.")])

summ = summary([
    "Thermal radiation is infrared radiation; all objects emit it, and hotter objects emit more each second.",
    "Radiation does not need a medium: it travels through a vacuum, which is how energy reaches the Earth from the Sun.",
    "Matt black surfaces are the best absorbers and emitters and the worst reflectors; shiny silver surfaces are the worst absorbers and emitters and the best reflectors.",
    "An object stays at a constant temperature when it transfers energy away at the same rate as it receives energy; otherwise its temperature rises or falls.",
    "The Earth&rsquo;s temperature depends on the balance between incoming radiation and radiation emitted from its surface; extra carbon dioxide reduces the energy escaping to space and causes global warming.",
    "A Leslie&rsquo;s cube compares emitters; plates with wax and pins (or cans of water) near a heater compare absorbers.",
    "The rate of emission increases with surface temperature and with surface area."])

prac = practice([
    (p("(a) State the part of the electromagnetic spectrum that carries thermal radiation. &nbsp;(b) Explain why energy from the Sun can reach the Earth by radiation but not by conduction or convection."),
     "(a) Infrared. &nbsp;(b) The space between the Sun and the Earth is almost a vacuum. Conduction and convection need particles (a medium) to transfer energy; radiation is an electromagnetic wave and does not need a medium, so it can cross the vacuum."),
    (p("Solar panels for heating water are usually painted matt black, while the outside of a fuel storage tank in a hot country is often painted shiny white or silver. Explain each choice."),
     "Matt black is the best absorber of infrared radiation, so the solar panel absorbs as much of the Sun&rsquo;s radiation as possible and heats the water faster. Shiny white or silver surfaces are poor absorbers and good reflectors, so the tank reflects most of the radiation and its contents stay cooler."),
    (p("Describe an experiment using a Leslie&rsquo;s cube to find which of its surfaces is the best emitter of infrared radiation. Include how you make it a fair test."),
     "Fill the cube with very hot water so all faces are at the same temperature. Place an infrared detector at the same distance from each face in turn and record the reading. Keep the distance the same and take the readings quickly so the temperature hardly changes. The face giving the highest reading (matt black) is the best emitter; the lowest (shiny silver) is the worst."),
    (p("A sealed can holds 0.40 kg of water (specific heat capacity 4200 J/(kg &deg;C)). In sunlight it absorbs energy at 50 W and transfers energy away at 35 W.") +
     p("(a) Calculate the rise in temperature of the water in 10 minutes. &nbsp;(b) Explain why the temperature of the water eventually becomes constant."),
     "(a) Net power = 50 &minus; 35 = 15 W; E = Pt = 15 &times; 600 = 9000 J; &Delta;T = E/(mc) = 9000 &divide; (0.40 &times; 4200) = 5.4 &deg;C. &nbsp;(b) As the can gets hotter it emits radiation (and loses energy) at a greater rate. When it transfers energy away at 50 W, the same rate as it receives energy, there is no net gain and the temperature stays constant."),
    (p("(a) Explain how an increase in carbon dioxide in the atmosphere causes the average temperature of the Earth to rise. &nbsp;(b) Penguins in Antarctica huddle together in large groups. Suggest, in terms of radiation, how this helps them survive."),
     "(a) The Earth&rsquo;s surface emits infrared radiation. Carbon dioxide absorbs some of it and re-emits much of it back to the surface, so less escapes to space. The Earth then receives energy at a greater rate than it transfers energy away, so its temperature rises until a new balance is reached (global warming). &nbsp;(b) Huddling reduces the total surface area exposed to the cold surroundings, so each penguin emits less radiation to the surroundings; they also absorb radiation emitted by their neighbours, so they lose energy more slowly.")])

book = bookrefs([dict(section="Topic 2.3 <em>Transfer of thermal energy</em>, 2.3.3 Radiation: infrared radiation, good and bad absorbers and emitters, Leslie&rsquo;s cube, rate of emission, the temperature of the Earth", pages="115&ndash;126")])
res = resources(book, "2.3.3", "22&ndash;23")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 23: Consequences of Thermal Energy Transfer",
                     "You will apply conduction, convection and radiation to kitchen pans, room heating, vacuum flasks, buildings, fires and car radiators.")]
HTML = lesson(N, "Radiation", "Topic 2: Thermal Physics &middot; Lesson 22", parts)
