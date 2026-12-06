import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 53
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 53.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.2.5", name="Safety precautions", page="38",
    core=[("State the effects of ionising nuclear radiations on living things, including cell death, mutations and cancer", ""),
          ("Describe how radioactive materials are moved, used and stored in a safe way", "")],
    ext=[("Explain safety precautions for all ionising radiation in terms of reducing exposure time, increasing distance between source and living tissue and using shielding to absorb radiation", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 49, 50 and 52 you need:") +
    ul(["background radiation and how ionising radiation is detected",
        "the ionising and penetrating abilities of alpha, beta and gamma radiation",
        "half-life"]))

intro = card(h2("Introduction") +
    p("Marie Curie, who shared two Nobel Prizes for her work on radioactivity, carried tubes of radium in her pockets and kept them in her desk drawer. Nobody then knew the danger. She died in 1934 of a blood disease almost certainly caused by her long exposure, and her notebooks are still so radioactive that they are kept in lead-lined boxes.") +
    p("Today radioactive sources are used safely every day in hospitals, factories, laboratories and power stations, because we understand how radiation damages living things and how to protect against it.") +
    p("In this lesson you will learn the effects of ionising radiation on living things and how radioactive materials are moved, used and stored safely. Extended candidates will also explain the three main precautions: less time, more distance and shielding."))

s1 = card(h2("1. Effects of Ionising Radiation on Living Things") +
    p("Ionising radiation knocks electrons out of atoms and molecules in living cells. This can damage molecules in the cell, including its DNA, which carries the cell&rsquo;s genetic instructions. The effects include:") +
    ul(["<strong>Cell death</strong>: a large dose kills cells. Very large doses kill so many cells that they cause radiation burns, radiation sickness and even death.",
        "<strong>Mutations</strong>: damaged DNA may be copied wrongly when the cell divides, changing the genetic instructions. Mutations in sex cells can be passed on to children.",
        "<strong>Cancer</strong>: a mutated cell may start to divide out of control, forming a tumour."]) +
    p("The danger depends on the type of radiation and on whether the source is <strong>outside</strong> or <strong>inside</strong> the body:") +
    table(["Radiation", "Source outside the body", "Source inside the body (breathed in or swallowed)"], [
        ["alpha", "least dangerous: stopped by the outer layer of dead skin", "most dangerous: strongly ionising, it damages nearby cells heavily"],
        ["beta", "dangerous: can pass into the skin and eyes", "dangerous"],
        ["gamma", "dangerous: passes deep into the body and its organs", "less dangerous than alpha: most passes out of the body"]]) +
    worked(1, p("Radon gas emits alpha particles. Explain why radon is a health hazard even though alpha particles cannot pass through skin."),
           p("Radon is a gas, so it is <strong>breathed in</strong>. Inside the lungs the source is right next to living cells.") +
           p("Alpha particles are <strong>strongly ionising</strong>, so they cause a great deal of damage to the lung cells close by, which can lead to mutations and lung cancer.") +
           p("Check: outside the body the same alpha particles would be stopped by dead skin cells.", "color:#4A5568;")) +
    note("Take care", "&lsquo;Alpha is not dangerous because paper stops it&rsquo; is only true for a source <strong>outside</strong> the body."))

s2 = card(h2("2. Moving, Using and Storing Radioactive Materials Safely") +
    p("Anyone working with radioactive materials follows strict rules:") +
    ul(["<strong>Moving and using</strong>: sources are handled with <strong>long-handled tongs</strong> (or remote-controlled robotic arms for strong sources), held at arm&rsquo;s length and never pointed at anyone. Users wear gloves and protective clothing, and often a lead apron, and they never eat, drink or touch their face while working.",
        "<strong>Time</strong>: sources are taken out of storage only when needed and returned as soon as possible.",
        "<strong>Storing</strong>: sources are kept in <strong>lead-lined boxes</strong>, in a locked store, labelled with the <strong>radiation hazard symbol</strong>. Strong gamma sources and waste need thick lead or concrete; used nuclear fuel is stored under deep water and behind thick concrete walls.",
        "<strong>Monitoring</strong>: workers wear a <strong>dosimeter</strong> (film badge or electronic badge) that records their total dose, so it can be kept below safe limits."]) +
    fig("fig53-1-handling-storage.png", 1, "A source is moved with long-handled tongs, held at arm&rsquo;s length, and stored in a labelled, lead-lined box.",
        "Left: a gloved hand with long tongs holding a small source at the far end, with dashed red lines showing radiation pointing away. Right: a lead-lined box containing the source, with a yellow and black radiation hazard symbol above it. Caption: short handling time, large distance, shielding when stored.", 720) +
    note("Take care", "A store for alpha or beta sources needs only thin shielding, but protective clothing is still worn because a source that gets <strong>into</strong> the body is very dangerous."))

s3 = card(h2("3. Time, Distance and Shielding (Supplement)") +
    p("All safety precautions for ionising radiation come down to three ideas:") +
    ul(["<strong>Reducing exposure time</strong>: the number of particles or rays that reach the body is proportional to the time spent near the source. Halving the time halves the dose.",
        "<strong>Increasing the distance</strong> between the source and living tissue: radiation spreads out as it travels, so less reaches each square centimetre further away. Alpha and beta are also absorbed by the air. Tongs, robotic arms and staying out of the room during a treatment all use distance.",
        "<strong>Using shielding</strong> to absorb the radiation: paper or the box walls for alpha, a few millimetres of aluminium or plastic for beta, and thick lead or concrete for gamma. Lead aprons, lead-lined boxes and concrete walls are all shielding."]) +
    fig("fig53-2-distance.png", 2, "The count rate from a small gamma source falls rapidly with distance: doubling the distance from 10 cm to 20 cm cuts it from 1600 to 400 counts/minute.",
        "Graph of count rate in counts per minute against distance in centimetres. The curve falls steeply: 1600 at 10 centimetres, 400 at 20 centimetres and 100 at 40 centimetres.", 720) +
    worked(2, p("A hospital radiographer takes X-ray images of many patients each day. Explain three precautions she takes, using the ideas of time, distance and shielding."),
           p("<strong>Time</strong>: the X-ray machine is switched on only for the short moment of each exposure, so her total exposure time is small.") +
           p("<strong>Distance</strong>: she stands well away from the patient and the machine when it is switched on, so much less radiation reaches her.") +
           p("<strong>Shielding</strong>: she stands behind a lead-lined screen (or wears a lead apron), which absorbs the radiation. She also wears a dosimeter badge to check her dose.") +
           p("Check: each precaution is linked to one idea.", "color:#4A5568;")) +
    note("Take care", "In explanations, say <strong>how</strong> each precaution reduces the dose: less time means fewer emissions reach you; more distance means the radiation is more spread out (and absorbed by air); shielding absorbs it."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Any exposure to radiation makes you radioactive.&rdquo;",
     "Being irradiated by alpha, beta or gamma radiation does not make a person or object radioactive. <strong>Contamination</strong> (radioactive material getting on or into you) is different and must be avoided."),
    ("&ldquo;Radiation is only dangerous at very high doses, so small doses do not matter.&rdquo;",
     "Any dose carries some risk of mutations and cancer; the risk increases with the dose, which is why doses are kept <strong>as low as possible</strong>.")])

apps = applications([
    ("Dosimeters", "Hospital staff, nuclear workers and some researchers wear badges that record their radiation dose each month."),
    ("Airline crews", "Pilots and cabin crew receive extra cosmic radiation at high altitude, so their flying hours and doses are monitored."),
    ("Nuclear waste", "Spent fuel is cooled under deep water, then sealed in steel and concrete containers or stored deep underground."),
    ("Radiotherapy rooms", "Treatment rooms have thick concrete walls and the staff operate the machine from outside while it is on.")])

summ = summary([
    "Ionising radiation damages living cells, causing cell death, mutations and cancer.",
    "Alpha is most dangerous inside the body; beta and gamma are dangerous from outside too.",
    "Sources are handled with tongs at arm&rsquo;s length, for as short a time as possible, and stored in labelled, lead-lined boxes in a locked store; workers wear dosimeters.",
    "Supplement: precautions reduce exposure time, increase the distance between the source and living tissue, and use shielding to absorb the radiation."])

terms = key_terms(5, [
    ["Nucleus", "The tiny, positively charged centre of an atom, containing protons and neutrons and nearly all the mass."],
    ["Ion", "An atom that has lost electrons (positive ion) or gained electrons (negative ion)."],
    ["Proton number <em>Z</em>", "The number of protons in a nucleus (atomic number); it decides the element."],
    ["Nucleon number <em>A</em>", "The total number of protons and neutrons in a nucleus (mass number)."],
    ["Isotopes", "Atoms of the same element with the same proton number but different numbers of neutrons."],
    ["Fission / fusion", "Splitting of a heavy nucleus / joining of light nuclei, both releasing energy (Supplement)."],
    ["Background radiation", "Ionising radiation present everywhere, all the time, from natural and artificial sources."],
    ["Count rate", "The number of counts recorded by a detector per second or per minute."],
    ["Alpha particle", "Two protons and two neutrons (a helium nucleus); strongly ionising, stopped by paper."],
    ["Beta particle", "A fast electron emitted from the nucleus; moderately ionising, stopped by a few mm of aluminium."],
    ["Gamma radiation", "Electromagnetic radiation from the nucleus; weakly ionising, reduced only by thick lead or concrete."],
    ["Radioactive decay", "A spontaneous, random change in an unstable nucleus with the emission of alpha, beta and/or gamma radiation."],
    ["Half-life", "The time taken for half the nuclei of an isotope in any sample to decay."]])

prac = practice([
    (p("State three effects of ionising radiation on living things."),
     "Cell death, mutations and cancer (also radiation burns or sickness at large doses)."),
    (p("Describe how a school radioactive source should be (a) moved and used (b) stored."),
     "(a) With long-handled tongs, held at arm&rsquo;s length and never pointed at anyone, for as short a time as possible. &nbsp;(b) In a lead-lined box labelled with the radiation hazard symbol, in a locked store."),
    (p("Explain why an alpha source is most dangerous inside the body but least dangerous outside it."),
     "Outside the body, alpha particles are stopped by the outer layer of dead skin. Inside, they are next to living cells and, being strongly ionising, cause a lot of damage to them."),
    (p("Explain why workers in a nuclear power station wear a dosimeter badge."),
     "It records the total radiation dose they receive, so that it can be checked and kept below safe limits."),
    (p("(Supplement) A technician must move a gamma source from its store to an experiment. Explain how she can reduce her dose using the ideas of time, distance and shielding."),
     "Time: move it quickly and return it to the store as soon as possible, so fewer emissions reach her. Distance: use long-handled tongs at arm&rsquo;s length and stand back during the experiment, so the radiation is more spread out by the time it reaches her. Shielding: keep the source in a lead container until it is needed and use lead shielding during the experiment, to absorb the gamma radiation.")])

book = bookrefs([dict(section="Topic 5.2 <em>Radioactivity</em>, 5.2.5 Safety precautions: effects of radiation, handling and storing sources", pages="260&ndash;275")])
res = resources(book, "5.2.5", "38")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 5 Quiz, then Lesson 54: The Earth",
                     "This completes Topic 5. Test yourself with the Topic 5 Quiz, then begin Topic 6, Space Physics, with the Earth&rsquo;s rotation, orbit and seasons.")]
HTML = lesson(N, "Safety Precautions", "Topic 5: Nuclear Physics &middot; Lesson 53", parts)
