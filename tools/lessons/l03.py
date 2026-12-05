import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 3
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 3.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.3", name="Mass and weight", page="13",
    core=[("State that mass is a measure of the quantity of matter in an object at rest relative to the observer", ""),
          ("State that weight is a gravitational force on an object that has mass", ""),
          ("Define gravitational field strength as force per unit mass; recall and use the equation g = W/m and know that this is equivalent to the acceleration of free fall", ""),
          ("Know that weights (and masses) may be compared using a balance", "")],
    ext=[("Describe, and use the concept of, weight as the effect of a gravitational field on a mass", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 1 and 2 you need:") +
    ul(["the kilogram (kg) as the SI unit of mass, and rearranging a simple equation such as v = s/t",
        "that a force is a vector (it has a direction) and that weight is a force",
        "that the acceleration of free fall g near the Earth is approximately 9.8 m/s<sup>2</sup>"]))

intro = card(h2("Introduction") +
    p("Can plants grow in space? Could we build and launch rockets from Mars? Space agencies can only answer such questions if they understand exactly how <strong>mass</strong> and <strong>weight</strong> are connected, and how each changes, or does not change, when gravity changes.") +
    p("In everyday English the two words are used as if they mean the same thing: people &ldquo;weigh&rdquo; themselves in kilograms. In physics they are different quantities with different units, and mixing them up is one of the most common errors in examinations.") +
    p("In this lesson you will define mass, weight and gravitational field strength, use the equation <strong>g = W/m</strong>, compare masses with a balance and, for Extended candidates, describe weight as the effect of a gravitational field on a mass."))

s1 = card(h2("1. Mass and Weight") +
    p("<strong>Mass</strong> is a measure of the quantity of matter in an object at rest relative to the observer. A large rock contains more atoms, and so more matter, than a small one. Mass is a scalar and its SI unit is the <strong>kilogram (kg)</strong>. If you took a rock into deep space, far from any planet, its atoms would all still be there, so its mass would not change.") +
    p("<strong>Weight</strong> is a gravitational force on an object that has mass. Like every push or pull, it is measured in <strong>newtons (N)</strong>, and it is a vector that acts downwards, towards the centre of the Earth (or of whichever planet or moon you are on).") +
    p("Astronauts on the Moon feel lighter and can jump much higher, because the Moon&rsquo;s gravity is weaker and pulls them down with a smaller force. Nothing about the astronauts has changed: their <strong>mass is the same</strong>, but their <strong>weight is smaller</strong>. In deep space, far from any planet, the same rock would be almost weightless but would still have its full mass.") +
    table(["", "Mass", "Weight"], [
        ["What it is", "the quantity of matter in an object", "the gravitational force on an object"],
        ["Unit", "kilogram (kg)", "newton (N)"],
        ["Scalar or vector?", "scalar", "vector (acts downwards)"],
        ["On the Moon", "unchanged", "about one-sixth of its value on Earth"],
        ["Measured with", "a balance (by comparison)", "a newton meter (forcemeter)"]]) +
    note("Take care", "Never give a weight in kilograms. &ldquo;The bag weighs 5 kg&rdquo; is everyday language; in physics, the bag has a <strong>mass</strong> of 5 kg and a <strong>weight</strong> of about 49 N."))

s2 = card(h2("2. Gravitational Field Strength and W = mg") +
    p("Near the Earth&rsquo;s surface every kilogram of mass is pulled down with a force of about 9.8 N. This force per unit mass is the <strong>gravitational field strength</strong>, g. Its unit is the newton per kilogram (N/kg).") +
    formula("gravitational field strength = weight &divide; mass &nbsp;&nbsp;&nbsp; g = W &divide; m",
            "W = weight in N, m = mass in kg, g in N/kg (9.8 N/kg on Earth). Rearranged: W = mg and m = W &divide; g.") +
    p("The value of g is different on other planets and moons, so the same mass has a different weight in each place (Figure 3.1). On the Moon g = 1.6 N/kg, about six times weaker than on Earth.") +
    fig("fig3-1-weight-on-planets.png", 1, "The weight of a 60 kg person on the Moon, Mars, Earth and Jupiter, from W = mg. The mass is 60 kg in every case.",
        "Bar chart of weight in newtons for a 60 kilogram mass: Moon 96 N (g = 1.6 N/kg), Mars 222 N (g = 3.7 N/kg), Earth 588 N (g = 9.8 N/kg), Jupiter 1500 N (g = 25 N/kg).", 640) +
    worked(1, p("A student has a mass of 65 kg. Calculate her weight (a) on Earth, where g = 9.8 N/kg (b) on the Moon, where g = 1.6 N/kg."),
           p("(a) W = mg = 65 &times; 9.8 = 637 N &asymp; <strong>640 N</strong>.") +
           p("(b) W = mg = 65 &times; 1.6 = <strong>104 N</strong> (about 100 N).") +
           p("Check: her mass is 65 kg in both places; only the weight changes.", "color:#4A5568;")) +
    worked(2, p("A robot rover of mass 5.0 kg has a weight of 18.5 N on Mars. Calculate the gravitational field strength on Mars."),
           p("g = W &divide; m = 18.5 &divide; 5.0 = <strong>3.7 N/kg</strong>.") +
           p("Check: 3.7 N/kg is less than 9.8 N/kg, so the rover weighs less on Mars than on Earth (49 N).", "color:#4A5568;")) +
    h3("g is also the acceleration of free fall") +
    p("The gravitational field strength, g = 9.8 N/kg, is <strong>equivalent to the acceleration of free fall</strong>, g = 9.8 m/s<sup>2</sup> (Lesson 2). The units N/kg and m/s<sup>2</sup> are the same, because 1 N = 1 kg m/s<sup>2</sup>. Use N/kg when you are working out weights and m/s<sup>2</sup> when you are describing motion.") +
    worked(3, p("On the Moon g = 1.6 N/kg. An astronaut drops a hammer from rest. Calculate its speed after 2.0 s (there is no air on the Moon)."),
           p("The acceleration of free fall on the Moon is 1.6 m/s<sup>2</sup>, so the speed increases by 1.6 m/s every second.") +
           p("speed = 1.6 &times; 2.0 = <strong>3.2 m/s</strong>.") +
           p("Check: on Earth the same hammer would reach 9.8 &times; 2.0 = 19.6 m/s, about six times faster.", "color:#4A5568;")) +
    note("Take care", "Write g with its unit. In a weight calculation use N/kg; in a motion calculation use m/s<sup>2</sup>. Use g = 9.8 unless the question gives another value."))

s3 = card(h2("3. Comparing Masses and Weights with a Balance") +
    p("Bathroom scales and electronic single-pan balances actually measure the force pushing down on them, which is the <strong>weight</strong>. They are simply marked in kilograms. On the Moon the same scales would give a much smaller reading.") +
    p("A <strong>beam balance</strong> (Figure 3.2) compares an unknown object with standard masses. When the beam is level, the weights on the two sides are equal, so the masses are equal too. Because the gravitational field pulls equally on both pans, a beam balance gives the same result anywhere: jewellers use this method to find the mass of a piece of gold.") +
    fig("fig3-2-beam-balance.png", 2, "A beam balance. When the beam is level, the weight of the object equals the weight of the standard masses, so their masses are equal.",
        "A beam balance with the pivot at the centre of a level beam. The left pan holds an orange object; the right pan holds three grey standard masses. Caption text: beam level, masses and weights are equal.", 600) +
    p("Weights (and masses) may therefore be compared using a balance. A newton meter (a spring balance) measures weight directly in newtons; dividing its reading by g gives the mass.") +
    note("Take care", "A beam balance compares <strong>masses</strong> and gives the same answer on the Moon; a newton meter measures <strong>weight</strong> and gives a smaller reading on the Moon."))

s4 = card(h2("4. Weight and the Gravitational Field (Supplement)") +
    p("The Earth is surrounded by a <strong>gravitational field</strong>: a region of space in which any mass experiences a force. The field lines point towards the centre of the Earth, showing the direction of the force (Figure 3.3). Every planet, moon and star has its own gravitational field.") +
    fig("fig3-3-gravitational-field.png", 3, "The Earth&rsquo;s gravitational field. A mass m placed anywhere in the field experiences a force, its weight W = mg, towards the centre of the Earth.",
        "A circle labelled Earth with twelve green arrows pointing inwards towards it from all directions. An orange mass m sits on one field line with an orange arrow pointing towards the Earth, labelled weight W = mg.", 560) +
    p("This gives a deeper meaning to weight: <strong>weight is the effect of a gravitational field on a mass</strong>. The size of the weight depends on both the mass and the strength of the field, W = mg. The field strength depends on where you are: it is weaker on the Moon, and it decreases as you move further from the Earth.") +
    worked(4, p("An astronaut of mass 75 kg lands on a planet where her weight is 1100 N. (a) Calculate her weight on Earth. (b) Calculate the gravitational field strength of the planet. (c) State the acceleration of free fall on the planet."),
           p("(a) W = mg = 75 &times; 9.8 = <strong>735 N</strong> (about 740 N).") +
           p("(b) g = W &divide; m = 1100 &divide; 75 = 14.7 &asymp; <strong>15 N/kg</strong>.") +
           p("(c) The acceleration of free fall equals the field strength: about <strong>15 m/s<sup>2</sup></strong>.") +
           p("Check: her weight on the planet is larger than on Earth, so the field must be stronger than 9.8 N/kg.", "color:#4A5568;")) +
    note("Take care", "Being in a weaker field changes the weight but never the mass. An astronaut floating far out in space is almost weightless, but still has her full mass: she still needs a force to start or stop moving."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Astronauts on the Moon have less mass because they are lighter.&rdquo;",
     "Their <strong>mass</strong> (the amount of matter in them) is unchanged. Their <strong>weight</strong> is smaller because the Moon&rsquo;s gravitational field strength (1.6 N/kg) is smaller than the Earth&rsquo;s."),
    ("&ldquo;Bathroom scales measure your mass, because they show kilograms.&rdquo;",
     "Scales measure the <strong>force</strong> you exert on them, which is your weight, and convert it to kilograms using Earth&rsquo;s g. On the Moon they would read about one-sixth as much, although your mass is the same.")])

apps = applications([
    ("Space missions", "Engineers calculate the weight of a lander on Mars (g = 3.7 N/kg) to design legs and engines strong enough to land it safely, even though its mass is the same as on Earth."),
    ("Jewellery and trade", "Gold and medicines are measured on balances that compare against standard masses, so the result does not depend on small differences in g between places."),
    ("Lifting and cranes", "A crane&rsquo;s safe working load is given as a mass; engineers multiply by 9.8 N/kg to find the force (weight) the cables and hook must hold."),
    ("Astronaut training", "Astronauts practise in large water tanks and on special aircraft flights to experience what moving their full mass feels like with a much smaller weight.")])

summ = summary([
    "Mass is a measure of the quantity of matter in an object at rest relative to the observer; unit kg; it does not change from place to place.",
    "Weight is a gravitational force on an object that has mass; unit N; it acts downwards and depends on where you are.",
    "Gravitational field strength is force per unit mass: <strong>g = W/m</strong> (W = mg); g = 9.8 N/kg on Earth and 1.6 N/kg on the Moon.",
    "g in N/kg is equivalent to the acceleration of free fall in m/s<sup>2</sup>.",
    "Weights (and masses) may be compared using a balance; a beam balance compares masses and gives the same result anywhere.",
    "<strong>(S)</strong> Weight is the effect of a gravitational field on a mass: the stronger the field, the larger the weight of the same mass."])

prac = practice([
    (p("(a) State what is meant by mass. &nbsp;(b) State what is meant by weight. &nbsp;(c) State the SI unit of each quantity."),
     "(a) A measure of the quantity of matter in an object (at rest relative to the observer). &nbsp;(b) The gravitational force on an object that has mass. &nbsp;(c) mass: kilogram (kg); weight: newton (N)"),
    (p("A bag of rice has a mass of 2.5 kg. Calculate its weight (a) on Earth (b) on the Moon, where g = 1.6 N/kg."),
     "(a) 2.5 &times; 9.8 = 24.5 &asymp; 25 N &nbsp;(b) 2.5 &times; 1.6 = 4.0 N"),
    (p("A space probe of mass 900 kg has a weight of 3330 N on the surface of Mars.") +
     p("(a) Calculate the gravitational field strength on Mars. &nbsp;(b) State the mass of the probe on Earth and explain your answer."),
     "(a) g = 3330 &divide; 900 = 3.7 N/kg &nbsp;(b) 900 kg. The quantity of matter in the probe does not depend on where it is; only its weight changes."),
    (p("A beam balance and a newton meter are both taken to the Moon.") +
     p("(a) Describe how a beam balance is used to find the mass of an object. &nbsp;(b) Explain why the beam balance gives the same mass on the Moon as on Earth, but the newton meter gives a smaller reading."),
     "(a) Put the object on one pan and add standard masses to the other pan until the beam is level; the mass of the object equals the total of the standard masses. &nbsp;(b) The weaker field reduces the weights on both pans by the same factor, so they still balance at the same masses. The newton meter measures the weight of the object directly, and the weight is smaller because g is smaller."),
    (p("An astronaut has a mass of 80 kg. On planet X her weight is 296 N.") +
     p("(a) Calculate the gravitational field strength on planet X. &nbsp;(b) Use the idea of a gravitational field to explain why her weight on planet X is different from her weight on Earth. &nbsp;(c) She drops a tool from rest on planet X, which has no atmosphere. Calculate its speed after 1.5 s."),
     "(a) 296 &divide; 80 = 3.7 N/kg &nbsp;(b) Weight is the effect of a gravitational field on a mass; the field of planet X is weaker (3.7 N/kg compared with 9.8 N/kg), so the same mass experiences a smaller force. &nbsp;(c) Acceleration = 3.7 m/s<sup>2</sup>; speed = 3.7 &times; 1.5 = 5.55 &asymp; 5.6 m/s")])

book = bookrefs([dict(section="Topic 1.3 <em>Mass and weight</em>: mass, weight, gravitational field strength and balances", pages="25&ndash;28")])
res = resources(book, "1.3", "13")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 4: Density",
                     "You will define density, measure it for liquids and solids, and use density data to predict what floats.")]
HTML = lesson(N, "Mass and Weight", "Topic 1: Motion, Forces and Energy &middot; Lesson 3", parts)
