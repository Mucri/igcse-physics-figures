import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 54
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 54.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.1.1", name="The Earth", page="38",
    core=[("Know that the Earth is a planet that rotates on its axis, which is tilted, once in approximately 24 hours, and use this to explain observations of the apparent daily motion of the Sun and the periodic cycle of day and night", ""),
          ("Know that the Earth orbits the Sun once in approximately 365 days and use this to explain the periodic nature of the seasons", ""),
          ("Know that it takes approximately one month for the Moon to orbit the Earth and use this to explain the periodic nature of the Moon&rsquo;s cycle of phases", "")],
    ext=[("Define average orbital speed from the equation <em>v</em> = 2&pi;<em>r</em> / <em>T</em> where <em>r</em> is the average radius of the orbit and <em>T</em> is the orbital period; recall and use this equation", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 1, 2 and 25 you need:") +
    ul(["speed = distance &divide; time, and converting units of time into seconds",
        "light travels in straight lines and is reflected from surfaces",
        "standard form, and the circumference of a circle, 2&pi;<em>r</em>"]))

intro = card(h2("Introduction") +
    p("If you write your address and keep going, the list grows: street, town, country, continent, the Earth&hellip; and then the Solar System, the Milky Way and the Universe. In 1990 the Voyager 1 spacecraft, about 6 billion kilometres away, turned its camera back and photographed the Earth as a single pale blue dot.") +
    p("Every day, every year and every month on that dot is set by motion: the Earth spinning, the Earth travelling around the Sun and the Moon travelling around the Earth. For thousands of years people explained the Sun crossing the sky with gods and chariots; it was not until the 16th century that astronomers showed that the Earth orbits the Sun.") +
    p("In this lesson you will use the Earth&rsquo;s rotation to explain day and night, its orbit and tilt to explain the seasons, and the Moon&rsquo;s orbit to explain its phases. Extended candidates will also calculate orbital speeds."))

s1 = card(h2("1. Day and Night: the Earth&rsquo;s Rotation") +
    p("The Earth is a planet that <strong>rotates on its axis</strong> once in approximately <strong>24 hours</strong>. The axis is an imaginary line through the North and South Poles, and it is <strong>tilted</strong>.") +
    ul(["At any moment, the half of the Earth facing the Sun has <strong>day</strong> and the other half has <strong>night</strong>.",
        "As the Earth turns, each place is carried from the dark half into the light (sunrise) and later back into the dark (sunset), so day and night repeat every 24 hours.",
        "The Earth turns from west to east, so the Sun <strong>appears</strong> to rise in the east, move across the sky and set in the west. It is the Earth that moves, not the Sun."]) +
    fig("fig54-1-day-night.png", 1, "The half of the Earth facing the Sun has day; the other half has night. The Earth spins once in about 24 hours.",
        "Parallel orange rays from the Sun on the left strike the Earth. The left half of the Earth, facing the Sun, is blue and labelled day; the right half is dark and labelled night. A dashed tilted axis passes through the Earth and a white curved arrow shows its spin.", 720) +
    worked(1, p("The Earth turns through 360&deg; in 24 hours. Calculate the angle through which the Sun appears to move across the sky in one hour."),
           p("Angle per hour = 360&deg; &divide; 24 = <strong>15&deg;</strong> per hour.") +
           p("Check: 15&deg; &times; 24 = 360&deg;.", "color:#4A5568;")) +
    note("Take care", "Day and night are caused by the Earth&rsquo;s <strong>rotation</strong> (spin), not by its orbit around the Sun."))

s2 = card(h2("2. The Seasons: the Earth&rsquo;s Orbit and Tilt") +
    p("The Earth <strong>orbits the Sun</strong> once in approximately <strong>365 days</strong> (one year). Its axis is tilted at about 23&frac12;&deg; and points the same way in space throughout the orbit, so:") +
    ul(["In <strong>June</strong> the northern hemisphere is tilted <strong>towards</strong> the Sun. The Sun is higher in the sky, its rays are more concentrated and days are longer: summer in the north, winter in the south.",
        "In <strong>December</strong> the northern hemisphere is tilted <strong>away</strong> from the Sun: winter in the north, summer in the south.",
        "In between come spring and autumn. The cycle repeats every year because each orbit takes about 365 days.",
        "Places near the equator get similar sunlight all year, so they have little seasonal change in temperature."]) +
    fig("fig54-2-seasons.png", 2, "The tilted axis points the same way all year. In June the northern hemisphere leans towards the Sun (northern summer); in December it leans away (northern winter).",
        "An oval orbit around the Sun with the Earth on the left labelled June and on the right labelled December. In both the axis leans to the right by the same angle with N at the top: in June the north is tilted towards the Sun, giving summer in the north and winter in the south; in December the north is tilted away, giving winter in the north and summer in the south.", 760) +
    worked(2, p("When it is summer in Sydney, Australia, it is winter in Toronto, Canada. Explain why."),
           p("Sydney is in the southern hemisphere and Toronto in the northern hemisphere. The Earth&rsquo;s axis is tilted, so at that time of the orbit (December) the southern hemisphere is tilted <strong>towards</strong> the Sun and the northern hemisphere <strong>away</strong> from it.") +
           p("Sydney receives more direct sunlight for longer each day (summer); Toronto receives less (winter).") +
           p("Check: six months later the tilt is reversed and so are the seasons.", "color:#4A5568;")) +
    note("Take care", "The seasons are <strong>not</strong> caused by the Earth being closer to the Sun in summer. They are caused by the <strong>tilt</strong> of the axis; in fact the Earth is closest to the Sun in early January, during the northern winter."))

s3 = card(h2("3. The Moon and Its Phases") +
    p("The Moon <strong>orbits the Earth</strong> in approximately <strong>one month</strong>. (The word &lsquo;month&rsquo; comes from &lsquo;Moon&rsquo;.) The Moon gives out no light of its own: we see it because it <strong>reflects sunlight</strong>.") +
    ul(["The Sun always lights up the half of the Moon facing it.",
        "As the Moon moves around its orbit, we see different amounts of that lit half from the Earth. These different shapes are the <strong>phases</strong> of the Moon: new moon, crescent, quarter, gibbous, full moon, and back again.",
        "One complete cycle of phases takes about a month (29&frac12; days), so the phases repeat every month."]) +
    fig("fig54-3-moon-phases.png", 3, "Inner ring: the Moon at eight points in its monthly orbit, always half lit by sunlight from the right. Outer ring: how each looks from the Earth. You do not need to learn the names of the phases.",
        "Sunlight arrives from the right. The Earth is at the centre with eight Moons around it on a dashed orbit, each half lit on the side facing the Sun. Outside, the view from Earth at each position: new moon (dark) on the Sun side, then waxing crescent, first quarter (right half lit), waxing gibbous, full moon (fully lit) on the far side, waning gibbous, third quarter (left half lit) and waning crescent.", 760) +
    worked(3, p("At full moon, where is the Moon compared with the Earth and the Sun? Explain why it looks fully lit."),
           p("The Moon is on the <strong>opposite side of the Earth from the Sun</strong>.") +
           p("The half of the Moon lit by the Sun is then the half facing the Earth, so we see the whole lit face.") +
           p("Check: at new moon the Moon is between the Earth and the Sun, and its lit half faces away from us.", "color:#4A5568;")) +
    note("Take care", "The phases are <strong>not</strong> caused by the Earth&rsquo;s shadow falling on the Moon; that is a lunar eclipse, which happens only occasionally."))

s4 = card(h2("4. Orbital Speed (Supplement)") +
    p("In one orbit an object travels once around a (nearly) circular path of circumference 2&pi;<em>r</em>, in a time called the <strong>orbital period</strong> <em>T</em>. So its <strong>average orbital speed</strong> is:") +
    formula("<em>v</em> = 2&pi;<em>r</em> / <em>T</em>", "<em>r</em> = average radius of the orbit (m); <em>T</em> = orbital period (s); <em>v</em> in m/s") +
    worked(4, p("The average distance from the Earth to the Sun is 1.5 &times; 10<sup>11</sup> m. Calculate the Earth&rsquo;s average orbital speed. Take one year as 365 days."),
           p("<em>T</em> = 365 &times; 24 &times; 60 &times; 60 = 31 536 000 s.") +
           p("<em>v</em> = 2&pi; &times; 1.5 &times; 10<sup>11</sup> &divide; 31 536 000 = <strong>29 900 m/s</strong> (about 30 km/s).") +
           p("Check: that is over 100 000 km every hour.", "color:#4A5568;")) +
    worked(5, p("The Moon orbits the Earth at an average radius of 3.84 &times; 10<sup>8</sup> m with a period of 27.3 days. Calculate its average orbital speed."),
           p("<em>T</em> = 27.3 &times; 86 400 = 2.36 &times; 10<sup>6</sup> s.") +
           p("<em>v</em> = 2&pi; &times; 3.84 &times; 10<sup>8</sup> &divide; 2.36 &times; 10<sup>6</sup> = <strong>1020 m/s</strong> (about 1.0 km/s).") +
           p("Check: 1 day = 24 &times; 3600 = 86 400 s.", "color:#4A5568;")) +
    note("Take care", "Convert <em>T</em> into <strong>seconds</strong> and <em>r</em> into <strong>metres</strong> before using <em>v</em> = 2&pi;<em>r</em>/<em>T</em>."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;It is summer when the Earth is closest to the Sun.&rdquo;",
     "The seasons are caused by the <strong>tilt</strong> of the Earth&rsquo;s axis. The two hemispheres have opposite seasons at the same time, which distance could not explain."),
    ("&ldquo;The phases of the Moon are caused by the Earth&rsquo;s shadow.&rdquo;",
     "The phases depend on how much of the Moon&rsquo;s <strong>sunlit half</strong> we can see from the Earth as the Moon moves around its orbit.")])

apps = applications([
    ("Time zones", "Because the Earth turns 15&deg; per hour, the world is divided into time zones roughly 15&deg; of longitude wide."),
    ("Solar panels", "Panels are tilted to face the Sun; their best angle depends on the latitude and the season."),
    ("Tides", "The Moon&rsquo;s gravity causes ocean tides, and the highest tides come near new moon and full moon."),
    ("Calendars", "Many calendars, such as the Islamic and Chinese calendars, use months based on the Moon&rsquo;s cycle of phases.")])

summ = summary([
    "The Earth rotates on its tilted axis once in about 24 hours, causing day and night and the apparent daily motion of the Sun across the sky.",
    "The Earth orbits the Sun once in about 365 days; because the axis is tilted, each hemisphere is tilted towards the Sun for part of the year, causing the seasons.",
    "The Moon orbits the Earth in about one month; we see different amounts of its sunlit half, causing the monthly cycle of phases.",
    "Supplement: average orbital speed <em>v</em> = 2&pi;<em>r</em>/<em>T</em>."])

prac = practice([
    (p("Explain why the Sun appears to rise in the east and set in the west."),
     "The Earth rotates on its axis (from west to east) once every 24 hours; as it turns, places are carried into and out of the half facing the Sun, so the Sun appears to move across the sky from east to west."),
    (p("State approximately how long it takes for (a) the Earth to rotate once on its axis (b) the Earth to orbit the Sun (c) the Moon to orbit the Earth."),
     "(a) 24 hours (one day). &nbsp;(b) 365 days (one year). &nbsp;(c) About one month."),
    (p("Explain why the northern hemisphere has summer in June."),
     "The Earth&rsquo;s axis is tilted; in June the northern hemisphere is tilted towards the Sun, so the Sun is higher in the sky, its rays are more concentrated and the days are longer."),
    (p("Explain why we see the Moon go through a cycle of phases each month."),
     "The Moon reflects sunlight; the Sun always lights half of it. As the Moon orbits the Earth (about once a month) we see different amounts of the lit half, so its shape appears to change, and the cycle repeats every month."),
    (p("(Supplement) The International Space Station orbits at an average radius of 6.78 &times; 10<sup>6</sup> m from the centre of the Earth, once every 92 minutes. Calculate its average orbital speed."),
     "<em>T</em> = 92 &times; 60 = 5520 s. <em>v</em> = 2&pi; &times; 6.78 &times; 10<sup>6</sup> &divide; 5520 = 7700 m/s (7.7 km/s).")])

book = bookrefs([dict(section="Topic 6.1 <em>Earth and the Solar System</em>, 6.1.1 The Earth: rotation, orbit, seasons and the Moon", pages="276&ndash;285")])
res = resources(book, "6.1.1", "38")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 55: The Solar System",
                     "You will meet the planets and other bodies of the Solar System, how it formed, and the gravity that holds it together.")]
HTML = lesson(N, "The Earth", "Topic 6: Space Physics &middot; Lesson 54", parts)
