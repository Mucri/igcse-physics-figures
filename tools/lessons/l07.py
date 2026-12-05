import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 7
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 7.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.5.3", name="Centre of gravity", page="15",
    core=[("State what is meant by centre of gravity", ""),
          ("Describe an experiment to determine the position of the centre of gravity of an irregularly shaped plane lamina", ""),
          ("Describe, qualitatively, the effect of the position of the centre of gravity on the stability of simple objects", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("From Lessons 3 and 6 you need:") +
    ul(["weight as the gravitational force on a mass, W = mg",
        "the moment of a force = force &times; perpendicular distance from the pivot, and the principle of moments",
        "lines of symmetry of simple shapes"]))

intro = card(h2("Introduction") +
    p("Every particle of an object is pulled down by gravity, so the weight of an object is really spread through all of it. To work out how the object balances, turns or falls over, it is far simpler to treat the whole weight as one force acting at a single point: the <strong>centre of gravity</strong>.") +
    p("Sumo wrestlers crouch low with their feet wide apart so that they are hard to push over. Racing cars are built low and wide, and buses are tested on a tilt table to make sure they will not roll over on a sharp bend. All of these depend on where the centre of gravity is.") +
    p("In this lesson you will state what the centre of gravity is, find it for a flat irregular shape by experiment, and explain how its position affects stability."))

s1 = card(h2("1. What Is the Centre of Gravity?") +
    p("The <strong>centre of gravity</strong> of an object is the point through which its whole weight appears to act. On a force diagram the weight is drawn as one arrow starting from this point. A typical person of mass 60 kg has a weight of about 60 &times; 9.8 = 590 N, drawn as one arrow from a point near the middle of the body.") +
    p("For a uniform object with a regular shape, the centre of gravity is at its geometric centre, on every line of symmetry (Figure 7.1): the middle of a uniform metre rule (the 50 cm mark), the centre of a disc, the point where the diagonals of a rectangle cross.") +
    fig("fig7-1-regular-shapes.png", 1, "The centres of gravity of uniform regular shapes lie where their lines of symmetry meet.",
        "Three blue shapes, each with a red dot at its centre of gravity: a rectangle with its diagonals crossing at the centre, a circle with two perpendicular diameters crossing at the centre, and an equilateral triangle with its three medians crossing inside it.", 640) +
    p("The centre of gravity does not have to be inside the material: for a ring or a horseshoe it is in the empty space in the middle.") +
    h3("Using the centre of gravity with moments") +
    p("Try balancing a 30 cm ruler on the edge of a table. With 5 cm hanging over the edge it stays put, because its centre of gravity (at the 15 cm mark) is still over the table. With 16 cm hanging over, the centre of gravity is beyond the edge: the weight now has a moment about the edge and the ruler tips and falls.") +
    worked(1, p("A uniform metre rule of weight 1.2 N is pivoted at its 30 cm mark. Calculate the weight that must hang at the 0 cm mark to keep the rule balanced."),
           p("The rule&rsquo;s weight acts at its centre of gravity, the 50 cm mark, 0.20 m from the pivot. Its clockwise moment = 1.2 &times; 0.20 = 0.24 N m.") +
           p("The hanging weight is 0.30 m from the pivot: W &times; 0.30 = 0.24, so W = <strong>0.80 N</strong>.") +
           p("Check: without the 0.80 N weight the rule would turn clockwise, because its centre of gravity is not above the pivot.", "color:#4A5568;")) +
    note("Take care", "In moment problems with a uniform beam, include the beam&rsquo;s own weight, acting at its centre, unless the question says the beam is light."))

s2 = card(h2("2. Finding the Centre of Gravity of a Lamina") +
    p("A <strong>plane lamina</strong> is a thin, flat sheet, such as a piece of card. If it is hung freely from a pin, it swings and comes to rest with its centre of gravity <strong>directly below</strong> the pin (then the weight has no moment about the pin). This is used to find the centre of gravity of an irregular shape (Figure 7.2).") +
    fig("fig7-2-plumb-line-method.png", 2, "The plumb-line method. The lamina hangs with its centre of gravity G vertically below the pin; lines drawn from two (or three) holes cross at G.",
        "Left: an irregular orange card hangs from a pin held in a clamp, with a green plumb line and bob hanging from the same pin straight down across the card. Right: the same card with two dashed lines drawn from two different holes, crossing at a red dot labelled G.", 640) +
    ul(["Make three small holes near the edge of the card, well apart from each other.",
        "Hang the card from a pin through one hole, held in a clamp, so that it can swing freely. Hang a <strong>plumb line</strong> (a thread with a small weight) from the same pin.",
        "When the card and plumb line are still, mark two points on the card along the thread, then draw a straight line through them.",
        "Repeat, hanging the card from the second hole and then the third.",
        "The centre of gravity is where the lines cross. The third line is a check: if the lines do not all meet at exactly one point, the centre of gravity is in the middle of the small triangle they make."]) +
    worked(2, p("A student uses this method but finds that her two lines cross at a point very near one of the holes. Suggest two ways she could improve the experiment."),
           p("(1) Use holes that are <strong>far apart</strong>, around the edge of the card, so that the lines cross at a clear angle.") +
           p("(2) Make sure the card and plumb line swing <strong>freely</strong> and are completely still before marking, and use a <strong>third hole</strong> as a check.") +
           p("Check: lines crossing at a shallow angle make a small marking error move the crossing point a long way.", "color:#4A5568;")) +
    note("Take care", "The card must be able to rotate freely on the pin. If the hole is tight, friction can stop the centre of gravity from settling directly below the pin."))

s3 = card(h2("3. Centre of Gravity and Stability") +
    p("An object is <strong>stable</strong> if, when it is tilted slightly and released, it falls back to its original position. Whether it falls back or topples depends on the line of action of its weight (Figure 7.3):") +
    ul(["If the vertical line through the centre of gravity passes <strong>inside the base</strong>, the weight has a moment that turns the object back. It is stable.",
        "If the vertical line through the centre of gravity passes <strong>outside the base</strong>, the weight has a moment that turns the object further over. It topples."]) +
    fig("fig7-3-stability.png", 3, "Two objects tilted by the same angle. The low, wide object&rsquo;s weight still acts inside its base, so it falls back; the tall, narrow object&rsquo;s weight acts outside its base, so it topples.",
        "Two blue blocks tilted by the same angle on a horizontal floor, each balancing on its bottom right corner. The low wide block has its red centre of gravity low down; a green arrow straight down from it lands inside the base, labelled low and wide: falls back. The tall narrow block has its centre of gravity high up; a red arrow straight down from it lands outside the base, labelled tall and narrow: topples.", 640) +
    p("So an object is <strong>more stable</strong> if it has a <strong>low centre of gravity</strong> and a <strong>wide base</strong>: it can then be tilted much further before the line of its weight passes outside the base. This is why sumo wrestlers crouch with their feet apart, why racing cars are low and wide, and why table lamps have heavy, wide bases.") +
    worked(3, p("A bus has passengers on its upper deck only. Explain why it is less stable on a bend than when the passengers sit on the lower deck."),
           p("Passengers on the upper deck raise the bus&rsquo;s <strong>centre of gravity</strong>.") +
           p("When the bus leans on a bend, the vertical line through a high centre of gravity passes outside the wheelbase at a smaller angle of tilt, so the weight then has a moment that turns the bus over and it can topple more easily.") +
           p("Check: the answer links the position of the centre of gravity to the base, which is what examiners look for.", "color:#4A5568;")) +
    note("Take care", "Say <strong>where</strong> the weight acts compared with the base: &ldquo;the centre of gravity is outside the base&rdquo; is not quite right; the correct idea is that the vertical line through the centre of gravity falls outside the base."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The centre of gravity is always inside the object.&rdquo;",
     "For shapes like a ring, a horseshoe or a boomerang, the centre of gravity is in the space between the material. The weight acts <strong>as if</strong> it were all concentrated at that point."),
    ("&ldquo;A heavier object is always more stable.&rdquo;",
     "Stability depends on the <strong>height of the centre of gravity</strong> and the <strong>width of the base</strong>, not on weight alone. A heavy wardrobe with a high centre of gravity and a narrow base topples easily.")])

apps = applications([
    ("Vehicle design", "Racing cars, sports cars and off-road vehicles have low, heavy engines and wide wheelbases to keep the centre of gravity low and make them hard to roll over."),
    ("Sport", "Wrestlers, judoka and rugby players lower their centre of gravity and widen their stance so that they are harder to knock over."),
    ("Furniture and toys", "Tall bookcases are fixed to walls, and toddlers&rsquo; toys and high chairs have wide bases so that they cannot easily tip."),
    ("Cranes and ships", "Mobile cranes put out stabiliser legs to widen their base, and ships carry heavy ballast low down so that they roll back upright in waves.")])

summ = summary([
    "The centre of gravity is the point through which the whole weight of an object appears to act.",
    "For a uniform, regular object it is at the geometric centre, on the lines of symmetry; it may lie outside the material.",
    "Plumb-line method: hang the lamina freely from a pin, draw the vertical line of the plumb line, repeat from other holes; the lines cross at the centre of gravity.",
    "An object is stable if the vertical line through its centre of gravity stays inside its base when it is tilted; otherwise it topples.",
    "A low centre of gravity and a wide base make an object more stable."])

prac = practice([
    (p("State what is meant by the centre of gravity of an object."),
     "The point through which the whole weight of the object appears to act."),
    (p("State the position of the centre of gravity of: (a) a uniform metre rule &nbsp;(b) a uniform circular disc &nbsp;(c) a uniform rectangular sheet of card."),
     "(a) at the 50 cm mark (its middle) &nbsp;(b) at its centre &nbsp;(c) where its diagonals cross (its centre)"),
    (p("Describe an experiment to find the position of the centre of gravity of an irregularly shaped piece of thin card. You may use a clamp, a pin, a plumb line and a pencil."),
     "Make three holes well apart near the edge. Hang the card from the pin through one hole so it swings freely; hang the plumb line from the pin. When still, mark the line of the thread on the card and draw it. Repeat for the other holes. The centre of gravity is where the lines cross (the third line is a check)."),
    (p("Racing cars are designed to be very low and to have their wheels far apart.") +
     p("(a) Explain how each feature improves stability. &nbsp;(b) Suggest why loading heavy luggage on a roof rack makes a car less stable."),
     "(a) Low: the centre of gravity is low, so the car can tilt further before the vertical line through it passes outside the base. Wheels far apart: a wider base, so again it must tilt further before toppling. &nbsp;(b) The luggage raises the centre of gravity, so a smaller tilt takes the line of action of the weight outside the base and the car can topple more easily."),
    (p("A uniform plank 4.0 m long has a weight of 200 N. It rests on a pivot 1.5 m from its left-hand end.") +
     p("(a) Explain why the plank tips if nothing else is placed on it. &nbsp;(b) Calculate the weight that must be placed on the left-hand end to balance it."),
     "(a) Its centre of gravity (at 2.0 m from the left end) is not above the pivot, so its weight has a moment (0.50 m from the pivot) that turns it clockwise. &nbsp;(b) 200 &times; 0.50 = W &times; 1.5, so W = 66.7 &asymp; 67 N")])

book = bookrefs([dict(section="Topic 1.5 <em>Forces</em>, 1.5.3 Centre of gravity: finding the centre of gravity, stability", pages="33&ndash;54")])
res = resources(book, "1.5.3", "15")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 8: Momentum",
                     "You will calculate momentum and impulse, use conservation of momentum in collisions, and link force to the rate of change of momentum.")]
HTML = lesson(N, "Centre of Gravity", "Topic 1: Motion, Forces and Energy &middot; Lesson 7", parts)
