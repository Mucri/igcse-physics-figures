"""The 58-lesson map for Cambridge IGCSE Physics 0625 (2026-2028 syllabus, version 2), Empiras Global Academy.

One lesson per lowest-level syllabus subtopic (1.1 ... 6.2.3), agreed with Brian on 5 Dec 2026.
Each lesson covers the Core (C) statements and the Supplement (S) statements of its subtopic.
Syllabus pages are the printed page numbers of the subject content (pages 12-41).
Wix article = the saved article in the private repo Mucri/igcse-physics-wix (articles/NNN-*.md) that holds this content.
Book pages = the page range of that Wix article in Kennett & Duncan, Cambridge IGCSE Physics, 4th ed (Hodder, 2021);
narrow it to the pages of this subtopic from the book or the article's own headings when writing the lesson.
"""

REPO = "igcse-physics-figures"
REPO_RAW = "https://raw.githubusercontent.com/Mucri/%s/main" % REPO
SYLLABUS_URL = "https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf"

TOPICS = [  # (number, name, first lesson, last lesson)
    (1, "Motion, Forces and Energy", 1, 13),
    (2, "Thermal Physics", 14, 23),
    (3, "Waves", 24, 30),
    (4, "Electricity and Magnetism", 31, 46),
    (5, "Nuclear Physics", 47, 53),
    (6, "Space Physics", 54, 58),
]

# n: (syllabus code, title, slug, syllabus page, Wix article number(s), book pages of that article)
L = {
 1: ("1.1", "Physical Quantities and Measurement Techniques", "physical-quantities", "12", [5], "2-11"),
 2: ("1.2", "Motion", "motion", "13", [6], "12-24"),
 3: ("1.3", "Mass and Weight", "mass-and-weight", "13", [7], "25-28"),
 4: ("1.4", "Density", "density", "14", [8], "29-32"),
 5: ("1.5.1", "Effects of Forces", "effects-of-forces", "14", [10], "33-54"),
 6: ("1.5.2", "Turning Effect of Forces", "turning-effect", "15", [10], "33-54"),
 7: ("1.5.3", "Centre of Gravity", "centre-of-gravity", "15", [10], "33-54"),
 8: ("1.6", "Momentum", "momentum", "16", [11], "55-59"),
 9: ("1.7.1", "Energy", "energy", "16", [13], "60-77"),
 10: ("1.7.2", "Work", "work", "17", [13], "60-77"),
 11: ("1.7.3", "Energy Resources", "energy-resources", "17", [13], "60-77"),
 12: ("1.7.4", "Power", "power", "18", [13], "60-77"),
 13: ("1.8", "Pressure", "pressure", "18", [14], "78-84"),
 14: ("2.1.1", "States of Matter", "states-of-matter", "18", [17], "86-99"),
 15: ("2.1.2", "Particle Model", "particle-model", "19", [17], "86-99"),
 16: ("2.1.3", "Gases and the Absolute Scale of Temperature", "gases-absolute-temperature", "19", [17], "86-99"),
 17: ("2.2.1", "Thermal Expansion of Solids, Liquids and Gases", "thermal-expansion", "20", [18], "100-114"),
 18: ("2.2.2", "Specific Heat Capacity", "specific-heat-capacity", "20", [18], "100-114"),
 19: ("2.2.3", "Melting, Boiling and Evaporation", "melting-boiling-evaporation", "20", [18], "100-114"),
 20: ("2.3.1", "Conduction", "conduction", "21", [19], "115-126"),
 21: ("2.3.2", "Convection", "convection", "21", [19], "115-126"),
 22: ("2.3.3", "Radiation", "radiation", "21", [19], "115-126"),
 23: ("2.3.4", "Consequences of Thermal Energy Transfer", "consequences-thermal-transfer", "22", [19], "115-126"),
 24: ("3.1", "General Properties of Waves", "general-properties-of-waves", "23", [21], "128-135"),
 25: ("3.2.1", "Reflection of Light", "reflection-of-light", "24", [22], "136-159"),
 26: ("3.2.2", "Refraction of Light", "refraction-of-light", "25", [22], "136-159"),
 27: ("3.2.3", "Thin Lenses", "thin-lenses", "25", [22], "136-159"),
 28: ("3.2.4", "Dispersion of Light", "dispersion-of-light", "25", [22], "136-159"),
 29: ("3.3", "Electromagnetic Spectrum", "electromagnetic-spectrum", "26", [23], "160-167"),
 30: ("3.4", "Sound", "sound", "27", [24], "167-174"),
 31: ("4.1", "Simple Phenomena of Magnetism", "magnetism", "28", [27], "176-183"),
 32: ("4.2.1", "Electric Charge", "electric-charge", "29", [28], "184-208"),
 33: ("4.2.2", "Electric Current", "electric-current", "29", [28], "184-208"),
 34: ("4.2.3", "Electromotive Force and Potential Difference", "emf-and-pd", "30", [28], "184-208"),
 35: ("4.2.4", "Resistance", "resistance", "30", [28], "184-208"),
 36: ("4.2.5", "Electrical Energy and Electrical Power", "electrical-energy-power", "30", [28], "184-208"),
 37: ("4.3.1", "Circuit Diagrams and Circuit Components", "circuit-diagrams", "31", [29], "209-221"),
 38: ("4.3.2", "Series and Parallel Circuits", "series-and-parallel", "31", [29], "209-221"),
 39: ("4.3.3", "Action and Use of Circuit Components", "circuit-components", "32", [29], "209-221"),
 40: ("4.4", "Electrical Safety", "electrical-safety", "32", [31], "222-229"),
 41: ("4.5.1", "Electromagnetic Induction", "electromagnetic-induction", "33", [32], "229-250"),
 42: ("4.5.2", "The a.c. Generator", "ac-generator", "33", [32], "229-250"),
 43: ("4.5.3", "Magnetic Effect of a Current", "magnetic-effect-of-current", "33", [32], "229-250"),
 44: ("4.5.4", "Force on a Current-carrying Conductor", "force-on-conductor", "34", [32], "229-250"),
 45: ("4.5.5", "The d.c. Motor", "dc-motor", "34", [32], "229-250"),
 46: ("4.5.6", "The Transformer", "transformer", "34", [32], "229-250"),
 47: ("5.1.1", "The Atom", "the-atom", "35", [34], "252-259"),
 48: ("5.1.2", "The Nucleus", "the-nucleus", "35", [34], "252-259"),
 49: ("5.2.1", "Detection of Radioactivity", "detection-of-radioactivity", "36", [35], "260-275"),
 50: ("5.2.2", "The Three Types of Nuclear Emission", "nuclear-emissions", "36", [35], "260-275"),
 51: ("5.2.3", "Radioactive Decay", "radioactive-decay", "37", [35], "260-275"),
 52: ("5.2.4", "Half-life", "half-life", "37", [35], "260-275"),
 53: ("5.2.5", "Safety Precautions", "safety-precautions", "38", [35], "260-275"),
 54: ("6.1.1", "The Earth", "the-earth", "38", [38], "276-285"),
 55: ("6.1.2", "The Solar System", "the-solar-system", "39", [38], "276-285"),
 56: ("6.2.1", "The Sun as a Star", "sun-as-a-star", "40", [39], "286-294"),
 57: ("6.2.2", "Stars", "stars", "41", [39], "286-294"),
 58: ("6.2.3", "The Universe", "the-universe", "42", [39], "286-294"),
}

def topic_of(n):
    for t in TOPICS:
        if t[2] <= n <= t[3]:
            return t
    raise KeyError(n)

def folder(n):
    """Figure folder in the repo, e.g. l01-physical-quantities"""
    return "l%02d-%s" % (n, L[n][2])

def filename(n):
    """Canvas lesson file, e.g. t1-lesson-01-physical-quantities.html"""
    return "t%d-lesson-%02d-%s.html" % (topic_of(n)[0], n, L[n][2])

LAST_OF_TOPIC = {t[3] for t in TOPICS}

if __name__ == "__main__":
    assert sorted(L) == list(range(1, 59))
    for t in TOPICS:
        print("Topic %d %s: lessons %d-%d (%d)" % (t[0], t[1], t[2], t[3], t[3] - t[2] + 1))
