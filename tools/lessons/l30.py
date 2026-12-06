import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 30
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 30.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.4", name="Sound", page="27",
    core=[("Describe the production of sound by vibrating sources", ""),
          ("Describe the longitudinal nature of sound waves", ""),
          ("State the approximate range of frequencies audible to humans as 20 Hz to 20 000 Hz", ""),
          ("Know that a medium is needed to transmit sound waves", ""),
          ("Know that the speed of sound in air is approximately 330&ndash;350 m/s", ""),
          ("Describe a method involving a measurement of distance and time for determining the speed of sound in air", ""),
          ("Describe how changes in amplitude and frequency affect the loudness and pitch of sound waves", ""),
          ("Describe an echo as the reflection of sound waves", ""),
          ("Define ultrasound as sound with a frequency higher than 20 kHz", "")],
    ext=[("Describe compression and rarefaction", ""),
         ("Know that, in general, sound travels faster in solids than in liquids and faster in liquids than in gases", ""),
         ("Describe the uses of ultrasound in non-destructive testing of materials, medical scanning of soft tissue and sonar including calculation of depth or distance from time and wave speed", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 2 and 24 you need:") +
    ul(["speed = distance &divide; time, v = s/t",
        "longitudinal waves: the vibrations are parallel to the direction of travel",
        "amplitude, frequency, wavelength and the wave equation v = f&lambda;",
        "waves are reflected at a boundary"]))

intro = card(h2("Introduction") +
    p("In a thunderstorm you see the lightning flash almost instantly, but the rumble of thunder arrives seconds later. Both were produced at the same moment: the lightning heats the air so strongly that it glows white hot and expands violently, making the thunder. Light travels at 3.0 &times; 10<sup>8</sup> m/s, but sound travels at only about 340 m/s, so for every 3 seconds of delay the storm is about 1 km further away.") +
    p("Sound is a wave produced by vibrations. It needs a medium to travel through, it is reflected as echoes, and its loudness and pitch depend on its amplitude and frequency. Sound we cannot hear, ultrasound, is used to measure the depth of the sea, find hidden cracks in metal and look safely inside the body.") +
    p("In this lesson you will describe how sound is produced and travels, measure its speed, link what we hear to the properties of the wave, and use echoes to calculate distances. The lesson ends with the Key Terms for the whole of Topic 3."))

s1 = card(h2("1. Producing Sound and How It Travels") +
    p("All sounds are produced by <strong>vibrating sources</strong>: a guitar string, the skin of a drum, the air column in a flute, your vocal cords, or the cone of a loudspeaker moving in and out. The vibrating object pushes and pulls on the air next to it, and the disturbance passes from particle to particle as a sound wave.") +
    p("When the wave reaches your ear, it makes the eardrum vibrate. Tiny bones pass the vibrations to the inner ear, where nerve cells send electrical signals to the brain.") +
    h3("Sound is a longitudinal wave") +
    p("The air particles vibrate backwards and forwards <strong>parallel</strong> to the direction in which the sound travels, so sound is a <strong>longitudinal</strong> wave. The particles do not travel with the wave: each one just vibrates about its own position while energy is passed on.") +
    h3("Compressions and rarefactions (Supplement)") +
    ul(["A <strong>compression</strong> is a region where the particles are pushed closer together than normal, so the pressure (and density) is higher.",
        "A <strong>rarefaction</strong> is a region where the particles are spread further apart than normal, so the pressure is lower.",
        "As the loudspeaker cone moves forwards it makes a compression; as it moves back it makes a rarefaction. Compressions and rarefactions travel outwards from the source.",
        "The <strong>wavelength</strong> is the distance from one compression to the next (or one rarefaction to the next)."]) +
    fig("fig30-1-compressions-rarefactions.png", 1, "Sound from a loudspeaker: the air particles are bunched into compressions (C) and spread into rarefactions (R), which travel away from the source.",
        "A loudspeaker on the left with its cone vibrating left and right. To the right, blue dots represent air particles: crowded bands labelled C alternate with sparse bands labelled R. A double arrow between two compressions is labelled wavelength. A green arrow shows the direction of travel to the right.", 720) +
    p("A slinky spring shows the same pattern: push one end in and out, and a compression followed by a rarefaction moves along the coils.") +
    h3("A medium is needed") +
    p("Sound can only travel through a <strong>medium</strong> (a solid, liquid or gas) because it needs particles to pass on the vibrations. It cannot travel through a <strong>vacuum</strong>. An electric bell is placed in a sealed glass jar and switched on. As a vacuum pump removes the air, the sound fades away, although the hammer can still be seen hitting the bell. When air is let back in, the sound returns.") +
    fig("fig30-4-bell-in-vacuum.png", 2, "An electric bell in a jar from which the air is pumped out: the bell is still seen vibrating, but the sound fades as the air is removed.",
        "A ringing electric bell on a stand inside a glass bell jar on a base plate. A pipe runs from under the jar to a vacuum pump labelled air removed. Labels: bell still seen vibrating; as the air is pumped out the sound fades away.", 560) +
    note("Take care", "Light from the bell still reaches your eye through the vacuum (it is an electromagnetic wave), but the sound cannot. In space, astronauts must communicate by radio."))

s2 = card(h2("2. The Speed of Sound") +
    p("The speed of sound in air is approximately <strong>330&ndash;350 m/s</strong> (it is slightly faster in warmer air). This is roughly a million times slower than light.") +
    h3("Measuring the speed of sound in air") +
    ul(["Two people stand a long, measured distance apart on an open field, for example 400 m (measure it with a trundle wheel or long tape).",
        "One person makes a loud sound that can also be <strong>seen</strong>, for example by banging two wooden blocks together above their head or firing a starting pistol.",
        "The other person starts a stopwatch on <strong>seeing</strong> the blocks hit (the light arrives almost instantly) and stops it on <strong>hearing</strong> the sound.",
        "Repeat several times and calculate the mean time. Then speed = distance &divide; time.",
        "Using a long distance makes the time long compared with the reaction time of the person with the stopwatch (about 0.2&ndash;0.3 s), which reduces the percentage error. Swapping the two people over and repeating cancels out the effect of any wind."]) +
    fig("fig30-3-speed-of-sound-and-sonar.png", 3, "(a) Measuring the speed of sound over a measured distance. (b) A ship&rsquo;s sonar finds the depth from the time for an ultrasound pulse to return.",
        "Panel a: a starter on the left banging two blocks, with sound waves spreading out, and a timer on the right 400 metres away who starts the watch on seeing and stops it on hearing. Panel b: a ship on the sea sends a red ultrasound pulse down to the seabed, and a green echo returns up to the ship. Text: depth equals speed times time divided by 2.", 720) +
    p("Echo method: stand a measured distance from a large wall or cliff, clap and time how long the echo takes to return. The sound travels to the wall <strong>and back</strong>, so the distance travelled is twice the distance to the wall. Timing many claps in rhythm with the echoes, or using two microphones connected to an electronic timer, gives much more accurate results.") +
    worked(1, p("In a speed-of-sound experiment, the timer stands 400 m from the starter. Three timings are 1.18 s, 1.22 s and 1.25 s. (a) Calculate the mean time. (b) Calculate the speed of sound. (c) Explain why the distance is made so large."),
           p("(a) Mean = (1.18 + 1.22 + 1.25) &divide; 3 = 3.65 &divide; 3 = <strong>1.22 s</strong>.") +
           p("(b) v = s/t = 400 &divide; 1.2167 = 328.8 m/s &asymp; <strong>330 m/s</strong>.") +
           p("(c) The timer&rsquo;s reaction time (about 0.2 s) is the main source of error. Over a large distance the time is longer, so the reaction time is a smaller fraction of it and the percentage error is smaller.") +
           p("Check: 330 m/s lies in the expected range of 330&ndash;350 m/s.", "color:#4A5568;")) +
    worked(2, p("A student stands 85 m from a tall wall and claps. She hears the echo 0.50 s later. Calculate the speed of sound."),
           p("Distance travelled = to the wall and back = 2 &times; 85 = 170 m.") +
           p("v = s/t = 170 &divide; 0.50 = <strong>340 m/s</strong>.") +
           p("Check: forgetting to double the distance would give 170 m/s, far too slow for sound in air.", "color:#4A5568;")) +
    h3("Sound in solids, liquids and gases (Supplement)") +
    p("In general, sound travels <strong>faster in solids than in liquids, and faster in liquids than in gases</strong>. The particles in solids and liquids are much closer together and strongly linked, so vibrations are passed on more quickly.") +
    table(["Medium", "State", "Approximate speed of sound / m/s"], [
        ["air", "gas", "340"],
        ["helium", "gas", "970"],
        ["water", "liquid", "1500"],
        ["mercury", "liquid", "1450"],
        ["gold", "solid", "3240"],
        ["iron", "solid", "5130"],
        ["glass", "solid", "about 5600"],
        ["diamond", "solid", "12 000"]]) +
    p("The general rule has exceptions (helium gas is faster than air, and mercury is slightly slower than water), but every solid in the table is faster than every liquid, and the liquids are faster than air.") +
    note("Take care", "In echo calculations the sound goes <strong>there and back</strong>: halve the total distance (or halve the time) to find the distance to the reflecting surface."))

s3 = card(h2("3. Loudness, Pitch and Echoes") +
    table(["Change to the source of vibration", "Change to the sound wave", "What we hear"], [
        ["larger vibrations", "increased amplitude", "louder sound"],
        ["faster vibrations (more each second)", "increased frequency", "higher pitch"]]) +
    ul(["<strong>Loudness</strong> depends on the <strong>amplitude</strong>: plucking a guitar string harder makes larger vibrations, a larger amplitude, more energy transferred and a louder sound.",
        "<strong>Pitch</strong> depends on the <strong>frequency</strong>: a shorter, thinner or tighter string vibrates more times per second, giving a higher frequency and a higher note."]) +
    p("A microphone connected to an oscilloscope shows the sound wave as a trace. A tuning fork gives a single frequency, so its trace is a simple, regular wave. A louder note gives taller waves; a higher note gives more waves across the screen (Figure 30.4).") +
    fig("fig30-2-oscilloscope-traces.png", 4, "Oscilloscope traces with the same settings. (b) A louder note has a larger amplitude. (c) A higher note has a higher frequency. (d) A quieter, lower note.",
        "Four oscilloscope screens with green traces. a: a medium wave with three cycles. b: three cycles with twice the height, labelled louder, larger amplitude, same pitch. c: six cycles with the same height, labelled higher pitch, higher frequency. d: one and a half cycles with half the height, labelled quieter and lower pitch.", 720) +
    h3("The range of hearing") +
    p("Humans can hear frequencies from about <strong>20 Hz to 20 000 Hz</strong> (20 kHz). This range gets smaller with age, especially at the high-frequency end. Elephants can detect lower frequencies than humans; bats and dogs can hear much higher frequencies.") +
    worked(3, p("The speed of sound in air is 340 m/s. Calculate the wavelengths of sound at the lower and upper limits of human hearing."),
           p("&lambda; = v/f.") +
           p("At 20 Hz: &lambda; = 340 &divide; 20 = <strong>17 m</strong>. At 20 000 Hz: &lambda; = 340 &divide; 20 000 = 0.017 m = <strong>1.7 cm</strong>.") +
           p("Check: the higher the frequency, the shorter the wavelength, because the speed is the same.", "color:#4A5568;")) +
    h3("Echoes") +
    p("An <strong>echo</strong> is the reflection of sound waves. Sound is reflected well by large, hard, smooth surfaces such as walls and cliffs, so you hear an echo if you shout in a large empty hall or near a cliff face. Echoes are a problem in concert halls and recording studios, so walls are covered with soft, sound-absorbing materials such as curtains, foam and carpet, which absorb sound instead of reflecting it.") +
    note("Take care", "Loudness goes with <strong>amplitude</strong> and pitch goes with <strong>frequency</strong>. Changing the loudness does not change the pitch, and the speed of sound in air does not depend on either."))

s4 = card(h2("4. Ultrasound and Its Uses (Supplement)") +
    p("<strong>Ultrasound</strong> is sound with a frequency higher than <strong>20 kHz</strong>, above the range of human hearing. Short pulses of ultrasound are partly reflected wherever they meet a boundary between two different materials, and the time for the echo to return gives the distance:") +
    formula("distance travelled = speed &times; time; &nbsp;distance to the boundary = (speed &times; time) &divide; 2", "Halve because the pulse travels to the boundary and back.") +
    ul(["<strong>Sonar:</strong> a ship sends ultrasound pulses down through the water. They reflect from the seabed or from a shoal of fish, and the time for the echo gives the depth or distance (speed of sound in sea water about 1500 m/s).",
        "<strong>Non-destructive testing of materials:</strong> pulses sent into a metal part, such as an aircraft wing or a turbine blade, are partly reflected by any hidden crack or flaw. The extra echoes show the size and depth of the flaw without cutting or damaging the part.",
        "<strong>Medical scanning of soft tissue:</strong> pulses enter the body and are partly reflected at each boundary between tissues. A computer uses the echo times to build up an image, for example of a developing fetus, or to measure the thickness of layers of tissue. Ultrasound is safe because, unlike X-rays, it is not ionising and does not damage cells."]) +
    worked(4, p("(a) An &lsquo;ultrasonic tape measure&rsquo; sends a pulse to a wall and receives the echo 80 ms later. The speed of sound in air is 340 m/s. Calculate the distance to the wall. (b) A trawler&rsquo;s sonar receives an echo from a shoal of fish 0.50 s after the pulse is sent. The speed of sound in sea water is 1500 m/s. Calculate the distance to the shoal."),
           p("(a) Distance there and back = 340 &times; 80 &times; 10<sup>&minus;3</sup> = 27.2 m. Distance to the wall = 27.2 &divide; 2 = <strong>13.6 m</strong>.") +
           p("(b) Distance there and back = 1500 &times; 0.50 = 750 m. Distance to the shoal = 750 &divide; 2 = <strong>375 m</strong> (380 m to 2 significant figures).") +
           p("Check: 1 ms = 10<sup>&minus;3</sup> s; in both cases the total distance is halved.", "color:#4A5568;")) +
    worked(5, p("In a scan, an ultrasound pulse takes 2.5 &times; 10<sup>&minus;6</sup> s to pass once through a layer of heart muscle. The speed of ultrasound in muscle is 1560 m/s. Calculate the thickness of the layer in mm."),
           p("Here the time is for one crossing of the layer, so no halving is needed.") +
           p("thickness = speed &times; time = 1560 &times; 2.5 &times; 10<sup>&minus;6</sup> = 3.9 &times; 10<sup>&minus;3</sup> m = <strong>3.9 mm</strong>.") +
           p("Check: if instead you were given the time for the echo to return from the far side, you would halve it.", "color:#4A5568;")) +
    note("Take care", "Read the question carefully: is the time given for the journey <strong>there and back</strong> (an echo time: halve it) or for <strong>one way</strong> through a layer (do not halve)?"))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;In a sound wave the air travels from the source to your ear.&rdquo;",
     "The air particles only <strong>vibrate</strong> backwards and forwards about their positions; the compressions and rarefactions, and the energy, travel to your ear."),
    ("&ldquo;A louder sound has a higher pitch, and travels faster.&rdquo;",
     "Loudness depends on <strong>amplitude</strong> and pitch on <strong>frequency</strong>; they are independent. Sounds of all loudnesses and pitches travel at the same speed in the same air.")])

apps = applications([
    ("Storm safety", "Counting the seconds between lightning and thunder and dividing by 3 gives the distance to the storm in kilometres."),
    ("Ocean mapping and fishing", "Sonar measures the depth of the sea, maps the seabed, locates shipwrecks and finds shoals of fish."),
    ("Engineering safety", "Ultrasound inspections find hidden cracks in aircraft parts, rails, pipelines and power-station turbine blades without damaging them."),
    ("Medical imaging", "Ultrasound scans check the development of a fetus and examine the heart, liver and other soft tissues without ionising radiation.")])

summ = summary([
    "Sound is produced by vibrating sources and travels as a longitudinal wave of compressions and rarefactions.",
    "Sound needs a medium; it cannot travel through a vacuum (bell-in-a-jar experiment).",
    "The speed of sound in air is about 330&ndash;350 m/s; it is measured from a measured distance and the time taken, using a long distance or an echo.",
    "In general sound travels faster in solids than in liquids, and faster in liquids than in gases.",
    "Larger amplitude gives a louder sound; higher frequency gives a higher pitch. Humans hear from about 20 Hz to 20 000 Hz.",
    "An echo is a reflection of sound. Ultrasound (above 20 kHz) is used in sonar, non-destructive testing and medical scanning; distance = speed &times; time &divide; 2 for an echo."])

terms = key_terms(3, [
    ["Wave", "A disturbance that transfers energy from place to place without transferring matter."],
    ["Transverse wave", "Vibrations at right angles to the direction of propagation, e.g. electromagnetic waves, water waves, seismic S-waves."],
    ["Longitudinal wave", "Vibrations parallel to the direction of propagation, e.g. sound waves and seismic P-waves."],
    ["Wavefront", "A line joining points of a wave that are vibrating in step, e.g. along a crest."],
    ["Amplitude", "The maximum displacement of a particle from its rest position."],
    ["Wavelength &lambda;", "The distance between two neighbouring crests (or compressions), in m."],
    ["Frequency f", "The number of complete waves passing a point per second, in Hz."],
    ["Wave speed", "v = f&lambda;, in m/s."],
    ["Diffraction", "The spreading of waves through a gap or around an edge; greatest when the gap is similar in size to the wavelength."],
    ["Normal", "A line at right angles to a surface at the point where a ray meets it."],
    ["Law of reflection", "The angle of incidence equals the angle of reflection."],
    ["Virtual image", "An image formed where rays only appear to come from; it cannot be shown on a screen."],
    ["Refraction", "The change in direction of a wave at a boundary, caused by a change of speed."],
    ["Refractive index n", "The ratio of the speeds of a wave in two regions; n = sin i/sin r = 1/sin c (Supplement)."],
    ["Critical angle c", "The angle of incidence in the denser medium for which the angle of refraction is 90&deg;."],
    ["Total internal reflection", "Complete reflection inside a denser medium when the angle of incidence is greater than the critical angle; used in optical fibres."],
    ["Principal focus and focal length", "The point where rays parallel to the principal axis meet (or appear to diverge from) after a lens; the focal length is its distance from the centre of the lens."],
    ["Real image", "An image formed where rays actually meet; it can be shown on a screen."],
    ["Dispersion", "The splitting of white light into the colours of the spectrum by a prism."],
    ["Monochromatic", "Light of a single frequency (Supplement)."],
    ["Electromagnetic spectrum", "Radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays; all travel at 3.0 &times; 10<sup>8</sup> m/s in a vacuum."],
    ["Analogue / digital signal", "An analogue signal varies continuously; a digital signal has only two values, 1 and 0 (Supplement)."],
    ["Compression / rarefaction", "Regions of a sound wave where the particles are closer together (higher pressure) or further apart (lower pressure) (Supplement)."],
    ["Echo", "A reflection of sound waves."],
    ["Ultrasound", "Sound with a frequency higher than 20 kHz."]])

prac = practice([
    (p("(a) State the approximate range of frequencies audible to humans. &nbsp;(b) Define ultrasound. &nbsp;(c) Explain why astronauts on a spacewalk cannot talk to each other directly, even when close together."),
     "(a) 20 Hz to 20 000 Hz. &nbsp;(b) Sound with a frequency higher than 20 kHz. &nbsp;(c) Sound needs a medium (particles) to travel through; space is a vacuum, so sound cannot be transmitted. (They use radio, an electromagnetic wave.)"),
    (p("A microphone connected to an oscilloscope shows the trace of a note from a loudspeaker. Describe how the trace changes when (a) the note is made louder at the same pitch (b) the note is made higher in pitch at the same loudness."),
     "(a) The waves become taller: larger amplitude, with the same number of waves across the screen. &nbsp;(b) More waves appear across the screen (higher frequency, shorter distance between peaks) with the same height (amplitude)."),
    (p("Describe how two students could measure the speed of sound in air on a school field. State the measurements, the equipment and how they would make the result as accurate as possible."),
     "Measure a long distance (e.g. 400 m) with a trundle wheel or tape. One student bangs two blocks together above their head; the other starts a stopwatch on seeing the blocks hit and stops it on hearing the sound. Repeat several times and take the mean time; speed = distance &divide; mean time. Use a long distance so the reaction time is small compared with the measured time; swap positions and repeat to cancel the effect of wind."),
    (p("A girl stands 160 m from a cliff and shouts. She hears the echo 0.96 s later. (a) Calculate the speed of sound in air. (b) A tuning fork of frequency 512 Hz is sounded in the same air. Calculate the wavelength of its sound."),
     "(a) Distance there and back = 2 &times; 160 = 320 m; v = 320 &divide; 0.96 = 333 m/s &asymp; 330 m/s. &nbsp;(b) &lambda; = v/f = 333 &divide; 512 = 0.65 m."),
    (p("A ship&rsquo;s sonar sends an ultrasound pulse vertically downwards. The echo from the seabed returns 0.12 s later. The speed of sound in sea water is 1500 m/s.") +
     p("(a) Calculate the depth of the sea. &nbsp;(b) Explain why sound travels faster in water than in air. &nbsp;(c) Suggest why ultrasound, and not X-rays, is used to check the development of a fetus."),
     "(a) Distance there and back = 1500 &times; 0.12 = 180 m; depth = 180 &divide; 2 = 90 m. &nbsp;(b) The particles in a liquid are much closer together than in a gas, so vibrations are passed from particle to particle more quickly (in general sound is faster in liquids than in gases). &nbsp;(c) Ultrasound is not ionising, so it does not damage the cells of the developing fetus; X-rays are ionising and can cause mutations or damage to cells. Ultrasound is also partly reflected at boundaries between soft tissues, so it can image them.")])

book = bookrefs([dict(section="Topic 3.4 <em>Sound</em>: production and transmission of sound, speed of sound, loudness and pitch, echoes, ultrasound", pages="167&ndash;174")])
res = resources(book, "3.4", "27")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, terms, prac, res, end_badge(N),
         coming_next("Topic 3 Quiz, then Lesson 31: Simple Phenomena of Magnetism",
                     "This completes Topic 3. Test yourself with the Topic 3 Quiz, then begin Topic 4, Electricity and Magnetism, with the properties of magnets and magnetic fields.")]
HTML = lesson(N, "Sound", "Topic 3: Waves &middot; Lesson 30", parts)
