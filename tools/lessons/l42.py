import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 42
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 42.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5.2", name="The a.c. generator", page="33",
    core=[],
    ext=[("Describe a simple form of a.c. generator (rotating coil or rotating magnet) and the use of slip rings and brushes where needed", ""),
         ("Sketch and interpret graphs of e.m.f. against time for simple a.c. generators and relate the position of the generator coil to the peaks, troughs and zeros of the e.m.f.", "")],
    extra_note="This subtopic is Supplement only: it is for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 33 and 41 you need:") +
    ul(["alternating current reverses direction continually; d.c. flows one way",
        "an e.m.f. is induced when a conductor cuts magnetic field lines; it is larger when it cuts them faster",
        "Fleming&rsquo;s right-hand rule for the direction of an induced current"]))

intro = card(h2("Introduction") +
    p("Wind farms now stand on hillsides, in deserts and far out at sea. Each turbine turns a generator, and together with hydroelectric, nuclear, gas and geothermal power stations (such as those in Kenya&rsquo;s Rift Valley) they supply the alternating current used in homes and industry.") +
    p("All of these use the same idea as Lesson 41: a coil and a magnetic field moving relative to each other induce an e.m.f. If a coil is made to <strong>rotate continuously</strong> in a magnetic field, the induced e.m.f. keeps reversing, giving an alternating e.m.f. This is an <strong>a.c. generator</strong> (alternator).") +
    p("In this lesson you will describe a simple a.c. generator, the job of its slip rings and brushes, and how the position of the coil relates to the peaks, troughs and zeros of the e.m.f.&ndash;time graph."))

s1 = card(h2("1. A Simple a.c. Generator (Supplement)") +
    fig("fig42-1-ac-generator.png", 1, "A simple a.c. generator: a coil rotates between the poles of a magnet; slip rings and carbon brushes connect the rotating coil to the outside circuit.",
        "A red N pole and a blue S pole with dashed field lines between them. An orange rectangular coil between the poles is turned about a vertical axle, shown by a green curved arrow. The ends of the coil connect to two slip rings on the axle, and two carbon brushes pressing on the rings connect to a lamp in an external circuit.", 720) +
    table(["Part", "Purpose"], [
        ["magnets (or electromagnets)", "provide a strong, steady magnetic field across the coil"],
        ["coil (armature)", "many turns of insulated wire on a rectangular frame, rotated by a turbine, engine or wind; its sides cut the field lines"],
        ["slip rings", "two complete metal rings fixed to the axle, each joined to one end of the coil; they turn with the coil and keep each end of the coil connected to the same brush"],
        ["carbon brushes", "press against the slip rings and connect the rotating coil to the external circuit without the wires twisting"]]) +
    p("As the coil rotates, each side moves first up and then down through the field, so the induced e.m.f. reverses every half turn. Because each end of the coil always stays connected to the same brush through its own slip ring, the reversing e.m.f. reaches the external circuit as <strong>alternating current</strong>.") +
    p("The size of the e.m.f. can be increased by rotating the coil <strong>faster</strong>, using a <strong>stronger magnetic field</strong>, or using <strong>more turns</strong> on the coil (or a larger coil).") +
    h3("Rotating-magnet generators") +
    p("In many generators it is the <strong>magnet</strong> that rotates, inside fixed coils: for example a bicycle dynamo, and the large alternators in power stations, which use a rotating electromagnet. The changing field linking the fixed coils induces an alternating e.m.f. Because the coils do not move, <strong>no slip rings or brushes are needed</strong> to take the output current from them, which is useful when the currents are very large.") +
    note("Take care", "An a.c. generator uses <strong>slip rings</strong> (two complete rings). A d.c. motor uses a <strong>split-ring commutator</strong> (Lesson 45). Do not mix them up."))

s2 = card(h2("2. The E.m.f.&ndash;time Graph (Supplement)") +
    p("Figure 42.2 shows an end view of the coil at four positions during one rotation, with the field from left to right, and the e.m.f. at each moment.") +
    fig("fig42-2-coil-positions.png", 2, "End views of the rotating coil (field from left to right) and the e.m.f.&ndash;time graph for one complete rotation, peak e.m.f. 12 V.",
        "Five small circles above a graph show the coil end-on: at A (time 0) the coil is vertical, at B (0.01 s) horizontal, at C (0.02 s) vertical, at D (0.03 s) horizontal and at A again (0.04 s) vertical. The graph of e.m.f. against time is a sine wave: zero at A, maximum 12 volts at B, zero at C, minimum minus 12 volts at D and zero again at A.", 760) +
    ul(["<strong>A (coil vertical, plane at right angles to the field):</strong> the two long sides are moving <strong>parallel</strong> to the field lines, so they cut no field lines: the e.m.f. is <strong>zero</strong>.",
        "<strong>B (coil horizontal, plane along the field):</strong> the sides move at <strong>right angles</strong> to the field lines, cutting them at the fastest rate: the e.m.f. is a <strong>maximum (peak)</strong>.",
        "<strong>C (vertical again):</strong> zero e.m.f.",
        "<strong>D (horizontal again):</strong> the sides cut the field at the fastest rate but moving in the opposite directions to B, so the e.m.f. is a maximum in the <strong>opposite direction (trough)</strong>.",
        "One complete rotation of the coil gives one complete cycle of the e.m.f. The <strong>period</strong> of the a.c. equals the time for one rotation, and the frequency equals the number of rotations per second."]) +
    worked(1, p("Use Figure 42.2. (a) State the peak e.m.f. (b) State the time for one rotation and calculate the number of rotations per second. (c) State the position of the coil at t = 0.03 s."),
           p("(a) <strong>12 V</strong>.") +
           p("(b) One cycle takes <strong>0.040 s</strong>; rotations per second = 1 &divide; 0.040 = <strong>25</strong> (a frequency of 25 Hz).") +
           p("(c) Horizontal (plane along the field): the e.m.f. is at its trough, &minus;12 V.") +
           p("Check: peaks and troughs occur when the coil plane is parallel to the field; zeros when it is perpendicular.", "color:#4A5568;")) +
    h3("Rotating faster") +
    fig("fig42-3-faster-rotation.png", 3, "Doubling the speed of rotation doubles the peak e.m.f. and halves the period (doubles the frequency).",
        "A graph of e.m.f. against time from 0 to 0.04 seconds. An orange sine wave with peak 12 volts completes one cycle in 0.04 seconds. A blue dashed sine wave with peak 24 volts completes two cycles in the same time.", 720) +
    p("If the coil turns faster, the sides cut the field lines faster, so the peak e.m.f. increases; each rotation also takes less time, so the cycles are closer together on the graph (higher frequency).") +
    worked(2, p("The generator of Figure 42.2 is turned twice as fast. Describe the new graph."),
           p("The peak e.m.f. doubles to <strong>24 V</strong>, and one rotation now takes <strong>0.020 s</strong>, so the frequency doubles to <strong>50 Hz</strong>: two complete cycles appear in 0.040 s, as in Figure 42.3.") +
           p("Check: speed affects both the size and the frequency; more turns or a stronger magnet increase only the size.", "color:#4A5568;")) +
    note("Take care", "When sketching the e.m.f.&ndash;time graph, start at zero if the coil starts perpendicular to the field, and mark peaks and troughs a quarter and three-quarters of the way through each rotation."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The e.m.f. is biggest when the coil faces the magnet&rsquo;s poles (its plane perpendicular to the field).&rdquo;",
     "In that position the sides move <strong>parallel</strong> to the field lines and cut none, so the e.m.f. is <strong>zero</strong>. The e.m.f. is largest when the coil&rsquo;s plane lies <strong>along</strong> the field."),
    ("&ldquo;Slip rings change the a.c. into d.c.&rdquo;",
     "Slip rings keep each end of the coil connected to the same brush, so the output stays <strong>alternating</strong>. A split-ring commutator is what reverses the connections each half turn.")])

apps = applications([
    ("Power stations", "Steam, gas or water turbines spin large alternators to generate the 50 Hz a.c. supplied to the grid."),
    ("Wind turbines", "Blades turn a generator through a gearbox; the output is controlled and fed into the grid."),
    ("Bicycle dynamos", "A rotating magnet inside a fixed coil powers bicycle lights with no slip rings needed."),
    ("Car alternators", "An engine-driven alternator charges the battery and powers the car&rsquo;s electrics while it runs.")])

summ = summary([
    "A simple a.c. generator is a coil rotating in a magnetic field (or a magnet rotating inside a coil); the induced e.m.f. reverses every half turn.",
    "Slip rings and carbon brushes connect a rotating coil to the external circuit without twisting the wires, keeping the output alternating.",
    "The e.m.f. is zero when the coil plane is perpendicular to the field (sides moving along the field) and a maximum when the plane is parallel to the field (sides cutting the field fastest).",
    "One rotation gives one cycle; faster rotation gives a larger peak e.m.f. and a higher frequency. More turns or a stronger field give a larger peak e.m.f."])

prac = practice([
    (p("(Supplement) State the purpose of (a) the slip rings (b) the carbon brushes in an a.c. generator."),
     "(a) They rotate with the coil, keeping each end of the coil connected to the same brush, so that the output is alternating current. &nbsp;(b) They press against the slip rings to make a sliding electrical contact between the rotating coil and the external circuit, so the wires do not get twisted."),
    (p("(Supplement) Sketch a graph of e.m.f. against time for two complete rotations of a generator coil that starts with its plane perpendicular to the magnetic field."),
     "A sine-shaped curve starting at zero, rising to a peak, back to zero, down to a trough of the same size, back to zero (one rotation), then repeating once more. Equal positive and negative peaks; zeros at the start, at every half rotation and at the end."),
    (p("(Supplement) Explain why the e.m.f. is zero when the plane of the coil is perpendicular to the magnetic field, and a maximum when it is parallel to the field."),
     "When the plane is perpendicular to the field, the long sides of the coil are moving parallel to the field lines, so they do not cut any field lines and no e.m.f. is induced. When the plane is parallel to the field, the sides are moving at right angles to the field lines, cutting them at the greatest rate, so the induced e.m.f. is a maximum."),
    (p("(Supplement) A generator produces an alternating e.m.f. with a peak of 8.0 V and a period of 40 ms. (a) Calculate the number of rotations per second. (b) State the peak e.m.f. and the period when the coil turns at twice the speed. (c) State <strong>one</strong> other way of increasing the peak e.m.f."),
     "(a) 1 &divide; 0.040 s = 25 rotations per second (25 Hz). &nbsp;(b) Peak 16 V; period 20 ms. &nbsp;(c) Any one: use a stronger magnet; use more turns on the coil; use a larger coil (or a soft iron core)."),
    (p("(Supplement) A bicycle dynamo has a magnet that rotates inside a fixed coil.") +
     p("(a) Explain how an e.m.f. is induced in the coil. &nbsp;(b) Explain why this design does not need slip rings and brushes. &nbsp;(c) Suggest why the lamp is brighter when the cyclist rides faster."),
     "(a) As the magnet rotates, the magnetic field linking the fixed coil keeps changing (its direction reverses every half turn), so an alternating e.m.f. is induced in the coil. &nbsp;(b) The coil does not move, so its ends can be connected directly to the lamp by fixed wires. &nbsp;(c) The magnet rotates faster, so the field changes more rapidly, inducing a larger e.m.f. and a larger current.")])

book = bookrefs([dict(section="Topic 4.5 <em>Electromagnetic effects</em>, 4.5.2 The a.c. generator: rotating coil and rotating magnet generators, slip rings and brushes, e.m.f.&ndash;time graphs", pages="229&ndash;250")])
res = resources(book, "4.5.2", "33")

parts = [obj, intro, s1, s2, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 43: Magnetic Effect of a Current",
                     "You will map the magnetic fields around wires and solenoids and see how relays and loudspeakers use them.")]
HTML = lesson(N, "The a.c. Generator", "Topic 4: Electricity and Magnetism &middot; Lesson 42", parts)
