import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 57
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 57.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="6.2.2", name="Stars", page="41",
    core=[("State that:<br>(a) galaxies are each made up of many billions of stars<br>(b) the Sun is a star in the galaxy known as the Milky Way<br>(c) other stars that make up the Milky Way are much further away from the Earth than the Sun is from the Earth<br>(d) astronomical distances can be measured in light-years, where one light-year is the distance travelled in (the vacuum of) space by light in one year", "")],
    ext=[("Know that one light-year is equal to 9.5 &times; 10<sup>15</sup> m", ""),
         ("Describe the life cycle of a star:<br>(a) a star is formed from interstellar clouds of gas and dust that contain hydrogen<br>(b) a protostar is an interstellar cloud collapsing and increasing in temperature as a result of its internal gravitational attraction<br>(c) a protostar becomes a stable star when the inward force of gravitational attraction is balanced by an outward force due to the high temperature in the centre of the star<br>(d) all stars eventually run out of hydrogen as fuel for the nuclear reaction<br>(e) most stars expand to form red giants and more massive stars expand to form red supergiants when most of the hydrogen in the centre of the star has been converted to helium<br>(f) a red giant from a less massive star forms a planetary nebula with a white dwarf star at its centre<br>(g) a red supergiant explodes as a supernova, forming a nebula containing hydrogen and new heavier elements, leaving behind a neutron star or a black hole at its centre<br>(h) the nebula from a supernova may form new stars with orbiting planets", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 1, 55 and 56 you need:") +
    ul(["standard form and speed = distance &divide; time",
        "the accretion model of how the Solar System formed",
        "the Sun is a medium-sized star powered (Supplement) by the fusion of hydrogen into helium"]))

intro = card(h2("Introduction") +
    p("On a clear, dark night, far from city lights, a faint band of light stretches across the sky. People in many cultures have named it, as a river, a road or a trail of spilled milk. With a telescope it turns out to be the combined light of countless distant stars: the Milky Way, our own galaxy, seen from inside.") +
    p("The stars in it are so far away that kilometres become useless for measuring their distances. And although stars seem eternal, every one of them is born, shines for millions or billions of years, and dies.") +
    p("In this lesson you will learn about galaxies and measure distances in light-years. Extended candidates will also follow the life cycle of a star."))

s1 = card(h2("1. Galaxies and the Milky Way") +
    ul(["A <strong>galaxy</strong> is a huge group of stars, gas and dust held together by gravity. Each galaxy is made up of <strong>many billions of stars</strong>.",
        "The Sun is a star in the galaxy known as the <strong>Milky Way</strong>. The Milky Way is a flat spiral disc, and the Solar System is about halfway out from the centre.",
        "The other stars that make up the Milky Way are <strong>much further away</strong> from the Earth than the Sun is. The nearest, Proxima Centauri, is about 270 000 times further away than the Sun."]) +
    fig("fig57-1-milky-way.png", 1, "An artist&rsquo;s sketch of the Milky Way seen from above: a spiral disc of many billions of stars, about 100 000 light-years across, with the Sun about halfway out from the centre.",
        "A dark background with a spiral of white dots around a bright yellow central bulge. An orange circle about halfway out on one spiral arm is labelled the Sun is here. A scale arrow underneath reads about 100 000 light-years. Text: the Milky Way is our galaxy, many billions of stars; every star we see at night is in the Milky Way and much further away than the Sun.", 760) +
    note("Take care", "The Sun is <strong>one</strong> star in the Milky Way; the Milky Way is <strong>one</strong> galaxy among many billions in the Universe."))

s2 = card(h2("2. Light-years") +
    p("Astronomical distances are often measured in <strong>light-years</strong>. One light-year is the <strong>distance</strong> travelled in (the vacuum of) space by light in one year.") +
    ul(["Proxima Centauri, the nearest star after the Sun, is about 4.2 light-years away: its light takes 4.2 years to reach us.",
        "The light-year is a unit of <strong>distance</strong>, not of time.",
        "<strong>(Supplement)</strong> One light-year = 9.5 &times; 10<sup>15</sup> m."]) +
    formula("1 light-year = 3.0 &times; 10<sup>8</sup> m/s &times; (365 &times; 24 &times; 60 &times; 60) s = 9.5 &times; 10<sup>15</sup> m") +
    worked(1, p("Show that one light-year is about 9.5 &times; 10<sup>15</sup> m. Take one year as 365 days and the speed of light as 3.0 &times; 10<sup>8</sup> m/s."),
           p("One year = 365 &times; 24 &times; 60 &times; 60 = 31 536 000 s.") +
           p("Distance = speed &times; time = 3.0 &times; 10<sup>8</sup> &times; 31 536 000 = 9.46 &times; 10<sup>15</sup> m &asymp; <strong>9.5 &times; 10<sup>15</sup> m</strong>.") +
           p("Check: that is 9.5 million million kilometres.", "color:#4A5568;")) +
    worked(2, p("(Supplement) Proxima Centauri is 4.0 &times; 10<sup>16</sup> m from the Earth. Calculate this distance in light-years."),
           p("4.0 &times; 10<sup>16</sup> &divide; 9.5 &times; 10<sup>15</sup> = <strong>4.2 light-years</strong>.") +
           p("Check: so its light takes 4.2 years to reach us.", "color:#4A5568;")) +
    note("Take care", "A light-year is how <strong>far</strong> light goes in a year. Do not write &lsquo;4.2 light-years&rsquo; as an amount of time."))

s3 = card(h2("3. The Life Cycle of a Star (Supplement)") +
    p("<strong>Birth.</strong> A star is formed from an <strong>interstellar cloud of gas and dust</strong> that contains <strong>hydrogen</strong>. Gravity makes part of the cloud collapse. The collapsing cloud is a <strong>protostar</strong>: as its own gravitational attraction pulls it inwards, its temperature rises.") +
    p("<strong>Stable star.</strong> When the centre is hot enough, hydrogen fusion begins. The protostar becomes a <strong>stable star</strong> when the inward force of <strong>gravitational attraction</strong> is balanced by an <strong>outward force due to the high temperature</strong> in the centre. The star stays like this for most of its life, millions to billions of years.") +
    fig("fig57-2-stable-star.png", 2, "In a stable star, the inward pull of gravity is balanced by an outward force due to the high temperature in the centre.",
        "A star with a hot central core. Dark arrows around the outside point inwards, labelled inward: gravitational attraction of all the star's matter. Red arrows from the core point outwards, labelled outward: force due to the high temperature in the centre. Caption: balanced, the star is stable.", 720) +
    p("<strong>Old age.</strong> All stars eventually <strong>run out of hydrogen</strong> as fuel for the nuclear reaction. When most of the hydrogen in the centre has been converted to helium, the star expands: <strong>most stars</strong> become <strong>red giants</strong>, and <strong>more massive stars</strong> become <strong>red supergiants</strong>.") +
    p("<strong>Death.</strong>") +
    ul(["A red giant from a less massive star (such as the Sun) throws off its outer layers as a <strong>planetary nebula</strong>, leaving a small, hot <strong>white dwarf</strong> star at its centre.",
        "A red supergiant explodes as a <strong>supernova</strong>, forming a nebula containing hydrogen and <strong>new heavier elements</strong>, and leaving behind a <strong>neutron star</strong> or a <strong>black hole</strong> at its centre.",
        "The nebula from a supernova may form <strong>new stars with orbiting planets</strong>. The heavy elements in the Earth, and in our bodies, were made in stars that died before the Sun was born."]) +
    fig("fig57-3-life-cycle.png", 3, "The life cycle of a star. Every star begins in a cloud of gas and dust; what happens at the end depends on its mass.",
        "Flowchart. Interstellar cloud of gas and dust containing hydrogen, to protostar (collapses under gravity and heats up), to stable star (fusion of hydrogen into helium, forces balanced). Then for most stars: red giant, then planetary nebula with a white dwarf at its centre. For more massive stars: red supergiant, then supernova making a nebula with new elements, leaving a neutron star or black hole. A dashed arrow from the supernova back to the cloud: nebula may form new stars and planets.", 760) +
    worked(3, p("Describe what will happen to the Sun when it runs out of hydrogen in its centre."),
           p("The Sun is a star of medium (not high) mass. When most of the hydrogen in its centre has been converted to helium, it will expand to become a <strong>red giant</strong>.") +
           p("It will then form a <strong>planetary nebula</strong>, with a <strong>white dwarf</strong> left at its centre. It is not massive enough to become a supernova.") +
           p("Check: only red supergiants (from more massive stars) explode as supernovae.", "color:#4A5568;")) +
    note("Take care", "A protostar heats up because of <strong>gravitational collapse</strong>, before fusion starts. Learn the two paths separately: red giant &rarr; planetary nebula + white dwarf; red supergiant &rarr; supernova &rarr; neutron star or black hole."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A light-year is a unit of time.&rdquo;",
     "A light-year is a <strong>distance</strong>: how far light travels in one year, 9.5 &times; 10<sup>15</sup> m."),
    ("&ldquo;All stars end their lives as supernovae and black holes.&rdquo;",
     "Only <strong>massive</strong> stars become red supergiants and supernovae. Most stars, including the Sun, end as a planetary nebula and a white dwarf.")])

apps = applications([
    ("Seeing the past", "Light from a star 1000 light-years away left it 1000 years ago, so telescopes show stars as they were, not as they are."),
    ("Supernova remnants", "The Crab Nebula is the remains of a supernova seen by astronomers in China in the year 1054, with a neutron star at its centre."),
    ("Where elements come from", "Iron, gold and the other heavy elements on Earth were made in stars and spread through space by supernovae."),
    ("Star nurseries", "Telescopes such as the James Webb Space Telescope see protostars forming inside clouds like the Orion Nebula.")])

summ = summary([
    "Galaxies are each made up of many billions of stars; the Sun is a star in the Milky Way.",
    "The other stars in the Milky Way are much further from the Earth than the Sun is.",
    "A light-year is the distance travelled by light in space in one year (Supplement: 9.5 &times; 10<sup>15</sup> m).",
    "Supplement: cloud of gas and dust (with hydrogen) &rarr; protostar &rarr; stable star (gravity balanced by the outward force from the high temperature) &rarr; red giant (most stars) or red supergiant (massive stars) when hydrogen runs out.",
    "Supplement: red giant &rarr; planetary nebula + white dwarf; red supergiant &rarr; supernova &rarr; nebula with new heavier elements + neutron star or black hole; the nebula may form new stars and planets."])

prac = practice([
    (p("State the name of the galaxy that contains the Sun, and state roughly how many stars a galaxy contains."),
     "The Milky Way; many billions of stars."),
    (p("Define the light-year."),
     "The distance travelled in (the vacuum of) space by light in one year."),
    (p("(Supplement) The star Sirius is 8.6 light-years from the Earth. Calculate this distance in metres."),
     "8.6 &times; 9.5 &times; 10<sup>15</sup> = 8.2 &times; 10<sup>16</sup> m."),
    (p("(Supplement) Explain how a protostar forms and why it becomes a stable star."),
     "Part of an interstellar cloud of gas and dust containing hydrogen collapses under its own gravitational attraction, heating up: this is a protostar. When the centre is hot enough for fusion, the outward force due to the high temperature balances the inward force of gravity, and the star becomes stable."),
    (p("(Supplement) A star is much more massive than the Sun. Describe what happens to it after it runs out of hydrogen in its centre."),
     "It expands to form a red supergiant, which then explodes as a supernova. This forms a nebula containing hydrogen and new heavier elements and leaves a neutron star or a black hole at its centre. The nebula may later form new stars with orbiting planets.")])

book = bookrefs([dict(section="Topic 6.2 <em>Stars and the Universe</em>, 6.2.2 Stars: galaxies, light-years and the life cycle of a star", pages="286&ndash;294")])
res = resources(book, "6.2.2", "41")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 58: The Universe",
                     "You will learn how redshift shows that the Universe is expanding, and (Extended) use the Hubble constant to estimate its age.")]
HTML = lesson(N, "Stars", "Topic 6: Space Physics &middot; Lesson 57", parts)
