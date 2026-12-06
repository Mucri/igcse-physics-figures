import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 26
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 26.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.2.2", name="Refraction of light", page="24",
    core=[("Define and use the terms normal, angle of incidence and angle of refraction", ""),
          ("Describe an experiment to show refraction of light by transparent blocks of different shapes", ""),
          ("Describe the passage of light through a transparent material (limited to the boundaries between two mediums only)", ""),
          ("State the meaning of critical angle", ""),
          ("Describe internal reflection and total internal reflection using both experimental and everyday examples", "")],
    ext=[("Define refractive index, n, as the ratio of the speeds of a wave in two different regions", ""),
         ("Recall and use the equation n = sin i / sin r", ""),
         ("Recall and use the equation n = 1 / sin c", ""),
         ("Describe the use of optical fibres, particularly in telecommunications", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 24 and 25 you need:") +
    ul(["waves refract when their speed changes; the frequency stays the same and the wavelength changes",
        "the normal is a line at 90&deg; to a surface, and angles are measured from it",
        "the law of reflection, i = r",
        "using sin and sin<sup>&minus;1</sup> on a calculator (degrees mode)"]))

intro = card(h2("Introduction") +
    p("Put a straw in a glass of water and it seems to bend at the surface. Look down into a swimming pool and it seems shallower than it really is. Look through a glass of water at a picture behind it and the picture appears shifted or even reversed. All of these effects happen because light changes <strong>speed</strong> when it passes from one transparent material to another, and so changes <strong>direction</strong>: it is <strong>refracted</strong>.") +
    p("Under some conditions, light inside glass or water cannot escape at all and is reflected back completely, as if from a perfect mirror. This <strong>total internal reflection</strong> makes diamonds sparkle and lets optical fibres carry internet data under oceans.") +
    p("In this lesson you will describe refraction at a boundary, investigate it with glass blocks, and explain the critical angle and total internal reflection. Extended candidates will also use refractive index, n = sin i / sin r and n = 1 / sin c, and describe optical fibres."))

s1 = card(h2("1. Refraction at a Boundary") +
    p("When a ray of light crosses the boundary between two transparent materials (mediums) at an angle, it changes direction. Draw the <strong>normal</strong> at the point where the ray crosses the boundary. The <strong>angle of incidence, i</strong>, is between the incident ray and the normal; the <strong>angle of refraction, r</strong>, is between the refracted ray and the normal.") +
    ul(["Light travelling from air into glass (or water) <strong>slows down</strong> and bends <strong>towards the normal</strong> (r is smaller than i).",
        "Light travelling from glass (or water) into air <strong>speeds up</strong> and bends <strong>away from the normal</strong> (the angle in air is larger).",
        "A ray that meets the boundary <strong>along the normal</strong> (i = 0) changes speed but does not change direction.",
        "At every boundary a little of the light is also reflected (partial reflection)."]) +
    fig("fig26-1-glass-block.png", 1, "A ray passing through a rectangular glass block. It bends towards the normal on entering and away from the normal on leaving, and emerges parallel to the incident ray but shifted sideways.",
        "A rectangular glass block. An incident ray from the upper left strikes the top face, where a dashed normal is drawn; the angle i between the ray and the normal in air is larger than the angle r between the refracted ray and the normal in the glass. Inside the block the ray is steeper. At the bottom face it bends away from the normal and leaves as the emergent ray, parallel to the incident ray but displaced sideways from the dotted extension of the incident ray.", 640) +
    h3("Experiment: refraction by transparent blocks") +
    ul(["Place a rectangular glass (or Perspex) block on a sheet of paper and draw round it.",
        "Shine a narrow ray from a ray box at the block at an angle. Mark the incident ray and the emergent ray with two small crosses each, far apart.",
        "Remove the block. Join the crosses and draw the ray through the block from the point of entry to the point of exit. Draw normals at both points and measure i and r with a protractor.",
        "Repeat for different angles of incidence. Then repeat with blocks of other shapes: a triangular prism (the ray is bent twice in the same direction), a semicircular block (a ray aimed at the centre of the flat face enters the curved face along a radius, so it is not bent there), and a lens shape."]) +
    p("For a rectangular block the emergent ray is <strong>parallel</strong> to the incident ray, because the bending at the two parallel faces is equal and opposite.") +
    note("Take care", "Measure the angle of refraction from the normal, not from the surface of the block. When the light enters a slower material it bends <strong>towards</strong> the normal; when it enters a faster material it bends <strong>away</strong>."))

s2 = card(h2("2. Refractive Index and Snell&rsquo;s Law (Supplement)") +
    p("Light travels at 3.0 &times; 10<sup>8</sup> m/s in a vacuum (and almost as fast in air), but only about 2.0 &times; 10<sup>8</sup> m/s in glass. The <strong>refractive index, n</strong>, of a material is the ratio of the speeds of the wave in the two regions:") +
    formula("n = speed of light in a vacuum (or air) &divide; speed of light in the material", "A ratio of two speeds, so n is a pure number with no unit. The larger n, the slower light travels in the material and the more it bends.") +
    p("Measurements of i and r show that sin i &divide; sin r has the same value for every angle of incidence: this constant ratio is the refractive index (<strong>Snell&rsquo;s law</strong>):") +
    formula("n = sin i / sin r", "i = angle in air (or vacuum); r = angle in the material") +
    worked(1, p("A narrow beam of light enters a transparent material with an angle of incidence of 50&deg; and is refracted at 20&deg;. Calculate (a) the refractive index of the material (b) the speed of light in the material. The speed of light in a vacuum is 3.00 &times; 10<sup>8</sup> m/s."),
           p("(a) n = sin i / sin r = sin 50&deg; / sin 20&deg; = 0.766 / 0.342 = <strong>2.24</strong>.") +
           p("(b) n = v<sub>vacuum</sub> / v<sub>material</sub>, so v<sub>material</sub> = v<sub>vacuum</sub> / n = 3.00 &times; 10<sup>8</sup> &divide; 2.24 = <strong>1.34 &times; 10<sup>8</sup> m/s</strong>.") +
           p("Check: light is slower in the material, as it must be when it bends towards the normal.", "color:#4A5568;")) +
    worked(2, p("Light travels at 2.00 &times; 10<sup>8</sup> m/s in a glass block. (a) Calculate the refractive index of the glass. (b) A ray strikes the block from air at an angle of incidence of 40&deg;. Calculate the angle of refraction."),
           p("(a) n = 3.00 &times; 10<sup>8</sup> &divide; 2.00 &times; 10<sup>8</sup> = <strong>1.50</strong>.") +
           p("(b) sin r = sin i / n = sin 40&deg; &divide; 1.50 = 0.643 &divide; 1.50 = 0.429, so r = sin<sup>&minus;1</sup> 0.429 = <strong>25&deg;</strong> (25.4&deg;).") +
           p("Check: r is less than i, so the ray bends towards the normal on entering the glass.", "color:#4A5568;")) +
    note("Take care", "Make sure your calculator is in <strong>degrees</strong> mode. In n = sin i / sin r, the angle i is always the one in air (the larger angle), so n is always greater than 1."))

s3 = card(h2("3. Critical Angle and Total Internal Reflection") +
    p("Now consider light travelling <strong>inside</strong> glass towards a boundary with air. It speeds up as it leaves, so it bends away from the normal, and a little light is reflected back into the glass (<strong>internal reflection</strong>). As the angle of incidence inside the glass is increased:") +
    ul(["the refracted ray bends further and further from the normal and the reflected ray becomes brighter;",
        "at one particular angle of incidence the refracted ray travels along the boundary, at 90&deg; to the normal. This angle of incidence is the <strong>critical angle, c</strong>;",
        "for any angle of incidence <strong>greater than the critical angle</strong>, no light leaves: all of it is reflected back inside the glass. This is <strong>total internal reflection</strong> (TIR)."]) +
    p("Total internal reflection can happen only when light is travelling from a slower (more optically dense) material towards a faster one, such as glass to air or water to air, <strong>and</strong> the angle of incidence is greater than the critical angle. For glass the critical angle is about 42&deg;; for water it is about 49&deg;.") +
    fig("fig26-2-critical-angle.png", 2, "Light inside a semicircular glass block meeting the flat glass&ndash;air face: (a) below the critical angle it is refracted out, with weak reflection (b) at the critical angle it travels along the surface (c) above the critical angle it is totally internally reflected.",
        "Three semicircular glass blocks with the flat face at the top and a dashed normal at its centre. In each, a red ray enters the curved face along a radius and strikes the centre of the flat face. In a, at a small angle, most light refracts out into the air, bending away from the normal, with a thin weak reflected ray. In b, at about 42 degrees, the refracted ray runs along the flat surface. In c, at a larger angle, all of the light is reflected back into the block.", 760) +
    h3("Showing total internal reflection") +
    p("Aim a ray from a ray box at the curved face of a semicircular glass block, directed at the centre of the flat face, so that it enters along a radius without bending. Slowly rotate the block (or the ray box) to increase the angle of incidence at the flat face, watching the refracted and reflected rays. Mark the position where the refracted ray just grazes the surface and measure the angle of incidence: this is the critical angle. Beyond it, only the reflected ray is seen.") +
    h3("Everyday examples") +
    ul(["Prisms in binoculars, periscopes and some cameras: light meets the glass&ndash;air face at 45&deg;, greater than 42&deg;, so it is totally reflected. Prisms reflect more light and give sharper images than silvered mirrors.",
        "A cut diamond sparkles because its critical angle is very small (about 24&deg;), so light entering it is totally internally reflected many times before it escapes from the top.",
        "Seen from under water, the surface of a swimming pool looks like a silvery mirror at steep angles, because light from under water is totally internally reflected.",
        "Cat&rsquo;s-eye road studs and bicycle reflectors send light back towards drivers.",
        "Optical fibres (Section 4)."]) +
    note("Take care", "The critical angle is an <strong>angle of incidence</strong> (inside the denser material), measured from the normal. Total internal reflection cannot happen when light travels from air into glass."))

s4 = card(h2("4. Critical Angle Calculations and Optical Fibres (Supplement)") +
    p("At the critical angle the angle of refraction in air is 90&deg;, and sin 90&deg; = 1. Applying Snell&rsquo;s law to light leaving the material gives:") +
    formula("n = 1 / sin c", "so sin c = 1/n; the larger the refractive index, the smaller the critical angle") +
    worked(3, p("(a) The refractive index of a type of glass is 1.50. Calculate the critical angle for a glass&ndash;air boundary. (b) Water has a refractive index of 1.33. Light in water strikes the water&ndash;air surface at an angle of incidence of 60&deg;. Determine whether it leaves the water."),
           p("(a) sin c = 1/n = 1 &divide; 1.50 = 0.667, so c = sin<sup>&minus;1</sup> 0.667 = <strong>41.8&deg;</strong> (about 42&deg;).") +
           p("(b) sin c = 1 &divide; 1.33 = 0.752, so c = 48.8&deg;. The angle of incidence, 60&deg;, is greater than the critical angle, so the light is <strong>totally internally reflected</strong> and does not leave the water.") +
           p("Check: glass has the larger n, so it has the smaller critical angle.", "color:#4A5568;")) +
    h3("Optical fibres") +
    p("An optical fibre is a very thin, flexible strand of extremely pure glass. It has a <strong>core</strong> surrounded by <strong>cladding</strong> made of glass with a lower refractive index. Light sent into one end strikes the core&ndash;cladding boundary at an angle greater than the critical angle, so it is <strong>totally internally reflected</strong> again and again, and travels along the fibre even when it bends. Very little light escapes, and the pure glass absorbs very little.") +
    fig("fig26-3-optical-fibre.png", 3, "Light travels along an optical fibre by repeated total internal reflection at the boundary between the core and the cladding.",
        "A long horizontal fibre with a light blue core between two grey cladding layers. A red ray zigzags along the core, reflecting from the top and bottom boundaries of the core. A caption says that at every reflection the angle of incidence is greater than the critical angle.", 700) +
    ul(["<strong>Telecommunications:</strong> telephone calls, television and internet data are coded as very fast pulses of infrared or visible light from lasers and sent along optical fibres, including cables under the oceans between continents. Compared with copper wires, fibres carry far more information, lose less energy over long distances (so fewer boosters are needed), are lighter and cheaper to lay, and are not affected by electrical interference.",
        "<strong>Medicine:</strong> an endoscope contains bundles of fibres; one carries light down into the patient&rsquo;s body and another carries the image back, so doctors can see inside the stomach or a joint without major surgery.",
        "<strong>Other uses:</strong> lighting, decorative lamps and sensors in hard-to-reach places."]) +
    note("Take care", "In explaining how an optical fibre works, state both conditions: the light is in the core, which has the <strong>higher</strong> refractive index, and it meets the boundary at an angle of incidence <strong>greater than the critical angle</strong>, so it is totally internally reflected."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Light always bends when it passes into glass.&rdquo;",
     "A ray that enters <strong>along the normal</strong> (angle of incidence 0&deg;) changes speed but not direction. Bending happens only when the ray meets the boundary at an angle."),
    ("&ldquo;Total internal reflection can happen when light passes from air into water.&rdquo;",
     "TIR needs light travelling towards a material in which it is <strong>faster</strong> (water to air, glass to air) at an angle of incidence greater than the critical angle.")])

apps = applications([
    ("Internet and telephone", "Undersea optical fibre cables carry most of the world&rsquo;s international data as pulses of light kept inside the fibre by total internal reflection."),
    ("Medical endoscopes", "Bundles of optical fibres light up and view the inside of the body through a small opening, allowing diagnosis and keyhole surgery."),
    ("Binoculars and cameras", "Prisms using total internal reflection fold the light path, making binoculars short and giving bright, sharp images."),
    ("Gemstones", "Diamonds are cut so that light is totally internally reflected inside many times, making them sparkle.")])

summ = summary([
    "Refraction is the change of direction of light when it crosses a boundary at an angle, because its speed changes; angles are measured from the normal.",
    "Light bends towards the normal when it slows down (air to glass) and away from the normal when it speeds up (glass to air); along the normal it does not bend.",
    "A ray through a rectangular block emerges parallel to the incident ray; prisms and semicircular blocks show refraction at other shapes.",
    "The critical angle is the angle of incidence in the denser material for which the angle of refraction is 90&deg;; above it, total internal reflection occurs.",
    "Refractive index n = speed in vacuum / speed in material = sin i / sin r = 1 / sin c.",
    "Optical fibres carry light by repeated total internal reflection; they are used in telecommunications and endoscopes."])

prac = practice([
    (p("(a) State what is meant by the critical angle. &nbsp;(b) State the <strong>two</strong> conditions needed for total internal reflection."),
     "(a) The angle of incidence (in the denser material) at which the angle of refraction is 90&deg;. &nbsp;(b) The light must be travelling from a material in which it is slower towards one in which it is faster (e.g. glass to air), and the angle of incidence must be greater than the critical angle."),
    (p("Describe an experiment to show refraction of light by a rectangular glass block, and state what you would observe for a ray that enters at an angle."),
     "Draw round the block on paper; shine a narrow ray from a ray box at an angle; mark the incident and emergent rays with crosses; remove the block, join the points and draw normals; measure i and r. Observation: the ray bends towards the normal on entering, away from the normal on leaving, and emerges parallel to the incident ray but displaced sideways."),
    (p("A ray of light in air strikes a Perspex block with an angle of incidence of 45&deg;. The angle of refraction is 28&deg;. Calculate (a) the refractive index of Perspex (b) the speed of light in Perspex. (Speed of light in air = 3.0 &times; 10<sup>8</sup> m/s.)"),
     "(a) n = sin 45&deg; / sin 28&deg; = 0.707 / 0.469 = 1.51. &nbsp;(b) v = 3.0 &times; 10<sup>8</sup> &divide; 1.51 = 2.0 &times; 10<sup>8</sup> m/s."),
    (p("The refractive index of diamond is 2.42. (a) Calculate the critical angle for diamond. (b) Suggest why a cut diamond sparkles much more than a glass copy of the same shape (n = 1.50)."),
     "(a) sin c = 1/2.42 = 0.413, so c = 24.4&deg;. &nbsp;(b) Diamond&rsquo;s critical angle is much smaller than glass&rsquo;s (about 42&deg;), so far more of the light inside it strikes the faces at angles greater than the critical angle and is totally internally reflected many times before leaving, mostly through the top, making it sparkle."),
    (p("An optical fibre has a core of refractive index 1.48. (a) Calculate the critical angle for light in the core. (b) A ray in the core strikes the boundary at an angle of incidence of 70&deg;. State and explain what happens. (c) Give <strong>two</strong> advantages of optical fibres over copper wires for telecommunications."),
     "(a) sin c = 1/1.48 = 0.676, so c = 42.5&deg;. &nbsp;(b) 70&deg; is greater than the critical angle, so the ray is totally internally reflected and stays in the core. &nbsp;(c) Any two of: carry much more information (data) per second; less energy lost over long distances, so fewer boosters needed; lighter and thinner; not affected by electrical interference; more secure.")])

book = bookrefs([dict(section="Topic 3.2 <em>Light</em>, 3.2.2 Refraction of light: refraction at a boundary, refractive index, critical angle, total internal reflection, optical fibres", pages="136&ndash;159")])
res = resources(book, "3.2.2", "24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 27: Thin Lenses",
                     "You will see how converging and diverging lenses bend light, draw ray diagrams to find the images they form, and learn how lenses correct short and long sight.")]
HTML = lesson(N, "Refraction of Light", "Topic 3: Waves &middot; Lesson 26", parts)
