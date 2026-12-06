import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 58
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 58.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.2.3", name="The Universe", page="42",
    core=[("Know that the Milky Way is one of many billions of galaxies making up the Universe and that the diameter of the Milky Way is approximately 100 000 light-years", ""),
          ("Describe redshift as an increase in the observed wavelength of electromagnetic radiation emitted from receding stars and galaxies", ""),
          ("Know that the light emitted from distant galaxies appears redshifted in comparison with light emitted on the Earth", ""),
          ("Know that redshift in the light from distant galaxies is evidence that the Universe is expanding and supports the Big Bang Theory", "")],
    ext=[("Know that microwave radiation of a specific frequency is observed at all points in space around us and is known as cosmic microwave background radiation (CMBR)", ""),
         ("Explain that the CMBR was produced shortly after the Universe was formed and that this radiation has been expanded into the microwave region of the electromagnetic spectrum as the Universe expanded", ""),
         ("Know that the speed <em>v</em> at which a galaxy is moving away from the Earth can be found from the change in wavelength of the galaxy&rsquo;s starlight due to redshift", ""),
         ("Know that the distance <em>d</em> of a far galaxy can be determined using the brightness of a supernova in that galaxy", ""),
         ("Define the Hubble constant <em>H</em><sub>0</sub> as the ratio of the speed at which the galaxy is moving away from the Earth to its distance from the Earth; recall and use the equation <em>H</em><sub>0</sub> = <em>v</em> / <em>d</em>", ""),
         ("Know that the current estimate for <em>H</em><sub>0</sub> is 2.2 &times; 10<sup>&ndash;18</sup> per second", ""),
         ("Know that the equation <em>d</em> / <em>v</em> = 1 / <em>H</em><sub>0</sub> represents an estimate for the age of the Universe and that this is evidence for the idea that all the matter in the Universe was present at a single point", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 24, 29 and 57 you need:") +
    ul(["wavelength and frequency of waves, and the order of the electromagnetic spectrum",
        "galaxies, the Milky Way and light-years (Supplement: 1 light-year = 9.5 &times; 10<sup>15</sup> m)",
        "(Supplement) supernovae in the life cycle of a star"]))

intro = card(h2("Introduction") +
    p("In the 1920s most astronomers believed that the Milky Way was the whole Universe, and that the Universe had always existed, unchanging. Then Edwin Hubble, using the largest telescope of the time, showed that faint smudges in the sky were other galaxies, far beyond the Milky Way, and that almost all of them are moving away from us.") +
    p("That discovery changed our picture of everything. If the galaxies are rushing apart, then in the past they must have been closer together, and long ago everything must have started from a single point: the Big Bang.") +
    p("In this lesson you will meet the scale of the Universe and the evidence from redshift that it is expanding. Extended candidates will also study the cosmic microwave background radiation and use the Hubble constant to estimate the age of the Universe."))

s1 = card(h2("1. The Universe of Galaxies") +
    ul(["The Milky Way is about <strong>100 000 light-years</strong> in diameter: light takes about 100 000 years to cross it.",
        "The Milky Way is just one of <strong>many billions of galaxies</strong> that make up the Universe. The nearest large galaxy, Andromeda, is about 2.5 million light-years away.",
        "When we look at distant galaxies, we see light that left them millions or billions of years ago."]) +
    worked(1, p("The Milky Way is 100 000 light-years across. Light travels 9.5 &times; 10<sup>15</sup> m in one year. Calculate the diameter of the Milky Way in metres."),
           p("100 000 &times; 9.5 &times; 10<sup>15</sup> = 1 &times; 10<sup>5</sup> &times; 9.5 &times; 10<sup>15</sup> = <strong>9.5 &times; 10<sup>20</sup> m</strong>.") +
           p("Check: add the powers of ten: 5 + 15 = 20.", "color:#4A5568;")) +
    note("Take care", "Keep the order clear: star (the Sun) &lt; Solar System &lt; galaxy (the Milky Way) &lt; Universe (billions of galaxies)."))

s2 = card(h2("2. Redshift and the Expanding Universe") +
    p("Each element absorbs light of particular wavelengths, so the spectrum of a star or galaxy contains a pattern of dark lines. <strong>Redshift</strong> is an <strong>increase in the observed wavelength</strong> of electromagnetic radiation emitted from <strong>receding</strong> (moving away) stars and galaxies. The whole pattern of lines moves towards the red, long-wavelength end of the spectrum.") +
    fig("fig58-1-redshift.png", 1, "The same pattern of dark lines in light from a source on the Earth and in light from a distant galaxy. In the galaxy&rsquo;s light every line is at a longer wavelength: it is redshifted.",
        "Two rainbow spectra from 400 to 700 nanometres. The top one, light from a source on the Earth, has four dark lines at about 410, 434, 486 and 656 nanometres. The bottom one, light from a distant galaxy, has the same pattern of four lines each moved to a longer wavelength, at about 430, 456, 510 and 689 nanometres. Dashed arrows join each line to its shifted position.", 760) +
    ul(["Light from <strong>distant galaxies appears redshifted</strong> compared with light emitted on the Earth, so they are moving away from us.",
        "The further away a galaxy is, the greater its redshift, so the faster it is moving away.",
        "Every distant galaxy is moving away from every other: the <strong>Universe is expanding</strong>. Running the expansion backwards suggests that everything began at a single point about 14 billion years ago. This redshift evidence <strong>supports the Big Bang Theory</strong>."]) +
    fig("fig58-2-expanding.png", 2, "As the Universe expands, the galaxies move apart. Seen from any galaxy, all the others are moving away, and the more distant ones are moving away faster.",
        "Left, labelled earlier: a small group of blue galaxies with one red galaxy. An arrow labelled time points right. Right, labelled later: the same galaxies spread much further apart, each with a grey arrow pointing away from the red galaxy; the arrows are longer for more distant galaxies. Caption: red is our galaxy; every other galaxy moves away from it and the furthest move away fastest.", 760) +
    worked(2, p("A line in the spectrum of hydrogen has a wavelength of 656 nm when measured in a laboratory. In the light from a distant galaxy it is measured as 689 nm. (a) Calculate the change in wavelength. (b) What does this show about the galaxy?"),
           p("(a) 689 &minus; 656 = <strong>33 nm</strong> increase.") +
           p("(b) The wavelength has increased (redshift), so the galaxy is <strong>moving away</strong> from the Earth.") +
           p("Check: an increase in wavelength is a shift towards the red end of the spectrum.", "color:#4A5568;")) +
    note("Take care", "Redshift means the observed <strong>wavelength increases</strong> (frequency decreases). It does not mean the galaxy looks red."))

s3 = card(h2("3. Cosmic Microwave Background Radiation (Supplement)") +
    p("Microwave radiation of a specific frequency is observed at <strong>all points in space around us</strong>, coming equally from every direction. It is called the <strong>cosmic microwave background radiation (CMBR)</strong>.") +
    ul(["The CMBR was produced <strong>shortly after the Universe was formed</strong>, when the Universe was extremely hot and dense and filled with high-energy radiation.",
        "As the Universe <strong>expanded</strong>, the radiation was stretched to longer and longer wavelengths. It has now been expanded into the <strong>microwave</strong> region of the electromagnetic spectrum.",
        "The CMBR is strong evidence for the Big Bang Theory: it is the &lsquo;afterglow&rsquo; of the hot, early Universe. Tiny variations in it show where galaxies would later form."]) +
    note("Take care", "The CMBR was <strong>not</strong> emitted as microwaves. It began as very high-energy, short-wavelength radiation and has been stretched into microwaves by the expansion of the Universe."))

s4 = card(h2("4. The Hubble Constant and the Age of the Universe (Supplement)") +
    ul(["The <strong>speed</strong> <em>v</em> at which a galaxy is moving away can be found from the <strong>change in wavelength</strong> of its starlight due to redshift: the bigger the change, the faster it is moving.",
        "The <strong>distance</strong> <em>d</em> of a far galaxy can be found from the <strong>brightness of a supernova</strong> in that galaxy. Certain supernovae always give out the same amount of light, so the dimmer one looks from the Earth, the further away it is."]) +
    p("Plotting speed against distance for many galaxies gives a straight line through the origin. The <strong>Hubble constant</strong> <em>H</em><sub>0</sub> is the ratio of the speed at which a galaxy is moving away from the Earth to its distance from the Earth:") +
    formula("<em>H</em><sub>0</sub> = <em>v</em> / <em>d</em>", "current estimate: <em>H</em><sub>0</sub> = 2.2 &times; 10<sup>&minus;18</sup> per second (<em>v</em> in m/s, <em>d</em> in m)") +
    fig("fig58-3-hubble-graph.png", 3, "Speed of recession against distance for distant galaxies. The points lie close to a straight line through the origin, whose gradient is the Hubble constant.",
        "Graph of speed v in millions of metres per second against distance d in units of 10 to the power 24 metres. Twelve points lie close to a straight red line through the origin. Dashed lines from the point d = 1.0 times 10 to the 24, v = 2.2 times 10 to the 6 show the gradient: H0 = 2.2 times 10 to the minus 18 per second.", 720) +
    p("If a galaxy has been moving away at speed <em>v</em> ever since the Big Bang, the time it has taken to reach distance <em>d</em> is <em>d</em>/<em>v</em>. This is the same for every galaxy, so:") +
    formula("age of the Universe &asymp; <em>d</em> / <em>v</em> = 1 / <em>H</em><sub>0</sub>") +
    p("That the same time is found for every galaxy is evidence that all the matter in the Universe was present at a single point.") +
    worked(3, p("The galaxy NGC 5248 is moving away from the Earth at 1200 km/s. Calculate its distance in (a) metres (b) light-years. (<em>H</em><sub>0</sub> = 2.2 &times; 10<sup>&minus;18</sup> /s; 1 light-year = 9.5 &times; 10<sup>15</sup> m.)"),
           p("(a) <em>v</em> = 1200 km/s = 1.2 &times; 10<sup>6</sup> m/s. <em>d</em> = <em>v</em> / <em>H</em><sub>0</sub> = 1.2 &times; 10<sup>6</sup> &divide; 2.2 &times; 10<sup>&minus;18</sup> = <strong>5.5 &times; 10<sup>23</sup> m</strong>.") +
           p("(b) 5.45 &times; 10<sup>23</sup> &divide; 9.5 &times; 10<sup>15</sup> = 5.7 &times; 10<sup>7</sup>, about <strong>57 million light-years</strong>.") +
           p("Check: change km/s to m/s first.", "color:#4A5568;")) +
    worked(4, p("Use <em>H</em><sub>0</sub> = 2.2 &times; 10<sup>&minus;18</sup> /s to estimate the age of the Universe in (a) seconds (b) years."),
           p("(a) Age = 1 / <em>H</em><sub>0</sub> = 1 &divide; 2.2 &times; 10<sup>&minus;18</sup> = <strong>4.5 &times; 10<sup>17</sup> s</strong>.") +
           p("(b) One year = 365 &times; 24 &times; 3600 = 3.15 &times; 10<sup>7</sup> s, so age = 4.5 &times; 10<sup>17</sup> &divide; 3.15 &times; 10<sup>7</sup> = <strong>1.4 &times; 10<sup>10</sup> years</strong> (about 14 billion years).") +
           p("Check: this agrees with the accepted age of about 13.8 billion years.", "color:#4A5568;")) +
    note("Take care", "<em>H</em><sub>0</sub> has units of per second (/s or s<sup>&minus;1</sup>), so <em>v</em> must be in m/s and <em>d</em> in m."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;The Big Bang was an explosion of matter into empty space from one place in the Universe.&rdquo;",
     "The Big Bang Theory says that <strong>space itself</strong> has been expanding from a very hot, dense state, so the galaxies move apart everywhere; there is no centre."),
    ("&ldquo;Redshift means a galaxy is red-coloured, or is getting hotter.&rdquo;",
     "Redshift is an <strong>increase in the wavelength</strong> of the light we receive because the galaxy is moving away; the whole spectrum shifts, not just its colour.")])

apps = applications([
    ("Space telescopes", "The Hubble and James Webb Space Telescopes observe galaxies so redshifted that their visible light now arrives as infrared."),
    ("Mapping the CMBR", "Satellites such as COBE, WMAP and Planck have mapped tiny temperature differences in the CMBR across the whole sky."),
    ("Supernova surveys", "Astronomers search for supernovae in distant galaxies to measure their distances and how the expansion has changed."),
    ("Radar and speed guns", "The same change in observed wavelength from a moving source lets police speed guns and weather radar measure speeds on Earth.")])

summ = summary([
    "The Milky Way, about 100 000 light-years across, is one of many billions of galaxies in the Universe.",
    "Redshift is an increase in the observed wavelength of radiation from receding stars and galaxies; light from distant galaxies is redshifted.",
    "Redshift shows that the Universe is expanding and supports the Big Bang Theory.",
    "Supplement: the CMBR, observed everywhere, was produced shortly after the Universe formed and has been stretched into microwaves by the expansion.",
    "Supplement: <em>v</em> from redshift, <em>d</em> from supernova brightness; <em>H</em><sub>0</sub> = <em>v</em>/<em>d</em> = 2.2 &times; 10<sup>&minus;18</sup> /s; age of the Universe &asymp; 1/<em>H</em><sub>0</sub>."])

terms = key_terms(6, [
    ["Orbital period", "The time taken for one complete orbit; the Earth&rsquo;s is about 365 days, the Moon&rsquo;s about one month."],
    ["Orbital speed", "<em>v</em> = 2&pi;<em>r</em>/<em>T</em>, the average speed of an object in orbit (Supplement)."],
    ["Solar System", "The Sun and everything that orbits it: eight planets, dwarf planets, asteroids, moons and comets."],
    ["Accretion model", "The Solar System formed as gravity pulled a rotating cloud of gas and dust into a disc in which planets grew."],
    ["Elliptical orbit", "An oval orbit with the Sun off-centre; the object moves fastest when closest to the Sun (Supplement)."],
    ["Star", "A huge ball of hot gas, powered by nuclear fusion, that gives out electromagnetic radiation."],
    ["Galaxy", "A group of many billions of stars held together by gravity; the Sun is in the Milky Way."],
    ["Light-year", "The distance travelled by light in space in one year (Supplement: 9.5 &times; 10<sup>15</sup> m)."],
    ["Protostar", "A collapsing cloud of gas and dust, heating up because of its own gravity (Supplement)."],
    ["Supernova", "The explosion of a red supergiant, forming a nebula and leaving a neutron star or black hole (Supplement)."],
    ["Redshift", "An increase in the observed wavelength of radiation from receding stars and galaxies."],
    ["Big Bang Theory", "The theory that the Universe began from a single point and has been expanding ever since."],
    ["CMBR", "Cosmic microwave background radiation: microwaves from all directions, left over from the early Universe (Supplement)."],
    ["Hubble constant <em>H</em><sub>0</sub>", "The ratio of a galaxy&rsquo;s speed of recession to its distance, <em>v</em>/<em>d</em>, about 2.2 &times; 10<sup>&minus;18</sup> /s (Supplement)."]])

prac = practice([
    (p("State the approximate diameter of the Milky Way and how many galaxies there are in the Universe."),
     "About 100 000 light-years; many billions of galaxies."),
    (p("Describe what is meant by redshift."),
     "An increase in the observed wavelength of electromagnetic radiation (light) emitted from stars and galaxies that are moving away from the Earth."),
    (p("Explain how the light from distant galaxies provides evidence for the Big Bang Theory."),
     "The light from distant galaxies is redshifted, so they are moving away from us, and more distant galaxies have bigger redshifts. So the Universe is expanding; going back in time, everything would have been together at a single point, as the Big Bang Theory says."),
    (p("(Supplement) Explain what the cosmic microwave background radiation (CMBR) is and why it is now in the microwave region."),
     "Microwave radiation observed from all directions in space. It was produced shortly after the Universe formed, as high-energy short-wavelength radiation; as the Universe expanded its wavelength was stretched, so it is now in the microwave region."),
    (p("(Supplement) A galaxy is 3.0 &times; 10<sup>24</sup> m from the Earth. (a) Calculate the speed at which it is moving away. (b) State how astronomers could have measured its distance. (<em>H</em><sub>0</sub> = 2.2 &times; 10<sup>&minus;18</sup> /s.)"),
     "(a) <em>v</em> = <em>H</em><sub>0</sub> &times; <em>d</em> = 2.2 &times; 10<sup>&minus;18</sup> &times; 3.0 &times; 10<sup>24</sup> = 6.6 &times; 10<sup>6</sup> m/s. &nbsp;(b) From the brightness (as seen from the Earth) of a supernova in that galaxy.")])

book = bookrefs([dict(section="Topic 6.2 <em>Stars and the Universe</em>, 6.2.3 The Universe: redshift, the Big Bang, CMBR and the Hubble constant", pages="286&ndash;294")])
res = resources(book, "6.2.3", "42")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 6 Quiz: Space Physics",
                     "This completes Topic 6 and the whole course: all 58 lessons of Cambridge IGCSE Physics. Test yourself with the Topic 6 Quiz, then revise each topic using its Key Terms and quiz.")]
HTML = lesson(N, "The Universe", "Topic 6: Space Physics &middot; Lesson 58", parts)
