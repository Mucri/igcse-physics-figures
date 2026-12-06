import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 55
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 55.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.1.2", name="The Solar System", page="39&ndash;40",
    core=[("Describe the Solar System as containing:<br>(a) one star, the Sun<br>(b) the eight named planets and know their order from the Sun<br>(c) minor planets that orbit the Sun, including dwarf planets such as Pluto and asteroids in the asteroid belt<br>(d) moons, that orbit the planets<br>(e) smaller Solar System bodies, including comets and natural satellites", ""),
          ("Know that, in comparison to each other, the four planets nearest the Sun are rocky and small and the four planets furthest from the Sun are gaseous and large, and explain this difference by referring to an accretion model for Solar System formation, to include:<br>(a) the model&rsquo;s dependence on gravity<br>(b) the presence of many elements in interstellar clouds of gas and dust<br>(c) the rotation of material in the cloud and the formation of an accretion disc", ""),
          ("Know that the strength of the gravitational field<br>(a) at the surface of a planet depends on the mass of the planet<br>(b) around a planet decreases as the distance from the planet increases", ""),
          ("Calculate the time it takes light to travel a significant distance such as between objects in the Solar System", ""),
          ("Know that the Sun contains most of the mass of the Solar System and this explains why the planets orbit the Sun", ""),
          ("Know that the force that keeps an object in orbit around the Sun is the gravitational attraction of the Sun", "")],
    ext=[("Know that planets, minor planets and comets have elliptical orbits, and recall that the Sun is not at the centre of the elliptical orbit, except when the orbit is approximately circular", ""),
         ("Analyse and interpret planetary data about orbital distance, orbital duration, density, surface temperature and uniform gravitational field strength at the planet&rsquo;s surface", ""),
         ("Know that the strength of the Sun&rsquo;s gravitational field decreases and that the orbital speeds of the planets decrease as the distance from the Sun increases", ""),
         ("Know that an object in an elliptical orbit travels faster when closer to the Sun and explain this using the conservation of energy", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 2, 3, 9 and 54 you need:") +
    ul(["speed = distance &divide; time, and standard form",
        "weight = mass &times; gravitational field strength",
        "kinetic and gravitational potential energy, and conservation of energy",
        "the Earth&rsquo;s orbit, and (Supplement) orbital speed <em>v</em> = 2&pi;<em>r</em>/<em>T</em>"]))

intro = card(h2("Introduction") +
    p("Ancient astronomers noticed that a few bright points of light did not stay fixed among the stars but slowly wandered across the sky. The Greeks called them <em>planetes</em>, &lsquo;wanderers&rsquo;, which gives us the word planet.") +
    p("We now know that those wanderers are worlds like our own, from scorching Mercury to icy Neptune, all held in orbit by the gravity of one star. Together with their moons, the asteroids, dwarf planets and comets, they make up the Solar System.") +
    p("In this lesson you will describe what the Solar System contains and how it formed, and use the speed of light to calculate travel times across it. Extended candidates will also study elliptical orbits and interpret data about the planets."))

s1 = card(h2("1. What the Solar System Contains") +
    ul(["<strong>One star, the Sun</strong>, at the centre.",
        "<strong>Eight planets</strong>, which in order from the Sun are: <strong>Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune</strong>. (A sentence such as &lsquo;My Very Easy Method Just Speeds Up Naming&rsquo; can help you remember the order.)",
        "<strong>Minor planets</strong> that orbit the Sun: <strong>dwarf planets</strong> such as Pluto and Ceres, which are too small to count as planets, and <strong>asteroids</strong>, rocky bodies mostly in the <strong>asteroid belt</strong> between Mars and Jupiter.",
        "<strong>Moons</strong>, which orbit the planets. The Earth has one; Mercury and Venus have none; Jupiter and Saturn each have dozens.",
        "<strong>Smaller bodies</strong> such as <strong>comets</strong>, balls of ice and dust in long elliptical orbits that grow glowing tails when they come close to the Sun, and <strong>natural satellites</strong> (any natural object that orbits a larger one)."]) +
    fig("fig55-1-solar-system.png", 1, "The members of the Solar System (not to scale): the Sun, four small rocky inner planets, the asteroid belt, four large gaseous outer planets, the dwarf planet Pluto, a moon and a comet.",
        "From the Sun on the left: Mercury, Venus, Earth with its Moon, and Mars, labelled inner planets small and rocky; then a band of dots, the asteroid belt; then Jupiter, Saturn with rings, Uranus and Neptune, labelled outer planets large and gaseous; then the tiny dwarf planet Pluto and a comet with a tail. Sizes and distances not to scale.", 760) +
    note("Take care", "The four <strong>inner</strong> planets (Mercury to Mars) are small and <strong>rocky</strong>; the four <strong>outer</strong> planets (Jupiter to Neptune) are large and <strong>gaseous</strong>. Pluto is a <strong>dwarf</strong> planet, not one of the eight."))

s2 = card(h2("2. How the Solar System Formed: the Accretion Model") +
    p("The Solar System formed about 4.6 billion years ago from an <strong>interstellar cloud of gas and dust</strong>. The cloud contained <strong>many elements</strong>, mostly hydrogen and helium but also smaller amounts of heavier elements such as carbon, oxygen, silicon and iron.") +
    ul(["<strong>Gravity</strong> pulled the material of the cloud together, so the cloud collapsed.",
        "The cloud was <strong>rotating</strong>; as it collapsed it spun faster and flattened into a spinning <strong>accretion disc</strong>, with most of the material at the centre forming the Sun.",
        "In the disc, particles stuck together and gravity pulled in more and more material, so clumps grew into planets. This gradual growth by gaining material is called <strong>accretion</strong>."]) +
    fig("fig55-2-accretion.png", 2, "The accretion model: a rotating cloud of gas and dust collapses under gravity into a spinning disc around the young Sun; planets grow in the disc by attracting more material.",
        "Three panels. 1: a scattered cloud of grey dust particles with a curved arrow showing rotation. 2: the particles flattened into a thin disc with an orange young Sun at the centre. 3: the Sun with a disc around it and planets formed in it: small rocky ones near the Sun and large gas giants further out.", 760) +
    p("This explains why the planets are of two kinds:") +
    ul(["<strong>Close to the Sun</strong> it was very hot, so light substances such as hydrogen, helium and ices could not condense; only rock and metal could form solids. The inner planets are therefore <strong>small and rocky</strong>.",
        "<strong>Further out</strong> it was cold, so ices could form solid cores; these grew large enough for their gravity to pull in huge amounts of the very plentiful hydrogen and helium gas. The outer planets are therefore <strong>large and gaseous</strong>."]) +
    note("Take care", "Mention all three parts of the model in an answer: <strong>gravity</strong>, a cloud containing <strong>many elements</strong>, and <strong>rotation</strong> forming an accretion disc."))

s3 = card(h2("3. Gravity, Orbits and Light Travel Times") +
    p("The <strong>gravitational field strength</strong> at the surface of a planet depends on the planet&rsquo;s <strong>mass</strong>: Jupiter, the most massive planet, has a surface field strength of about 23 N/kg, while Mars has 3.7 N/kg. Around any planet, the field gets <strong>weaker as the distance from the planet increases</strong>.") +
    p("The Sun contains about <strong>99.8%</strong> of the mass of the whole Solar System, so its gravitational pull is by far the strongest. This explains why the planets orbit the Sun. The force that keeps a planet, asteroid or comet in orbit is the <strong>gravitational attraction of the Sun</strong>; in the same way, a planet&rsquo;s gravity keeps its moons in orbit.") +
    p("Distances in the Solar System are so large that even light, travelling at 3.0 &times; 10<sup>8</sup> m/s, takes minutes or hours to cross them:") +
    formula("time = distance &divide; speed &nbsp;&nbsp;&nbsp; <em>t</em> = <em>s</em> / <em>v</em>", "speed of light <em>v</em> = 3.0 &times; 10<sup>8</sup> m/s") +
    worked(1, p("Jupiter is 7.8 &times; 10<sup>11</sup> m from the Sun. Calculate the time taken for sunlight to reach Jupiter, in minutes."),
           p("<em>t</em> = <em>s</em> / <em>v</em> = 7.8 &times; 10<sup>11</sup> &divide; 3.0 &times; 10<sup>8</sup> = 2600 s.") +
           p("2600 &divide; 60 = <strong>43 minutes</strong>.") +
           p("Check: powers of ten: 10<sup>11</sup> &divide; 10<sup>8</sup> = 10<sup>3</sup>; 7.8 &divide; 3.0 = 2.6.", "color:#4A5568;")) +
    worked(2, p("Sunlight takes 8.0 minutes to reach the Earth. Calculate the distance from the Sun to the Earth."),
           p("<em>t</em> = 8.0 &times; 60 = 480 s.") +
           p("<em>s</em> = <em>v</em> &times; <em>t</em> = 3.0 &times; 10<sup>8</sup> &times; 480 = <strong>1.44 &times; 10<sup>11</sup> m</strong> (144 million km).") +
           p("Check: this is close to the average Sun&ndash;Earth distance of 1.5 &times; 10<sup>11</sup> m (the true time is about 8.3 minutes).", "color:#4A5568;")) +
    note("Take care", "Change the time into <strong>seconds</strong> and the distance into <strong>metres</strong> before using the speed of light in m/s."))

s4 = card(h2("4. Elliptical Orbits and Planetary Data (Supplement)") +
    p("Planets, minor planets and comets move in <strong>elliptical</strong> (oval) orbits. The Sun is <strong>not at the centre</strong> of the ellipse but at a point (a focus) to one side, so the distance from the Sun changes. Only when an orbit is approximately circular, as the planets&rsquo; orbits nearly are, is the Sun close to the centre. Comets have very elongated orbits.") +
    fig("fig55-3-elliptical-orbit.png", 3, "An elliptical orbit (much more elongated than a planet&rsquo;s). The Sun is not at the centre. The object moves fastest when closest to the Sun and slowest when furthest away.",
        "An oval orbit with a grey dot at its centre and the Sun to the left of the centre. Five positions of an orbiting object carry red speed arrows: the longest arrow at the point closest to the Sun, labelled closest, fastest; the shortest at the point furthest from the Sun, labelled furthest, slowest.", 720) +
    p("An object in an elliptical orbit travels <strong>faster when it is closer to the Sun</strong>. This follows from the <strong>conservation of energy</strong>: as the object moves towards the Sun, it falls through the Sun&rsquo;s gravitational field, so it loses gravitational potential energy and gains the same amount of kinetic energy, and speeds up. Moving away again, its kinetic energy changes back into gravitational potential energy and it slows down. The total energy stays the same.") +
    p("The table gives data for the eight planets. As the <strong>distance from the Sun increases</strong>, the strength of the Sun&rsquo;s gravitational field decreases and the <strong>orbital speed decreases</strong>, so the outer planets move more slowly as well as having further to go:") +
    table(["Planet", "Orbital distance / million km", "Orbital duration / Earth days", "Density / kg/m<sup>3</sup>", "Surface temperature / &deg;C", "Surface <em>g</em> / N/kg", "Orbital speed / km/s"], [
        ["Mercury", "57.9", "88", "5427", "167", "3.7", "47.8"],
        ["Venus", "108.2", "224.7", "5243", "464", "8.9", "35.0"],
        ["Earth", "149.6", "365.2", "5514", "15", "9.8", "29.8"],
        ["Mars", "227.9", "687", "3933", "&minus;65", "3.7", "24.1"],
        ["Jupiter", "778.6", "4331", "1326", "&minus;110", "23.1", "13.1"],
        ["Saturn", "1433.5", "10 747", "687", "&minus;140", "9.0", "9.7"],
        ["Uranus", "2872.5", "30 589", "1271", "&minus;195", "8.7", "6.8"],
        ["Neptune", "4495.1", "59 800", "1638", "&minus;200", "11.0", "5.5"]]) +
    fig("fig55-4-orbital-speeds.png", 4, "Orbital speed of each planet, calculated from <em>v</em> = 2&pi;<em>r</em>/<em>T</em> with the data in the table, against distance from the Sun. Orbital speed decreases as distance increases.",
        "Graph of orbital speed in kilometres per second against distance from the Sun in millions of kilometres. Points fall along a smooth curve: Mercury 48, Venus 35, Earth 30, Mars 24, Jupiter 13, Saturn 10, Uranus 7 and Neptune 5 kilometres per second.", 720) +
    worked(3, p("Use the table to describe (a) how orbital duration changes with orbital distance (b) how surface temperature changes with orbital distance, and name the planet that does not fit the pattern (c) how the densities of the inner and outer planets compare."),
           p("(a) As the orbital distance increases, the orbital duration increases (and increases more rapidly than the distance).") +
           p("(b) As the orbital distance increases, the surface temperature generally decreases. <strong>Venus</strong> does not fit: it is hotter than Mercury (464 &deg;C) because its thick carbon dioxide atmosphere traps heat.") +
           p("(c) The inner (rocky) planets have high densities (about 4000&ndash;5500 kg/m<sup>3</sup>); the outer (gaseous) planets have low densities (about 700&ndash;1600 kg/m<sup>3</sup>). Saturn is less dense than water.") +
           p("Check: describe patterns in the form &lsquo;as X increases, Y &hellip;&rsquo;.", "color:#4A5568;")) +
    note("Take care", "Surface <em>g</em> depends on the planet&rsquo;s mass <strong>and</strong> its radius, so a huge but low-density planet such as Uranus can have a weaker surface field than the Earth."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;There is no gravity in space, so the planets just drift around the Sun.&rdquo;",
     "The Sun&rsquo;s <strong>gravitational attraction</strong> keeps every planet in orbit. Without it, each planet would fly off in a straight line."),
    ("&ldquo;The Sun is at the centre of every orbit, and planets move at a steady speed.&rdquo;",
     "Orbits are <strong>elliptical</strong> with the Sun off-centre, and an orbiting object moves <strong>faster when closer</strong> to the Sun.")])

apps = applications([
    ("Space probes", "Mission controllers allow for the light travel time: a radio command takes between about 3 and 22 minutes to reach Mars, depending on where the two planets are."),
    ("Asteroid watching", "Telescopes track asteroids and comets whose elliptical orbits cross the Earth&rsquo;s, to spot any risk of a collision."),
    ("Gravity assists", "Probes such as Voyager used the gravity of Jupiter and Saturn to change speed and direction on their way to the outer planets."),
    ("Searching for other worlds", "Astronomers have found thousands of planets orbiting other stars, many in systems that formed from accretion discs like ours.")])

summ = summary([
    "The Solar System contains the Sun, eight planets (Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune), minor planets (dwarf planets and asteroids), moons, and smaller bodies such as comets.",
    "The inner planets are small and rocky and the outer planets large and gaseous, explained by the accretion model: gravity, a cloud of many elements, and a rotating accretion disc.",
    "Surface gravitational field strength depends on a planet&rsquo;s mass; the field weakens with distance. The Sun has most of the mass, and its gravity keeps the planets in orbit.",
    "Light travel time = distance &divide; 3.0 &times; 10<sup>8</sup> m/s.",
    "Supplement: orbits are elliptical with the Sun off-centre; an object moves faster when closer to the Sun (energy conservation); orbital speed and the Sun&rsquo;s field decrease with distance."])

prac = practice([
    (p("List the eight planets in order from the Sun and state where the asteroid belt is."),
     "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. The asteroid belt is between Mars and Jupiter."),
    (p("Explain, using the accretion model, why the planets close to the Sun are small and rocky while those further away are large and gaseous."),
     "The Solar System formed from a rotating cloud of gas and dust containing many elements, which gravity pulled into a spinning accretion disc. Near the Sun it was hot, so only rock and metal could form solids, giving small rocky planets. Further out it was cold enough for ices to form large cores, whose gravity then attracted large amounts of hydrogen and helium gas, giving large gaseous planets."),
    (p("Saturn is 1.43 &times; 10<sup>12</sup> m from the Sun. Calculate how long sunlight takes to reach Saturn, in minutes."),
     "<em>t</em> = 1.43 &times; 10<sup>12</sup> &divide; 3.0 &times; 10<sup>8</sup> = 4770 s = 79 minutes (about 1 hour 20 minutes)."),
    (p("Explain why the planets orbit the Sun and not the Earth or Jupiter."),
     "The Sun contains most (99.8%) of the mass of the Solar System, so its gravitational attraction is far stronger than any planet&rsquo;s; this attraction is the force that keeps the planets in orbit around it."),
    (p("(Supplement) A comet has a very elongated elliptical orbit. (a) State where the Sun is in relation to the orbit. (b) Explain, in terms of energy, why the comet is fastest when it is closest to the Sun."),
     "(a) The Sun is not at the centre; it is near one end of the ellipse (at a focus). &nbsp;(b) As the comet moves towards the Sun it loses gravitational potential energy, which is converted into kinetic energy (total energy is conserved), so its speed is greatest at the closest point.")])

book = bookrefs([dict(section="Topic 6.1 <em>Earth and the Solar System</em>, 6.1.2 The Solar System: planets, formation, gravity, orbits and planetary data", pages="276&ndash;285")])
res = resources(book, "6.1.2", "39&ndash;40")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 56: The Sun as a Star",
                     "You will learn what kind of star the Sun is, what it is made of, the radiation it gives out and (Extended) what powers it.")]
HTML = lesson(N, "The Solar System", "Topic 6: Space Physics &middot; Lesson 55", parts)
