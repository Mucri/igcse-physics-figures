import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 2
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 2.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.2", name="Motion", page="13",
    core=[("Define speed as distance travelled per unit time; recall and use the equation v = s/t", ""),
          ("Define velocity as speed in a given direction", ""),
          ("Recall and use the equation average speed = total distance travelled &divide; total time taken", ""),
          ("Sketch, plot and interpret distance&ndash;time and speed&ndash;time graphs", ""),
          ("Determine, qualitatively, from given data or the shape of a distance&ndash;time graph or speed&ndash;time graph when an object is: (a) at rest (b) moving with constant speed (c) accelerating (d) decelerating", ""),
          ("Calculate speed from the gradient of a straight-line section of a distance&ndash;time graph", ""),
          ("Calculate the area under a speed&ndash;time graph to determine the distance travelled for motion with constant speed or constant acceleration", ""),
          ("State that the acceleration of free fall g for an object near to the surface of the Earth is approximately constant and is approximately 9.8 m/s<sup>2</sup>", "")],
    ext=[("Define acceleration as change in velocity per unit time; recall and use the equation a = &Delta;v/&Delta;t", ""),
         ("Determine from given data or the shape of a speed&ndash;time graph when an object is moving with: (a) constant acceleration (b) changing acceleration", ""),
         ("Calculate acceleration from the gradient of a speed&ndash;time graph", ""),
         ("Know that a deceleration is a negative acceleration and use this in calculations", ""),
         ("Describe the motion of objects falling in a uniform gravitational field with and without air/liquid resistance, including reference to terminal velocity", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lesson 1 you need:") +
    ul(["SI units and prefixes, especially converting minutes and hours to seconds and kilometres to metres",
        "the difference between a scalar (magnitude only) and a vector (magnitude and direction)",
        "the gradient of a straight line (rise &divide; run) and the areas of rectangles and triangles"]))

intro = card(h2("Introduction") +
    p("Almost everything in our lives involves motion, from blood moving round your body to the bus that takes you to school. Sport scientists now fit athletes with wearable sensors that record speed and acceleration many times a second, so coaches can improve performance during a match and spot muscle fatigue before it causes an injury.") +
    p("To describe motion precisely, physicists use a small set of quantities: <strong>distance</strong>, <strong>speed</strong>, <strong>velocity</strong> and <strong>acceleration</strong>. They also draw two kinds of graph, the <strong>distance&ndash;time graph</strong> and the <strong>speed&ndash;time graph</strong>, which show a whole journey at a glance.") +
    p("In this lesson you will calculate speed and average speed, read both kinds of graph (gradients and areas), and learn that objects near the Earth fall with an acceleration of about 9.8 m/s<sup>2</sup>. Extended candidates also calculate acceleration and deceleration and explain terminal velocity."))

s1 = card(h2("1. Speed and Velocity") +
    p("<strong>Speed</strong> is the distance travelled per unit time. Its SI unit is the metre per second (m/s). Road signs use km/h or miles per hour, but in physics calculations always use m/s.") +
    formula("speed = distance &divide; time &nbsp;&nbsp;&nbsp; v = s &divide; t",
            "v = speed in m/s, s = distance in m, t = time in s. Rearranged: s = vt and t = s &divide; v.") +
    p("Speed usually changes during a journey. Dividing the whole distance by the whole time gives the <strong>average speed</strong>:") +
    formula("average speed = total distance travelled &divide; total time taken") +
    worked(1, p("A mouse runs 20 m across a field in 1 minute. Calculate the average speed of the mouse."),
           p("Convert the time to seconds: 1 minute = 60 s.") +
           p("v = s &divide; t = 20 &divide; 60 = <strong>0.33 m/s</strong>.") +
           p("Check: the mouse may speed up and slow down, but 0.33 m/s is its average over the whole run.", "color:#4A5568;")) +
    h3("Velocity") +
    p("<strong>Velocity</strong> is speed in a given direction, so it is a vector. A swimmer in a 50 m pool who swims 100 m (one length out, one length back) in 50 s has an average speed of 100 &divide; 50 = 2 m/s. Her velocity is +2 m/s on the way out and &minus;2 m/s on the way back; because she finishes where she started, her <strong>displacement</strong> (distance in a given direction from the start) is zero and her average velocity is zero.") +
    worked(2, p("A runner completes one 400 m lap of an athletics track in 55 s. Determine (a) the average speed of the runner (b) the average velocity of the runner over the lap."),
           p("(a) average speed = 400 &divide; 55 = 7.27&hellip; = <strong>7.3 m/s</strong> (2 s.f.).") +
           p("(b) The runner finishes at the starting point, so the displacement is 0 m and the average velocity is <strong>0 m/s</strong>.") +
           p("Check: speed ignores direction; velocity does not.", "color:#4A5568;")) +
    note("Take care", "Change every time into seconds and every distance into metres before you divide. 3 minutes is 180 s, not 3 s, and 2.4 km is 2400 m."))

s2 = card(h2("2. Distance&ndash;Time and Speed&ndash;Time Graphs") +
    p("On a <strong>distance&ndash;time graph</strong> the gradient (steepness) is the speed. Figure 2.1 shows the four shapes you must recognise.") +
    fig("fig2-1-distance-time-shapes.png", 1, "Distance&ndash;time graphs: horizontal = at rest; straight sloping line = constant speed; curve getting steeper = accelerating; curve getting less steep = decelerating.",
        "Four small distance-time graphs. At rest: a horizontal line. Constant speed: a straight line sloping up from the origin. Accelerating: a curve that gets steeper. Decelerating: a curve that rises steeply then levels off.", 640) +
    formula("speed = gradient of a distance&ndash;time graph = change in distance &divide; change in time",
            "Use a straight-line section and choose two points far apart on it.") +
    worked(3, p("A distance&ndash;time graph for a cyclist is a straight line from (0 s, 0 m) to (40 s, 240 m). Calculate the speed of the cyclist."),
           p("Gradient = (240 &minus; 0) &divide; (40 &minus; 0) = <strong>6.0 m/s</strong>.") +
           p("Check: a straight line means the speed was constant for the whole 40 s.", "color:#4A5568;")) +
    h3("Speed&ndash;time graphs") +
    p("On a <strong>speed&ndash;time graph</strong> a horizontal line means constant speed (a line along the time axis means at rest), a line sloping upwards means accelerating and a line sloping downwards means decelerating. The <strong>area under the graph is the distance travelled</strong>.") +
    fig("fig2-2-speed-time-area.png", 2, "A car accelerates for 4 s, travels at a constant 12 m/s for 6 s, then decelerates to rest in 5 s. The shaded area (A + B + C) is the distance travelled.",
        "Speed-time graph. The line rises from 0 at t = 0 to 12 m/s at t = 4 s (accelerating), stays at 12 m/s until t = 10 s (constant speed), then falls to 0 at t = 15 s (decelerating). The area under the line is shaded and split into triangle A, rectangle B and triangle C.", 640) +
    worked(4, p("Use Figure 2.2 to calculate (a) the total distance travelled by the car (b) its average speed for the whole journey."),
           p("(a) A (triangle) = &frac12; &times; 4 &times; 12 = 24 m; B (rectangle) = 6 &times; 12 = 72 m; C (triangle) = &frac12; &times; 5 &times; 12 = 30 m.") +
           p("Total distance = 24 + 72 + 30 = <strong>126 m</strong>.") +
           p("(b) average speed = 126 &divide; 15 = <strong>8.4 m/s</strong>.") +
           p("Check: the average (8.4 m/s) is less than the top speed (12 m/s), as it must be.", "color:#4A5568;")) +
    note("Take care", "Do not mix the two graphs up. A horizontal line on a distance&ndash;time graph means <strong>stopped</strong>; a horizontal line on a speed&ndash;time graph means moving at <strong>constant speed</strong>. Always read the axis labels first."))

s3 = card(h2("3. Acceleration (Supplement)") +
    p("<strong>Acceleration</strong> is the change in velocity per unit time. Compare two firework rockets: the blue rocket goes from 0 to 12 m/s in 4 s, the purple one from 0 to 8 m/s in 2 s. Per second, the blue rocket gains 12 &divide; 4 = 3 m/s but the purple rocket gains 8 &divide; 2 = 4 m/s, so the purple rocket has the greater acceleration.") +
    formula("acceleration = change in velocity &divide; time taken &nbsp;&nbsp;&nbsp; a = &Delta;v &divide; &Delta;t",
            "&Delta; (delta) means &ldquo;change in&rdquo;. Unit: m/s<sup>2</sup> (metres per second squared).") +
    worked(5, p("A snowball rolls down a slope and speeds up from 2 m/s to 14 m/s in 2 s. Calculate its acceleration."),
           p("a = &Delta;v &divide; &Delta;t = (14 &minus; 2) &divide; 2 = 12 &divide; 2 = <strong>6 m/s<sup>2</sup></strong>.") +
           p("Check: the speed rises by 6 m/s every second: 2, 8, 14 m/s.", "color:#4A5568;")) +
    p("Acceleration is a vector. When an object slows down its velocity decreases, so &Delta;v is negative and the acceleration is negative. A <strong>deceleration is a negative acceleration</strong>: a car going from 20 m/s to rest in 4 s has a = (0 &minus; 20) &divide; 4 = &minus;5 m/s<sup>2</sup>, which means it decelerates at 5 m/s<sup>2</sup>.") +
    h3("Acceleration from a speed&ndash;time graph") +
    p("The <strong>gradient of a speed&ndash;time graph is the acceleration</strong>. A straight sloping line means <strong>constant acceleration</strong>; a curved line means <strong>changing acceleration</strong> (a curve getting less steep means the acceleration is decreasing).") +
    worked(6, p("Use Figure 2.2 to calculate the acceleration of the car (a) during the first 4 s (b) during the last 5 s."),
           p("(a) a = (12 &minus; 0) &divide; 4 = <strong>3.0 m/s<sup>2</sup></strong>.") +
           p("(b) a = (0 &minus; 12) &divide; 5 = <strong>&minus;2.4 m/s<sup>2</sup></strong> (a deceleration of 2.4 m/s<sup>2</sup>).") +
           p("Check: the falling line has a negative gradient, so the acceleration must be negative.", "color:#4A5568;")) +
    note("Take care", "When an object slows down, keep the minus sign in your answer (&minus;2.4 m/s<sup>2</sup>), or say clearly that it is a deceleration of 2.4 m/s<sup>2</sup>. Do not write both a minus sign and the word deceleration."))

s4 = card(h2("4. Free Fall and Terminal Velocity") +
    p("Near the surface of the Earth, every object falling freely (with no air resistance) has the same acceleration, the <strong>acceleration of free fall g</strong>. It is approximately constant and is approximately <strong>9.8 m/s<sup>2</sup></strong>: a falling object gains about 9.8 m/s of speed every second. In a vacuum a feather and a hammer fall together.") +
    h3("Falling with air or liquid resistance (Supplement)") +
    p("In real life a falling object is slowed by air resistance (or by liquid resistance if it falls through a liquid). Think of a skydiver (Figure 2.3):") +
    ul(["At the start the speed is low, air resistance is small and the acceleration is about 9.8 m/s<sup>2</sup>.",
        "As the speed increases, air resistance increases. The resultant downward force (weight minus air resistance) gets smaller, so the acceleration decreases: the speed&ndash;time graph becomes less steep.",
        "Eventually air resistance equals the weight. The resultant force is zero, the acceleration is zero and the skydiver falls at a constant speed called the <strong>terminal velocity</strong>.",
        "Opening the parachute greatly increases air resistance, so the skydiver decelerates until a new, much lower terminal velocity is reached."]) +
    fig("fig2-3-falling-terminal-velocity.png", 3, "Speed&ndash;time graphs for a falling object. Without air resistance the speed rises steadily at 9.8 m/s<sup>2</sup>; with air resistance the acceleration decreases until the object reaches terminal velocity.",
        "Speed-time graph from 0 to 30 s. A red dashed straight line rises steeply with gradient 9.8 metres per second squared, labelled no air resistance. A blue curve starts with the same gradient but bends over and levels off at about 55 metres per second, labelled with air resistance, gradient falls to zero. A green dotted horizontal line marks terminal velocity.", 640) +
    p("A small ball bearing dropped into a tall tube of oil shows the same pattern: it reaches its terminal velocity after a very short distance, because liquid resistance is much larger than air resistance.") +
    note("Take care", "At terminal velocity the object is still moving, quickly. It is the <strong>acceleration</strong> that is zero, not the speed, because the forces on it are balanced."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A horizontal line on any motion graph means the object has stopped.&rdquo;",
     "Only on a <strong>distance&ndash;time</strong> graph. On a <strong>speed&ndash;time</strong> graph a horizontal line means the object is moving at constant speed."),
    ("&ldquo;At terminal velocity the forces on a skydiver are zero, so gravity has stopped acting.&rdquo;",
     "The weight still acts. At terminal velocity air resistance is <strong>equal and opposite</strong> to the weight, so the <strong>resultant</strong> force and the acceleration are zero.")])

apps = applications([
    ("Road safety", "Average-speed cameras time a car between two cameras a known distance apart and divide distance by time, so a driver cannot avoid a fine by braking only near one camera."),
    ("Sports science", "Wearable trackers and GPS vests record an athlete&rsquo;s speed and acceleration throughout a match, helping coaches plan training and spot fatigue."),
    ("Skydiving", "Skydivers change their body position to change air resistance: spread out they fall at about 55 m/s, head-down much faster. The parachute brings the terminal velocity down to about 5 m/s for landing."),
    ("Vehicle testing", "Car makers quote the time to go from 0 to 100 km/h; engineers draw speed&ndash;time graphs from test data to find accelerations and braking distances.")])

summ = summary([
    "Speed = distance &divide; time (v = s/t); average speed = total distance &divide; total time. Velocity is speed in a given direction.",
    "Distance&ndash;time graph: horizontal = at rest; straight slope = constant speed; gradient = speed; curving up = accelerating; flattening = decelerating.",
    "Speed&ndash;time graph: horizontal = constant speed; upward slope = accelerating; downward slope = decelerating; <strong>area under the graph = distance travelled</strong>.",
    "Near the Earth&rsquo;s surface the acceleration of free fall g is approximately constant and about 9.8 m/s<sup>2</sup>.",
    "<strong>(S)</strong> Acceleration a = &Delta;v &divide; &Delta;t (m/s<sup>2</sup>) = gradient of a speed&ndash;time graph; straight line = constant acceleration, curve = changing acceleration; deceleration is a negative acceleration.",
    "<strong>(S)</strong> With air or liquid resistance, a falling object&rsquo;s acceleration decreases as its speed rises, until resistance equals weight and it falls at terminal velocity."])

prac = practice([
    (p("(a) Define speed. &nbsp;(b) A bus travels 1.8 km in 4.0 minutes. Calculate its average speed in m/s."),
     "(a) Speed is the distance travelled per unit time. &nbsp;(b) 1800 m &divide; 240 s = 7.5 m/s"),
    (p("A distance&ndash;time graph for a walker has three straight sections. OA rises from 0 m to 300 m in the first 200 s. AB is horizontal for the next 100 s. BC rises from 300 m to 900 m in the final 300 s.") +
     p("(a) State what the walker is doing during AB. &nbsp;(b) Calculate the speed of the walker during OA and during BC. &nbsp;(c) Calculate the average speed for the whole walk."),
     "(a) At rest (stationary). &nbsp;(b) OA: 300 &divide; 200 = 1.5 m/s; BC: 600 &divide; 300 = 2.0 m/s. &nbsp;(c) 900 &divide; 600 = 1.5 m/s"),
    (p("A train starts from rest and accelerates uniformly to 24 m/s in 30 s. It then travels at a constant 24 m/s for a further 60 s.") +
     p("(a) Sketch the speed&ndash;time graph for the 90 s. &nbsp;(b) Calculate the total distance travelled. &nbsp;(c) Calculate the acceleration during the first 30 s."),
     "(a) A straight line from (0, 0) to (30 s, 24 m/s), then a horizontal line to 90 s. &nbsp;(b) &frac12; &times; 30 &times; 24 + 60 &times; 24 = 360 + 1440 = 1800 m &nbsp;(c) 24 &divide; 30 = 0.80 m/s<sup>2</sup>"),
    (p("A car travelling at 25 m/s brakes and stops uniformly in 5.0 s.") +
     p("(a) Calculate the acceleration of the car and explain the sign of your answer. &nbsp;(b) Calculate the distance the car travels while braking."),
     "(a) a = (0 &minus; 25) &divide; 5.0 = &minus;5.0 m/s<sup>2</sup>; negative because the velocity is decreasing (a deceleration of 5.0 m/s<sup>2</sup>). &nbsp;(b) Area = &frac12; &times; 5.0 &times; 25 = 62.5 &asymp; 63 m"),
    (p("A skydiver jumps from a hovering helicopter.") +
     p("(a) Ignoring air resistance, calculate her speed 3.0 s after jumping. &nbsp;(b) In reality air resistance acts. Describe and explain how her speed changes from the moment she jumps until she reaches terminal velocity."),
     "(a) v = 9.8 &times; 3.0 = 29.4 &asymp; 29 m/s &nbsp;(b) At first her acceleration is about 9.8 m/s<sup>2</sup>. As her speed increases, air resistance increases, so the resultant downward force (weight &minus; air resistance) and her acceleration decrease. When air resistance equals her weight the resultant force is zero, so the acceleration is zero and she falls at a constant speed, the terminal velocity.")])

book = bookrefs([dict(section="Topic 1.2 <em>Motion</em>: speed and velocity, acceleration, distance&ndash;time and speed&ndash;time graphs, free fall and terminal velocity", pages="12&ndash;24")])
res = resources(book, "1.2", "13")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 3: Mass and Weight",
                     "You will separate mass from weight, use W = mg, and see why the same object weighs less on the Moon.")]
HTML = lesson(N, "Motion", "Topic 1: Motion, Forces and Energy &middot; Lesson 2", parts)
