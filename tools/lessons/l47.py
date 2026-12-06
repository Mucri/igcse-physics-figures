import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 47
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 47.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.1.1", name="The atom", page="35",
    core=[("Describe the structure of an atom in terms of a positively charged nucleus and negatively charged electrons in orbit around the nucleus", ""),
          ("Know how atoms may form positive ions by losing electrons or form negative ions by gaining electrons", "")],
    ext=[("Describe how the scattering of alpha (&alpha;) particles by a sheet of thin metal supports the nuclear model of the atom, by providing evidence for:<br>(a) a very small nucleus surrounded by mostly empty space<br>(b) a nucleus containing most of the mass of the atom<br>(c) a nucleus that is positively charged", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 8, 15 and 32 you need:") +
    ul(["matter is made of tiny particles (atoms and molecules)",
        "like charges repel and unlike charges attract; objects become charged by gaining or losing electrons",
        "standard form for very large and very small numbers, and momentum (Supplement)"]))

intro = card(h2("Introduction") +
    p("A single grain of sand contains about 8 &times; 10<sup>19</sup> atoms. A typical atom has a diameter of about 2 &times; 10<sup>&minus;10</sup> m, and its nucleus is tens of thousands of times smaller still. Atoms are far smaller than the wavelength of visible light, so no light microscope can ever show one.") +
    p("Yet scientists have worked out a great deal about what atoms are made of. They did it with clever experiments in which things we can detect, such as fast-moving alpha particles, interact with atoms and reveal their structure.") +
    p("In this lesson you will describe the nuclear model of the atom and how atoms form ions. Extended candidates will also see how Rutherford&rsquo;s alpha-scattering experiment provided the evidence for a tiny, massive, positively charged nucleus."))

s1 = card(h2("1. The Structure of an Atom") +
    p("An atom has a tiny, <strong>positively charged nucleus</strong> at its centre, containing protons and neutrons packed tightly together. <strong>Negatively charged electrons</strong> are in orbit around the nucleus, arranged in shells.") +
    fig("fig47-1-atom-model.png", 1, "The nuclear model of the atom (not to scale): a tiny positive nucleus of protons and neutrons, with negative electrons in orbit around it.",
        "A small central nucleus of red protons and grey neutrons, with blue electrons marked with minus signs on dashed circular orbits around it. Labels: nucleus of protons and neutrons; electrons in orbit around the nucleus. Caption: lithium-7, 3 protons, 4 neutrons, 3 electrons, not to scale.", 680) +
    table(["Particle", "Where it is", "Relative charge", "Relative mass"], [
        ["proton", "in the nucleus", "+1", "1"],
        ["neutron", "in the nucleus", "0", "1"],
        ["electron", "in orbit around the nucleus", "&minus;1", "about 1/2000 (almost 0)"]]) +
    ul(["An atom normally has <strong>equal numbers of protons and electrons</strong>, so the positive and negative charges balance and the atom is <strong>neutral</strong>.",
        "Almost all of the mass is in the nucleus; the electrons have very little mass.",
        "The nucleus is tiny: if an atom were the size of a football stadium, the nucleus would be about the size of a marble at the centre. Most of the atom is <strong>empty space</strong>."]) +
    worked(1, p("A typical atom has a diameter of 1 &times; 10<sup>&minus;10</sup> m and its nucleus a diameter of about 1 &times; 10<sup>&minus;14</sup> m. (a) Calculate how many times larger the atom is than the nucleus. (b) A model nucleus is a 1.0 cm marble. Calculate the diameter of the model atom."),
           p("(a) 1 &times; 10<sup>&minus;10</sup> &divide; 1 &times; 10<sup>&minus;14</sup> = <strong>10 000</strong> times (10<sup>4</sup>).") +
           p("(b) 1.0 cm &times; 10 000 = 10 000 cm = <strong>100 m</strong>, the size of a sports stadium.") +
           p("Check: subtract the powers of ten: &minus;10 &minus; (&minus;14) = 4.", "color:#4A5568;")) +
    note("Take care", "The nucleus is <strong>positive</strong> (it contains protons; neutrons are neutral). The electrons are <strong>outside</strong> the nucleus, in orbit around it."))

s2 = card(h2("2. Ions") +
    p("The only way an atom can become charged is by <strong>losing or gaining electrons</strong>; the number of protons in the nucleus does not change in chemical reactions or when charging by friction. A charged atom is called an <strong>ion</strong>.") +
    ul(["An atom that <strong>loses</strong> electrons has more protons than electrons, so it becomes a <strong>positive ion</strong>. Losing one electron gives a charge of +1.",
        "An atom that <strong>gains</strong> electrons has more electrons than protons, so it becomes a <strong>negative ion</strong>. Gaining two electrons gives a charge of &minus;2."]) +
    worked(2, p("(a) A sodium atom has 11 protons and 11 electrons. It loses one electron. State the charge on the ion and the number of electrons it has. (b) An oxygen atom has 8 protons. It gains two electrons. State the charge on the ion and its number of electrons."),
           p("(a) 11 protons, 10 electrons: charge <strong>+1</strong> (a positive ion, Na<sup>+</sup>), <strong>10 electrons</strong>.") +
           p("(b) 8 protons, 10 electrons: charge <strong>&minus;2</strong> (a negative ion, O<sup>2&minus;</sup>), <strong>10 electrons</strong>.") +
           p("Check: charge = (number of protons) &minus; (number of electrons).", "color:#4A5568;")) +
    note("Take care", "A positive ion has <strong>lost</strong> electrons; it has not gained protons."))

s3 = card(h2("3. Evidence for the Nucleus: Alpha Scattering (Supplement)") +
    p("In 1909&ndash;1911 Hans Geiger and Ernest Marsden, working with Ernest Rutherford, fired a beam of <strong>alpha particles</strong> (small, fast, positively charged particles) at a sheet of very thin gold foil, only a few hundred atoms thick, in a vacuum. A small fluorescent screen viewed through a microscope gave a tiny flash each time an alpha particle hit it, and could be moved round to count the particles scattered at different angles.") +
    fig("fig47-2-scattering-apparatus.png", 2, "The alpha-scattering experiment (plan view): alpha particles from a source strike thin gold foil in a vacuum; a fluorescent screen and microscope count the particles scattered at each angle.",
        "Plan view of a dashed circular vacuum chamber. An alpha source in a lead block on the left sends a red beam to a thin gold foil in the centre. Dashed red lines go from the foil to two positions of a green fluorescent screen with a microscope, at different angles around the chamber edge.", 680) +
    table(["Observation", "What it shows"], [
        ["Most alpha particles passed straight through the foil, undeflected.", "Most of the atom is <strong>empty space</strong>; the nucleus is <strong>very small</strong>."],
        ["A few were deflected through small or large angles.", "The nucleus is <strong>positively charged</strong>: positive alpha particles passing close to it are repelled."],
        ["A very small number (about 1 in 8000) bounced back towards the source.", "The nucleus contains <strong>most of the mass</strong> of the atom (and is very small): only a tiny, very massive, positive centre could turn a fast alpha particle right round."]]) +
    fig("fig47-3-alpha-paths.png", 3, "Paths of alpha particles near a gold nucleus, calculated from the repulsion between the positive charges. The closer an alpha particle passes to the nucleus, the more it is deflected.",
        "Many horizontal paths from the left. Those far from a small red positive nucleus continue almost straight on; those passing closer bend away, orange ones by large angles; a red one heading almost straight at the nucleus turns back towards the left.", 720) +
    worked(3, p("Explain how the alpha-scattering results show that (a) the nucleus is very small (b) it is positively charged (c) it contains most of the mass of the atom."),
           p("(a) Most alpha particles passed straight through without being deflected, so they met nothing: most of the atom is empty space and the nucleus occupies only a tiny fraction of it.") +
           p("(b) The deflected alpha particles were pushed away from the nucleus; alpha particles are positive and like charges repel, so the nucleus must be positive.") +
           p("(c) A few alpha particles were turned back. To reverse the momentum of a fast alpha particle, the nucleus must be much more massive than the alpha particle, so it contains most of the atom&rsquo;s mass (like a table-tennis ball bouncing off a heavy metal railing).") +
           p("Check: the rarity of large deflections shows that very few alpha particles come close to a nucleus.", "color:#4A5568;")) +
    note("Take care", "Link <strong>each</strong> observation to <strong>one</strong> conclusion: straight through &rarr; mostly empty space; deflected &rarr; positive nucleus; bounced back &rarr; tiny, massive nucleus."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;An atom is a solid ball, like a tiny marble.&rdquo;",
     "An atom is <strong>mostly empty space</strong>: a tiny, dense nucleus with electrons moving around it at relatively great distances."),
    ("&ldquo;A positive ion is formed when an atom gains protons.&rdquo;",
     "Ions form by losing or gaining <strong>electrons</strong>. A positive ion has <strong>lost</strong> electrons; the number of protons is unchanged.")])

apps = applications([
    ("Ions in batteries", "Lithium-ion batteries in phones and electric cars work by moving positive lithium ions between electrodes."),
    ("Particle physics", "Modern versions of Rutherford&rsquo;s experiment, firing particles at targets, are still used to study what nuclei and protons are made of."),
    ("Mass spectrometry", "Atoms are ionised so that electric and magnetic fields can sort them by mass, for example in forensic science and medicine."),
    ("Electron microscopes", "Beams of electrons, with wavelengths much smaller than light, produce images of individual rows of atoms on surfaces.")])

summ = summary([
    "An atom has a tiny, positively charged nucleus (protons and neutrons) with negatively charged electrons in orbit around it.",
    "A neutral atom has equal numbers of protons and electrons; most of the atom is empty space and most of the mass is in the nucleus.",
    "Atoms form positive ions by losing electrons and negative ions by gaining electrons.",
    "Supplement: in alpha scattering, most alpha particles go straight through (very small nucleus, mostly empty space), some are deflected (positive nucleus) and a very few bounce back (nucleus contains most of the mass)."])

prac = practice([
    (p("Describe the structure of an atom. Include the charges of the nucleus and the electrons."),
     "A very small, positively charged nucleus at the centre, containing protons and neutrons, with negatively charged electrons in orbit around it (in shells). Most of the atom is empty space."),
    (p("A magnesium atom has 12 protons and 12 electrons. It loses two electrons. (a) State the type of particle formed. (b) State its charge and the number of electrons it has."),
     "(a) A positive ion. &nbsp;(b) Charge +2; 10 electrons."),
    (p("A chlorine atom has 17 protons. Explain how it can form an ion with a charge of &minus;1, and state the number of electrons in the ion."),
     "It gains one electron, so it has one more electron than protons: 18 electrons and 17 protons, giving a charge of &minus;1."),
    (p("An atom has a diameter of 3.0 &times; 10<sup>&minus;10</sup> m and its nucleus has a diameter of 6.0 &times; 10<sup>&minus;15</sup> m. (a) Calculate how many times larger the atom is than its nucleus. (b) In a scale model the nucleus is a dot 1.0 mm across. Calculate the diameter of the model atom, in m."),
     "(a) 3.0 &times; 10<sup>&minus;10</sup> &divide; 6.0 &times; 10<sup>&minus;15</sup> = 5.0 &times; 10<sup>4</sup> (50 000 times). &nbsp;(b) 1.0 mm &times; 50 000 = 50 000 mm = 50 m."),
    (p("(Supplement) In the alpha-scattering experiment, alpha particles were fired at thin gold foil.") +
     p("(a) Describe what happened to most of the alpha particles and what this shows. &nbsp;(b) A very small number of alpha particles were deflected back towards the source. Explain what this shows about the nucleus. &nbsp;(c) Explain why the experiment was carried out in a vacuum."),
     "(a) Most passed straight through the foil without being deflected: most of the atom is empty space and the nucleus is very small. &nbsp;(b) Only a very small, positively charged nucleus containing most of the mass of the atom could repel a fast, positive alpha particle strongly enough to reverse its direction. &nbsp;(c) So that the alpha particles were not absorbed or deflected by air molecules before or after reaching the foil (alpha particles travel only a few centimetres in air).")])

book = bookrefs([dict(section="Topic 5.1 <em>The nuclear model of the atom</em>, 5.1.1 The atom: structure of the atom, ions, alpha-particle scattering", pages="252&ndash;259")])
res = resources(book, "5.1.1", "35")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 48: The Nucleus",
                     "You will describe the nucleus with proton and nucleon numbers, use nuclide notation, meet isotopes, and (Extended) compare fission and fusion.")]
HTML = lesson(N, "The Atom", "Topic 5: Nuclear Physics &middot; Lesson 47", parts)
