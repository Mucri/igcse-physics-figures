import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 28
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 28.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.2.4", name="Dispersion of light", page="25",
    core=[("Describe the dispersion of light as illustrated by the refraction of white light by a glass prism", ""),
          ("Know the traditional seven colours of the visible spectrum in order of frequency and in order of wavelength", "")],
    ext=[("Recall that visible light of a single frequency is described as monochromatic", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 24 and 26 you need:") +
    ul(["v = f&lambda;, and that the frequency of a wave does not change when it is refracted",
        "light slows down and bends towards the normal on entering glass; the more it slows, the more it bends",
        "refractive index n = speed in vacuum / speed in material = sin i / sin r (Supplement)"]))

intro = card(h2("Introduction") +
    p("After a shower of rain, with the Sun low behind you, a rainbow may appear: an arc of colours from red on the outside to violet on the inside. Sunlight looks white, yet it contains all of these colours. The raindrops have separated them.") +
    p("In 1666 Isaac Newton showed the same effect indoors with a glass prism. He split a narrow beam of sunlight into a band of colours, the <strong>spectrum</strong>, and then used a second prism to recombine the colours into white light, proving that the colours came from the sunlight, not from the glass.") +
    p("In this lesson you will describe how a prism disperses white light, learn the seven colours of the visible spectrum in order of frequency and wavelength, and (Extended) meet monochromatic light."))

s1 = card(h2("1. Dispersion by a Prism") +
    p("White light is a mixture of light of many different frequencies (wavelengths). In a vacuum all of them travel at the same speed, 3.0 &times; 10<sup>8</sup> m/s. In glass, water or any other transparent material, <strong>different frequencies travel at slightly different speeds</strong>, so each colour is refracted by a slightly different amount.") +
    ul(["When a narrow beam of white light enters a triangular glass prism at an angle, each colour is refracted through a different angle, so the colours begin to separate.",
        "At the second face the light is refracted again in the same sense, so the colours spread out further.",
        "<strong>Red</strong> light slows down least and is refracted (deviated) <strong>least</strong>; <strong>violet</strong> light slows down most and is refracted <strong>most</strong>.",
        "The splitting of white light into its colours by refraction is called <strong>dispersion</strong>. The band of colours produced is the <strong>visible spectrum</strong>."]) +
    fig("fig28-1-prism-dispersion.png", 1, "Dispersion of white light by a glass prism. Violet is refracted most and red least; the spread of colours is exaggerated for clarity.",
        "A triangular glass prism. A black ray of white light enters the left face from the lower left. Inside the prism it begins to separate, and at the right face it leaves as a fan of seven coloured rays from red at the top to violet at the bottom. Red is deviated least and violet most.", 680) +
    h3("Demonstrating dispersion") +
    p("In a darkened room, shine a narrow beam of white light from a ray box through a slit onto one face of a glass prism. Rotate the prism until a band of colours appears on a white screen on the far side. If the light enters the glass along the normal it is not bent at that face, so no dispersion occurs there; a rectangular block produces only a slight coloured fringe because the two parallel faces undo each other&rsquo;s dispersion. The triangular shape of the prism adds the two deviations together.") +
    h3("Rainbows") +
    p("A rainbow forms when sunlight enters raindrops. Each drop refracts the light as it enters (dispersing it), reflects it from the back of the drop, and refracts it again as it leaves, spreading the colours further. Light of each colour reaches your eye from drops at a particular angle, so you see coloured arcs, with red on the outside and violet on the inside.") +
    fig("fig28-3-raindrop.png", 2, "In a raindrop, sunlight is refracted on entering, reflected from the back surface and refracted again on leaving, so the colours are separated (spread exaggerated).",
        "A large circle representing a raindrop. A black ray of sunlight enters at the upper left and splits into red, green and violet rays, which cross the drop, reflect from the back on the right, cross the drop again and leave at the bottom, spreading apart into separate red, green and violet rays.", 600) +
    note("Take care", "The prism does not add colour to the light: the colours were already present in the white light. Dispersion only <strong>separates</strong> them, because each frequency travels at a different speed in glass."))

s2 = card(h2("2. The Visible Spectrum") +
    p("The traditional seven colours of the visible spectrum, in order of <strong>increasing frequency</strong> (and so <strong>decreasing wavelength</strong>), are:") +
    formula("red, orange, yellow, green, blue, indigo, violet", "Red: lowest frequency, longest wavelength. Violet: highest frequency, shortest wavelength.") +
    p("In order of increasing wavelength the list is reversed: violet, indigo, blue, green, yellow, orange, red. A memory aid uses the first letters, ROY G BIV; you can make up your own sentence, for example <em>Run Over Your Garden But Into Vegetables</em>. The colours merge gradually into one another, so the boundaries between them are not sharp.") +
    fig("fig28-2-visible-spectrum.png", 3, "The visible spectrum from red (wavelength about 700 nm, frequency about 4.3 &times; 10<sup>14</sup> Hz) to violet (about 400 nm, 7.5 &times; 10<sup>14</sup> Hz).",
        "A horizontal colour band shading from red on the left through orange, yellow, green, blue and indigo to violet on the right. A wavelength scale beneath runs from 700 nanometres on the left to 400 nanometres on the right. A frequency scale below runs from 4.3 to 7.5 times 10 to the 14 hertz. An arrow above points right: increasing frequency, decreasing wavelength.", 700) +
    table(["Colour", "Approximate wavelength / nm", "Position in the spectrum"], [
        ["red", "about 620&ndash;700", "longest wavelength, lowest frequency, least refracted"],
        ["orange, yellow, green, blue, indigo", "between 620 and 420", "in order of decreasing wavelength"],
        ["violet", "about 400&ndash;420", "shortest wavelength, highest frequency, most refracted"]]) +
    worked(1, p("The speed of light in air is 3.0 &times; 10<sup>8</sup> m/s. Calculate the frequency of (a) red light of wavelength 700 nm (b) violet light of wavelength 400 nm. (1 nm = 1 &times; 10<sup>&minus;9</sup> m.)"),
           p("(a) f = v/&lambda; = 3.0 &times; 10<sup>8</sup> &divide; (700 &times; 10<sup>&minus;9</sup>) = <strong>4.3 &times; 10<sup>14</sup> Hz</strong>.") +
           p("(b) f = 3.0 &times; 10<sup>8</sup> &divide; (400 &times; 10<sup>&minus;9</sup>) = <strong>7.5 &times; 10<sup>14</sup> Hz</strong>.") +
           p("Check: violet has the shorter wavelength, so it must have the higher frequency.", "color:#4A5568;")) +
    worked(2, p("(Supplement) For a type of glass, the refractive index is 1.51 for red light and 1.53 for violet light. (a) Calculate the speed of each colour in the glass. (b) A ray of white light enters the glass from air at an angle of incidence of 50&deg;. Calculate the angle of refraction for each colour."),
           p("(a) Red: v = 3.0 &times; 10<sup>8</sup> &divide; 1.51 = <strong>1.99 &times; 10<sup>8</sup> m/s</strong>. Violet: v = 3.0 &times; 10<sup>8</sup> &divide; 1.53 = <strong>1.96 &times; 10<sup>8</sup> m/s</strong>.") +
           p("(b) Red: sin r = sin 50&deg; &divide; 1.51 = 0.507, r = <strong>30.5&deg;</strong>. Violet: sin r = sin 50&deg; &divide; 1.53 = 0.501, r = <strong>30.0&deg;</strong>.") +
           p("Check: violet is slower and has the smaller angle of refraction, so it is bent more; the half-degree difference is why the spread from a prism is small and needs a screen some distance away to show clearly.", "color:#4A5568;")) +
    note("Take care", "Learn the order both ways. Questions may ask for the colours in order of <strong>increasing frequency</strong> (red first) or <strong>increasing wavelength</strong> (violet first)."))

s3 = card(h2("3. Monochromatic Light (Supplement)") +
    p("Visible light of a <strong>single frequency</strong> (and so a single wavelength and a single colour) is described as <strong>monochromatic</strong>. Lasers produce monochromatic light; for example, a green laser pointer emits light of wavelength about 532 nm.") +
    ul(["Monochromatic light passing into glass at an angle is still refracted, but because it contains only one frequency it is <strong>not dispersed</strong>: it is not split into other colours.",
        "Shine a green laser beam through a glass block or prism and rotate it: the beam bends, but it stays a single green beam whatever the angle.",
        "White light, sunlight and the light from ordinary lamps contain many frequencies and are not monochromatic."]) +
    worked(3, p("A student shines (a) a narrow beam of white light and (b) a red laser beam through the same glass prism. Describe and explain what is seen on a screen in each case."),
           p("(a) A band of colours from red to violet: white light contains many frequencies, which travel at different speeds in glass and are refracted by different amounts, so they are dispersed.") +
           p("(b) A single red spot, deviated by the prism: laser light is <strong>monochromatic</strong> (one frequency), so every part of the beam is refracted by the same amount and no dispersion occurs.") +
           p("Check: dispersion needs a mixture of frequencies.", "color:#4A5568;")) +
    note("Take care", "Monochromatic means <strong>one frequency</strong>, not just &ldquo;one colour as it looks to the eye&rdquo;: white paint or a white lamp is not monochromatic, and some light that looks like one colour (such as yellow from a mixture of red and green) contains several frequencies."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The prism colours the light; the colours are made by the glass.&rdquo;",
     "The colours are <strong>already present</strong> in white light. The prism only separates them, because each frequency is refracted by a different amount. A second prism can recombine them into white light."),
    ("&ldquo;Red light is refracted most because it has the longest wavelength.&rdquo;",
     "In glass, <strong>violet</strong> light slows down most and is refracted most; <strong>red</strong> is refracted least.")])

apps = applications([
    ("Rainbows and halos", "Dispersion of sunlight in raindrops (and in ice crystals high in the atmosphere) produces rainbows and coloured halos around the Sun and Moon."),
    ("Spectroscopes", "Prisms (and gratings) split light from stars and flames into spectra, revealing which elements are present, from steel analysis to astronomy."),
    ("Gemstones and crystal glass", "Cut diamonds and crystal glass disperse white light into flashes of colour, known as &lsquo;fire&rsquo;."),
    ("Lasers", "Monochromatic laser light does not disperse, so it gives a sharp, single-colour beam for barcode scanners, surveying and optical fibre links.")])

summ = summary([
    "White light is a mixture of frequencies; in glass each frequency travels at a different speed and is refracted by a different amount.",
    "Dispersion is the splitting of white light into its colours; a glass prism shows it, with red refracted least and violet most.",
    "In order of increasing frequency (decreasing wavelength): red, orange, yellow, green, blue, indigo, violet.",
    "Rainbows form by refraction, dispersion and reflection of sunlight in raindrops.",
    "Light of a single frequency is monochromatic; it is refracted but not dispersed."])

prac = practice([
    (p("List the seven colours of the visible spectrum in order of <strong>increasing wavelength</strong>, and state which colour has the highest frequency."),
     "Violet, indigo, blue, green, yellow, orange, red. Violet has the highest frequency."),
    (p("Describe how you would use a glass prism to show the dispersion of white light, and what you would see."),
     "In a darkened room, shine a narrow beam of white light from a ray box (through a slit) at one face of a triangular glass prism, at an angle. Place a white screen beyond the prism and rotate the prism until a band of colours (spectrum) appears: red, orange, yellow, green, blue, indigo, violet, with red deviated least and violet most."),
    (p("Explain why a prism separates white light into colours, and why violet light is deviated more than red light."),
     "White light contains many frequencies. In glass they travel at different speeds, so each is refracted through a different angle at each face and the colours separate. Violet light is slowed down more than red light in glass, so it is refracted (bent) more."),
    (p("The speed of light in air is 3.0 &times; 10<sup>8</sup> m/s. (a) Calculate the frequency of green light of wavelength 530 nm. (b) A light has a frequency of 4.6 &times; 10<sup>14</sup> Hz. Calculate its wavelength and suggest its colour."),
     "(a) f = 3.0 &times; 10<sup>8</sup> &divide; (530 &times; 10<sup>&minus;9</sup>) = 5.7 &times; 10<sup>14</sup> Hz. &nbsp;(b) &lambda; = 3.0 &times; 10<sup>8</sup> &divide; 4.6 &times; 10<sup>14</sup> = 6.5 &times; 10<sup>&minus;7</sup> m (650 nm): red."),
    (p("(a) State what is meant by monochromatic light. &nbsp;(b) A beam from a green laser is passed through a glass prism. Describe and explain what is seen on a screen. &nbsp;(c) For a glass, n = 1.514 for red light and n = 1.530 for violet light. Calculate the difference between the speeds of red and violet light in the glass."),
     "(a) Light of a single frequency. &nbsp;(b) A single green spot (the beam is refracted, changing direction) but no spectrum: the light has only one frequency, so it cannot be dispersed. &nbsp;(c) Red: 3.0 &times; 10<sup>8</sup> &divide; 1.514 = 1.98 &times; 10<sup>8</sup> m/s; violet: 3.0 &times; 10<sup>8</sup> &divide; 1.530 = 1.96 &times; 10<sup>8</sup> m/s; difference = 2.1 &times; 10<sup>6</sup> m/s (red faster).")])

book = bookrefs([dict(section="Topic 3.2 <em>Light</em>, 3.2.4 Dispersion of light: the prism, the visible spectrum, monochromatic light", pages="136&ndash;159")])
res = resources(book, "3.2.4", "25")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 29: Electromagnetic Spectrum",
                     "You will place visible light in the full electromagnetic spectrum, from radio waves to gamma rays, and learn the uses and dangers of each region.")]
HTML = lesson(N, "Dispersion of Light", "Topic 3: Waves &middot; Lesson 28", parts)
