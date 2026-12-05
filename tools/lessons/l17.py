import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 17
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 17.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="2.2.1", name="Thermal expansion of solids, liquids and gases", page="20",
    core=[("Describe, qualitatively, the thermal expansion of solids, liquids and gases at constant pressure", ""),
          ("Describe some of the everyday applications and consequences of thermal expansion", "")],
    ext=[("Explain, in terms of the motion and arrangement of particles, the relative order of magnitudes of the expansion of solids, liquids and gases as their temperatures rise", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 14 to 16 you need:") +
    ul(["the arrangement and motion of particles in solids, liquids and gases",
        "that the particles move faster (or vibrate more) when the temperature rises",
        "that a gas in a sealed container exerts a pressure because its particles collide with the walls"]))

intro = card(h2("Introduction") +
    p("On a hot afternoon, long steel railway lines can bend sideways and a road bridge can grow by several centimetres. Overhead power cables sag lower in summer than in winter. All of these are caused by <strong>thermal expansion</strong>: almost every material gets slightly bigger when it is heated and smaller (it <strong>contracts</strong>) when it cools.") +
    p("The effect is small, but the forces involved are very large. A heated bar that is stopped from expanding, or a hot bar that is stopped from contracting as it cools, can snap a thick iron pin. Engineers must allow for expansion in every bridge, railway, pipeline and building.") +
    p("In this lesson you will describe the expansion of solids, liquids and gases, explain it with the particle model, compare how much each state expands, and look at everyday uses and problems of expansion."))

s1 = card(h2("1. Expansion of Solids, Liquids and Gases") +
    p("When a material is heated, its particles gain kinetic energy and move faster:") +
    ul(["In a <strong>solid</strong> the particles stay in their fixed positions but <strong>vibrate more</strong>. They push each other slightly further apart, so the solid gets slightly longer, wider and thicker (Figure 17.1).",
        "In a <strong>liquid</strong> the particles move faster and more freely, so on average they are further apart and the liquid takes up more volume.",
        "In a <strong>gas</strong> the particles move faster. If the <strong>pressure is kept constant</strong> the gas expands a great deal. If the gas is sealed in a rigid container it cannot expand, so its <strong>pressure rises</strong> instead."]) +
    fig("fig17-1-particles-in-a-solid.png", 1, "When a solid is heated its particles vibrate more and push each other slightly further apart, so the solid expands.",
        "Two grids of 25 blue particles. The cold solid on the left has particles close together inside a dashed outline. An arrow labelled heat points to the hot solid on the right, where the particles are slightly further apart, each surrounded by a dashed orange circle showing larger vibrations, and the dashed outline is bigger.", 640) +
    p("You can see the expansion of a liquid by heating a flask filled with coloured water with a narrow glass tube in its stopper: the liquid rises up the tube. This is how a liquid-in-glass thermometer works. A flask of air with its tube dipped into water shows the expansion of a gas: warming the flask with your hands is enough to push bubbles of air out of the tube.") +
    note("Take care", "The <strong>particles themselves do not get bigger</strong> when a material expands. The number of particles and their size stay the same; it is the <strong>spacing</strong> between them that increases. This is why the mass does not change but the density decreases slightly.") +
    worked(1, p("A brass ball just passes through a metal ring at room temperature. The ball is heated strongly. (a) State what happens when the ball is placed on the ring. (b) Explain this in terms of particles. (c) State what happens to the mass and the density of the ball."),
           p("(a) The ball <strong>no longer passes through the ring</strong>: it has expanded.") +
           p("(b) Heating makes the particles of brass vibrate more, so they push each other further apart and the ball takes up a larger volume.") +
           p("(c) The <strong>mass stays the same</strong> (same particles); the volume increases, so the <strong>density decreases</strong> (&rho; = m/V).") +
           p("Check: when the ball cools, it contracts and passes through the ring again.", "color:#4A5568;")))

s2 = card(h2("2. Comparing Solids, Liquids and Gases (Supplement)") +
    p("For the same rise in temperature, the three states of matter expand by very different amounts. Figure 17.2 compares the percentage increase in volume of a solid, two liquids and a gas for a temperature rise of 50 &deg;C.") +
    fig("fig17-2-relative-expansion.png", 2, "Percentage increase in volume for a temperature rise of 50 &deg;C: a solid expands least, liquids more, and a gas at constant pressure by far the most.",
        "Bar chart of increase in volume in percent for a 50 degree Celsius rise. Steel 0.18 percent, a barely visible bar; mercury 0.91 percent; ethanol 5.5 percent; air at constant pressure 17 percent.", 640) +
    p("The order <strong>solid &lt; liquid &lt; gas</strong> is explained by the arrangement and motion of the particles:") +
    table(["State", "Particles", "Expansion when heated"], [
        ["Solid", "Very close together in fixed positions; strong forces hold each particle in place, so it can only vibrate.", "<strong>Smallest</strong>: the strong forces allow the particles to move only slightly further apart."],
        ["Liquid", "Close together but able to move past each other; the forces between them are weaker than in a solid.", "<strong>Larger</strong> (typically ten or more times a solid): the particles move more freely and spread out more easily."],
        ["Gas", "Far apart, moving randomly at high speed; the forces between them are almost zero.", "<strong>Largest</strong> (hundreds of times a solid) at constant pressure: nothing holds the particles together, so faster particles spread out a lot."]]) +
    worked(2, p("Explain why a gas at constant pressure expands much more than a solid for the same temperature rise."),
           p("In a solid the particles are held in fixed positions by <strong>strong forces</strong>; when heated they only vibrate more, so they move apart very slightly.") +
           p("In a gas the forces between the particles are <strong>negligible</strong> and the particles are far apart; when heated they move faster and, at constant pressure, spread out into a <strong>much larger volume</strong>.") +
           p("Check: a full answer mentions both the arrangement (spacing) and the motion (forces, freedom to move).", "color:#4A5568;")) +
    note("Take care", "The comparison for a gas only holds &ldquo;at constant pressure&rdquo;. A gas sealed in a rigid container cannot expand at all: heating it raises its pressure instead (you met this in Lesson 16).") )

s3 = card(h2("3. Applications and Consequences of Thermal Expansion") +
    p("The forces produced when a solid expands or contracts are very large, so structures must be designed to allow it:") +
    ul(["<strong>Railway lines</strong> used to be laid with small gaps between lengths of rail. Modern continuous rails are fixed firmly to heavy sleepers and stretched when laid, so they cannot buckle on hot days.",
        "<strong>Bridges</strong> have expansion gaps (expansion joints) at their ends, and one end often rests on rollers, so the deck can expand on hot days without cracking (Figure 17.3a).",
        "<strong>Overhead power cables</strong> are hung slack, so that they do not snap when they contract on cold nights. They sag more in summer.",
        "<strong>Concrete roads and pavements</strong> are laid in sections with gaps filled with a soft material such as tar.",
        "<strong>Bottles and cans</strong> of liquid are not filled to the top, leaving space for the liquid to expand on a hot day.",
        "A <strong>stuck metal lid</strong> on a glass jar can be loosened by running it under hot water: the metal expands more than the glass."]) +
    p("Expansion is also useful:") +
    ul(["<strong>Liquid-in-glass thermometers</strong>: the liquid (alcohol or mercury) in the bulb expands and moves up a narrow tube as the temperature rises.",
        "<strong>Bimetallic strips</strong>: two different metals, such as brass and invar, are joined together. When heated, the brass expands more, so the strip bends (Figure 17.3b). This is used in thermostats (for example in irons and ovens) and fire alarms to switch circuits on or off at a set temperature.",
        "<strong>Shrink fitting</strong>: a metal tyre or ring is heated so that it expands and slides over a wheel; as it cools it contracts and grips very tightly. Hot rivets are used in the same way to hold metal plates together."]) +
    fig("fig17-3-gap-and-bimetallic-strip.png", 3, "(a) An expansion gap between the road and the end of a bridge deck. (b) A bimetallic strip is straight when cold and bends when hot, because brass expands more than invar.",
        "Panel a: the end of a bridge deck resting on a pier, separated from the road on the bank by a small gap labelled gap; a red arrow shows the deck expands towards the road. Panel b: a brass and invar strip clamped at one end; cold, it is straight; hot, it curves downwards with brass on the outside of the curve.", 680) +
    worked(3, p("A length of steel rail is 25 m long. Steel expands by 0.012 mm for each metre of length for each 1 &deg;C rise in temperature. Calculate the increase in length of the rail when its temperature rises from 10 &deg;C to 50 &deg;C."),
           p("Temperature rise = 50 &minus; 10 = 40 &deg;C.") +
           p("Increase in length = 0.012 mm &times; 25 m &times; 40 &deg;C = <strong>12 mm</strong>.") +
           p("Check: a 300 m steel bridge heated by 50 &deg;C would grow by 0.012 &times; 300 &times; 50 = 180 mm, which is why bridges need expansion joints.", "color:#4A5568;")) +
    note("Take care", "You are not expected to recall an equation for expansion. In questions like Worked Example 3 the expansion per metre per degree is given, and you simply multiply by the length and the temperature rise."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;When a solid is heated the particles themselves get bigger.&rdquo;",
     "The particles stay the same size. They <strong>vibrate more</strong> and push each other <strong>further apart</strong>, so the spacing increases and the material takes up more volume."),
    ("&ldquo;Heating an object increases its mass because it gets bigger.&rdquo;",
     "The number of particles does not change, so the <strong>mass stays the same</strong>. Only the volume increases, so the <strong>density decreases</strong>.")])

apps = applications([
    ("Thermostats", "Bimetallic strips bend as they warm and break a circuit at a set temperature, controlling irons, ovens, kettles and room heaters."),
    ("Bridges and roads", "Expansion joints and rollers let bridge decks grow and shrink by many centimetres between hot and cold seasons without cracking."),
    ("Power lines", "Engineers calculate how far cables will sag on the hottest day so that they stay a safe height above the ground."),
    ("Thermometers", "In a liquid-in-glass thermometer, the expansion of alcohol or mercury moves a thread of liquid along a scale.")])

summ = summary([
    "Solids, liquids and gases expand when heated and contract when cooled.",
    "Expansion happens because the particles move faster (vibrate more), so they move further apart; the particles do not get bigger.",
    "A gas expands at constant pressure; a gas in a sealed rigid container cannot expand, so its pressure rises instead.",
    "For the same temperature rise, solids expand least, liquids more, and gases at constant pressure by far the most, because the forces between particles are strongest in solids and almost zero in gases (Supplement).",
    "Expansion causes problems (buckled rails, cracked bridges, sagging cables) and has uses (thermometers, bimetallic thermostats, shrink fitting)."])

prac = practice([
    (p("State what happens to (a) the volume (b) the mass (c) the density of a liquid when it is heated."),
     "(a) The volume increases. &nbsp;(b) The mass stays the same. &nbsp;(c) The density decreases."),
    (p("Describe, in terms of particles, what happens when a metal rod is heated and expands."),
     "The particles stay in their fixed positions but vibrate more (with larger amplitude), so they push each other slightly further apart; the spacing between particles increases, so the rod gets longer. The particles do not get bigger."),
    (p("Overhead electricity cables are hung so that they sag between the pylons.") +
     p("(a) Explain why the cables are not pulled tight. &nbsp;(b) Suggest how the sag changes between a winter night and a summer afternoon."),
     "(a) If pulled tight, the cables would contract on cold days and could snap (or pull the pylons together). &nbsp;(b) The sag is greater on the summer afternoon, because the cables are hotter and have expanded."),
    (p("Explain, in terms of the arrangement and motion of the particles, why a liquid expands more than a solid for the same rise in temperature."),
     "In a solid the particles are held in fixed positions by strong forces and can only vibrate, so they move apart only slightly. In a liquid the forces are weaker and the particles can move past each other, so when they move faster they spread out more."),
    (p("An aluminium power cable between two pylons is 200 m long. Aluminium expands by 0.023 mm for each metre of length for each 1 &deg;C rise in temperature.") +
     p("(a) Calculate the increase in length of the cable when its temperature rises by 30 &deg;C. &nbsp;(b) A bimetallic strip is made from aluminium and steel. Steel expands by 0.012 mm per metre per &deg;C. State and explain which metal is on the outside of the curve when the strip is heated."),
     "(a) 0.023 &times; 200 &times; 30 = 138 mm &asymp; 140 mm (0.14 m) &nbsp;(b) Aluminium: it expands more than steel for the same temperature rise, so it becomes longer and is on the outside of the curve.")])

book = bookrefs([dict(section="Topic 2.2 <em>Thermal properties and temperature</em>, 2.2.1 Thermal expansion of solids, liquids and gases", pages="100&ndash;114")])
res = resources(book, "2.2.1", "20")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 18: Specific Heat Capacity",
                     "You will link a rise in temperature to an increase in internal energy, use c = &Delta;E/(m&Delta;&theta;), and describe experiments to measure the specific heat capacity of a solid and a liquid.")]
HTML = lesson(N, "Thermal Expansion of Solids, Liquids and Gases", "Topic 2: Thermal Physics &middot; Lesson 17", parts)
