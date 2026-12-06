import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 50
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 50.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.2.2", name="The three types of nuclear emission", page="36",
    core=[("Describe the emission of radiation from a nucleus as spontaneous and random in direction", ""),
          ("Identify alpha (&alpha;), beta (&beta;) and gamma (&gamma;) emissions from the nucleus by recalling:<br>(a) their nature<br>(b) their relative ionising effects<br>(c) their relative penetrating abilities<br>(&beta;<sup>+</sup> are not included, &beta;-particles will be taken to refer to &beta;<sup>&ndash;</sup>)", "")],
    ext=[("Describe the deflection of &alpha;-particles, &beta;-particles and &gamma;-radiation in electric fields and magnetic fields", ""),
         ("Explain their relative ionising effects with reference to:<br>(a) kinetic energy<br>(b) electric charge", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 29, 32, 44, 47 and 49 you need:") +
    ul(["gamma rays are part of the electromagnetic spectrum",
        "the structure of the atom, and how atoms are ionised by losing electrons",
        "how a GM tube and counter measure count rate",
        "like charges repel and unlike charges attract; (Supplement) the left-hand rule for moving charges in a magnetic field"]))

intro = card(h2("Introduction") +
    p("In 1899 Ernest Rutherford found that the radiation from uranium was of two kinds: one was stopped by a thin sheet of paper, the other went through. He named them after the first two letters of the Greek alphabet, alpha and beta. A third, even more penetrating kind was found the next year and called gamma.") +
    p("These three emissions behave very differently. Some can be stopped by your skin; others pass through walls. Their differences decide how each one is used, and how we protect ourselves from it.") +
    p("In this lesson you will describe what alpha, beta and gamma radiation are, and compare how strongly they ionise and how far they penetrate. Extended candidates will also explain their ionising effects and how they are deflected by electric and magnetic fields."))

s1 = card(h2("1. Spontaneous and Random Emission") +
    p("Some nuclei are <strong>unstable</strong>. An unstable nucleus becomes more stable by emitting radiation from the nucleus: an alpha particle, a beta particle or gamma radiation.") +
    ul(["The emission is <strong>spontaneous</strong>: it happens by itself and cannot be started, stopped or speeded up by changing the temperature, pressure or chemical conditions.",
        "The emission is <strong>random</strong>: it is impossible to predict when a particular nucleus will emit, and the radiation is emitted in a <strong>random direction</strong>."]) +
    p("This is why the count from a source (and from background radiation) varies from one minute to the next, as you saw in Lesson 49.") +
    note("Take care", "&lsquo;Random&rsquo; does not mean unpredictable for a large sample: the <strong>average</strong> rate of emission from many nuclei is predictable, even though each single emission is not."))

s2 = card(h2("2. Alpha, Beta and Gamma: Nature, Ionising Effect and Penetration") +
    fig("fig50-1-alpha-beta-gamma.png", 1, "The nature of the three emissions: an alpha particle is two protons and two neutrons; a beta particle is a fast electron; gamma radiation is an electromagnetic wave.",
        "Three panels. Alpha particle: a cluster of 2 red protons and 2 grey neutrons, a helium nucleus, charge +2, mass 4. Beta particle: a single blue electron, charge minus 1, mass about 1/2000. Gamma ray: a purple wavy line, electromagnetic radiation of very short wavelength, no charge, no mass.", 720) +
    p("All three are <strong>ionising</strong>: as they pass through matter they knock electrons out of atoms, producing ions. Each ionisation takes energy from the radiation, so the more strongly a radiation ionises, the faster it loses its energy and the <strong>less penetrating</strong> it is.") +
    table(["Emission", "Nature", "Relative charge", "Relative mass", "Ionising effect", "Penetrating ability (stopped by)"], [
        ["alpha (&alpha;)", "2 protons + 2 neutrons (a helium nucleus)", "+2", "4", "strong", "low: a sheet of paper, skin or a few cm of air"],
        ["beta (&beta;)", "a fast electron emitted from the nucleus", "&minus;1", "about 1/2000", "moderate", "moderate: a few mm of aluminium"],
        ["gamma (&gamma;)", "electromagnetic radiation", "0", "0", "weak", "high: only reduced by several cm of lead or thick concrete"]]) +
    fig("fig50-2-penetration.png", 2, "Penetrating abilities: alpha is stopped by paper, beta by a few millimetres of aluminium, and gamma is only reduced by thick lead or concrete.",
        "Three sources labelled alpha, beta and gamma on the left. The red alpha arrow stops at a sheet of paper; the blue beta arrow passes the paper and stops at a few millimetres of aluminium; the purple gamma line passes both and is reduced, not fully stopped, by several centimetres of lead.", 720) +
    worked(1, p("A source is placed in front of a GM tube. With no absorber the corrected count rate is 400 counts/minute. With a sheet of paper in between it is still 400 counts/minute; with 5 mm of aluminium it falls to 0. Which emission does the source give out? Explain."),
           p("Paper does not reduce the count, so there is <strong>no alpha</strong>.") +
           p("5 mm of aluminium stops all of it, so there is <strong>no gamma</strong> (gamma would pass through aluminium).") +
           p("So the source emits <strong>beta particles only</strong>.") +
           p("Check: beta passes through paper and is stopped by a few mm of aluminium.", "color:#4A5568;")) +
    note("Take care", "Strongly ionising means <strong>weakly</strong> penetrating, and the other way round: alpha ionises most and penetrates least; gamma ionises least and penetrates most."))

s3 = card(h2("3. Explaining Ionising Effects (Supplement)") +
    p("How strongly a radiation ionises depends on its <strong>electric charge</strong> and its <strong>kinetic energy</strong>:") +
    ul(["<strong>Alpha</strong> particles have the largest charge (+2), so they exert large forces on the electrons of atoms they pass. They are heavy and move relatively slowly, so they spend longer near each atom, and they carry a large kinetic energy. They cause a great many ionisations in a short distance, so they are <strong>strongly ionising</strong> and soon lose all their energy.",
        "<strong>Beta</strong> particles have a smaller charge (&minus;1) and move very fast, spending less time near each atom, so they cause fewer ionisations per centimetre: <strong>moderately ionising</strong>.",
        "<strong>Gamma</strong> rays have <strong>no charge</strong>, so they rarely interact with the atoms they pass through: <strong>weakly ionising</strong>, though each gamma ray carries a lot of energy."]) +
    note("Take care", "Link ionising effect to <strong>both</strong> charge and kinetic energy in your answer, as the syllabus asks."))

s4 = card(h2("4. Deflection in Electric and Magnetic Fields (Supplement)") +
    p("Alpha and beta particles are charged, so they are deflected by electric and magnetic fields; gamma radiation is uncharged and is <strong>not deflected</strong>.") +
    ul(["In an <strong>electric field</strong>, positive alpha particles are attracted towards the negative plate and negative beta particles towards the positive plate.",
        "In a <strong>magnetic field</strong>, the force is at right angles to both the field and the motion (Fleming&rsquo;s left-hand rule). Alpha particles act like a current in their direction of motion; beta particles, being negative, act like a current in the opposite direction, so they are deflected the opposite way.",
        "Beta particles are deflected <strong>much more</strong> than alpha particles, because their mass is so much smaller compared with their charge."]) +
    fig("fig50-3-deflection.png", 3, "(a) In an electric field alpha bends towards the negative plate and beta, more sharply, towards the positive plate. (b) In a magnetic field into the page alpha curves upwards slightly and beta curves sharply downwards. Gamma goes straight on in both.",
        "Left: a source between a positive plate on top and a negative plate below; the red alpha track curves gently down, the blue beta track curves sharply up, the purple gamma track is straight. Right: the same source in a magnetic field shown by crosses; alpha curves gently up, beta curves sharply down, gamma is straight.", 760) +
    worked(2, p("A beam of alpha particles moves to the right through a magnetic field directed into the page. Use the left-hand rule to find the direction of the force on the alpha particles, and say how the force on beta particles moving the same way would differ."),
           p("Alpha particles are positive, so the current is to the right. First finger (field) into the page, second finger (current) to the right: the thumb points <strong>up the page</strong>, so the alpha particles are deflected upwards.") +
           p("Beta particles are negative, so the current is to the left: the force is <strong>down the page</strong>, and the deflection is much larger because beta particles are so light.") +
           p("Check: this matches Figure 50.3(b).", "color:#4A5568;")) +
    note("Take care", "For a <strong>negative</strong> particle, point the current finger <strong>opposite</strong> to the direction of motion."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Gamma rays are the most dangerous in every situation because they are the most penetrating.&rdquo;",
     "Outside the body gamma is the hardest to shield, but <strong>inside</strong> the body alpha is the most harmful, because it is the most strongly ionising."),
    ("&ldquo;A beta particle is an electron from the atom&rsquo;s outer shell.&rdquo;",
     "A beta particle is a fast electron emitted from the <strong>nucleus</strong>, not one of the orbiting electrons.")])

apps = applications([
    ("Smoke alarms", "A tiny alpha source ionises the air in the alarm; smoke absorbs the alpha particles and triggers the alarm."),
    ("Paper and foil mills", "Beta sources and detectors measure the thickness of paper, plastic film and metal foil as it is made."),
    ("Medical treatment", "Beams of gamma rays from many directions are aimed at a tumour to destroy cancer cells."),
    ("Sterilising", "Gamma radiation passes through sealed packs to kill bacteria on syringes, gloves and surgical instruments.")])

summ = summary([
    "Radioactive emission is spontaneous and random in direction.",
    "Alpha: 2 protons + 2 neutrons (helium nucleus), charge +2; strongly ionising, stopped by paper.",
    "Beta: a fast electron from the nucleus, charge &minus;1; moderately ionising, stopped by a few mm of aluminium.",
    "Gamma: electromagnetic radiation, no charge; weakly ionising, only reduced by thick lead or concrete.",
    "Supplement: alpha ionises strongly because of its large charge and kinetic energy; alpha and beta are deflected in opposite directions by electric and magnetic fields (beta much more), gamma is not deflected."])

prac = practice([
    (p("Describe the nature of (a) an alpha particle (b) a beta particle (c) gamma radiation."),
     "(a) Two protons and two neutrons (a helium nucleus). &nbsp;(b) A fast-moving electron emitted from the nucleus. &nbsp;(c) Electromagnetic radiation (of very short wavelength)."),
    (p("Put alpha, beta and gamma in order of (a) ionising effect, strongest first (b) penetrating ability, most penetrating first."),
     "(a) alpha, beta, gamma. &nbsp;(b) gamma, beta, alpha."),
    (p("Explain what is meant by saying that radioactive emission is spontaneous and random."),
     "Spontaneous: it happens by itself and is not affected by temperature, pressure or chemical conditions. Random: it is impossible to predict when a particular nucleus will emit, and the radiation goes off in a random direction."),
    (p("A source gives a corrected count rate of 500 counts/minute. A sheet of paper reduces it to 300 counts/minute, and 5 mm of aluminium reduces it further to 0. State which emissions the source gives out and explain."),
     "Alpha and beta. Paper stopped some of the radiation, so alpha is present; the rest passed through paper but was stopped by aluminium, so it is beta; nothing passed through aluminium, so there is no gamma."),
    (p("(Supplement) (a) Explain why alpha particles are more strongly ionising than gamma rays. &nbsp;(b) Alpha, beta and gamma radiation pass between two charged plates. Describe what happens to each."),
     "(a) Alpha particles have a large charge (+2) and a large kinetic energy, and being heavy and slow they interact strongly with the electrons of atoms they pass; gamma rays have no charge, so they rarely interact. &nbsp;(b) Alpha is deflected slightly towards the negative plate; beta is deflected strongly towards the positive plate; gamma is not deflected.")])

book = bookrefs([dict(section="Topic 5.2 <em>Radioactivity</em>, 5.2.2 The three types of nuclear emission: nature, ionising and penetrating abilities, deflection in fields", pages="260&ndash;275")])
res = resources(book, "5.2.2", "36")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 51: Radioactive Decay",
                     "You will see how alpha and beta decay change a nucleus into a different element, and (Extended) write decay equations in nuclide notation.")]
HTML = lesson(N, "The Three Types of Nuclear Emission", "Topic 5: Nuclear Physics &middot; Lesson 50", parts)
