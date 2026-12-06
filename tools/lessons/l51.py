import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 51
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 51.%d" % k, cap, alt, width)

def nuc(A, Z, X):
    """Nuclide notation: A above Z, to the left of the symbol."""
    return ('<span style="display:inline-block;vertical-align:middle;text-align:right;line-height:1.05;font-size:0.75em;margin-right:1px;">%s<br>%s</span>%s'
            % (A, Z, X))

ALPHA = nuc(4, 2, "&alpha;")
BETA = nuc(0, "&minus;1", "&beta;")
GAMMA = nuc(0, 0, "&gamma;")

obj = objectives([dict(
    code="5.2.3", name="Radioactive decay", page="37",
    core=[("Know that radioactive decay is a change in an unstable nucleus that can result in the emission of &alpha;-particles or &beta;-particles and/or &gamma;-radiation and know that these changes are spontaneous and random", ""),
          ("State that during &alpha;-decay or &beta;-decay, the nucleus changes to that of a different element", "")],
    ext=[("Know that isotopes of an element may be radioactive due to an excess of neutrons in the nucleus and/or the nucleus being too heavy", ""),
         ("Describe the effect of &alpha;-decay, &beta;-decay and &gamma;-emissions on the nucleus, including an increase in stability and a reduction in the number of excess neutrons; the following change in the nucleus occurs during &beta;-emission<br>neutron &rarr; proton + electron", ""),
         ("Use decay equations, using nuclide notation, to show the emission of &alpha;-particles, &beta;-particles and &gamma;-radiation", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 48 and 50 you need:") +
    ul(["proton number <em>Z</em>, nucleon number <em>A</em>, nuclide notation and isotopes",
        "the nature of alpha, beta and gamma emissions",
        "that emission is spontaneous and random"]))

intro = card(h2("Introduction") +
    p("Medieval alchemists spent centuries trying to turn one element into another, such as lead into gold, and always failed. Yet inside many rocks, elements are changing into other elements all the time, with no help from anyone.") +
    p("Uranium in the Earth&rsquo;s crust slowly changes, step by step, through thorium, radium and radon, until it finally becomes stable lead. Each step is a radioactive decay.") +
    p("In this lesson you will learn what radioactive decay is and why alpha and beta decay change the element. Extended candidates will also explain why some nuclei are unstable, and write decay equations in nuclide notation."))

s1 = card(h2("1. What Is Radioactive Decay?") +
    p("<strong>Radioactive decay</strong> is a change in an <strong>unstable nucleus</strong> that can result in the emission of alpha particles or beta particles and/or gamma radiation. Like the emissions themselves, these changes are <strong>spontaneous and random</strong>: nothing we do starts or stops them, and we cannot predict when a particular nucleus will decay.") +
    ul(["In <strong>alpha decay</strong> the nucleus loses 2 protons (and 2 neutrons), so its proton number changes: it becomes a <strong>different element</strong>.",
        "In <strong>beta decay</strong> a neutron in the nucleus becomes a proton, so the proton number increases by 1: it becomes a <strong>different element</strong>.",
        "In <strong>gamma emission</strong> only energy is given out. The numbers of protons and neutrons do not change, so the element <strong>stays the same</strong>. Gamma emission often follows an alpha or beta decay."]) +
    fig("fig51-1-decay-types.png", 1, "What each type of decay does to a nucleus. Alpha and beta decay change the number of protons, so the element changes; gamma emission does not.",
        "Three rows. Alpha decay: a nucleus of 8 protons and 10 neutrons becomes 6 protons and 8 neutrons plus an alpha particle of 2 protons and 2 neutrons. Beta decay: 6 protons and 8 neutrons become 7 protons and 7 neutrons plus an emitted electron. Gamma emission: the nucleus is unchanged and gives out a gamma ray.", 760) +
    worked(1, p("A nucleus of polonium (proton number 84) emits an alpha particle. Another nucleus, of iodine (proton number 53), emits a beta particle. State the new proton number in each case and whether the element has changed."),
           p("Polonium: 84 &minus; 2 = <strong>82</strong> (lead): a different element.") +
           p("Iodine: 53 + 1 = <strong>54</strong> (xenon): a different element.") +
           p("Check: both alpha and beta decay change the proton number, so both change the element.", "color:#4A5568;")) +
    note("Take care", "The <strong>element</strong> is decided by the proton number. Alpha and beta decay change it; gamma emission never does."))

s2 = card(h2("2. Why Some Nuclei Are Unstable (Supplement)") +
    p("Isotopes of an element may be radioactive because:") +
    ul(["the nucleus has <strong>too many neutrons</strong> compared with protons (an excess of neutrons), or",
        "the nucleus is <strong>too heavy</strong>: very large nuclei (all those with more than 83 protons) are unstable."]) +
    fig("fig51-2-stability.png", 2, "Neutron number against proton number. Stable nuclei lie in a narrow band (shown simplified); light ones have about equal numbers of neutrons and protons, heavier ones need more neutrons. No nucleus with more than 83 protons is stable.",
        "Graph of neutron number N against proton number Z from 0 to 100. A green band of stable nuclei rises from N equals Z at the bottom left and curves above the dashed N equals Z line. Carbon-14 (N 8, Z 6) is just above the band near the origin; uranium-238 is at the top right. Notes: above the band too many neutrons so beta decay; very heavy nuclei too heavy, often alpha decay.", 760) +
    p("Each kind of decay makes the nucleus <strong>more stable</strong>:") +
    ul(["<strong>Alpha decay</strong> makes a heavy nucleus smaller and lighter.",
        "<strong>Beta decay</strong> reduces the number of excess neutrons, because a neutron changes into a proton:"]) +
    formula("neutron &rarr; proton + electron", "the electron is emitted from the nucleus as the beta particle") +
    ul(["<strong>Gamma emission</strong> lets a nucleus with too much energy (often just after an alpha or beta decay) lose that energy without changing its composition."]) +
    note("Take care", "In beta decay the nucleon number <em>A</em> does not change: one neutron is replaced by one proton."))

s3 = card(h2("3. Decay Equations (Supplement)") +
    p("Decay equations use nuclide notation. As in all nuclear equations, the nucleon numbers and the proton numbers must <strong>balance</strong> on the two sides. The emissions are written as:") +
    table(["Emission", "Symbol", "Effect on <em>A</em>", "Effect on <em>Z</em>"], [
        ["alpha particle", ALPHA + " (or " + nuc(4, 2, "He") + ")", "decreases by 4", "decreases by 2"],
        ["beta particle", BETA + " (or " + nuc(0, "&minus;1", "e") + ")", "no change", "increases by 1"],
        ["gamma radiation", GAMMA, "no change", "no change"]]) +
    formula(nuc(238, 92, "U") + " &rarr; " + nuc(234, 90, "Th") + " + " + ALPHA + " &nbsp;&nbsp;&nbsp; " + nuc(14, 6, "C") + " &rarr; " + nuc(14, 7, "N") + " + " + BETA, "alpha decay of uranium-238 and beta decay of carbon-14") +
    worked(2, p("Write the decay equations for (a) radium-226, " + nuc(226, 88, "Ra") + ", which emits an alpha particle to become radon (Rn) (b) strontium-90, " + nuc(90, 38, "Sr") + ", which emits a beta particle to become yttrium (Y)."),
           p("(a) <em>A</em>: 226 &minus; 4 = 222; <em>Z</em>: 88 &minus; 2 = 86. &nbsp;" + nuc(226, 88, "Ra") + " &rarr; " + nuc(222, 86, "Rn") + " + " + ALPHA) +
           p("(b) <em>A</em> unchanged at 90; <em>Z</em>: 38 + 1 = 39. &nbsp;" + nuc(90, 38, "Sr") + " &rarr; " + nuc(90, 39, "Y") + " + " + BETA) +
           p("Check (b): 90 = 90 + 0 and 38 = 39 + (&minus;1).", "color:#4A5568;")) +
    worked(3, p("A uranium-238 nucleus, " + nuc(238, 92, "U") + ", emits an alpha particle, then a beta particle, then another beta particle. Find the nucleon number and proton number of the final nucleus and identify it."),
           p("After &alpha;: <em>A</em> = 234, <em>Z</em> = 90. After &beta;: <em>A</em> = 234, <em>Z</em> = 91. After &beta;: <em>A</em> = 234, <em>Z</em> = <strong>92</strong>.") +
           p("<em>Z</em> = 92 again, so the final nucleus is <strong>uranium-234</strong>, " + nuc(234, 92, "U") + ", an isotope of the original element.") +
           p("Check: overall <em>A</em> falls by 4 and <em>Z</em> by 2 &minus; 1 &minus; 1 = 0.", "color:#4A5568;")) +
    note("Take care", "A gamma emission does not change the nuclide: " + nuc("<em>A</em>", "<em>Z</em>", "X") + " &rarr; " + nuc("<em>A</em>", "<em>Z</em>", "X") + " + " + GAMMA + "."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;In beta decay an electron from the atom&rsquo;s shells is thrown out.&rdquo;",
     "The beta particle is created in the <strong>nucleus</strong> when a neutron changes into a proton and an electron."),
    ("&ldquo;Heating or compressing a radioactive substance makes it decay faster.&rdquo;",
     "Radioactive decay is <strong>spontaneous</strong>: it is not affected by temperature, pressure or chemical reactions.")])

apps = applications([
    ("Radon in homes", "Uranium in granite decays through radium to radon gas, which seeps into buildings and adds to background radiation."),
    ("Dating rocks", "The ratio of lead to uranium in ancient rocks shows how many uranium nuclei have decayed, giving ages of billions of years."),
    ("Radiocarbon dating", "Carbon-14 beta-decays to nitrogen-14; the carbon-14 left in old organic material tells us its age."),
    ("Medical isotopes", "Technetium-99m, produced by the beta decay of molybdenum-99, emits only gamma rays and is used in hospital scans.")])

summ = summary([
    "Radioactive decay is a spontaneous, random change in an unstable nucleus, with the emission of &alpha;, &beta; and/or &gamma; radiation.",
    "In &alpha;-decay and &beta;-decay the nucleus changes to that of a different element; &gamma;-emission does not change the element.",
    "Supplement: nuclei are unstable if they have too many neutrons and/or are too heavy; decay makes them more stable.",
    "Supplement: in &beta;-decay, neutron &rarr; proton + electron; <em>A</em> unchanged, <em>Z</em> + 1. In &alpha;-decay, <em>A</em> &minus; 4 and <em>Z</em> &minus; 2.",
    "Supplement: in decay equations the nucleon numbers and proton numbers balance."])

prac = practice([
    (p("State what is meant by radioactive decay."),
     "A change in an unstable nucleus, which is spontaneous and random, in which alpha particles, beta particles and/or gamma radiation are emitted."),
    (p("Which types of decay change a nucleus into a different element? Explain why gamma emission does not."),
     "Alpha decay and beta decay (they change the proton number). Gamma emission changes neither the number of protons nor of neutrons; the nucleus only loses energy."),
    (p("(Supplement) Write the decay equation for the alpha decay of polonium-210, " + nuc(210, 84, "Po") + ", to lead (Pb)."),
     nuc(210, 84, "Po") + " &rarr; " + nuc(206, 82, "Pb") + " + " + ALPHA),
    (p("(Supplement) Iodine-131, " + nuc(131, 53, "I") + ", decays by beta emission to xenon (Xe). (a) Write the decay equation. (b) State what happens to the numbers of protons and neutrons in the nucleus."),
     "(a) " + nuc(131, 53, "I") + " &rarr; " + nuc(131, 54, "Xe") + " + " + BETA + ". &nbsp;(b) A neutron changes into a proton (and an electron): protons increase by 1 (53 to 54), neutrons decrease by 1 (78 to 77)."),
    (p("(Supplement) Thorium-232, " + nuc(232, 90, "Th") + ", emits an alpha particle to form radium (Ra), which then emits a beta particle to form actinium (Ac). (a) Find <em>A</em> and <em>Z</em> for the radium and the actinium nuclei. (b) Explain why thorium-232 is unstable."),
     "(a) Radium: <em>A</em> = 228, <em>Z</em> = 88; actinium: <em>A</em> = 228, <em>Z</em> = 89. &nbsp;(b) It is too heavy: it has more than 83 protons (90), and nuclei this large are unstable.")])

book = bookrefs([dict(section="Topic 5.2 <em>Radioactivity</em>, 5.2.3 Radioactive decay: unstable nuclei, decay equations", pages="260&ndash;275")])
res = resources(book, "5.2.3", "37")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 52: Half-life",
                     "You will define half-life, find it from tables and decay curves, and (Extended) see how half-life decides which isotope is used for each job.")]
HTML = lesson(N, "Radioactive Decay", "Topic 5: Nuclear Physics &middot; Lesson 51", parts)
