import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 52
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 52.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.2.4", name="Half-life", page="37",
    core=[("Define the half-life of a particular isotope as the time taken for half the nuclei of that isotope in any sample to decay; recall and use this definition in simple calculations, which might involve information in tables or decay curves (calculations will not include background radiation)", "")],
    ext=[("Calculate half-life from data or decay curves from which background radiation has not been subtracted", ""),
         ("Explain how the type of radiation emitted and the half-life of an isotope determine which isotope is used for applications including:<br>(a) household fire (smoke) alarms<br>(b) irradiating food to kill bacteria<br>(c) sterilisation of equipment using gamma rays<br>(d) measuring and controlling thicknesses of materials with the choice of radiations used linked to penetration and absorption<br>(e) diagnosis and treatment of cancer using gamma rays", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 49, 50 and 51 you need:") +
    ul(["count rate, and (Supplement) correcting a count rate for background radiation",
        "the ionising and penetrating abilities of alpha, beta and gamma radiation",
        "that radioactive decay is spontaneous and random"]))

intro = card(h2("Introduction") +
    p("Nobody can say when a particular radioactive nucleus will decay. Yet for a sample of millions of nuclei, physicists can say exactly how long it will take for half of them to decay, and they get the same answer every time.") +
    p("This time, the <strong>half-life</strong>, ranges from a tiny fraction of a second for some isotopes to billions of years for others. It decides how long a radioactive source stays useful, how long waste stays dangerous and how archaeologists date ancient objects.") +
    p("In this lesson you will define half-life and use it in calculations with tables and decay curves. Extended candidates will also find half-lives from data that include background radiation and see how half-life and type of radiation decide which isotope is used for each job."))

s1 = card(h2("1. What Is Half-life?") +
    p("The <strong>half-life</strong> of a particular isotope is the time taken for <strong>half the nuclei</strong> of that isotope in any sample to decay.") +
    p("Because the number of decays per second depends on how many undecayed nuclei are left, the <strong>count rate</strong> (activity) of the sample also halves in one half-life. After each half-life, whatever is left halves again:") +
    table(["Number of half-lives", "0", "1", "2", "3", "4"], [
        ["Fraction of nuclei left", "1", "&frac12;", "&frac14;", "&#8539;", "1/16"],
        ["Percentage left", "100%", "50%", "25%", "12.5%", "6.25%"]]) +
    fig("fig52-1-cobalt-decay-curve.png", 1, "The decay curve of cobalt-60. The time taken to fall from 100% to 50% is the same as from 50% to 25%, or from 25% to 12.5%: the half-life, 5.27 years.",
        "Graph of percentage of cobalt-60 nuclei left against time in years from 0 to 22. The curve falls from 100 per cent, reaching 50 per cent at 5.27 years, 25 per cent at 10.5 years and 12.5 per cent at 15.8 years, with dashed construction lines to both axes.", 720) +
    p("<strong>Study skill:</strong> to read a half-life accurately from a decay curve, measure the time for <strong>several</strong> half-lives (say three) and divide by that number.") +
    note("Take care", "The sample does <strong>not</strong> all decay in two half-lives: after two half-lives a quarter is still left."))

s2 = card(h2("2. Half-life Calculations") +
    p("Count the number of halvings, then link it to the time:") +
    formula("time = number of half-lives &times; half-life") +
    worked(1, p("The mass of a radioactive isotope in a sample is 32 g. After 12 years only 2 g of the isotope is left. Calculate its half-life."),
           p("32 g &rarr; 16 g &rarr; 8 g &rarr; 4 g &rarr; 2 g: that is <strong>4 half-lives</strong>.") +
           p("Half-life = 12 years &divide; 4 = <strong>3 years</strong>.") +
           p("Check: 32 &times; (&frac12;)<sup>4</sup> = 32 &divide; 16 = 2 g.", "color:#4A5568;")) +
    fig("fig52-2-count-rate-curve.png", 2, "A count-rate decay curve. The count rate halves from 16 000 to 8000 counts per minute in 8 days, and from 8000 to 4000 in the next 8 days.",
        "Graph of count rate in counts per minute against time in days from 0 to 40. The curve starts at 16 000, passes 8000 at 8 days and 4000 at 16 days, with dashed construction lines.", 720) +
    worked(2, p("Use Figure 52.2 to find the half-life of the sample, then predict the count rate after 32 days."),
           p("The count rate falls from 16 000 to 8000 counts/minute in <strong>8 days</strong>, and from 8000 to 4000 in a further 8 days, so the half-life is <strong>8 days</strong>.") +
           p("32 days = 32 &divide; 8 = 4 half-lives: 16 000 &divide; 2<sup>4</sup> = 16 000 &divide; 16 = <strong>1000 counts/minute</strong>.") +
           p("Check: 16 000 &rarr; 8000 &rarr; 4000 &rarr; 2000 &rarr; 1000.", "color:#4A5568;")) +
    note("Take care", "Any quantity proportional to the number of undecayed nuclei (mass, count rate, number of nuclei, percentage left) gives the same half-life."))

s3 = card(h2("3. Half-life When Background Has Not Been Subtracted (Supplement)") +
    p("Real measurements include background radiation. Before finding a half-life, <strong>subtract the background count rate</strong> from each reading; only the source&rsquo;s own count rate halves in each half-life. The measured count rate levels off at the background value, not at zero.") +
    fig("fig52-3-background-not-subtracted.png", 3, "Measured count rate including a background of 20 counts/minute. The source&rsquo;s own count rate halves from 400 to 200 in 4.0 minutes, so the measured count rate falls from 420 to 220.",
        "Graph of measured count rate against time in minutes from 0 to 20. Points at 420, 220, 120, 70 and 45 counts per minute at 0, 4, 8, 12 and 16 minutes lie on a curve that levels towards a dashed background line at 20 counts per minute. The point at 4 minutes is labelled 220 = 200 + 20: half-life 4.0 min.", 720) +
    worked(3, p("A source gives measured count rates of 420 counts/minute at the start and 220 counts/minute after 4.0 minutes. The background count rate is 20 counts/minute. Find the half-life."),
           p("Corrected count rates: 420 &minus; 20 = 400 and 220 &minus; 20 = 200 counts/minute.") +
           p("The source&rsquo;s count rate has halved, so the half-life is <strong>4.0 minutes</strong>.") +
           p("Check: halving the measured 420 to 210 would wrongly give about 4.3 minutes.", "color:#4A5568;")) +
    note("Take care", "Subtract background <strong>first</strong>, then halve. Never halve the measured reading."))

s4 = card(h2("4. Choosing an Isotope for a Job (Supplement)") +
    p("Two things decide which radioactive isotope is used: the <strong>type of radiation</strong> it emits (how far it must penetrate and how much it ionises) and its <strong>half-life</strong> (long enough to last the job, short enough not to stay dangerous).") +
    table(["Application", "Radiation", "Half-life", "Reason"], [
        ["Household smoke alarm", "alpha (americium-241)", "long (432 years)", "Alpha strongly ionises the air between two plates, giving a current; smoke absorbs the alpha particles and the drop in current sets off the alarm. Alpha cannot escape the casing. A long half-life means the source never needs replacing."],
        ["Irradiating food", "gamma (e.g. cobalt-60)", "long (5.27 years)", "Gamma penetrates the packed food and kills bacteria, so food keeps longer; the food does not become radioactive. A long half-life gives a steady source."],
        ["Sterilising equipment", "gamma (e.g. cobalt-60)", "long", "Gamma passes through sealed packaging to kill bacteria on syringes and instruments, which stay sterile in the pack. The source does not need replacing often."],
        ["Measuring and controlling thickness", "beta for paper, plastic and thin metal (gamma for thick steel)", "long (e.g. strontium-90, 29 years)", "The amount of beta passing through depends on the thickness: alpha would be stopped completely and gamma would pass almost unchanged. A long half-life means changes in count rate are due to thickness, not decay."],
        ["Diagnosis of cancer (tracers)", "gamma (e.g. technetium-99m)", "short (6 hours)", "Gamma escapes the body to be detected by a camera and is weakly ionising; a short half-life keeps the patient&rsquo;s dose low but lasts long enough for the scan."],
        ["Treatment of cancer", "gamma (e.g. cobalt-60)", "long", "Beams of gamma from several directions penetrate deep into the body and meet at the tumour, killing cancer cells."]]) +
    worked(4, p("A factory makes aluminium foil 0.1 mm thick. Explain which type of radiation, and what half-life, should be used to monitor its thickness."),
           p("<strong>Beta</strong>: alpha would be completely stopped by the foil, so the count would not change with thickness; gamma would pass through almost unaffected. Beta is partly absorbed, so the count rate changes noticeably when the thickness changes.") +
           p("A <strong>long half-life</strong> (years): the count rate from the source then stays steady, so any change in the reading is caused by a change in thickness, and the source does not need replacing often.") +
           p("Check: feedback from the detector adjusts the rollers when the count rate rises (too thin) or falls (too thick).", "color:#4A5568;")) +
    note("Take care", "Answer both parts: the <strong>radiation</strong> (linked to penetration and ionisation) <strong>and</strong> the <strong>half-life</strong> (linked to how long the source must last or how long it stays in a body)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;After two half-lives all of the radioactive material has decayed.&rdquo;",
     "Each half-life halves what is <strong>left</strong>: after two half-lives a quarter remains, after three an eighth, and so on."),
    ("&ldquo;Half-life is half the time it takes for a sample to decay completely.&rdquo;",
     "Half-life is the time for <strong>half the nuclei</strong> to decay; in theory the decay never quite finishes.")])

apps = applications([
    ("Radiocarbon dating", "Carbon-14 has a half-life of about 5700 years, so the fraction left in wood or bone dates objects up to about 50 000 years old."),
    ("Medical scans", "Technetium-99m&rsquo;s six-hour half-life is long enough for a scan but short enough that little remains a day later."),
    ("Nuclear waste", "Some waste contains isotopes with half-lives of thousands of years, so it must be stored safely for a very long time."),
    ("Smoke alarms", "The americium-241 in a home smoke alarm decays so slowly that its source lasts far longer than the alarm.")])

summ = summary([
    "Half-life: the time taken for half the nuclei of an isotope in any sample to decay; the count rate also halves in one half-life.",
    "After <em>n</em> half-lives the fraction left is (&frac12;)<sup><em>n</em></sup>; time = number of half-lives &times; half-life.",
    "Read half-life from a decay curve as the time for any value to halve; using several half-lives gives a more accurate result.",
    "Supplement: subtract background from each reading before halving.",
    "Supplement: the isotope for a job is chosen by its radiation (penetration and ionisation) and its half-life (how long it must last or stay in the body)."])

prac = practice([
    (p("Define the half-life of a radioactive isotope."),
     "The time taken for half the nuclei of that isotope in any sample to decay."),
    (p("A sample has a count rate of 800 counts/minute. Its half-life is 5 days. Calculate the count rate after 20 days (ignore background radiation)."),
     "20 &divide; 5 = 4 half-lives; 800 &divide; 2<sup>4</sup> = 800 &divide; 16 = 50 counts/minute."),
    (p("A hospital receives 48 mg of an isotope with a half-life of 6.0 hours. Calculate the mass of the isotope left after one day."),
     "24 &divide; 6.0 = 4 half-lives: 48 &rarr; 24 &rarr; 12 &rarr; 6 &rarr; 3.0 mg."),
    (p("(Supplement) The background count rate is 30 counts/minute. A source gives a measured count rate of 990 counts/minute at the start and 270 counts/minute after 10 minutes. Calculate the half-life."),
     "Corrected: 990 &minus; 30 = 960 and 270 &minus; 30 = 240 counts/minute. 960 &rarr; 480 &rarr; 240 is 2 half-lives in 10 minutes, so the half-life is 5.0 minutes."),
    (p("(Supplement) A doctor wants to inject a radioactive tracer to show how well a patient&rsquo;s kidneys are working. Explain what type of radiation and what half-life the tracer should have."),
     "Gamma: it penetrates out of the body so it can be detected outside, and it is only weakly ionising, causing least damage to cells (alpha would not escape and is strongly ionising). A short half-life (hours): long enough for the test, but the activity falls quickly so the patient receives a small dose.")])

book = bookrefs([dict(section="Topic 5.2 <em>Radioactivity</em>, 5.2.4 Half-life: decay curves, half-life calculations and uses of radioactive isotopes", pages="260&ndash;275")])
res = resources(book, "5.2.4", "37")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 53: Safety Precautions",
                     "You will learn how ionising radiation affects living things and how radioactive materials are moved, used and stored safely.")]
HTML = lesson(N, "Half-life", "Topic 5: Nuclear Physics &middot; Lesson 52", parts)
