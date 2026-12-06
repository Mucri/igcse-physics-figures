import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 27
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 27.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.2.3", name="Thin lenses", page="25",
    core=[("Describe the action of thin converging and thin diverging lenses on a parallel beam of light", ""),
          ("Define and use the terms focal length, principal axis and principal focus (focal point)", ""),
          ("Draw and use ray diagrams for the formation of a real image by a converging lens", ""),
          ("Describe the characteristics of an image using the terms enlarged/same size/diminished, upright/inverted and real/virtual", ""),
          ("Know that a virtual image is formed when diverging rays are extrapolated backwards and does not form a visible projection on a screen", "")],
    ext=[("Draw and use ray diagrams for the formation of a virtual image by a converging lens", ""),
         ("Describe the use of a single lens as a magnifying glass", ""),
         ("Describe the use of converging and diverging lenses to correct long-sightedness and short-sightedness", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 25 and 26 you need:") +
    ul(["light refracts (bends) when it passes from air into glass at an angle, and when it leaves",
        "a ray along the normal passes straight through",
        "the difference between a real image (rays meet; can be put on a screen) and a virtual image (rays only appear to come from it)"]))

intro = card(h2("Introduction") +
    p("A <strong>lens</strong> is a shaped piece of transparent material, usually glass or plastic, whose curved surfaces refract light in a controlled way. Lenses are in cameras, phones, projectors, microscopes, telescopes and spectacles, and you have two in each eye: the cornea and the eye lens, which are made of living cells and proteins.") +
    p("There are two types. A <strong>converging</strong> (convex) lens is thicker in the middle and bends light inwards to a point. A <strong>diverging</strong> (concave) lens is thinner in the middle and spreads light out. Whether the image is bigger or smaller, upright or upside down, real or virtual depends on the lens and on where the object is placed.") +
    p("In this lesson you will describe how each type of lens acts on a parallel beam, use the terms focal length, principal axis and principal focus, and draw ray diagrams to find images. Extended candidates will also draw virtual images, explain the magnifying glass, and see how lenses correct short and long sight."))

s1 = card(h2("1. Converging and Diverging Lenses") +
    ul(["The <strong>principal axis</strong> is the line through the centre of the lens at right angles to it.",
        "A <strong>converging lens</strong> refracts a beam of light parallel to the principal axis so that the rays <strong>converge</strong> (come together) and pass through a single point on the axis: the <strong>principal focus</strong> (focal point), F.",
        "A <strong>diverging lens</strong> refracts a parallel beam so that the rays <strong>diverge</strong> (spread out) as if they came from a single point on the axis on the same side as the incoming light: its principal focus, F.",
        "The <strong>focal length, f</strong>, is the distance from the centre of the lens to the principal focus. A lens has a principal focus on each side, at the same distance.",
        "A more powerful (more strongly curved, or thicker) lens bends light more and has a <strong>shorter</strong> focal length."]) +
    fig("fig27-1-parallel-beams.png", 1, "(a) A converging lens brings a parallel beam to a real focus F. (b) A diverging lens spreads a parallel beam so that it appears to come from F (dashed lines).",
        "Part a: four horizontal red rays enter a convex lens and converge to the point F on the principal axis to the right, then spread out again. The distance from the lens to F is labelled focal length f. Part b: four horizontal red rays enter a concave lens and spread out; dashed lines traced back from them meet at F on the left of the lens, on the same side as the incoming light. The distance from the lens to F is labelled focal length f.", 700) +
    p("You can measure the focal length of a converging lens roughly by forming a sharp image of a distant window (whose rays are almost parallel) on a sheet of paper: the distance from the lens to the paper is approximately f.") +
    note("Take care", "The principal focus of a converging lens is <strong>real</strong>: light actually passes through it. The principal focus of a diverging lens is <strong>virtual</strong>: the rays only appear to come from it, so draw the traced-back lines dashed."))

s2 = card(h2("2. Ray Diagrams for Real Images") +
    p("To locate the image of an object (drawn as an upright arrow standing on the principal axis), draw at least two of these three rays from the top of the object. The lens is drawn as a thin line or lens shape; all bending is shown at its centre line.") +
    ul(["<strong>Ray 1:</strong> parallel to the principal axis, then refracted through the principal focus F on the far side.",
        "<strong>Ray 2:</strong> through the centre of the lens, undeviated (straight on).",
        "<strong>Ray 3:</strong> through the principal focus F on the near side, then refracted parallel to the axis."]) +
    p("Where the rays cross after the lens is the top of the image. Because the light really passes through that point, the image is <strong>real</strong> and can be formed on a screen. Describe the image using three pairs of words:") +
    table(["Size", "Orientation", "Nature"], [
        ["enlarged / same size / diminished", "upright / inverted", "real / virtual"]]) +
    fig("fig27-2-real-images.png", 2, "Ray diagrams for a converging lens with focal length 10 cm and an object 4.0 cm tall (a) at 25 cm, beyond 2F (b) at 15 cm, between F and 2F.",
        "Two ray diagrams. In each, a navy object arrow stands on the principal axis to the left of a convex lens, with F and 2F marked on both sides. A red ray goes parallel to the axis then through F; a blue ray goes straight through the centre; a green ray goes through the left F then parallel. The rays meet below the axis on the right, where an orange inverted image arrow is drawn. In a, the object is beyond 2F and the image is between F and 2F, smaller. In b, the object is between F and 2F and the image is beyond 2F, larger.", 600) +
    table(["Object", "Image", "Use"], [
        ["very far away", "at F; diminished, inverted, real", "camera, eye"],
        ["beyond 2F", "between F and 2F; diminished, inverted, real", "camera, eye"],
        ["at 2F", "at 2F; same size, inverted, real", "same-size copier"],
        ["between F and 2F", "beyond 2F; enlarged, inverted, real", "projector"],
        ["at F", "no image: rays leave parallel", "spotlight"],
        ["inside F", "same side as object; enlarged, upright, <strong>virtual</strong>", "magnifying glass"]]) +
    worked(1, p("An object 4.0 cm tall stands 25 cm from a converging lens of focal length 10 cm. A scale drawing (Figure 27.2(a)) is used to find the image. (a) State the measured image distance and height. (b) Describe the image."),
           p("(a) The rays meet <strong>16.7 cm</strong> (about 17 cm) from the lens on the far side; the image is <strong>2.7 cm</strong> tall, below the axis.") +
           p("(b) Diminished, inverted, real.") +
           p("Check: the object is beyond 2F (20 cm), so the image must lie between F and 2F (10 cm to 20 cm) and be smaller; 16.7 cm and 2.7 cm fit.", "color:#4A5568;")) +
    worked(2, p("A projector lens has a focal length of 10 cm. The slide (object), 4.0 cm high, is 15 cm from the lens. Using a ray diagram (Figure 27.2(b)), the image forms 30 cm from the lens and is 8.0 cm high. (a) Describe the image. (b) Explain why the slide is put into the projector upside down."),
           p("(a) <strong>Enlarged</strong> (8.0 cm from 4.0 cm, twice the size), <strong>inverted</strong>, <strong>real</strong> (it can be formed on the screen).") +
           p("(b) The lens inverts the image, so an upside-down slide gives an upright picture on the screen.") +
           p("Check: object between F and 2F gives an image beyond 2F (20 cm): 30 cm fits.", "color:#4A5568;")) +
    note("Take care", "Draw ray diagrams with a ruler on squared or graph paper and choose a scale (for example 1 cm on paper = 2 cm in reality). Real rays are solid lines with arrows; only lines traced backwards to find a virtual image are dashed."))

s3 = card(h2("3. Virtual Images and the Magnifying Glass (Supplement)") +
    p("When the object is <strong>closer to a converging lens than its principal focus</strong>, the rays leaving the lens are still <strong>diverging</strong>: they never meet. To find the image, extend (extrapolate) the refracted rays <strong>backwards</strong> as dashed lines until they meet, on the same side of the lens as the object. The rays only appear to come from this point, so the image is <strong>virtual</strong>: it can be seen by looking through the lens, but it does not form a visible projection on a screen.") +
    fig("fig27-3-virtual-images.png", 3, "Virtual images. (a) An object inside F of a converging lens gives an enlarged, upright, virtual image: a magnifying glass. (b) A diverging lens always gives a diminished, upright, virtual image.",
        "Part a: a small navy object arrow inside F of a convex lens. A red ray parallel to the axis is refracted through F on the far side, and a blue ray passes straight through the centre; both diverge. Dashed lines traced back from them meet further left, above the axis, at a larger dashed orange upright arrow labelled virtual image. Part b: an object arrow to the left of a concave lens. A red ray parallel to the axis leaves the lens diverging, as if from F on the left (dashed); a blue ray passes through the centre. The dashed line and the blue ray cross between F and the lens at a small dashed orange upright arrow labelled virtual image.", 760) +
    h3("The magnifying glass") +
    ul(["A single converging lens is used as a magnifying glass by holding it so that the object is <strong>inside the focal length</strong> (closer to the lens than F).",
        "Looking through the lens, you see an <strong>enlarged, upright, virtual</strong> image, further away than the object.",
        "A lens with a shorter focal length (more strongly curved) gives greater magnification."]) +
    h3("Diverging lenses") +
    p("Wherever the object is placed, a diverging lens forms an image that is <strong>virtual</strong> (it cannot be projected onto a screen), <strong>diminished</strong> and <strong>upright</strong>, on the same side of the lens as the object.") +
    worked(3, p("A stamp 3.0 cm wide is viewed through a converging lens of focal length 10 cm held 6.0 cm from it. A ray diagram (Figure 27.3(a)) shows the image 15 cm from the lens on the same side as the stamp, 7.5 cm wide. (a) Describe the image. (b) Explain why it cannot be formed on a screen. (c) Calculate how many times wider the image is than the stamp."),
           p("(a) <strong>Enlarged, upright, virtual</strong>.") +
           p("(b) The refracted rays diverge and never actually meet; they only appear to come from the image, which is found by extending them backwards.") +
           p("(c) 7.5 &divide; 3.0 = <strong>2.5 times</strong>.") +
           p("Check: object inside F (6.0 cm &lt; 10 cm), so the image must be virtual and upright on the same side.", "color:#4A5568;")) +
    note("Take care", "For a virtual image, draw the real rays to the right of the lens with arrows, and draw only the backwards extensions dashed; draw the image arrow dashed too."))

s4 = card(h2("4. Correcting Sight (Supplement)") +
    p("In the eye, the <strong>cornea</strong> (fixed focal length) does most of the focusing and the <strong>eye lens</strong> makes fine adjustments: small muscles change its shape, making it thinner (longer focal length) to focus on distant objects and fatter for near ones. Together they form a real, inverted image on the light-sensitive <strong>retina</strong>, which sends signals to the brain. A normal adult eye can focus from a <strong>near point</strong> of about 25 cm to a <strong>far point</strong> at infinity.") +
    ul(["<strong>Short sight</strong> (myopia): distant objects look blurred. The eye lens cannot be made thin enough, or the eyeball is too long, so light from a distant object is focused <strong>in front of</strong> the retina. The far point is only a few metres away. Correction: a <strong>diverging lens</strong> (spectacles or contact lens) spreads the rays out a little before they enter the eye, so they are focused on the retina.",
        "<strong>Long sight</strong> (hypermetropia): near objects look blurred. The lens cannot be made fat enough, or the eyeball is too short, so light from a near object is focused <strong>behind</strong> the retina. The near point is further than 25 cm, so reading is difficult. Correction: a <strong>converging lens</strong> bends the rays inwards before they enter the eye, bringing the focus forward onto the retina and the near point back to about 25 cm."]) +
    fig("fig27-4-sight-correction.png", 4, "(a) A short-sighted eye focuses light from a distant object in front of the retina; (b) a diverging lens corrects it. (c) A long-sighted eye focuses light from a near object behind the retina; (d) a converging lens corrects it.",
        "Four eye diagrams, each a circle with a lens at the front and the retina at the back shown in red. a: parallel rays from a distant object cross in front of the retina. b: a diverging lens in front of the eye spreads the rays slightly so they meet on the retina. c: rays from a near point object would meet behind the retina (dashed). d: a converging lens in front of the eye bends the rays inwards so they meet on the retina.", 720) +
    note("Take care", "Short sight: <strong>can</strong> see near objects, needs a <strong>diverging</strong> lens. Long sight: <strong>can</strong> see far objects, needs a <strong>converging</strong> lens. Say where the light is focused without correction (in front of or behind the retina)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;If you cover half of a lens, half of the image disappears.&rdquo;",
     "Every part of the lens receives light from every point of the object, so covering half the lens leaves the <strong>whole image</strong>, just dimmer."),
    ("&ldquo;A virtual image is not really there, so you cannot see it.&rdquo;",
     "You can see a virtual image by looking through the lens (or into a mirror). It is called virtual because the rays do <strong>not actually meet</strong> there, so it cannot be projected onto a screen.")])

apps = applications([
    ("Cameras and phones", "A converging lens forms a diminished, inverted, real image of a distant scene on the sensor; moving the lens focuses objects at different distances."),
    ("Projectors", "With the object between F and 2F, a converging lens forms an enlarged, inverted, real image on a distant screen."),
    ("Spectacles and contact lenses", "Diverging lenses correct short sight and converging lenses correct long sight, helping hundreds of millions of people to see clearly."),
    ("Magnifying glasses", "A converging lens held close to small print, a stamp or a circuit board gives an enlarged, upright, virtual image.")])

summ = summary([
    "A converging lens brings a parallel beam to a real principal focus; a diverging lens spreads it as if from a virtual principal focus.",
    "Focal length is the distance from the centre of the lens to the principal focus; the principal axis passes through the centre at 90&deg; to the lens.",
    "Ray diagrams use a ray parallel to the axis (then through F), a ray through the centre (undeviated) and a ray through F (then parallel).",
    "Images are described as enlarged/same size/diminished, upright/inverted and real/virtual.",
    "A virtual image is found by extending diverging rays backwards; it cannot be projected onto a screen.",
    "A converging lens with the object inside F is a magnifying glass; diverging lenses correct short sight and converging lenses correct long sight."])

prac = practice([
    (p("Define (a) the principal focus (b) the focal length of a converging lens."),
     "(a) The point on the principal axis through which rays parallel to the axis pass after refraction by the lens. &nbsp;(b) The distance from the centre of the lens to the principal focus."),
    (p("Describe what happens to a parallel beam of light passing through (a) a converging lens (b) a diverging lens. (c) State why the principal focus of a diverging lens is described as virtual."),
     "(a) The rays are refracted inwards and converge to (meet at) the principal focus, then spread out. &nbsp;(b) The rays are refracted outwards and diverge. &nbsp;(c) The rays do not actually pass through it; they only appear to come from it when traced backwards."),
    (p("An object 3.0 cm high is placed 30 cm from a converging lens of focal length 12 cm. A scale ray diagram shows the image 20 cm from the lens. (a) Use the ray through the centre of the lens to calculate the height of the image. (b) Describe the image."),
     "(a) The ray through the centre is straight, so the heights are in the same ratio as the distances: 3.0 &times; 20/30 = 2.0 cm. &nbsp;(b) Diminished, inverted, real (formed on the other side of the lens)."),
    (p("A student uses a converging lens of focal length 8.0 cm as a magnifying glass to look at an insect 0.50 cm long, placed 5.0 cm from the lens. A ray diagram shows the image 13 cm from the lens on the same side as the insect.") +
     p("(a) Calculate the length of the image. &nbsp;(b) Describe the image. &nbsp;(c) Explain why the insect must be closer than 8.0 cm to the lens."),
     "(a) The ray through the centre gives 0.50 &times; 13.3/5.0 = 1.3 cm. &nbsp;(b) Enlarged, upright, virtual. &nbsp;(c) Only when the object is inside the focal length do the refracted rays diverge, so they appear to come from an enlarged, upright, virtual image; further away the lens forms an inverted real image instead."),
    (p("A person can read a book clearly but cannot see the board at the front of a classroom clearly. (a) Name this defect of vision. (b) Explain where light from the board is focused in the eye. (c) State the type of lens needed to correct it and explain how it helps."),
     "(a) Short sight (short-sightedness, myopia). &nbsp;(b) The eye lens is too powerful (cannot be made thin enough) or the eyeball too long, so light from the distant board is focused in front of the retina, giving a blurred image. &nbsp;(c) A diverging lens: it spreads the rays out before they enter the eye, so the eye focuses them further back, on the retina.")])

book = bookrefs([dict(section="Topic 3.2 <em>Light</em>, 3.2.3 Thin lenses: converging and diverging lenses, ray diagrams, real and virtual images, the magnifying glass, correcting sight", pages="136&ndash;159")])
res = resources(book, "3.2.3", "25")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 28: Dispersion of Light",
                     "You will see how a prism splits white light into the colours of the spectrum, and why each colour is refracted by a different amount.")]
HTML = lesson(N, "Thin Lenses", "Topic 3: Waves &middot; Lesson 27", parts)
