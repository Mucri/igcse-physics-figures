import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 56
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 56.%d" % k, cap, alt, width)

def nuc(A, Z, X):
    """Nuclide notation: A above Z, to the left of the symbol."""
    return ('<span style="display:inline-block;vertical-align:middle;text-align:right;line-height:1.05;font-size:0.75em;margin-right:1px;">%s<br>%s</span>%s'
            % (A, Z, X))

obj = objectives([dict(
    code="6.2.1", name="The Sun as a star", page="40",
    core=[("Know that the Sun is a star of medium size, consisting mostly of hydrogen and helium, and that it radiates most of its energy in the infrared, visible light and ultraviolet regions of the electromagnetic spectrum", "")],
    ext=[("Know that stars are powered by nuclear reactions that release energy and that in stable stars the nuclear reactions involve the fusion of hydrogen into helium", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 29, 48 and 55 you need:") +
    ul(["the regions of the electromagnetic spectrum, in order of wavelength",
        "(Supplement) nuclear fusion and nuclide equations",
        "the Sun contains most of the mass of the Solar System"]))

intro = card(h2("Introduction") +
    p("The Sun looks unique to us: huge, blinding and the source of almost all the energy that keeps the Earth alive. Yet look at the night sky and every one of the thousands of points of light you can see is also a sun. Some are smaller and cooler than ours; others are hundreds of times larger.") +
    p("Over a million Earths would fit inside the Sun, and it has been shining steadily for about 4.6 billion years. Understanding what it is made of and how it shines tells us about every other star in the Universe.") +
    p("In this lesson you will describe the Sun as a medium-sized star, made mostly of hydrogen and helium, and the radiation it gives out. Extended candidates will also see that stars are powered by nuclear fusion."))

s1 = card(h2("1. A Medium-sized Star") +
    p("A <strong>star</strong> is a huge ball of hot gas that gives out energy as electromagnetic radiation. The Sun is a star of <strong>medium size</strong>: some stars have less than a tenth of its diameter, while red giants and supergiants can be hundreds or even more than a thousand times wider.") +
    ul(["The Sun consists mostly of <strong>hydrogen</strong> (about three-quarters of its mass) and <strong>helium</strong> (about a quarter), with small amounts of heavier elements.",
        "Its diameter is about 1.4 &times; 10<sup>9</sup> m, and it contains about 99.8% of the mass of the Solar System.",
        "It is the nearest star to the Earth, about 1.5 &times; 10<sup>11</sup> m away. The next nearest star is over 250 000 times further away."]) +
    worked(1, p("The diameter of the Sun is 1.39 &times; 10<sup>9</sup> m and the diameter of the Earth is 1.27 &times; 10<sup>7</sup> m. (a) How many times wider is the Sun than the Earth? (b) Volume depends on diameter cubed. Estimate how many Earths would fit inside the Sun."),
           p("(a) 1.39 &times; 10<sup>9</sup> &divide; 1.27 &times; 10<sup>7</sup> = <strong>109 times</strong>.") +
           p("(b) 109<sup>3</sup> &asymp; <strong>1.3 million</strong> Earths.") +
           p("Check: 100<sup>3</sup> = 1 000 000, so just over a million is sensible.", "color:#4A5568;")) +
    note("Take care", "The Sun is an <strong>ordinary, medium-sized</strong> star. It looks so much bigger and brighter than other stars only because it is so much closer."))

s2 = card(h2("2. The Radiation the Sun Gives Out") +
    p("The Sun radiates energy across the electromagnetic spectrum, but <strong>most of its energy</strong> is in three regions:") +
    ul(["<strong>Infrared</strong>, which we feel as heat (about half of the energy).",
        "<strong>Visible light</strong>, which lets us see; the Sun is brightest in the middle of the visible range.",
        "<strong>Ultraviolet</strong>, which causes sunburn and tanning; most of it is absorbed by the ozone layer before it reaches the ground."]) +
    fig("fig56-1-sun-spectrum.png", 1, "The energy given out by the Sun at each wavelength (calculated for a body at the Sun&rsquo;s surface temperature). Roughly half is infrared, over a third is visible light and about an eighth is ultraviolet.",
        "Graph of relative energy emitted against wavelength in nanometres from 0 to 2500. The curve rises steeply to a peak at about 500 nanometres and then falls slowly. The area under it is shaded purple from 100 to 400 nanometres (ultraviolet, about 12 per cent), yellow from 400 to 700 (visible, about 37 per cent) and pink beyond 700 (infrared, about 51 per cent).", 720) +
    worked(2, p("Give one effect on people of each of the three main types of radiation from the Sun."),
           p("<strong>Infrared</strong>: warms the skin (we feel the Sun&rsquo;s heat).") +
           p("<strong>Visible light</strong>: lets us see; plants use it for photosynthesis.") +
           p("<strong>Ultraviolet</strong>: causes sunburn and tanning and can damage skin and eyes, which is why we use sunscreen and sunglasses.") +
           p("Check: these are the three regions named in the syllabus.", "color:#4A5568;")) +
    note("Take care", "Name all three regions: <strong>infrared, visible and ultraviolet</strong>. The Sun gives out very little radio, X-ray or gamma radiation by comparison."))

s3 = card(h2("3. What Powers the Stars (Supplement)") +
    p("Stars do not &lsquo;burn&rsquo; like a fire. They are powered by <strong>nuclear reactions</strong> that release energy. In a <strong>stable</strong> star such as the Sun, the reaction is the <strong>fusion of hydrogen into helium</strong> in the core.") +
    ul(["The core is extremely hot (about 15 million &deg;C) and dense, so hydrogen nuclei move fast enough to overcome their electrical repulsion and fuse.",
        "In a series of steps, four hydrogen nuclei (protons) become one helium nucleus.",
        "The products have slightly less mass than the hydrogen that fused; this mass is released as a large amount of energy, which eventually leaves the surface as electromagnetic radiation."]) +
    fig("fig56-2-fusion-core.png", 2, "Inside the Sun: hydrogen fuses into helium in the very hot core, and the energy released travels out and leaves the surface as radiation.",
        "A cross-section of the Sun with a dark orange core, a lighter middle layer and a pale outer layer, with short rays around it. Notes: core about 15 million degrees Celsius, hydrogen nuclei fuse into helium releasing energy; overall 4 hydrogen nuclei give 1 helium nucleus plus energy, mass decreases; energy travels out and leaves the surface at about 5500 degrees Celsius as electromagnetic radiation.", 720) +
    worked(3, p("Two steps in the fusion of hydrogen in the Sun are: " + nuc(2, 1, "H") + " + " + nuc(1, 1, "H") + " &rarr; X and X + X &rarr; " + nuc(4, 2, "He") + " + 2" + nuc(1, 1, "H") + ". Identify X."),
           p("First step: nucleon number 2 + 1 = 3; proton number 1 + 1 = 2. X is " + nuc(3, 2, "He") + " (helium-3).") +
           p("Check the second step: nucleon numbers 3 + 3 = 4 + 2 &times; 1 = 6; proton numbers 2 + 2 = 2 + 2 &times; 1 = 4. Both balance.") +
           p("Check: proton number 2 means helium.", "color:#4A5568;")) +
    note("Take care", "Stars are powered by <strong>fusion</strong> (joining light nuclei), not fission. Fission of heavy nuclei is what happens in nuclear power stations."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The Sun is a giant fire, burning fuel with oxygen.&rdquo;",
     "There is no burning. The Sun shines because of <strong>nuclear fusion</strong> of hydrogen into helium in its core."),
    ("&ldquo;The Sun is the biggest and brightest star there is.&rdquo;",
     "The Sun is a <strong>medium-sized</strong> star; many stars are far larger and brighter, but much further away.")])

apps = applications([
    ("Solar power", "Solar panels convert the visible light and some infrared from the Sun into electricity; solar water heaters absorb its infrared."),
    ("UV index", "Weather services give a daily UV index so that people know when to use sunscreen and shade."),
    ("Fusion research", "Scientists are trying to copy the Sun&rsquo;s fusion on Earth as a clean source of energy."),
    ("Solar observatories", "Telescopes in space watch the Sun in ultraviolet and X-rays to warn of solar storms that can disrupt satellites and power grids.")])

summ = summary([
    "The Sun is a star of medium size, consisting mostly of hydrogen and helium.",
    "It radiates most of its energy as infrared, visible light and ultraviolet radiation.",
    "Supplement: stars are powered by nuclear reactions that release energy; in stable stars these involve the fusion of hydrogen into helium."])

prac = practice([
    (p("State the two elements that make up most of the Sun."),
     "Hydrogen and helium."),
    (p("Name the three regions of the electromagnetic spectrum in which the Sun radiates most of its energy."),
     "Infrared, visible light and ultraviolet."),
    (p("The Sun is described as a medium-sized star. Explain why it looks so much bigger and brighter than any other star."),
     "It is much closer to the Earth than any other star (the next nearest is over 250 000 times further away)."),
    (p("The Sun is 1.5 &times; 10<sup>11</sup> m from the Earth. Calculate how long its light takes to reach us, in minutes. (Speed of light = 3.0 &times; 10<sup>8</sup> m/s.)"),
     "<em>t</em> = 1.5 &times; 10<sup>11</sup> &divide; 3.0 &times; 10<sup>8</sup> = 500 s = 8.3 minutes."),
    (p("(Supplement) Explain what powers a stable star such as the Sun, and why this releases energy."),
     "Nuclear fusion: in the hot, dense core, hydrogen nuclei fuse to form helium. The products have slightly less mass than the hydrogen, and this lost mass is released as energy.")])

book = bookrefs([dict(section="Topic 6.2 <em>Stars and the Universe</em>, 6.2.1 The Sun as a star", pages="286&ndash;294")])
res = resources(book, "6.2.1", "40")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 57: Stars",
                     "You will learn about galaxies and light-years, and (Extended) follow the life cycle of a star from cloud to white dwarf, neutron star or black hole.")]
HTML = lesson(N, "The Sun as a Star", "Topic 6: Space Physics &middot; Lesson 56", parts)
