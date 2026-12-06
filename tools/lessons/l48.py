import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 48
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 48.%d" % k, cap, alt, width)

def nuc(A, Z, X):
    """Nuclide notation: A above Z, to the left of the symbol."""
    return ('<span style="display:inline-block;vertical-align:middle;text-align:right;line-height:1.05;font-size:0.75em;margin-right:1px;">%s<br>%s</span>%s'
            % (A, Z, X))

obj = objectives([dict(
    code="5.1.2", name="The nucleus", page="35",
    core=[("Describe the composition of the nucleus in terms of protons and neutrons", ""),
          ("State the relative charges of protons, neutrons and electrons as +1, 0 and &ndash;1 respectively", ""),
          ("Define the terms proton number (atomic number) <em>Z</em> and nucleon number (mass number) <em>A</em> and be able to calculate the number of neutrons in a nucleus", ""),
          ("Use the nuclide notation " + nuc("<em>A</em>", "<em>Z</em>", "X"), ""),
          ("Explain what is meant by an isotope and state that an element may have more than one isotope", "")],
    ext=[("Describe the processes of nuclear fission and nuclear fusion as the splitting or joining of nuclei, to include the nuclide equation and qualitative description of mass and energy changes without values", ""),
         ("Know the relationship between the proton number and the relative charge on a nucleus", ""),
         ("Know the relationship between the nucleon number and the relative mass of a nucleus", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lesson 47 you need:") +
    ul(["an atom has a tiny positive nucleus with negative electrons in orbit around it",
        "the relative charges and masses of protons, neutrons and electrons",
        "a neutral atom has equal numbers of protons and electrons"]))

intro = card(h2("Introduction") +
    p("Gold, oxygen, uranium and every other element are built from the same three particles. What makes gold different from oxygen is simply the number of protons in the nucleus: 79 for gold, 8 for oxygen.") +
    p("Physicists and chemists use a compact code, the <strong>nuclide notation</strong>, to show exactly what is in a nucleus. With it you can count protons and neutrons, compare <strong>isotopes</strong> of the same element, and check that nuclear reactions balance.") +
    p("In this lesson you will use proton and nucleon numbers and the nuclide notation, and explain what isotopes are. Extended candidates will also describe nuclear fission and fusion, the processes that power nuclear reactors and the stars."))

s1 = card(h2("1. Proton Number, Nucleon Number and Nuclide Notation") +
    p("The nucleus is made of <strong>protons</strong> and <strong>neutrons</strong>, together called <strong>nucleons</strong>. Their relative charges are: proton <strong>+1</strong>, neutron <strong>0</strong>, electron <strong>&minus;1</strong>.") +
    ul(["The <strong>proton number</strong> (atomic number) <em>Z</em> is the number of protons in the nucleus. It decides which element the atom is. In a neutral atom it also equals the number of electrons.",
        "The <strong>nucleon number</strong> (mass number) <em>A</em> is the total number of protons and neutrons in the nucleus."]) +
    formula("number of neutrons = nucleon number &minus; proton number &nbsp;&nbsp;&nbsp; <em>n</em> = <em>A</em> &minus; <em>Z</em>") +
    p("A particular nucleus (a <strong>nuclide</strong>) is written " + nuc("<em>A</em>", "<em>Z</em>", "X") + ", where X is the element&rsquo;s symbol, <em>A</em> is written at the top left and <em>Z</em> at the bottom left.") +
    fig("fig48-1-nuclide-notation.png", 1, "Nuclide notation: the nucleon number is written above the proton number, to the left of the element&rsquo;s symbol. Lithium-7 has 3 protons and 4 neutrons.",
        "A large letter X with A written above and Z below to its left, labelled nucleon number (mass number) and proton number (atomic number). An example box shows lithium-7 with 7 above 3, a cluster of 3 red protons and 4 grey neutrons, and the working: protons Z = 3, neutrons n = 7 minus 3 = 4, electrons in a neutral atom = 3.", 680) +
    worked(1, p("Uranium-238 is written " + nuc(238, 92, "U") + ". State (a) the number of protons (b) the number of neutrons (c) the number of electrons in a neutral atom."),
           p("(a) <em>Z</em> = <strong>92 protons</strong>.") +
           p("(b) <em>n</em> = <em>A</em> &minus; <em>Z</em> = 238 &minus; 92 = <strong>146 neutrons</strong>.") +
           p("(c) Neutral, so electrons = protons = <strong>92</strong>.") +
           p("Check: 92 + 146 = 238 nucleons.", "color:#4A5568;")) +
    p("<strong>Study skill:</strong> when the proton number changes, the element changes. Potassium has 19 protons; add one proton and the nucleus becomes calcium, with 20 protons and very different chemical properties.") +
    note("Take care", "<em>A</em> counts protons <strong>and</strong> neutrons; <em>Z</em> counts protons only. The bigger number always goes on top."))

s2 = card(h2("2. Charge and Mass of a Nucleus (Supplement)") +
    p("Each proton has a relative charge of +1 and neutrons are uncharged, so:") +
    formula("relative charge on a nucleus = proton number <em>Z</em>") +
    p("Each proton and each neutron has a relative mass of 1 (electrons hardly count), so:") +
    formula("relative mass of a nucleus = nucleon number <em>A</em>") +
    worked(2, p("For the sodium nucleus " + nuc(23, 11, "Na") + ", state (a) its relative charge (b) its relative mass (c) the number of neutrons."),
           p("(a) Relative charge = <em>Z</em> = <strong>+11</strong>.") +
           p("(b) Relative mass = <em>A</em> = <strong>23</strong>.") +
           p("(c) <em>n</em> = 23 &minus; 11 = <strong>12</strong>.") +
           p("Check: 11 protons + 12 neutrons = 23 nucleons, each of relative mass 1.", "color:#4A5568;")) +
    note("Take care", "The relative charge of a <strong>nucleus</strong> is +<em>Z</em>; the <strong>atom</strong> as a whole is neutral because its <em>Z</em> electrons cancel it."))

s3 = card(h2("3. Isotopes") +
    p("<strong>Isotopes</strong> are atoms of the same element (same proton number) with <strong>different numbers of neutrons</strong>, and so different nucleon numbers. An element may have more than one isotope. Isotopes of an element have the same chemical properties because they have the same number of electrons.") +
    fig("fig48-2-carbon-isotopes.png", 2, "Two isotopes of carbon: both have 6 protons, but carbon-14 has two more neutrons than carbon-12.",
        "Two nucleon clusters. Left: carbon-12, written 12 over 6 C, with 6 protons and 6 neutrons. Right: carbon-14, written 14 over 6 C, with 6 protons and 8 neutrons. Between them: same Z, different A.", 680) +
    table(["Isotope", "Nuclide", "Protons", "Neutrons"], [
        ["carbon-12", nuc(12, 6, "C"), "6", "12 &minus; 6 = 6"],
        ["carbon-14", nuc(14, 6, "C"), "6", "14 &minus; 6 = 8"],
        ["chlorine-35", nuc(35, 17, "Cl"), "17", "35 &minus; 17 = 18"],
        ["chlorine-37", nuc(37, 17, "Cl"), "17", "37 &minus; 17 = 20"]]) +
    worked(3, p("Two nuclei are " + nuc(40, 19, "X") + " and " + nuc(40, 20, "Y") + ". Are they isotopes of the same element? Explain."),
           p("No. They have the same nucleon number (40) but <strong>different proton numbers</strong> (19 and 20), so they are different elements (potassium and calcium).") +
           p("Isotopes must have the <strong>same</strong> proton number and different nucleon numbers.") +
           p("Check: neutrons are 40 &minus; 19 = 21 and 40 &minus; 20 = 20.", "color:#4A5568;")) +
    note("Take care", "Isotopes differ only in the number of <strong>neutrons</strong>. A different number of protons means a different element."))

s4 = card(h2("4. Nuclear Fission and Nuclear Fusion (Supplement)") +
    p("<strong>Nuclear fusion</strong> is the <strong>joining</strong> of two light nuclei to form a heavier nucleus. It needs very high temperatures and pressures, so that the positive nuclei collide fast enough to overcome their repulsion. Fusion releases the energy of the Sun and other stars.") +
    formula(nuc(2, 1, "H") + " + " + nuc(3, 1, "H") + " &rarr; " + nuc(4, 2, "He") + " + " + nuc(1, 0, "n") + " + energy") +
    p("<strong>Nuclear fission</strong> is the <strong>splitting</strong> of a heavy, unstable nucleus into two smaller nuclei, usually after it absorbs a neutron. Two or three neutrons are also released. Fission is used in nuclear power stations.") +
    formula(nuc(1, 0, "n") + " + " + nuc(235, 92, "U") + " &rarr; " + nuc(141, 56, "Ba") + " + " + nuc(92, 36, "Kr") + " + 3" + nuc(1, 0, "n") + " + energy") +
    fig("fig48-3-fusion-fission.png", 3, "Fusion joins light nuclei; fission splits a heavy nucleus. In both nuclide equations the nucleon numbers and the proton numbers balance.",
        "Top: hydrogen-2 plus hydrogen-3 gives helium-4 plus a neutron plus energy; nucleon numbers 2 + 3 = 4 + 1, proton numbers 1 + 1 = 2 + 0. Bottom: a neutron hits uranium-235, which splits into barium-141 and krypton-92 and three neutrons plus energy; nucleon numbers 1 + 235 = 141 + 92 + 3, proton numbers 0 + 92 = 56 + 36 + 0.", 720) +
    ul(["In a nuclide equation the total nucleon number and the total proton number are the <strong>same on both sides</strong>.",
        "In both fission and fusion the total <strong>mass</strong> of the products is very slightly <strong>less</strong> than the mass of the starting particles. This lost mass has become a large amount of <strong>energy</strong> (the kinetic energy of the products and gamma radiation). You do not need to calculate it."]) +
    worked(4, p("Complete the fission equation: " + nuc(1, 0, "n") + " + " + nuc(235, 92, "U") + " &rarr; " + nuc(140, 54, "Xe") + " + " + nuc(94, "<em>Z</em>", "Sr") + " + <em>x</em>" + nuc(1, 0, "n") + ". Find <em>Z</em> and <em>x</em>."),
           p("Proton numbers: 0 + 92 = 54 + <em>Z</em> + 0, so <em>Z</em> = <strong>38</strong>.") +
           p("Nucleon numbers: 1 + 235 = 140 + 94 + <em>x</em>, so 236 = 234 + <em>x</em> and <em>x</em> = <strong>2</strong> neutrons.") +
           p("Check: 140 + 94 + 2 = 236 and 54 + 38 = 92.", "color:#4A5568;")) +
    note("Take care", "<strong>Fission</strong> = splitting (think &lsquo;fissure&rsquo;, a crack); <strong>fusion</strong> = joining (like fusing two things together). Both release energy because mass decreases."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The nucleon number is the number of neutrons.&rdquo;",
     "The nucleon number <em>A</em> is the number of protons <strong>plus</strong> neutrons. The number of neutrons is <em>A</em> &minus; <em>Z</em>."),
    ("&ldquo;Isotopes of an element have different numbers of protons.&rdquo;",
     "Isotopes have the <strong>same</strong> number of protons (same element) and different numbers of <strong>neutrons</strong>.")])

apps = applications([
    ("Nuclear power", "Fission of uranium-235 in reactors provides about a tenth of the world&rsquo;s electricity, in countries from France to South Korea."),
    ("Fusion research", "Experimental reactors such as ITER in France aim to produce electricity from the fusion of hydrogen isotopes."),
    ("Radiocarbon dating", "The ratio of carbon-14 to carbon-12 in old wood, bone or cloth tells archaeologists how long ago it died."),
    ("The Sun", "Fusion of hydrogen into helium in the Sun&rsquo;s core releases the energy that reaches Earth as light and heat.")])

summ = summary([
    "The nucleus contains protons (relative charge +1) and neutrons (0); electrons (&minus;1) orbit outside it.",
    "Proton number <em>Z</em> = number of protons; nucleon number <em>A</em> = protons + neutrons; neutrons <em>n</em> = <em>A</em> &minus; <em>Z</em>. Nuclide notation: " + nuc("<em>A</em>", "<em>Z</em>", "X") + ".",
    "Isotopes of an element have the same proton number but different numbers of neutrons; an element can have several isotopes.",
    "Supplement: relative charge of a nucleus = <em>Z</em>; relative mass = <em>A</em>.",
    "Supplement: fission splits a heavy nucleus and fusion joins light nuclei; nucleon and proton numbers balance in the equation, and a small loss of mass appears as released energy."])

prac = practice([
    (p("State the relative charge of (a) a proton (b) a neutron (c) an electron."),
     "(a) +1 &nbsp;(b) 0 &nbsp;(c) &minus;1"),
    (p("A gold nucleus is " + nuc(197, 79, "Au") + ". Calculate the number of neutrons and state the number of electrons in a neutral gold atom."),
     "Neutrons = 197 &minus; 79 = 118. Electrons = 79."),
    (p("Chlorine has two isotopes, " + nuc(35, 17, "Cl") + " and " + nuc(37, 17, "Cl") + ". (a) Explain what is meant by an isotope. (b) State one similarity and one difference between the nuclei of these two isotopes."),
     "(a) Atoms of the same element (same proton number) with different numbers of neutrons (different nucleon numbers). &nbsp;(b) Similarity: both have 17 protons. Difference: chlorine-35 has 18 neutrons and chlorine-37 has 20 neutrons."),
    (p("(Supplement) For the nucleus " + nuc(27, 13, "Al") + ", state (a) its relative charge (b) its relative mass."),
     "(a) +13 &nbsp;(b) 27"),
    (p("(Supplement) (a) Describe the difference between nuclear fission and nuclear fusion. &nbsp;(b) Complete the fusion equation " + nuc(2, 1, "H") + " + " + nuc(2, 1, "H") + " &rarr; " + nuc("?", "?", "He") + " + " + nuc(1, 0, "n") + ". &nbsp;(c) State what happens to the total mass in the reaction and why energy is released."),
     "(a) Fission is the splitting of a heavy nucleus into two smaller nuclei; fusion is the joining of two light nuclei to form a heavier one. &nbsp;(b) Nucleons: 2 + 2 = <em>A</em> + 1, so <em>A</em> = 3; protons: 1 + 1 = <em>Z</em> + 0, so <em>Z</em> = 2: helium-3, " + nuc(3, 2, "He") + ". &nbsp;(c) The total mass of the products is slightly less than the mass of the reactants; the lost mass is released as energy.")])

book = bookrefs([dict(section="Topic 5.1 <em>The nuclear model of the atom</em>, 5.1.2 The nucleus: nucleon and proton numbers, nuclide notation, isotopes, fission and fusion", pages="252&ndash;259")])
res = resources(book, "5.1.2", "35")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 49: Detection of Radioactivity",
                     "You will learn how ionising radiation is detected and measured, and where background radiation comes from.")]
HTML = lesson(N, "The Nucleus", "Topic 5: Nuclear Physics &middot; Lesson 48", parts)
