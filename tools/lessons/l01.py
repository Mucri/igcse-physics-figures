import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 1
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 1.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.1", name="Physical quantities and measurement techniques", page="12",
    core=[("Describe the use of rulers and measuring cylinders to find a length or a volume", ""),
          ("Describe how to measure a variety of time intervals using clocks and digital timers", ""),
          ("Determine an average value for a small distance and for a short interval of time by measuring multiples (including the period of oscillation of a pendulum)", "")],
    ext=[("Understand that a scalar quantity has magnitude (size) only and that a vector quantity has magnitude and direction", ""),
         ("Know that the following quantities are scalars: distance, speed, time, mass, energy and temperature", ""),
         ("Know that the following quantities are vectors: force, weight, velocity, acceleration, momentum, electric field strength and gravitational field strength", ""),
         ("Determine, by calculation or graphically, the resultant of two vectors at right angles, limited to forces or velocities only", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("This is the first lesson of the course. You need:") +
    ul(["multiplying and dividing by 10, 100 and 1000, and writing numbers in standard form (e.g. 4 &times; 10<sup>9</sup>)",
        "finding a mean (average) of a set of readings",
        "Pythagoras&rsquo; theorem and the tangent ratio in a right-angled triangle (for the Supplement section)"]))

intro = card(h2("Introduction") +
    p("Physics is a measuring science. Every law in this course was found, and is tested, by measuring <strong>physical quantities</strong> such as length, volume, time, mass and force. A physical quantity always has two parts: a <strong>number</strong> and a <strong>unit</strong>. &ldquo;5&rdquo; means nothing; &ldquo;5 m&rdquo; is a length.") +
    p("Scientists all over the world use the same system of units, the <strong>SI system</strong> (Syst&egrave;me International). The metre (m), kilogram (kg) and second (s) are SI base units, and prefixes such as kilo and milli make units larger or smaller.") +
    p("In this lesson you will use rulers, measuring cylinders, clocks and timers correctly, improve your accuracy by measuring <strong>multiples</strong>, and (for Extended candidates) sort quantities into <strong>scalars</strong> and <strong>vectors</strong> and find the resultant of two vectors at right angles."))

s1 = card(h2("1. Units, Lengths and Volumes") +
    p("The table shows the prefixes you need at IGCSE. A prefix multiplies the unit by a power of ten: 3000 J = 3 kJ, and 4 GW = 4 000 000 000 W = 4 &times; 10<sup>9</sup> W.") +
    table(["Prefix (symbol)", "Meaning", "Example"], [
        ["giga (G)", "&times; 1 000 000 000 = &times; 10<sup>9</sup>", "2 GW = 2 &times; 10<sup>9</sup> W"],
        ["mega (M)", "&times; 1 000 000 = &times; 10<sup>6</sup>", "5 MJ = 5 000 000 J"],
        ["kilo (k)", "&times; 1000 = &times; 10<sup>3</sup>", "1 km = 1000 m"],
        ["centi (c)", "&divide; 100 = &times; 10<sup>&minus;2</sup>", "1 m = 100 cm"],
        ["milli (m)", "&divide; 1000 = &times; 10<sup>&minus;3</sup>", "1 m = 1000 mm; 1 s = 1000 ms"],
        ["micro (&micro;)", "&divide; 1 000 000 = &times; 10<sup>&minus;6</sup>", "1 &micro;s = 0.000 001 s"]]) +
    note("Take care", "Always write the unit with a numerical answer. &ldquo;3 m + 2 m = 5&rdquo; is incomplete; the answer is <strong>5 m</strong>. Answers without units lose marks.") +
    worked(1, p("How many millijoules (mJ) are there in 0.5 kJ?"),
           p("Convert both to joules: 1 mJ = 0.001 J and 0.5 kJ = 0.5 &times; 1000 = 500 J.") +
           p("Number of millijoules = 500 &divide; 0.001 = <strong>500 000 mJ</strong> (5 &times; 10<sup>5</sup> mJ).") +
           p("Check: kilo to milli is a factor of 1000 &times; 1000 = 10<sup>6</sup>, and 0.5 &times; 10<sup>6</sup> = 5 &times; 10<sup>5</sup>.", "color:#4A5568;")) +
    h3("Measuring length with a ruler") +
    p("A metre rule or 30 cm ruler is used for lengths from about 1 mm to 1 m; a tape measure for longer distances. Useful conversions: 1 m = 100 cm = 1000 mm, and 1 km = 1000 m. A ruler marked in millimetres can be read to the nearest millimetre.") +
    ul(["Put the zero mark of the scale exactly at one end of the object. Many rulers have a short blank piece before the zero: if the end of the ruler is used instead of the zero mark, every reading is wrong by that amount (a <strong>zero error</strong>).",
        "Look straight at the scale, at right angles to it, so that the reading does not shift when you move your head (this shift is called <strong>parallax</strong>).",
        "If the zero is worn or hard to use, measure from another mark (e.g. 10.0 cm) and subtract."]) +
    h3("Measuring volume with a measuring cylinder") +
    p("A <strong>measuring cylinder</strong> measures the volume of a liquid. Volumes are measured in cm<sup>3</sup> (1 cm<sup>3</sup> = 1 ml) or, for large volumes, litres and m<sup>3</sup> (1 litre = 1000 cm<sup>3</sup>; 1 m<sup>3</sup> = 1 000 000 cm<sup>3</sup>).") +
    p("Water curves at its surface, forming a <strong>meniscus</strong>. Read the scale level with the <strong>bottom of the meniscus</strong>, with your eye level with the liquid surface (Figure 1.1). Before reading, work out what one small division is worth: on many cylinders the unlabelled lines are 1, 2, 5 or 10 cm<sup>3</sup> apart.") +
    fig("fig1-1-measuring-cylinder.png", 1, "Reading a measuring cylinder. The marks are 2 cm<sup>3</sup> apart, so the bottom of the meniscus is at 46 cm<sup>3</sup>.",
        "A measuring cylinder scale from 30 to 50 cubic centimetres with a mark every 2 cubic centimetres and labels at 30, 40 and 50. The liquid surface curves down to a meniscus whose bottom is at 46. A dashed line from an eye at the side runs level with the bottom of the meniscus. Labels: read the bottom of the meniscus; 1 division = 2 cm cubed; reading = 46 cm cubed.", 560) +
    p("To find the volume of an irregular solid, such as a stone, read the cylinder before and after lowering the solid in: the volume of the solid is the <strong>rise</strong> in the reading (the displacement method).") +
    note("Take care", "Do not read the top edge of the meniscus, and do not assume every line is 1 cm<sup>3</sup>. Count the divisions between two numbered marks first."))

s2 = card(h2("2. Measuring Time and Using Multiples") +
    p("Time intervals are measured with clocks, stopwatches and digital timers; the SI unit is the second (s). An analogue clock or stopwatch is read from the hands on its dial; a digital timer shows the time in figures. A light gate connected to an electronic timer can measure very short intervals, because no human reaction is involved.") +
    p("Read a digital stopwatch carefully. A display showing 0:04.33 means 4.33 s: the last two digits are <strong>hundredths</strong> of a second, not milliseconds.") +
    h3("Why measure multiples?") +
    p("Your reaction time when starting and stopping a stopwatch is about 0.1&ndash;0.3 s. If you time one short event, this error can be as big as the event itself. If you time 20 events in a row, the same reaction error is shared between 20 events, so it becomes 20 times smaller for each one. The same idea works for very small lengths: measure the thickness of a stack of identical sheets and divide by the number of sheets.") +
    formula("average value of one = total for the multiple &divide; number in the multiple",
            "e.g. period T = (time for 20 oscillations) &divide; 20") +
    p("The <strong>period</strong> T of a pendulum is the time for one complete oscillation: from one end of the swing to the other end and back again (Figure 1.2). Start the stopwatch as the bob passes a fixed mark (a <strong>fiducial mark</strong>) at the centre of the swing, where it moves fastest and its position is easiest to judge, and count oscillations each time it passes that mark in the same direction.") +
    fig("fig1-2-pendulum-oscillation.png", 2, "One complete oscillation is A &rarr; O &rarr; B &rarr; O &rarr; A. Timing starts and stops as the bob passes the fiducial mark at O.",
        "A pendulum hanging from a fixed support. The bob is shown at the left end A, the centre O and the right end B. An arrow below shows the swing, labelled one oscillation: A to O to B to O to A. A note says the fiducial mark is at O: start and stop timing as the bob passes it.", 600) +
    worked(2, p("A student times 20 complete oscillations of a pendulum. The stopwatch reads 31.6 s. (a) Calculate the period of the pendulum. (b) Explain why the student timed 20 oscillations rather than one."),
           p("(a) T = 31.6 &divide; 20 = <strong>1.58 s</strong>.") +
           p("(b) The stopwatch is started and stopped by hand, so the reaction-time error is the same whatever is timed. Timing 20 oscillations makes the total time much longer than this error, so the <strong>percentage error</strong> in the period is about 20 times smaller.") +
           p("Check: repeat the timing two or three times and find the mean; readings that agree closely show the method is reliable.", "color:#4A5568;")) +
    worked(3, p("A stack of 250 sheets of paper is 2.6 cm thick. Calculate the average thickness of one sheet in millimetres."),
           p("Thickness of one sheet = 2.6 cm &divide; 250 = 0.0104 cm.") +
           p("0.0104 cm &times; 10 = <strong>0.104 mm</strong> (about 0.10 mm).") +
           p("Check: one sheet is far too thin to measure with a ruler marked in millimetres, which is why the stack is measured.", "color:#4A5568;")))

s3 = card(h2("3. Scalars, Vectors and Resultants (Supplement)") +
    p("A <strong>scalar</strong> quantity has magnitude (size) only. A <strong>vector</strong> quantity has magnitude <strong>and direction</strong>. Walking 3 km is a distance (scalar); walking 3 km north is a displacement (vector). A vector is drawn as an arrow: its length shows the magnitude and it points in the direction.") +
    table(["Scalars (magnitude only)", "Vectors (magnitude and direction)"], [
        ["distance", "force"],
        ["speed", "weight"],
        ["time", "velocity"],
        ["mass", "acceleration"],
        ["energy", "momentum"],
        ["temperature", "electric field strength; gravitational field strength"]]) +
    p("Notice the pairs: <strong>speed</strong> is a scalar but <strong>velocity</strong> (speed in a given direction) is a vector; <strong>mass</strong> is a scalar but <strong>weight</strong>, a force, is a vector.") +
    h3("The resultant of two vectors at right angles") +
    p("The <strong>resultant</strong> is the single vector that has the same effect as two or more vectors acting together. For two forces (or two velocities) at right angles, draw them <strong>tip to tail</strong>: the resultant joins the start of the first arrow to the end of the second (Figure 1.3).") +
    fig("fig1-3-resultant-forces.png", 3, "Forces of 6.0 N and 4.5 N at right angles, drawn tip to tail. The resultant is 7.5 N at an angle &theta; = 37&deg; to the 6.0 N force.",
        "A right-angled triangle of arrows. A blue arrow of 6.0 newtons points right; from its tip a green arrow of 4.5 newtons points up. A red arrow labelled resultant 7.5 N goes from the start of the blue arrow to the tip of the green arrow, making an angle theta with the blue arrow. Note: drawn to scale, each 1.0 N is the same length.", 600) +
    formula("resultant R = &radic;(F<sub>1</sub><sup>2</sup> + F<sub>2</sub><sup>2</sup>) &nbsp;&nbsp; and &nbsp;&nbsp; tan &theta; = F<sub>2</sub> &divide; F<sub>1</sub>",
            "&theta; is the angle between the resultant and F<sub>1</sub>. For Figure 1.3: R = &radic;(6.0<sup>2</sup> + 4.5<sup>2</sup>) = 7.5 N and &theta; = tan<sup>&minus;1</sup>(4.5 &divide; 6.0) = 37&deg;.") +
    p("<strong>Graphically:</strong> choose a scale (for example 1.0 cm represents 1.0 N), draw the two vectors tip to tail at right angles with a ruler and protractor, draw the resultant, then measure its length and convert with the scale, and measure the angle with a protractor. A careful drawing agrees with the calculation to within about 0.1 N and 1&deg;.") +
    worked(4, p("A boat points straight across a river and moves through the water at 3.0 m/s. The river current flows at 1.2 m/s at right angles to this. Determine, by calculation, the resultant velocity of the boat."),
           p("Magnitude: v = &radic;(3.0<sup>2</sup> + 1.2<sup>2</sup>) = &radic;10.44 = 3.23&hellip; = <strong>3.2 m/s</strong>.") +
           p("Direction: tan &theta; = 1.2 &divide; 3.0 = 0.40, so &theta; = <strong>22&deg;</strong> downstream from the straight-across direction.") +
           p("Check: the resultant (3.2 m/s) is larger than either velocity but smaller than their sum (4.2 m/s), as it must be for vectors at right angles.", "color:#4A5568;")) +
    note("Take care", "A velocity answer needs a direction as well as a size. Give the angle and say what it is measured from (&ldquo;22&deg; downstream from straight across&rdquo;, &ldquo;15&deg; east of north&rdquo;)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The resultant of a 3 N force and a 4 N force is always 7 N.&rdquo;",
     "The forces only add to 7 N if they act in the <strong>same direction</strong>. At right angles the resultant is &radic;(3<sup>2</sup> + 4<sup>2</sup>) = 5 N, because vectors add by direction as well as size."),
    ("&ldquo;Mass and weight are the same kind of quantity, so both are scalars.&rdquo;",
     "Mass is a scalar measured in kilograms. Weight is a <strong>force</strong>, measured in newtons, and acts vertically downwards, so it is a <strong>vector</strong>.")])

apps = applications([
    ("Medicine", "Nurses measure doses of liquid medicine with measuring cylinders, cups and syringes. Reading the bottom of the meniscus at eye level stops a patient getting too much or too little."),
    ("Sport timing", "Athletics races are timed by light gates and electronic timers to 0.01 s, because a hand-held stopwatch would add the timekeeper&rsquo;s reaction time to every result."),
    ("Navigation", "A pilot flying north at 75 m/s in a 20 m/s east wind moves at about 78 m/s, 15&deg; east of north. Pilots and sailors combine velocities at right angles to plan their route."),
    ("Manufacturing", "Paper, foil and sheet metal are too thin for a ruler, so factories check their thickness by measuring stacks or rolls of many layers and dividing.")])

summ = summary([
    "A physical quantity has a number and a unit; SI units include the metre, kilogram and second, and prefixes such as k (&times; 10<sup>3</sup>) and m (&times; 10<sup>&minus;3</sup>) change their size.",
    "Read rulers from the zero mark, at right angles to the scale, to avoid zero errors and parallax.",
    "Read a measuring cylinder at eye level, at the <strong>bottom of the meniscus</strong>, after checking the value of one division.",
    "Measure multiples to reduce the effect of reaction time or the size of the smallest scale division: <strong>T = total time &divide; number of oscillations</strong>.",
    "<strong>(S)</strong> Scalars have magnitude only (distance, speed, time, mass, energy, temperature); vectors have magnitude and direction (force, weight, velocity, acceleration, momentum, field strengths).",
    "<strong>(S)</strong> For two vectors at right angles: R = &radic;(F<sub>1</sub><sup>2</sup> + F<sub>2</sub><sup>2</sup>) and tan &theta; = F<sub>2</sub> &divide; F<sub>1</sub>, or use a scale drawing."])

prac = practice([
    (p("Convert each quantity to the unit given.") +
     p("(a) 3.5 km to metres &nbsp; (b) 250 mA to amperes &nbsp; (c) 4.2 MW to watts, in standard form"),
     "(a) 3500 m &nbsp;(b) 0.25 A &nbsp;(c) 4.2 &times; 10<sup>6</sup> W"),
    (p("A measuring cylinder has a mark every 2 cm<sup>3</sup>. It contains water up to the 32 cm<sup>3</sup> mark. A small stone is lowered into the water and the bottom of the meniscus rises to 46 cm<sup>3</sup>.") +
     p("(a) Calculate the volume of the stone. &nbsp;(b) State where the observer&rsquo;s eye should be when the reading is taken, and why."),
     "(a) 46 &minus; 32 = 14 cm<sup>3</sup> &nbsp;(b) Level with the bottom of the meniscus (at right angles to the scale), to avoid a parallax error."),
    (p("A student uses a stopwatch to time 20 complete oscillations of a pendulum. The reading is 25.4 s.") +
     p("(a) Calculate the period of the pendulum. &nbsp;(b) Describe one oscillation of the pendulum. &nbsp;(c) Suggest one way of making the value of the period more reliable."),
     "(a) 25.4 &divide; 20 = 1.27 s &nbsp;(b) From one end of the swing to the other end and back again. &nbsp;(c) Repeat the timing and find the mean (or time more oscillations, or use a fiducial mark at the centre of the swing)."),
    (p("Here is a list of quantities.") +
     p("acceleration &nbsp;&nbsp; energy &nbsp;&nbsp; momentum &nbsp;&nbsp; speed &nbsp;&nbsp; temperature &nbsp;&nbsp; weight", "text-align:center;font-weight:700;") +
     p("(a) State which of these quantities are vectors. &nbsp;(b) Explain the difference between a scalar and a vector."),
     "(a) acceleration, momentum, weight &nbsp;(b) A scalar has magnitude only; a vector has magnitude and direction."),
    (p("An aircraft heads due north with a velocity of 75 m/s relative to the air. A wind blows due east at 20 m/s.") +
     p("Determine, by calculation, the magnitude and direction of the resultant velocity of the aircraft. Give the direction as an angle measured from north."),
     "&radic;(75<sup>2</sup> + 20<sup>2</sup>) = 77.6&hellip; &asymp; 78 m/s; tan &theta; = 20 &divide; 75, &theta; = 15&deg; east of north (14.9&deg;).")])

book = bookrefs([dict(section="Topic 1.1 <em>Physical quantities and measurement techniques</em>: units and prefixes, measuring length, volume and time, scalars and vectors", pages="2&ndash;11")])
res = resources(book, "1.1", "12")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 2: Motion",
                     "You will define speed, velocity and acceleration, and draw and use distance&ndash;time and speed&ndash;time graphs.")]
HTML = lesson(N, "Physical Quantities and Measurement Techniques", "Topic 1: Motion, Forces and Energy &middot; Lesson 1", parts)
