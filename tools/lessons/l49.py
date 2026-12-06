import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 49
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 49.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="5.2.1", name="Detection of radioactivity", page="36",
    core=[("Know what is meant by background radiation", ""),
          ("Know the sources that make a significant contribution to background radiation including:<br>(a) radon gas (in the air)<br>(b) rocks and buildings<br>(c) food and drink<br>(d) cosmic rays", ""),
          ("Know that ionising nuclear radiation can be measured using a detector connected to a counter", ""),
          ("Use count rate measured in counts / s or counts / minute", "")],
    ext=[("Use measurements of background radiation to determine a corrected count rate", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 47 and 48 you need:") +
    ul(["the structure of the atom and nucleus, and how atoms become ions",
        "nuclide notation and isotopes",
        "how to calculate a rate: quantity divided by time"]))

intro = card(h2("Introduction") +
    p("Hold a radiation detector anywhere on Earth, even in an empty room far from any laboratory, and it will click every few seconds. Ionising radiation is all around us, all the time, coming from the air we breathe, the ground beneath us, our food and even outer space.") +
    p("Most of this radiation is natural and at levels far too low to harm us. But when scientists measure the radiation from a particular source, they must allow for it, or their results will be wrong.") +
    p("In this lesson you will learn what background radiation is and where it comes from, how radiation is detected and counted, and how to use count rates. Extended candidates will also correct a count rate for background radiation."))

s1 = card(h2("1. Background Radiation") +
    p("<strong>Background radiation</strong> is the ionising radiation that is present all the time, everywhere, from natural and artificial sources. The main sources that contribute to it are:") +
    ul(["<strong>Radon gas in the air</strong>: a radioactive gas that seeps out of rocks and soil, especially granite, and can collect in buildings. It is usually the largest single source.",
        "<strong>Rocks and buildings</strong>: the ground and building materials such as granite, brick and concrete contain small amounts of radioactive elements such as uranium, thorium and potassium-40.",
        "<strong>Food and drink</strong>: everything we eat and drink contains small amounts of radioactive isotopes, for example potassium-40 in bananas and carbon-14 in all living things.",
        "<strong>Cosmic rays</strong>: high-energy particles from the Sun and outer space. Their effect is greater at high altitude, so aircraft crews and people in mountain cities receive more."]) +
    p("Artificial sources, mainly medical X-rays and scans, add to this. The nuclear industry and fallout from past weapons tests contribute very little.") +
    fig("fig49-1-background-sources.png", 1, "Approximate shares of the average radiation dose people receive each year from each source. Natural sources make up about four-fifths.",
        "Pie chart: radon gas in the air 42 per cent, rocks and buildings 16 per cent, cosmic rays 13 per cent, food and drink 10 per cent, medical 20 per cent, other including the nuclear industry under 1 per cent. Note: approximate world averages that vary greatly from place to place.", 700) +
    note("Take care", "Background radiation is <strong>always</strong> present; you cannot switch it off. Most of it comes from <strong>natural</strong> sources, with radon the largest."))

s2 = card(h2("2. Detecting and Counting Radiation") +
    p("Ionising radiation cannot be seen, heard or felt, so it is measured with a <strong>detector connected to a counter</strong>. The most common detector is a <strong>Geiger&ndash;M&uuml;ller (GM) tube</strong>. Each time an alpha particle, beta particle or gamma ray enters the tube and ionises the gas inside, a small pulse of current is produced. The counter adds up the pulses; a loudspeaker may also give a &lsquo;click&rsquo; for each one.") +
    fig("fig49-2-gm-tube-counter.png", 2, "A Geiger&ndash;M&uuml;ller tube connected to a counter. The thin window at the end lets even weakly penetrating radiation enter.",
        "A radioactive source on the left with dashed red lines going into the thin orange mica window of a long GM tube, which is connected by two wires to a counter box showing 0473. Labels: counts each particle or ray detected; count rate = counts divided by time.", 700) +
    p("The <strong>count rate</strong> is the number of counts recorded per unit time:") +
    formula("count rate = number of counts &divide; time", "measured in counts/s or counts/minute") +
    worked(1, p("A GM tube and counter record 1800 counts in 5.0 minutes. Calculate the count rate in (a) counts/minute (b) counts/s."),
           p("(a) count rate = 1800 &divide; 5.0 = <strong>360 counts/minute</strong>.") +
           p("(b) 5.0 minutes = 5.0 &times; 60 = 300 s, so count rate = 1800 &divide; 300 = <strong>6.0 counts/s</strong>.") +
           p("Check: 360 counts/minute &divide; 60 = 6.0 counts/s.", "color:#4A5568;")) +
    note("Take care", "Check the units of time: to change counts/minute into counts/s, <strong>divide by 60</strong>."))

s3 = card(h2("3. Correcting for Background Radiation (Supplement)") +
    p("A detector near a radioactive source counts the radiation from the source <strong>plus</strong> background radiation. To find the count rate due to the source alone, first measure the background count rate with the source removed, then subtract it:") +
    formula("corrected count rate = measured count rate &minus; background count rate") +
    p("Radioactive emission is random, so the background count changes from one minute to the next. It should be measured over a long time (several minutes) and an average taken.") +
    fig("fig49-3-background-counts.png", 3, "Background counts recorded in ten successive minutes with no source present. The counts vary randomly about a mean of 24 counts/minute.",
        "Bar chart of background counts in minutes 1 to 10: 28, 20, 25, 24, 23, 23, 19, 26, 26, 26. A red dashed line marks the mean of 24 counts per minute.", 700) +
    worked(2, p("The background counts in Figure 49.3 total 240 in 10 minutes. With a source placed near the tube, 3240 counts are recorded in 3.0 minutes. Calculate the corrected count rate."),
           p("Background count rate = 240 &divide; 10 = 24 counts/minute.") +
           p("Measured count rate = 3240 &divide; 3.0 = 1080 counts/minute.") +
           p("Corrected count rate = 1080 &minus; 24 = <strong>1056 counts/minute</strong>.") +
           p("Check: both rates are in counts/minute before subtracting.", "color:#4A5568;")) +
    note("Take care", "Only subtract count <strong>rates</strong> measured in the <strong>same units</strong> (both counts/s or both counts/minute)."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Background radiation comes mainly from nuclear power stations and nuclear weapons.&rdquo;",
     "Most background radiation is <strong>natural</strong>: radon gas, rocks and buildings, food and drink, and cosmic rays. The nuclear industry contributes well under 1%."),
    ("&ldquo;If no source is present, a GM tube should read zero.&rdquo;",
     "A detector always records some counts from <strong>background radiation</strong>, and the number varies randomly from minute to minute.")])

apps = applications([
    ("Radon testing", "In regions with granite rock, homes are tested for radon and fitted with ventilation if levels are high."),
    ("Flight crews", "Airline pilots and cabin crew receive extra cosmic radiation at cruising altitude, so their annual dose is monitored."),
    ("Radiation monitoring", "Networks of detectors around the world measure background levels continuously and can spot a release from an accident."),
    ("Prospecting", "Geologists use portable detectors to find rocks containing uranium and thorium by their higher count rates.")])

summ = summary([
    "Background radiation is the ionising radiation present all the time, everywhere.",
    "Its main sources are radon gas in the air, rocks and buildings, food and drink, and cosmic rays (plus artificial sources such as medical X-rays).",
    "Ionising radiation is measured with a detector, such as a GM tube, connected to a counter.",
    "Count rate = number of counts &divide; time, in counts/s or counts/minute.",
    "Supplement: corrected count rate = measured count rate &minus; background count rate."])

prac = practice([
    (p("(a) State what is meant by background radiation. (b) Name two natural sources of background radiation."),
     "(a) Ionising radiation that is present all the time, everywhere, from natural and artificial sources. &nbsp;(b) Any two of: radon gas in the air; rocks and buildings; food and drink; cosmic rays."),
    (p("A detector records 2700 counts in 3.0 minutes. Calculate the count rate in (a) counts/minute (b) counts/s."),
     "(a) 2700 &divide; 3.0 = 900 counts/minute. &nbsp;(b) 2700 &divide; 180 = 15 counts/s."),
    (p("Name the equipment used to measure ionising radiation in a school laboratory, and explain why it records counts even when no source is nearby."),
     "A Geiger&ndash;M&uuml;ller tube (detector) connected to a counter. It records background radiation, which is present everywhere all the time."),
    (p("(Supplement) The background count rate in a laboratory is 0.40 counts/s. With a source in place the measured count rate is 15 counts/s. Calculate the corrected count rate."),
     "15 &minus; 0.40 = 14.6 counts/s (about 15 counts/s)."),
    (p("(Supplement) A student records 240 counts in 10 minutes with no source present, then measures a count rate of 45 counts/minute with a source in place.") +
     p("(a) Calculate the corrected count rate. &nbsp;(b) Explain why the background count was recorded over 10 minutes rather than 1 minute."),
     "(a) Background = 240 &divide; 10 = 24 counts/minute; corrected = 45 &minus; 24 = 21 counts/minute. &nbsp;(b) Emission is random, so counts vary from minute to minute; counting for longer and averaging gives a more reliable value.")])

book = bookrefs([dict(section="Topic 5.2 <em>Radioactivity</em>, 5.2.1 Detection of radioactivity: background radiation, detectors and count rate", pages="260&ndash;275")])
res = resources(book, "5.2.1", "36")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 50: The Three Types of Nuclear Emission",
                     "You will compare alpha, beta and gamma radiation: their nature, ionising effects and penetrating abilities, and (Extended) how fields deflect them.")]
HTML = lesson(N, "Detection of Radioactivity", "Topic 5: Nuclear Physics &middot; Lesson 49", parts)
