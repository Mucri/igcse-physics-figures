import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 45
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 45.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.5.5", name="The d.c. motor", page="34",
    core=[("Know that a current-carrying coil in a magnetic field may experience a turning effect and that the turning effect is increased by increasing:<br>(a) the number of turns on the coil<br>(b) the current<br>(c) the strength of the magnetic field", "")],
    ext=[("Describe the operation of an electric motor, including the action of a split-ring commutator and brushes", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 6, 42 and 44 you need:") +
    ul(["a current-carrying wire in a magnetic field feels a force at right angles to the field and the current",
        "Fleming&rsquo;s left-hand rule (Supplement)",
        "a moment (turning effect) is produced by forces acting on either side of a pivot; slip rings and brushes in a generator"]))

intro = card(h2("Introduction") +
    p("Electric motors are everywhere: in lifts, washing machines, fans, blenders, drills, robots, drones, trains and electric cars. They are reliable, quiet, efficient and easy to control, and they can spin slowly or very fast without gears.") +
    p("A motor uses the force on a current-carrying conductor (Lesson 44). If the conductor is a <strong>coil</strong>, the forces on its two sides act in opposite directions and produce a <strong>turning effect</strong>. With some clever design, the coil can be made to keep turning in the same direction.") +
    p("In this lesson you will learn what increases the turning effect on a coil, and (for Extended candidates) how the split-ring commutator and brushes keep a d.c. motor turning."))

s1 = card(h2("1. The Turning Effect on a Coil") +
    fig("fig45-1-dc-motor.png", 1, "A simple d.c. motor: a coil between the poles of a magnet, connected to a d.c. supply through carbon brushes and a split-ring commutator.",
        "A red N pole and a blue S pole with dashed field lines between them. An orange rectangular coil between them turns about a vertical axle, shown by a green arrow. The coil ends join two halves of a split ring on the axle; two carbon brushes press on the split ring and connect to a cell.", 720) +
    p("A rectangular coil carrying a current sits in a magnetic field. The current flows one way along one side of the coil and the opposite way along the other side, so the two sides experience forces in <strong>opposite directions</strong> (one up, one down). These two forces form a turning effect (a moment) about the axle, so the coil rotates.") +
    p("The turning effect is increased by increasing:") +
    ul(["the <strong>number of turns</strong> on the coil (each turn adds its own force);",
        "the <strong>current</strong> in the coil;",
        "the <strong>strength of the magnetic field</strong> (using stronger magnets, or curved pole pieces and a soft iron core in the coil to concentrate the field)."]) +
    p("Reversing the current, or reversing the magnetic field, reverses the direction of rotation.") +
    worked(1, p("A toy motor turns too slowly. Suggest <strong>three</strong> changes that would make it turn with a greater turning effect, and one change that would make it turn the other way."),
           p("Greater turning effect: use a coil with <strong>more turns</strong>; increase the <strong>current</strong> (for example a battery of larger e.m.f.); use <strong>stronger magnets</strong>.") +
           p("Reverse the rotation: <strong>reverse the battery connections</strong> (or swap the magnets&rsquo; poles).") +
           p("Check: reversing both the current and the field would leave the direction unchanged.", "color:#4A5568;")) +
    note("Take care", "The forces on the two sides are equal and opposite, so there is no resultant force on the coil, but there <strong>is</strong> a resultant turning effect, because the forces do not act along the same line."))

s2 = card(h2("2. How a d.c. Motor Keeps Turning (Supplement)") +
    table(["Part", "Purpose"], [
        ["coil (armature)", "many turns of insulated wire on a rectangular frame, often wound on a soft iron core; the forces on its sides make it turn"],
        ["magnets", "provide a strong magnetic field across the coil, from N to S"],
        ["split-ring commutator", "a ring split into two halves, fixed to the axle and turning with the coil, each half joined to one end of the coil; it reverses the current in the coil every half turn"],
        ["carbon brushes", "press against the commutator and keep a sliding electrical contact with it while the coil turns, so the wires do not twist"]]) +
    fig("fig45-2-forces-on-coil.png", 2, "End views of the coil (field from left to right). (a) Horizontal: the forces give the largest turning effect. (b) Vertical: the forces act through the axle, so there is no turning effect; the commutator reverses the current here. (c) Just past vertical, the reversed current keeps the turning effect anticlockwise.",
        "Three end views of a coil turning about a central pivot in a field from left to right. a: coil horizontal; the left side has current into the page with a downward force and the right side current out of the page with an upward force; a green arrow shows anticlockwise rotation. b: coil vertical; the forces point straight up and down through the pivot. c: coil past vertical; the upper-left side now has current into the page and a downward force, and the lower-right side current out of the page and an upward force, still turning anticlockwise.", 760) +
    ul(["<strong>Coil horizontal</strong> (Figure 45.2(a)): using the left-hand rule, the side with the current into the page is pushed down and the side with the current out of the page is pushed up. The turning effect is largest because the forces are furthest from the axle line.",
        "<strong>Coil vertical</strong> (b): the forces act along the same line through the axle, so the turning effect is zero; the coil&rsquo;s momentum carries it on past this position.",
        "At this moment the <strong>split-ring commutator</strong> changes which half of the ring touches each brush, so the current in the coil <strong>reverses</strong>.",
        "<strong>Past vertical</strong> (c): the side now on the left has its current reversed, so it is again pushed down and the side on the right is pushed up. The turning effect is in the <strong>same direction</strong> as before, so the coil keeps rotating."]) +
    fig("fig45-3-turning-effect.png", 3, "Turning effect on the coil as it rotates. With a split-ring commutator the turning effect is always in the same direction; without one it would reverse every half turn.",
        "A graph of turning effect against angle from 0 to 720 degrees. A green curve rises and falls between zero and maximum, always positive, reaching zero at 90, 270, 450 and 630 degrees. A grey dashed curve follows a cosine shape, going negative between 90 and 270 degrees and between 450 and 630 degrees.", 720) +
    p("Without the commutator (for example with slip rings) the current would not reverse. After passing the vertical position the forces would push the coil back the other way, so it would just rock to and fro around the vertical position instead of turning.") +
    worked(2, p("In Figure 45.2(a) the field is from left to right. The current flows into the page in the left side of the coil and out of the page in the right side. (a) Use the left-hand rule to find the force on each side. (b) State the direction of rotation. (c) Explain why the commutator must reverse the current when the coil is vertical."),
           p("(a) Left side: first finger right, second finger into the page: thumb <strong>down</strong>. Right side: current out of the page: force <strong>up</strong>.") +
           p("(b) Left side down, right side up: the coil turns <strong>anticlockwise</strong> (as viewed).") +
           p("(c) After the vertical position the two sides have swapped places. If the current did not reverse, the side now on the left would be pushed up and the side on the right down, turning the coil back clockwise. Reversing the current keeps the turning effect anticlockwise.") +
           p("Check: real motors use several coils at different angles and a commutator with many segments, giving a smoother, more constant turning effect.", "color:#4A5568;")) +
    note("Take care", "Motor: <strong>split-ring commutator</strong> (reverses the current every half turn). a.c. generator: <strong>slip rings</strong> (no reversal). Both use carbon brushes."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The commutator reverses the direction in which the motor turns every half turn.&rdquo;",
     "The commutator reverses the <strong>current in the coil</strong> every half turn, so that the coil keeps turning in the <strong>same</strong> direction."),
    ("&ldquo;The turning effect on a motor coil is the same at every position.&rdquo;",
     "It is <strong>largest</strong> when the coil is parallel to the field and <strong>zero</strong> when the coil is perpendicular to it; the coil&rsquo;s momentum carries it through the zero positions.")])

apps = applications([
    ("Electric vehicles", "Powerful electric motors drive cars, buses, motorbikes and trains, with no exhaust fumes from the vehicle."),
    ("Household appliances", "Washing machines, fans, blenders, vacuum cleaners and hair dryers all use electric motors."),
    ("Drones and robots", "Small, light d.c. motors with precise speed control spin propellers and move robot arms."),
    ("Lifts and conveyor belts", "Electric motors raise lifts and move goods in factories, airports and supermarkets.")])

summ = summary([
    "A current-carrying coil in a magnetic field experiences a turning effect, because the forces on its two sides act in opposite directions.",
    "The turning effect is increased by more turns on the coil, a larger current or a stronger magnetic field; reversing the current or field reverses the rotation.",
    "In a d.c. motor the split-ring commutator reverses the current in the coil every half turn, so the turning effect stays in the same direction and the coil keeps rotating (Supplement).",
    "Carbon brushes keep a sliding contact with the commutator so the supply can reach the rotating coil without twisting the wires (Supplement)."])

prac = practice([
    (p("Explain why a current-carrying coil in a magnetic field turns."),
     "The current flows in opposite directions along the two sides of the coil, so the forces on the two sides act in opposite directions (one up, one down). These forces produce a turning effect (moment) about the axle, so the coil rotates."),
    (p("State <strong>three</strong> ways of increasing the turning effect on the coil of a motor."),
     "Increase the number of turns on the coil; increase the current; increase the strength of the magnetic field."),
    (p("State <strong>two</strong> ways of reversing the direction of rotation of a d.c. motor."),
     "Reverse the current (swap the supply connections); reverse the magnetic field (swap the magnets&rsquo; poles). (Doing both together leaves the direction unchanged.)"),
    (p("(Supplement) Describe the operation of a simple d.c. motor, including the action of the split-ring commutator and brushes."),
     "A current flows through a coil between the poles of a magnet, entering and leaving through carbon brushes that press on a split-ring commutator fixed to the coil&rsquo;s axle. The forces on the two sides of the coil (given by the left-hand rule) are in opposite directions and turn the coil. When the coil passes the vertical position the commutator halves swap brushes, reversing the current in the coil, so the forces keep turning it the same way. The brushes keep a sliding contact so the wires do not twist."),
    (p("(Supplement) A student replaces the split-ring commutator of a motor with two slip rings.") +
     p("(a) Describe and explain what happens when the current is switched on. &nbsp;(b) Explain why the turning effect is zero when the plane of the coil is perpendicular to the field."),
     "(a) The coil turns until it reaches the vertical position, overshoots slightly, then is pushed back; it rocks to and fro and comes to rest in the vertical position. With slip rings the current in the coil never reverses, so after the sides swap places the forces turn the coil back the other way. &nbsp;(b) In that position the forces on the two sides act along the same line through the axle (one directly up, one directly down), so they have no moment about the axle.")])

book = bookrefs([dict(section="Topic 4.5 <em>Electromagnetic effects</em>, 4.5.5 The d.c. motor: turning effect on a coil, split-ring commutator and brushes", pages="229&ndash;250")])
res = resources(book, "4.5.5", "34")

parts = [obj, intro, s1, s2, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 46: The Transformer",
                     "You will see how transformers step alternating voltages up and down, and why electricity is transmitted at very high voltages.")]
HTML = lesson(N, "The d.c. Motor", "Topic 4: Electricity and Magnetism &middot; Lesson 45", parts)
