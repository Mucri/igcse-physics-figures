import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 6
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 6.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.5.2", name="Turning effect of forces", page="15",
    core=[("Describe the moment of a force as a measure of its turning effect and give everyday examples", ""),
          ("Define the moment of a force as moment = force &times; perpendicular distance from the pivot; recall and use this equation", ""),
          ("Apply the principle of moments to situations with one force each side of the pivot, including balancing of a beam", ""),
          ("State that, when there is no resultant force and no resultant moment, an object is in equilibrium", "")],
    ext=[("Apply the principle of moments to other situations, including those with more than one force each side of the pivot", ""),
         ("Describe an experiment to demonstrate that there is no resultant moment on an object in equilibrium", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 3 and 5 you need:") +
    ul(["weight W = mg, in newtons, with g = 9.8 N/kg",
        "finding the resultant of forces along a straight line, and the idea that balanced forces give no acceleration",
        "converting centimetres to metres"]))

intro = card(h2("Introduction") +
    p("When you open a door, loosen the lid of a jar or tighten a nut with a spanner, the object does not move in a straight line: it <strong>turns</strong> about a fixed point. A force that makes something turn has a <strong>turning effect</strong>, called its <strong>moment</strong>.") +
    p("Moments explain why door handles are placed far from the hinges, why a long spanner makes a stiff nut easier to turn, and how a small child can balance a heavier adult on a seesaw. Engineers use them to design cranes, bridges and wheelbarrows that stay balanced.") +
    p("In this lesson you will calculate moments, use the <strong>principle of moments</strong> to balance beams and state the conditions for <strong>equilibrium</strong>. Extended candidates also handle several forces on each side of a pivot and describe an experiment to show that there is no resultant moment on a balanced object."))

s1 = card(h2("1. The Moment of a Force") +
    p("The <strong>moment</strong> of a force is a measure of its turning effect. Everyday examples include opening a door, turning a tap, using a spanner, a bottle opener or a wheelbarrow, pedalling a bicycle and riding a seesaw. The point about which the object turns is the <strong>pivot</strong> (or fulcrum).") +
    formula("moment = force &times; perpendicular distance from the pivot",
            "Unit: newton metre (N m) when the force is in N and the distance is in m.") +
    fig("fig6-1-spanner-moment.png", 1, "A spanner turning a nut. The moment is the force multiplied by the perpendicular distance from the pivot to the line of the force.",
        "A hexagonal nut at the left is the pivot. A blue spanner extends to the right. A red arrow labelled force F pushes down near the end of the spanner. A dimension line from the pivot to the force is labelled perpendicular distance d from the pivot. Heading: moment = F times d, clockwise here.", 600) +
    p("Pushing harder on the spanner increases the moment; using a longer spanner (a bigger distance) also increases the moment, which is why a long spanner makes a stiff nut easier to turn. The distance must be measured <strong>at right angles (perpendicular)</strong> to the line of the force: pushing a door towards its hinges, along the door, has no turning effect at all.") +
    worked(1, p("A force of 25 N is applied at right angles to a door handle 0.80 m from the hinges. Calculate the moment about the hinges."),
           p("moment = F &times; d = 25 &times; 0.80 = <strong>20 N m</strong>.") +
           p("Check: the same 25 N applied 0.20 m from the hinges gives only 5.0 N m, so the door is much harder to open.", "color:#4A5568;")) +
    note("Take care", "Use metres for the distance if the answer is in N m. A force of 40 N at 30 cm gives 40 &times; 0.30 = 12 N m, not 1200 N m."))

s2 = card(h2("2. The Principle of Moments and Equilibrium") +
    p("A moment can turn an object <strong>clockwise</strong> or <strong>anticlockwise</strong> about the pivot. To decide which, imagine the beam is pinned at the pivot and the force is the only one acting: which way would it turn?") +
    p("The <strong>principle of moments</strong>: for an object that is balanced (not turning),") +
    formula("total clockwise moment = total anticlockwise moment", "both moments taken about the same pivot") +
    fig("fig6-2-balanced-beam.png", 2, "A balanced beam. The 8 N weight 0.50 m left of the pivot balances the 5 N weight 0.80 m to the right; the pivot pushes up with 13 N.",
        "A horizontal beam on a triangular pivot. A green 8 N box sits 0.50 m to the left of the pivot and a red 5 N box sits 0.80 m to the right, each with a downward arrow. An orange arrow pushes up at the pivot, labelled 13 N from the pivot. Heading: 8 times 0.50 = 5 times 0.80 = 4.0 N m, balanced.", 640) +
    worked(2, p("In Figure 6.2 an 8.0 N box is 0.50 m to the left of the pivot. Calculate where the 5.0 N box must be placed to balance the beam."),
           p("Anticlockwise moment = 8.0 &times; 0.50 = 4.0 N m.") +
           p("For balance, clockwise moment = 4.0 N m, so 5.0 &times; d = 4.0 and d = 4.0 &divide; 5.0 = <strong>0.80 m to the right of the pivot</strong>.") +
           p("Check: the smaller weight must be further from the pivot.", "color:#4A5568;")) +
    h3("Equilibrium") +
    p("When there is <strong>no resultant force and no resultant moment</strong>, an object is in <strong>equilibrium</strong>: it does not start to move or to turn. For the beam in Figure 6.2 the moments balance, but the two boxes also push down with a total of 8 + 5 = 13 N. The beam does not fall because the pivot pushes up with 13 N, so the forces balance as well.") +
    worked(3, p("A person holds a light wheelbarrow steady by applying an upward force of 200 N to the handles. The handles are 1.2 m (horizontally) from the wheel, and the load is 0.70 m (horizontally) from the wheel. Calculate the weight of the load and its mass."),
           p("The pivot is the wheel. The upward force on the handles gives an anticlockwise moment of 200 &times; 1.2 = 240 N m.") +
           p("The load gives a clockwise moment W &times; 0.70. Balanced: W &times; 0.70 = 240, so W = 240 &divide; 0.70 = 342.9 &asymp; <strong>340 N</strong>.") +
           p("Mass = W &divide; g = 342.9 &divide; 9.8 = <strong>35 kg</strong>.") +
           p("Check: the load is closer to the pivot than the handles, so it is heavier than the 200 N lifting force.", "color:#4A5568;")) +
    note("Take care", "Use the <strong>perpendicular</strong> distance from the pivot to the line of each force: for vertical forces, this is the horizontal distance, not the length along a sloping handle."))

s3 = card(h2("3. More Than One Force Each Side (Supplement)") +
    p("When several forces act on each side of the pivot, add up all the clockwise moments and all the anticlockwise moments separately. In equilibrium the two totals are equal.") +
    worked(4, p("A metre rule is balanced on a pivot at its 50 cm mark (Figure 6.3). A 2.0 N weight hangs at 20 cm and a 1.0 N weight at 35 cm. Calculate where a 3.0 N weight must hang to balance the rule."),
           p("Distances from the pivot: 0.30 m and 0.15 m on the left.") +
           p("Total anticlockwise moment = 2.0 &times; 0.30 + 1.0 &times; 0.15 = 0.60 + 0.15 = 0.75 N m.") +
           p("Clockwise: 3.0 &times; d = 0.75, so d = 0.25 m. The 3.0 N weight hangs at <strong>75 cm</strong>.") +
           p("Check: 3.0 &times; 0.25 = 0.75 N m, equal to the anticlockwise total.", "color:#4A5568;")) +
    fig("fig6-3-metre-rule-moments.png", 3, "A metre rule pivoted at 50 cm with 2.0 N at 20 cm and 1.0 N at 35 cm balanced by 3.0 N at 75 cm.",
        "A metre rule marked 0, 50 and 100 cm, pivoted at 50 cm. Weights hang from it: green 2.0 N at 20 cm, blue 1.0 N at 35 cm, red 3.0 N at 75 cm. Text: anticlockwise 2.0 times 0.30 plus 1.0 times 0.15 = 0.75 N m; clockwise 3.0 times 0.25 = 0.75 N m.", 640) +
    worked(5, p("A light beam is pivoted at its left-hand end. A 30 N cat sits 0.80 m from the pivot and a person stands 1.4 m from the pivot. A force meter attached 3.0 m from the pivot pulls vertically upwards with 288 N and keeps the beam level. Calculate the weight of the person."),
           p("Clockwise moments (cat and person pushing down): 30 &times; 0.80 + W &times; 1.4.") +
           p("Anticlockwise moment (force meter pulling up): 288 &times; 3.0 = 864 N m.") +
           p("864 = 24 + 1.4W, so 1.4W = 840 and W = <strong>600 N</strong>.") +
           p("Check: 24 + 600 &times; 1.4 = 24 + 840 = 864 N m.", "color:#4A5568;")) +
    worked(6, p("A crane arm 50 m long is pivoted 5.0 m from one end. A counterweight hangs at that end. A load of 6000 N hangs at the far end, and the arm itself weighs 2000 N, acting at its middle. Calculate the counterweight needed to balance the arm."),
           p("Distances from the pivot: load 45 m; arm&rsquo;s weight 25 &minus; 5.0 = 20 m (same side as the load); counterweight 5.0 m on the other side.") +
           p("Moments on the load side = 6000 &times; 45 + 2000 &times; 20 = 270 000 + 40 000 = 310 000 N m.") +
           p("Counterweight &times; 5.0 = 310 000, so counterweight = <strong>62 000 N</strong>.") +
           p("Check: the counterweight is very close to the pivot, so it must be much heavier than the load.", "color:#4A5568;")) +
    h3("Experiment: showing there is no resultant moment in equilibrium") +
    ul(["Balance a metre rule on a pivot (a knife-edge or a nail through a hole) at its centre, so that the rule&rsquo;s own weight has no moment.",
        "Hang known weights at different positions on both sides, using loops of thread, and move them until the rule balances horizontally.",
        "Record each weight and its distance from the pivot (read at the thread).",
        "Calculate the total clockwise moment and the total anticlockwise moment. Within experimental error they are equal, so the resultant moment is zero.",
        "Repeat with different weights and positions, including more than one weight on each side."]) +
    note("Take care", "In the experiment, measure every distance from the <strong>pivot</strong>, not from the end of the rule. A weight at the 20 cm mark is 30 cm from a pivot at 50 cm."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A beam balances when the weights on each side are equal.&rdquo;",
     "A beam balances when the <strong>moments</strong> are equal. A small weight far from the pivot can balance a large weight close to it, as on a seesaw."),
    ("&ldquo;Any distance between the force and the pivot can be used in the moment equation.&rdquo;",
     "Only the <strong>perpendicular</strong> distance from the pivot to the line of action of the force counts. A force acting along a line through the pivot has no moment.")])

apps = applications([
    ("Tools", "Spanners, crowbars and bottle openers have long handles, so a small force at a large distance gives a large moment."),
    ("Cranes", "Tower cranes carry a heavy concrete counterweight on the short arm so that the moments balance when they lift loads on the long arm."),
    ("Seesaws", "A heavier child sits closer to the pivot so that both children&rsquo;s moments are equal and the seesaw balances."),
    ("The human body", "Your forearm is a lever pivoted at the elbow: the biceps pulls close to the pivot, so it must exert a much larger force than the weight held in your hand.")])

summ = summary([
    "The moment of a force is a measure of its turning effect (doors, spanners, taps, seesaws, wheelbarrows).",
    "<strong>moment = force &times; perpendicular distance from the pivot</strong>; unit N m.",
    "Principle of moments: for a balanced object, total clockwise moment = total anticlockwise moment.",
    "An object is in equilibrium when there is no resultant force and no resultant moment.",
    "<strong>(S)</strong> With several forces on each side, add the clockwise moments and the anticlockwise moments separately, then equate them.",
    "<strong>(S)</strong> Balancing a metre rule with weights on both sides shows that the resultant moment on an object in equilibrium is zero."])

prac = practice([
    (p("(a) State what is meant by the moment of a force. &nbsp;(b) Give two everyday examples of the turning effect of a force."),
     "(a) The turning effect of a force: force &times; perpendicular distance from the pivot. &nbsp;(b) Any two, e.g. opening a door, using a spanner, turning a tap, a seesaw, a wheelbarrow."),
    (p("A force of 25 N is applied at the end of a spanner, at right angles to it, 30 cm from the centre of a nut.") +
     p("(a) Calculate the moment of the force about the nut. &nbsp;(b) Explain why a longer spanner makes a stiff nut easier to turn."),
     "(a) 25 &times; 0.30 = 7.5 N m &nbsp;(b) The perpendicular distance is larger, so the same moment is produced by a smaller force (or the same force gives a larger moment)."),
    (p("A child of weight 400 N sits 1.5 m from the pivot of a seesaw. A second child of weight 600 N sits on the other side so that the seesaw balances. The seesaw is light (its weight can be ignored) and is pivoted at its centre.") +
     p("(a) Calculate the distance of the second child from the pivot. &nbsp;(b) State the upward force exerted by the pivot. &nbsp;(c) State the two conditions for the seesaw to be in equilibrium."),
     "(a) 400 &times; 1.5 = 600 &times; d, d = 1.0 m &nbsp;(b) 400 + 600 = 1000 N &nbsp;(c) No resultant force and no resultant moment."),
    (p("A uniform metre rule is pivoted at its 50 cm mark. A 4.0 N weight hangs at the 10 cm mark and a 2.0 N weight at the 30 cm mark.") +
     p("Calculate the weight that must hang at the 90 cm mark to balance the rule."),
     "Anticlockwise = 4.0 &times; 0.40 + 2.0 &times; 0.20 = 2.0 N m; W &times; 0.40 = 2.0, W = 5.0 N"),
    (p("A light plank is pivoted at its centre. Two boxes are placed to the left of the pivot: 300 N at 0.80 m and 200 N at 0.60 m.") +
     p("(a) Calculate how far to the right of the pivot a person of weight 450 N must stand to balance the plank. &nbsp;(b) Describe an experiment, using a metre rule, a pivot and some weights, to show that there is no resultant moment on an object in equilibrium."),
     "(a) 300 &times; 0.80 + 200 &times; 0.60 = 360 N m; 450 &times; d = 360, d = 0.80 m &nbsp;(b) Balance the rule at its centre on a pivot; hang weights on both sides and adjust their positions until the rule is horizontal; record each weight and its distance from the pivot; calculate the total clockwise and anticlockwise moments and show they are equal; repeat for other arrangements.")])

book = bookrefs([dict(section="Topic 1.5 <em>Forces</em>, 1.5.2 Turning effect of forces: moments, the principle of moments and equilibrium", pages="33&ndash;54")])
res = resources(book, "1.5.2", "15")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 7: Centre of Gravity",
                     "You will find the centre of gravity of a lamina by experiment and see how its position affects stability.")]
HTML = lesson(N, "Turning Effect of Forces", "Topic 1: Motion, Forces and Energy &middot; Lesson 6", parts)
