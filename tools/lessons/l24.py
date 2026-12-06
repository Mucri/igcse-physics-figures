import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 24
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 24.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.1", name="General properties of waves", page="23&ndash;24",
    core=[("Know that waves transfer energy without transferring matter", ""),
          ("Describe what is meant by wave motion as illustrated by vibrations in ropes and springs, and by experiments using water waves", ""),
          ("Describe the features of a wave in terms of wavefront, wavelength, frequency, crest (peak), trough, amplitude and wave speed", ""),
          ("Recall and use the equation for wave speed v = f&lambda;", ""),
          ("Know that for a transverse wave, the direction of vibration is at right angles to the direction of propagation and understand that electromagnetic radiation, water waves and seismic S-waves (secondary) can be modelled as transverse", ""),
          ("Know that for a longitudinal wave, the direction of vibration is parallel to the direction of propagation and understand that sound waves and seismic P-waves (primary) can be modelled as longitudinal", ""),
          ("Describe how waves can undergo:<br>(a) reflection at a plane surface<br>(b) refraction due to a change of speed<br>(c) diffraction through a narrow gap", ""),
          ("Describe the use of a ripple tank to show:<br>(a) reflection at a plane surface<br>(b) refraction due to a change in speed caused by a change in depth<br>(c) diffraction due to a gap<br>(d) diffraction due to an edge", "")],
    ext=[("Describe how wavelength and gap size affects diffraction through a gap", ""),
         ("Describe how wavelength affects diffraction at an edge", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 2, 9 and 22 you need:") +
    ul(["speed = distance &divide; time, in m/s",
        "energy can be transferred from one store to another, and from place to place",
        "infrared radiation is part of the electromagnetic spectrum and travels through a vacuum"]))

intro = card(h2("Introduction") +
    p("Most of what we know about the world reaches us as waves. Your eyes detect light waves and your ears detect sound waves. When a guitar string is plucked, a wave travels back and forth along the string; it makes sound waves in the air inside the hollow body, which spread out to your eardrum. Drums, flutes and every other instrument work by vibrations and waves.") +
    p("Drop a stone into a calm pond and ripples spread out from the point where it lands. A leaf floating on the pond bobs up and down as the ripples pass, but it does not travel outwards with them. After the ripples have gone, the water is back where it started. The ripples have carried <strong>energy</strong> across the pond without carrying the water.") +
    p("In this lesson you will describe waves using wavefronts, wavelength, frequency, amplitude and speed, use the wave equation v = f&lambda;, compare transverse and longitudinal waves, and see how a ripple tank shows reflection, refraction and diffraction."))

s1 = card(h2("1. Wave Motion: Transverse and Longitudinal") +
    p("Waves are produced by <strong>vibrations</strong> (oscillations). A vibrating source disturbs the medium around it, and the disturbance spreads out from the source. <strong>Waves transfer energy from one place to another without transferring matter</strong>: the particles of the medium vibrate about fixed positions and return there once the wave has passed. Most waves need a medium to travel through; electromagnetic waves, such as light, are the exception.") +
    p("You can see wave motion with simple apparatus:") +
    ul(["<strong>A rope:</strong> fix one end and move the other end quickly up and down. A wave travels along the rope while each part of the rope moves only up and down.",
        "<strong>A long spring (slinky):</strong> stretch it along a bench and move one end sharply backwards and forwards along its length. Regions where the coils are squashed together (<strong>compressions</strong>) and spread apart (<strong>rarefactions</strong>) travel along the spring.",
        "<strong>Water waves:</strong> in a ripple tank (Section 3), a vibrating bar makes ripples that travel across the water while a floating cork just bobs up and down."]) +
    fig("fig24-1-transverse-longitudinal.png", 1, "(a) In a transverse wave the rope vibrates at right angles to the direction of travel. (b) In a longitudinal wave the coils vibrate parallel to the direction of travel, forming compressions and rarefactions.",
        "Part a: a blue wave along a rope with a crest and a trough labelled. A red dot on the rope has a vertical double arrow: rope vibrates up and down. An orange arrow to the right shows the direction of travel. Part b: a spring drawn as vertical lines bunched together at compressions labelled C and spread apart at rarefactions labelled R. A horizontal red double arrow shows the coils vibrate backwards and forwards; an orange arrow to the right shows the direction of travel.", 680) +
    table(["", "Transverse wave", "Longitudinal wave"], [
        ["Direction of vibration", "at right angles to the direction of propagation (travel)", "parallel to the direction of propagation"],
        ["Shape", "crests and troughs", "compressions and rarefactions"],
        ["Examples (modelled as)", "electromagnetic radiation (light, radio, infrared), water waves, waves on a rope, seismic S-waves", "sound waves, seismic P-waves, a spring pushed and pulled along its length"]]) +
    h3("Earthquake waves") +
    p("An earthquake releases energy when rocks in the Earth&rsquo;s crust suddenly slip. Two kinds of wave spread out: <strong>P-waves</strong> (primary) are longitudinal, squashing and stretching the ground in the direction the wave travels; <strong>S-waves</strong> (secondary) are transverse, moving the ground at right angles to their direction of travel. Electromagnetic waves are also modelled as transverse, although nothing material vibrates: the vibrating quantities are electric and magnetic fields.") +
    note("Take care", "A wave does <strong>not</strong> carry the medium along with it. When asked what a wave transfers, the answer is <strong>energy</strong> (and information), not matter."))

s2 = card(h2("2. Describing Waves and the Wave Equation") +
    ul(["<strong>Crest (peak)</strong> and <strong>trough</strong>: the highest and lowest points of a transverse wave.",
        "<strong>Wavefront</strong>: a line joining points on a wave that are vibrating in step, for example all the points along one crest. Ripples from a dripping tap have circular wavefronts; a straight vibrating bar makes plane (straight) wavefronts. Wavefronts are always at right angles to the direction of travel.",
        "<strong>Amplitude</strong>: the greatest distance a point moves from its rest position, measured from the centre line to a crest (or to a trough). The larger the amplitude, the more energy the wave transfers.",
        "<strong>Wavelength &lambda;</strong>: the distance between a point on one wave and the same point on the next wave, for example crest to crest or compression to compression, in metres.",
        "<strong>Frequency f</strong>: the number of complete waves passing a point (or produced by the source) per second, in hertz (Hz). 1 Hz = 1 wave per second; 1 kHz = 1000 Hz.",
        "<strong>Wave speed v</strong>: the distance a crest (or any wavefront) travels per unit time, in m/s."]) +
    fig("fig24-2-wavelength-amplitude.png", 2, "A displacement&ndash;distance graph of a wave at one instant. The wavelength is the distance from one crest to the next; the amplitude is the height of a crest above the centre line.",
        "A graph of displacement in centimetres against distance in metres showing a smooth wave between plus 3 and minus 3 centimetres. Crests are at 0.1, 0.5 and 0.9 metres, troughs at 0.3 and 0.7 metres. A red double arrow from the crest at 0.1 metres to the crest at 0.5 metres is labelled wavelength. A green double arrow from the centre line up to the crest at 0.9 metres is labelled amplitude.", 640) +
    p("If f waves pass a point each second and each is &lambda; long, the waves move forward a distance f&lambda; each second. So:") +
    formula("v = f&lambda;", "wave speed (m/s) = frequency (Hz) &times; wavelength (m)") +
    worked(1, p("A fisherman watches the waves on a lake. The crest of one wave travels 6.0 m in 12 s, and 30 waves pass his boat in one minute. Calculate (a) the wave speed (b) the frequency (c) the wavelength."),
           p("(a) v = distance &divide; time = 6.0 &divide; 12 = <strong>0.50 m/s</strong>.") +
           p("(b) f = number of waves &divide; time = 30 &divide; 60 s = <strong>0.50 Hz</strong>.") +
           p("(c) &lambda; = v/f = 0.50 &divide; 0.50 = <strong>1.0 m</strong>.") +
           p("Check: f&lambda; = 0.50 &times; 1.0 = 0.50 m/s, the measured speed.", "color:#4A5568;")) +
    worked(2, p("(a) A wave on a spring has a frequency of 2.0 Hz and a wavelength of 0.40 m. Calculate its speed. (b) Sound travels at 340 m/s in air. Calculate the wavelength of a sound of frequency 256 Hz."),
           p("(a) v = f&lambda; = 2.0 &times; 0.40 = <strong>0.80 m/s</strong>.") +
           p("(b) &lambda; = v/f = 340 &divide; 256 = 1.328&hellip; &asymp; <strong>1.3 m</strong>.") +
           p("Check: rearranging v = f&lambda; gives &lambda; = v/f and f = v/&lambda;.", "color:#4A5568;")) +
    worked(3, p("Figure 24.2 shows a wave on a long rope. The source vibrates at 5.0 Hz. Use the graph to find (a) the amplitude (b) the wavelength, and then (c) calculate the wave speed."),
           p("(a) Amplitude = <strong>3.0 cm</strong> (centre line to crest, not crest to trough).") +
           p("(b) Crests at 0.1 m and 0.5 m, so &lambda; = 0.5 &minus; 0.1 = <strong>0.40 m</strong>.") +
           p("(c) v = f&lambda; = 5.0 &times; 0.40 = <strong>2.0 m/s</strong>.") +
           p("Check: there are 2.5 wavelengths in 1.0 m, and 1.0 &divide; 2.5 = 0.40 m.", "color:#4A5568;")) +
    note("Take care", "Amplitude is measured from the <strong>centre line</strong> to a crest, not from a crest to a trough (that is twice the amplitude). Measure wavelength between two points at the same stage of their motion, such as crest to crest, and convert cm to m before using v = f&lambda;."))

s3 = card(h2("3. Reflection, Refraction and Diffraction in a Ripple Tank") +
    p("A <strong>ripple tank</strong> is a shallow, transparent tray of water. A motor-driven bar (or a small dipper) vibrating on the surface makes plane (or circular) ripples. A lamp above the tank shines through the water, and each crest acts like a lens, so the wavefronts appear as bright lines on a sheet of paper or screen below, where they can be observed and measured. Barriers and plates placed in the water show how waves behave.") +
    ul(["<strong>Reflection at a plane surface:</strong> place a straight barrier in the water. The waves bounce off it. Wavefronts that arrive at an angle leave at the same angle on the other side of the normal; the speed, wavelength and frequency do not change.",
        "<strong>Refraction due to a change in speed caused by a change in depth:</strong> place a flat glass or plastic plate in the tank so that part of the water is shallower. Waves travel more slowly in shallow water, so the wavefronts get closer together (shorter wavelength). If the wavefronts meet the boundary at an angle, their direction changes too. The frequency stays the same, because it is set by the source.",
        "<strong>Diffraction due to a gap:</strong> place two barriers with a gap between them. The waves spread out beyond the gap.",
        "<strong>Diffraction due to an edge:</strong> place a single barrier part of the way across the tank. The waves bend around its edge into the region behind it."]) +
    fig("fig24-3-reflection-refraction.png", 3, "(a) Plane wavefronts reflected by a plane barrier. (b) Wavefronts refracted as they pass from deep to shallow water: they slow down, get closer together and change direction.",
        "Part a: blue incident wavefronts with a red ray travel down to the right towards a grey barrier; green reflected wavefronts with a red ray travel up to the right, at the same angle to the dashed normal. Part b: a tank with deep water above a boundary and shallow, darker water below. Wavefronts in the shallow water are closer together and the red ray bends towards the dashed normal as it crosses the boundary.", 700) +
    worked(4, p("In a ripple tank the dipper vibrates at 10 Hz. The waves travel at 0.30 m/s in deep water and at 0.20 m/s over a shallow region. Calculate the wavelength in (a) the deep water (b) the shallow water, and (c) state the frequency in the shallow water."),
           p("(a) &lambda; = v/f = 0.30 &divide; 10 = 0.030 m = <strong>3.0 cm</strong>.") +
           p("(b) &lambda; = 0.20 &divide; 10 = 0.020 m = <strong>2.0 cm</strong>.") +
           p("(c) <strong>10 Hz</strong>: the frequency is fixed by the source and does not change on refraction.") +
           p("Check: speed falls by a third, so the wavelength also falls by a third.", "color:#4A5568;")) +
    note("Take care", "To draw a refraction or reflection diagram, draw the <strong>ray</strong> (direction of travel) first, then draw the wavefronts at right angles to it. In refraction, change the spacing of the wavefronts; in reflection, keep it the same."))

s4 = card(h2("4. How Much Do Waves Diffract? (Supplement)") +
    p("All waves diffract, but the amount of spreading depends on the wavelength compared with the size of the gap or obstacle.") +
    ul(["<strong>Gap size and wavelength:</strong> diffraction through a gap is greatest when the gap is about the <strong>same size as the wavelength</strong>. The waves then spread out as almost semicircular wavefronts. If the gap is much wider than the wavelength, the waves pass through almost unchanged, spreading only a little at the edges.",
        "Making the gap narrower (for the same wavelength), or increasing the wavelength (for the same gap), increases the spreading. The wavelength is the same before and after the gap.",
        "<strong>Diffraction at an edge:</strong> waves bend around the edge of an obstacle into the region behind it. The <strong>longer the wavelength</strong>, the more the waves bend around the edge."]) +
    fig("fig24-4-diffraction.png", 4, "Diffraction (a) through a gap similar in size to the wavelength (b) through a gap much wider than the wavelength (c) at an edge.",
        "Three panels with plane wavefronts arriving from the top at a barrier. In a, the gap is small and the waves beyond it are semicircles: strong spreading. In b, the gap is wide and the waves beyond it are straight with only slightly curved ends: little spreading. In c, a single barrier ends half way across; the waves beyond are straight but curve around the edge into the region behind the barrier.", 720) +
    p("Sound waves have wavelengths from a few centimetres to several metres, similar to the size of doorways, so sound diffracts strongly: you can hear someone talking in the corridor before you can see them. Light has a wavelength of about 5 &times; 10<sup>&minus;7</sup> m, far smaller than a doorway, so light does not noticeably diffract around it. Light does spread out when it passes through a very narrow slit, a fraction of a millimetre wide. Long-wave radio signals diffract around hills, so they can be received in valleys where short-wavelength signals cannot reach.") +
    worked(5, p("A person speaks at a frequency of 680 Hz near an open doorway 0.90 m wide. The speed of sound is 340 m/s. (a) Calculate the wavelength of the sound. (b) Explain why the sound can be heard by someone around the corner from the doorway, but the speaker cannot be seen."),
           p("(a) &lambda; = v/f = 340 &divide; 680 = <strong>0.50 m</strong>.") +
           p("(b) The wavelength of the sound (0.50 m) is similar to the width of the doorway (0.90 m), so the sound diffracts strongly through the doorway and spreads around the corner. Light has a wavelength of about 5 &times; 10<sup>&minus;7</sup> m, about a million times smaller than the doorway, so it hardly diffracts and travels on in straight lines.") +
           p("Check: 0.50 m &divide; (5 &times; 10<sup>&minus;7</sup> m) = 1 000 000.", "color:#4A5568;")) +
    note("Take care", "Diffraction changes the <strong>direction</strong> and shape of the wavefronts, but not the wavelength, frequency or speed. Draw the wavefronts beyond a gap with the <strong>same spacing</strong> as before it."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Water waves carry the water across the pond to the shore.&rdquo;",
     "The water moves up and down (and slightly back and forth) about a fixed position. The wave transfers <strong>energy</strong>, not water: a floating cork bobs in place as the waves pass."),
    ("&ldquo;The amplitude is the height from a trough to a crest.&rdquo;",
     "The amplitude is the maximum displacement from the <strong>rest position</strong> (centre line) to a crest or trough. The crest-to-trough height is twice the amplitude.")])

apps = applications([
    ("Earthquake detection", "Seismometers around the world record P-waves and S-waves. Their arrival times locate the earthquake, and the way S-waves are stopped reveals the Earth&rsquo;s liquid outer core."),
    ("Music", "Guitar strings, drum skins and the air in a flute all vibrate; changing the length or tension of a string changes the frequency of the wave and the note you hear."),
    ("Harbour design", "Harbour walls reflect sea waves, and engineers choose the width of the harbour entrance to limit how much the waves diffract into the calm water inside."),
    ("Radio broadcasting", "Long-wavelength radio waves diffract around hills and buildings, so they reach places that short-wavelength signals, which travel in straighter lines, cannot.")])

summ = summary([
    "Waves are produced by vibrations and transfer energy without transferring matter.",
    "In a transverse wave the vibration is at right angles to the direction of travel (electromagnetic waves, water waves, S-waves); in a longitudinal wave it is parallel (sound, P-waves).",
    "Wavefront, crest, trough, amplitude, wavelength &lambda;, frequency f and wave speed v describe a wave; v = f&lambda;.",
    "Waves reflect at a plane surface, refract when their speed changes (in a ripple tank, by a change of depth) and diffract through a gap or at an edge.",
    "Refraction changes the speed and wavelength but not the frequency; diffraction and reflection change neither the wavelength nor the speed.",
    "Diffraction through a gap is greatest when the gap is similar in size to the wavelength; longer wavelengths diffract more at an edge."])

prac = practice([
    (p("(a) State what is transferred by a wave. &nbsp;(b) State <strong>one</strong> difference between a transverse wave and a longitudinal wave, and give <strong>one</strong> example of each."),
     "(a) Energy (not matter). &nbsp;(b) In a transverse wave the direction of vibration is at right angles to the direction of travel; in a longitudinal wave it is parallel to the direction of travel. Transverse: light (or any electromagnetic wave), water waves, S-waves. Longitudinal: sound, P-waves."),
    (p("Define (a) the wavelength (b) the frequency of a wave, and (c) explain how you would show the amplitude on a diagram of a transverse wave."),
     "(a) The distance between a point on one wave and the same point on the next wave, for example crest to crest. &nbsp;(b) The number of complete waves passing a point per second (in Hz). &nbsp;(c) Draw an arrow from the centre (rest) line to the top of a crest (or bottom of a trough): the maximum displacement from the rest position."),
    (p("12 waves pass a buoy in 60 s. The distance between neighbouring crests is 15 m.") +
     p("(a) Calculate the frequency of the waves. &nbsp;(b) Calculate the speed of the waves. &nbsp;(c) Calculate the time taken for a crest to travel 450 m."),
     "(a) f = 12 &divide; 60 = 0.20 Hz. &nbsp;(b) v = f&lambda; = 0.20 &times; 15 = 3.0 m/s. &nbsp;(c) t = 450 &divide; 3.0 = 150 s."),
    (p("Describe how a ripple tank can be used to show refraction. In the deep water the waves have a speed of 0.24 m/s and a wavelength of 1.2 cm. Calculate (a) the frequency (b) the speed in a shallow region where the wavelength is 0.80 cm."),
     "Place a glass or plastic plate in the tank to make a shallow region; send plane waves towards its edge (at an angle) and observe the wavefronts on a screen below: in the shallow water they are closer together and change direction. &nbsp;(a) f = v/&lambda; = 0.24 &divide; 0.012 = 20 Hz. &nbsp;(b) The frequency is unchanged, so v = f&lambda; = 20 &times; 0.0080 = 0.16 m/s."),
    (p("(a) Describe how the diffraction of water waves through a gap changes when the gap is made narrower, keeping the wavelength the same. &nbsp;(b) A ship sits behind a long harbour wall. Suggest why long-wavelength swell waves reach the ship more than short ripples do."),
     "(a) The waves spread out more beyond the gap; when the gap is about the same size as the wavelength the wavefronts become almost semicircular. The wavelength is unchanged. &nbsp;(b) Diffraction at an edge increases with wavelength, so the long-wavelength swell bends further around the end of the harbour wall into the region behind it, while short ripples hardly bend and are blocked.")])

book = bookrefs([dict(section="Topic 3.1 <em>General properties of waves</em>: wave motion, transverse and longitudinal waves, wave terms, v = f&lambda;, reflection, refraction and diffraction in a ripple tank", pages="128&ndash;135")])
res = resources(book, "3.1", "23&ndash;24")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 25: Reflection of Light",
                     "You will apply the law of reflection to light, and describe the image formed by a plane mirror.")]
HTML = lesson(N, "General Properties of Waves", "Topic 3: Waves &middot; Lesson 24", parts)
