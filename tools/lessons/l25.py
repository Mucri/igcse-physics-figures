import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 25
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 25.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.2.1", name="Reflection of light", page="24",
    core=[("Define and use the terms normal, angle of incidence and angle of reflection", ""),
          ("Describe the formation of an optical image by a plane mirror and give its characteristics, i.e. same size, same distance from mirror, virtual", ""),
          ("State that for reflection, the angle of incidence is equal to the angle of reflection; recall and use this relationship", "")],
    ext=[("Use simple constructions, measurements and calculations for reflection by plane mirrors", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lesson 24 you need:") +
    ul(["light is a transverse electromagnetic wave that can travel through a vacuum",
        "waves are reflected at a plane surface, and a ray shows the direction in which a wave travels",
        "wavefronts are drawn at right angles to rays"]))

intro = card(h2("Introduction") +
    p("Your eyes detect light that comes straight from light sources, such as the Sun or a lamp, and light that has been <strong>reflected</strong> from everything else around you. Most objects are seen only because they reflect light into your eyes.") +
    p("On its way to your eyes, light can also pass through water, glass and other transparent materials, changing speed and direction. This can produce strange effects, such as a straw that seems bent in a glass of water. Understanding how light travels has let us design mirrors, periscopes, cameras and the lenses in spectacles that correct poor eyesight. Over the next four lessons you will study reflection, refraction, lenses and the colours of white light.") +
    p("In this lesson you will use the terms normal, angle of incidence and angle of reflection, state and use the law of reflection, and describe the image formed by a plane (flat) mirror. Extended candidates will also construct ray diagrams and carry out calculations for plane mirrors."))

s1 = card(h2("1. The Law of Reflection") +
    p("A <strong>ray diagram</strong> shows the path of narrow beams of light (rays) as straight lines with arrows. When light meets a plane mirror:") +
    ul(["the <strong>incident ray</strong> is the ray arriving at the mirror; the <strong>reflected ray</strong> is the ray leaving it;",
        "the <strong>normal</strong> is a line drawn at right angles (90&deg;) to the mirror surface at the point where the incident ray strikes it;",
        "the <strong>angle of incidence, i</strong>, is the angle between the incident ray and the normal;",
        "the <strong>angle of reflection, r</strong>, is the angle between the reflected ray and the normal."]) +
    fig("fig25-1-law-of-reflection.png", 1, "The angle of incidence i and the angle of reflection r are both measured from the normal, and are equal.",
        "A horizontal plane mirror with hatching on its back. A dashed vertical normal rises from the point where an incident ray from the upper left strikes the mirror. A reflected ray leaves to the upper right. The angle between the incident ray and the normal is marked i; the angle between the reflected ray and the normal is marked r. A label reads i equals r.", 600) +
    formula("angle of incidence = angle of reflection &nbsp;&nbsp; (i = r)", "The incident ray, the reflected ray and the normal all lie in the same plane.") +
    p("This is the <strong>law of reflection</strong>. It is obeyed by all waves (Lesson 24), and it works for curved mirrors too, as long as the normal is drawn at right angles to the surface at the point where the ray strikes.") +
    h3("Investigating the law") +
    ul(["Draw a straight line on a sheet of paper and stand a plane mirror along it. Draw a normal at the middle of the line.",
        "Shine a narrow ray of light from a ray box along a line at a measured angle of incidence, for example 20&deg;, to strike the mirror where the normal meets it.",
        "Mark two points far apart on the reflected ray with small crosses, remove the mirror and join them up to the point of incidence.",
        "Measure the angle of reflection with a protractor. Repeat for 30&deg;, 40&deg;, 50&deg; and 60&deg;. Each time, r is equal to i (within the uncertainty of about 1&deg; or 2&deg;)."]) +
    worked(1, p("A ray of light strikes a plane mirror. The angle between the incident ray and the <strong>mirror surface</strong> is 35&deg;. Calculate (a) the angle of incidence (b) the angle of reflection (c) the angle between the incident ray and the reflected ray."),
           p("(a) The normal is at 90&deg; to the mirror, so i = 90&deg; &minus; 35&deg; = <strong>55&deg;</strong>.") +
           p("(b) r = i = <strong>55&deg;</strong>.") +
           p("(c) Angle between the rays = i + r = 55&deg; + 55&deg; = <strong>110&deg;</strong>.") +
           p("Check: the reflected ray also makes 35&deg; with the mirror surface, and 35&deg; + 110&deg; + 35&deg; = 180&deg;, a straight line along the mirror.", "color:#4A5568;")) +
    note("Take care", "Always measure the angles of incidence, reflection (and, later, refraction) from the <strong>normal</strong>, never from the surface. If a question gives the angle to the mirror, subtract it from 90&deg; first."))

s2 = card(h2("2. The Image in a Plane Mirror") +
    p("When you look into a plane mirror, you see an image of yourself that seems to be behind the glass. The image formed by a plane mirror is:") +
    ul(["the <strong>same size</strong> as the object;",
        "the <strong>same distance</strong> behind the mirror as the object is in front of it (on a line through the object at right angles to the mirror);",
        "<strong>upright</strong> (the same way up as the object), but laterally inverted: left and right appear swapped, which is why writing looks reversed in a mirror;",
        "<strong>virtual</strong>."]) +
    h3("Virtual and real images") +
    p("A <strong>virtual image</strong> is one that the rays of light only <strong>appear</strong> to come from: the rays do not actually pass through it, so it cannot be formed (projected) on a screen. If you put a sheet of paper behind a mirror where the image seems to be, no picture appears on it. The image in a plane mirror is always virtual.") +
    p("A <strong>real image</strong> is one where the rays of light actually meet, so it can be projected onto a screen. A data projector or a camera uses a lens to form a real image; you will draw these in Lesson 27.") +
    worked(2, p("A student stands 1.5 m in front of a plane mirror. (a) State the distance between the student and her image. (b) She walks 0.5 m towards the mirror. Calculate the new distance between her and her image. (c) She walks towards the mirror at 0.4 m/s. State how fast she and her image approach each other."),
           p("(a) The image is 1.5 m behind the mirror, so the distance is 1.5 + 1.5 = <strong>3.0 m</strong>.") +
           p("(b) She is now 1.0 m from the mirror and the image is 1.0 m behind it: 1.0 + 1.0 = <strong>2.0 m</strong>.") +
           p("(c) The image also moves towards the mirror at 0.4 m/s, so they approach each other at 0.4 + 0.4 = <strong>0.8 m/s</strong>.") +
           p("Check: moving 0.5 m closer reduced the gap by 1.0 m, twice the distance walked.", "color:#4A5568;")) +
    note("Take care", "&ldquo;Virtual&rdquo; does not mean the image is not there or is imaginary: you can see it and photograph it. It means the light does not actually pass through the image position, so it cannot be caught on a screen."))

s3 = card(h2("3. Constructions and Calculations for Plane Mirrors (Supplement)") +
    p("An image is formed when all the rays from one point on an object are reflected so that they <strong>seem to come from a single point</strong> behind the mirror. To locate the image of a point object O by construction:") +
    ul(["Draw two rays from O to the mirror, at different angles.",
        "At each point of incidence draw the normal, measure the angle of incidence and draw the reflected ray at the same angle on the other side of the normal (i = r).",
        "Extend the two reflected rays backwards behind the mirror as <strong>dashed</strong> lines (virtual rays). The point where they cross is the image I.",
        "Check with a ruler: I is the same perpendicular distance behind the mirror as O is in front, and the line OI is at right angles to the mirror."]) +
    fig("fig25-2-plane-mirror-image.png", 2, "Locating the image of a point object in a plane mirror. The reflected rays, extended backwards as dashed lines, meet at the virtual image I, the same distance d behind the mirror as the object O is in front.",
        "A vertical plane mirror with an orange object point O on the left. A red ray and a blue ray travel from O to the mirror and are reflected back to the left. Dashed red and blue lines extend the reflected rays behind the mirror to meet at a hollow orange point, image I. A dotted line joins O and I at right angles to the mirror. Two double arrows labelled d show that O and I are the same distance from the mirror.", 640) +
    p("To find the image of an extended object, such as a candle, repeat the construction for each end (the tip of the flame and the base): the image is the same size and upright.") +
    h3("The periscope") +
    p("A periscope uses two plane mirrors, parallel to each other and each at 45&deg; to the tube. Light from the object strikes the top mirror with an angle of incidence of 45&deg;, so it is turned through 90&deg; down the tube; the bottom mirror turns it through another 90&deg; into the eye. The observer sees over a wall or out of a submarine while staying hidden.") +
    fig("fig25-3-periscope.png", 3, "A periscope: two plane mirrors at 45&deg; each turn the light through 90&deg;.",
        "A tall tube with an opening at the top left and the bottom right. A plane mirror at 45 degrees sits in each end. A red ray from the left enters the top opening, reflects off the top mirror straight down the tube, reflects off the bottom mirror and leaves through the bottom opening to the right, towards an eye.", 520) +
    worked(3, p("A ray strikes a plane mirror with an angle of incidence of 30&deg;. Keeping the ray fixed, the mirror is turned through 10&deg; so that the angle of incidence increases. Calculate (a) the new angle of reflection (b) the angle through which the reflected ray turns."),
           p("(a) Turning the mirror by 10&deg; turns its normal by 10&deg;, so i = 30&deg; + 10&deg; = 40&deg; and r = <strong>40&deg;</strong>.") +
           p("(b) Angle between incident and reflected rays: before 30&deg; + 30&deg; = 60&deg;; after 40&deg; + 40&deg; = 80&deg;. The incident ray is fixed, so the reflected ray has turned through 80&deg; &minus; 60&deg; = <strong>20&deg;</strong>.") +
           p("Check: rotating a mirror by an angle always turns the reflected ray by twice that angle.", "color:#4A5568;")) +
    worked(4, p("A person 1.70 m tall wants to see the whole of herself in a vertical plane mirror. Explain why the mirror needs to be only half her height, 0.85 m tall."),
           p("Light from her feet reflects into her eye from a point on the mirror halfway (in height) between her feet and her eye, because i = r. Light from the top of her head reflects into her eye from a point halfway between the top of her head and her eye.") +
           p("So the mirror must stretch from half her eye height to halfway between her eye and the top of her head: its length is half of her total height, 1.70 &divide; 2 = <strong>0.85 m</strong>, whatever her distance from the mirror.") +
           p("Check: each reflecting point is at the midpoint because the incident and reflected rays make equal angles with the horizontal normal.", "color:#4A5568;")) +
    note("Take care", "In constructions use a sharp pencil, a ruler and a protractor; draw real rays as solid lines with arrows and virtual rays (behind the mirror) as dashed lines with no arrows."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The angle of incidence is measured between the ray and the mirror.&rdquo;",
     "Both the angle of incidence and the angle of reflection are measured between the ray and the <strong>normal</strong>, the line at 90&deg; to the surface."),
    ("&ldquo;The image in a mirror is on the surface of the mirror.&rdquo;",
     "The image is <strong>behind</strong> the mirror, as far behind as the object is in front. It is virtual: the reflected rays only appear to come from it.")])

apps = applications([
    ("Periscopes", "Two mirrors at 45&deg; let submarine crews, tank drivers and spectators at crowded events see over obstacles."),
    ("Road safety", "Mirrors on cars, and plane or curved mirrors at blind corners and in car parks, let drivers see traffic they could not otherwise see."),
    ("Dentistry", "A small mirror on a handle lets a dentist see the backs of teeth by reflecting light from them into the dentist&rsquo;s eye."),
    ("Optical instruments", "Mirrors fold the light path in cameras, telescopes and laser equipment, where each reflection obeys i = r.")])

summ = summary([
    "The normal is a line at 90&deg; to the surface where the ray strikes; the angles of incidence and reflection are measured from it.",
    "Law of reflection: angle of incidence = angle of reflection (i = r).",
    "A plane mirror forms an image that is the same size as the object, the same distance behind the mirror as the object is in front, upright (laterally inverted) and virtual.",
    "A virtual image cannot be projected onto a screen because the rays only appear to come from it; a real image can, because the rays actually meet there.",
    "To construct the image, draw reflected rays using i = r and extend them backwards as dashed lines to where they meet."])

prac = practice([
    (p("(a) Define the angle of incidence. &nbsp;(b) State the law of reflection."),
     "(a) The angle between the incident ray and the normal at the point of incidence. &nbsp;(b) The angle of incidence is equal to the angle of reflection (i = r)."),
    (p("A ray of light strikes a plane mirror at an angle of 25&deg; to the surface of the mirror. Calculate (a) the angle of reflection (b) the angle between the incident ray and the reflected ray."),
     "(a) i = 90&deg; &minus; 25&deg; = 65&deg;, so r = 65&deg;. &nbsp;(b) 65&deg; + 65&deg; = 130&deg;."),
    (p("State <strong>three</strong> characteristics of the image formed by a plane mirror, and explain why it cannot be shown on a screen."),
     "Any three of: same size as the object; same distance behind the mirror as the object is in front; upright; laterally inverted; virtual. It cannot be shown on a screen because it is virtual: the reflected rays do not actually pass through the image position; they only appear to come from it."),
    (p("A man stands 2.5 m in front of a plane mirror on a wall. (a) Calculate the distance between the man and his image. (b) He walks 1.0 m towards the mirror. Calculate the new distance between him and his image."),
     "(a) 2.5 + 2.5 = 5.0 m. &nbsp;(b) He is now 1.5 m from the mirror, so the distance is 1.5 + 1.5 = 3.0 m."),
    (p("A girl 1.60 m tall, whose eyes are 1.50 m above the floor, stands in front of a vertical plane mirror. Using the law of reflection, calculate (a) the height above the floor of the bottom edge of the shortest mirror in which she can see her feet (b) the minimum length of mirror in which she can see her whole body."),
     "(a) Light from her feet reflects into her eyes from a point halfway between her feet and her eyes: 1.50 &divide; 2 = 0.75 m above the floor. &nbsp;(b) The top edge must be halfway between her eyes and the top of her head: 1.50 + (1.60 &minus; 1.50)/2 = 1.55 m. Length = 1.55 &minus; 0.75 = 0.80 m (half her height).")])

book = bookrefs([dict(section="Topic 3.2 <em>Light</em>, 3.2.1 Reflection of light: the law of reflection, plane mirror images, real and virtual images, periscopes", pages="136&ndash;159")])
res = resources(book, "3.2.1", "24")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 26: Refraction of Light",
                     "You will see how light changes speed and direction as it enters glass and water, meet refractive index and Snell&rsquo;s law, and explain total internal reflection and optical fibres.")]
HTML = lesson(N, "Reflection of Light", "Topic 3: Waves &middot; Lesson 25", parts)
