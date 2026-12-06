import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 29
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 29.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="3.3", name="Electromagnetic spectrum", page="26&ndash;27",
    core=[("Know the main regions of the electromagnetic spectrum in order of frequency and in order of wavelength", ""),
          ("Know that all electromagnetic waves travel at the same high speed in a vacuum", ""),
          ("Describe typical uses of the different regions of the electromagnetic spectrum including:<br>(a) radio waves; radio and television transmissions, astronomy, radio frequency identification (RFID)<br>(b) microwaves; satellite television, mobile phones (cell phones), microwave ovens<br>(c) infrared; electric grills, short range communications such as remote controllers for televisions, intruder alarms, thermal imaging, optical fibres<br>(d) visible light; vision, photography, illumination<br>(e) ultraviolet; security marking, detecting fake bank notes, sterilising water<br>(f) X-rays; medical scanning, security scanners<br>(g) gamma rays; sterilising food and medical equipment, detection of cancer and its treatment", ""),
          ("Describe the harmful effects on people of excessive exposure to electromagnetic radiation, including:<br>(a) microwaves; internal heating of body cells<br>(b) infrared; skin burns<br>(c) ultraviolet; damage to surface cells and eyes, leading to skin cancer and eye conditions<br>(d) X-rays and gamma rays; mutation or damage to cells in the body", ""),
          ("Know that communication with artificial satellites is mainly by microwaves:<br>(a) some satellite phones use low orbit artificial satellites<br>(b) some satellite phones and direct broadcast satellite television use geostationary satellites", "")],
    ext=[("Know that the speed of electromagnetic waves in a vacuum is 3.0 &times; 10<sup>8</sup> m/s and is approximately the same in air", ""),
         ("Know that many important systems of communications rely on electromagnetic radiation including:<br>(a) mobile phones (cell phones) and wireless internet use microwaves because microwaves can penetrate some walls and only require a short aerial for transmission and reception<br>(b) Bluetooth uses radio waves because radio waves pass through walls but the signal is weakened on doing so<br>(c) optical fibres (visible light or infrared) are used for cable television and high-speed broadband because glass is transparent to visible light and some infrared; visible light and short wavelength infrared can carry high rates of data", ""),
         ("Know the difference between a digital and analogue signal", ""),
         ("Know that a sound can be transmitted as a digital or analogue signal", ""),
         ("Explain the benefits of digital signalling including increased rate of transmission of data and increased range due to accurate signal regeneration", "")],
    extra_note="Supplement statements are for Extended candidates (Papers 2 and 4).")],
    p("From Lessons 22, 24, 26 and 28 you need:") +
    ul(["v = f&lambda;: for waves of the same speed, higher frequency means shorter wavelength",
        "light and infrared are transverse waves that travel through a vacuum",
        "the seven colours of the visible spectrum, and total internal reflection in optical fibres"]))

intro = card(h2("Introduction") +
    p("On 15 September 2017, after a 20-year mission to Saturn, the Cassini space probe was sent an instruction to dive into the planet&rsquo;s atmosphere and be destroyed. During its mission its cameras recorded visible, infrared and ultraviolet images, revealing temperatures and structures hidden beneath Saturn&rsquo;s clouds. Its radar, using microwaves, looked through the hazy atmosphere of the moon Titan to measure mountains and seas.") +
    p("All of Cassini&rsquo;s data travelled back to Earth as radio waves, and the commands to the probe were sent the other way from large dishes on Earth. Even at the speed of light the signals took over an hour to make the journey. Every part of the mission depended on different regions of the <strong>electromagnetic spectrum</strong>.") +
    p("In this lesson you will learn the regions of the electromagnetic spectrum in order, their common properties, their uses and their dangers, and how satellites communicate. Extended candidates will also study communication systems and the difference between analogue and digital signals."))

s1 = card(h2("1. The Regions of the Electromagnetic Spectrum") +
    p("Visible light is just one small part of a much larger family of waves, the <strong>electromagnetic spectrum</strong>. In order of <strong>increasing frequency</strong> (and so <strong>decreasing wavelength</strong>), its main regions are:") +
    formula("radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays", "Radio waves: lowest frequency, longest wavelength. Gamma rays: highest frequency, shortest wavelength.") +
    fig("fig29-1-em-spectrum.png", 1, "The electromagnetic spectrum on a wavelength scale that changes by a factor of 100 at each mark. Visible light is a very narrow band between infrared and ultraviolet.",
        "A horizontal band divided into regions from left to right: radio waves, microwaves, infrared, a very narrow rainbow strip labelled visible light, ultraviolet, X-rays and gamma rays. A wavelength scale beneath runs from 10 to the power 3 metres on the left to 10 to the power minus 13 metres on the right. An arrow pointing right reads increasing frequency and energy, decreasing wavelength. Text: all travel at 3.0 times 10 to the 8 metres per second in a vacuum.", 760) +
    p("All electromagnetic waves have these properties in common:") +
    ul(["they are <strong>transverse</strong> waves (vibrating electric and magnetic fields);",
        "they can travel through a <strong>vacuum</strong>;",
        "they all travel at the <strong>same high speed in a vacuum</strong>, 3.0 &times; 10<sup>8</sup> m/s (Supplement), and at approximately the same speed in air;",
        "they transfer energy, and they can be reflected, refracted and diffracted, and obey v = f&lambda;."]) +
    p("The regions merge into one another; the boundaries are not sharp. The waves are produced and detected in different ways, and higher-frequency radiation carries more energy, which is why ultraviolet, X-rays and gamma rays are the most dangerous to living cells.") +
    worked(1, p("The speed of electromagnetic waves is 3.0 &times; 10<sup>8</sup> m/s. Calculate (a) the frequency of long-wave radio of wavelength 1500 m (b) the wavelength of the microwaves in a microwave oven, of frequency 2.45 &times; 10<sup>9</sup> Hz (c) the time for a radio signal from Cassini to travel 1.4 &times; 10<sup>12</sup> m to Earth."),
           p("(a) f = v/&lambda; = 3.0 &times; 10<sup>8</sup> &divide; 1500 = <strong>2.0 &times; 10<sup>5</sup> Hz</strong> (200 kHz).") +
           p("(b) &lambda; = v/f = 3.0 &times; 10<sup>8</sup> &divide; 2.45 &times; 10<sup>9</sup> = <strong>0.12 m</strong> (12 cm).") +
           p("(c) t = distance &divide; speed = 1.4 &times; 10<sup>12</sup> &divide; 3.0 &times; 10<sup>8</sup> = 4700 s &asymp; <strong>78 minutes</strong>.") +
           p("Check: all three use the same speed, because every region of the spectrum travels at 3.0 &times; 10<sup>8</sup> m/s in a vacuum.", "color:#4A5568;")) +
    note("Take care", "Learn the order in both directions. A useful sentence for increasing frequency is <em>Rich Men In Vegas Use X-ray Glasses</em> (radio, microwaves, infrared, visible, ultraviolet, X-rays, gamma). Do not confuse ultraviolet with infrared: <strong>infra</strong>red is <em>below</em> red in frequency; <strong>ultra</strong>violet is <em>beyond</em> violet."))

s2 = card(h2("2. Uses of Electromagnetic Waves") +
    table(["Region", "Typical uses", "Why it is suitable"], [
        ["radio waves", "radio and television transmissions; astronomy (radio telescopes); radio frequency identification (RFID) tags in shop goods, travel cards and pet microchips", "long wavelengths diffract around hills and buildings and travel long distances; easily produced and detected by aerials"],
        ["microwaves", "satellite television; mobile phones (cell phones); microwave ovens", "pass through the atmosphere to satellites; absorbed by water molecules in food, heating it"],
        ["infrared", "electric grills; short range communications such as remote controllers for televisions; intruder alarms; thermal imaging; optical fibres", "emitted by all warm objects and absorbed as heating; detected by sensors; travels along glass fibres"],
        ["visible light", "vision; photography; illumination", "detected by the eye and by camera sensors"],
        ["ultraviolet", "security marking; detecting fake bank notes; sterilising water", "makes some substances glow (fluoresce); kills bacteria and viruses"],
        ["X-rays", "medical scanning; security scanners at airports", "pass through soft tissue and clothing but are absorbed by bone, metal and dense materials"],
        ["gamma rays", "sterilising food and medical equipment; detection of cancer and its treatment", "very high energy: kill bacteria and cancer cells; pass through packaging"]]) +
    ul(["<strong>Security marking:</strong> an invisible ink pen marks valuables; under an ultraviolet lamp the ink glows, identifying stolen property. Real bank notes carry special marks that glow under ultraviolet; many forgeries do not.",
        "<strong>Thermal imaging</strong> cameras detect the infrared emitted by warm bodies, used by rescue teams, police and to find heat leaking from buildings (Lesson 22).",
        "<strong>Medical gamma rays</strong> from radioactive tracers are detected outside the body to locate tumours, and carefully aimed beams of gamma rays destroy cancer cells."]) +
    worked(2, p("For each use, name the region of the electromagnetic spectrum and give one reason it is chosen: (a) checking a bank note in a shop (b) finding a person trapped under rubble at night (c) checking luggage at an airport."),
           p("(a) <strong>Ultraviolet</strong>: special marks on genuine notes glow (fluoresce) under ultraviolet light.") +
           p("(b) <strong>Infrared</strong> (thermal imaging): the warm body emits more infrared than the cooler rubble, so it shows up even in darkness.") +
           p("(c) <strong>X-rays</strong>: they pass through the bag and clothing but are absorbed by metal and dense objects, which show up on the image.") +
           p("Check: each answer names the region and the property that makes it suitable.", "color:#4A5568;")) +
    note("Take care", "When asked for a use, be specific: &ldquo;remote controllers for televisions&rdquo;, not just &ldquo;communication&rdquo;. If asked why a region is used, link the use to a property, such as penetration, absorption or heating."))

s3 = card(h2("3. Dangers and Satellite Communication") +
    p("Excessive exposure to some electromagnetic radiation harms people. In general, the higher the frequency, the more energy the radiation carries and the more damage it can do.") +
    table(["Radiation", "Harmful effect of excessive exposure", "Reducing the risk"], [
        ["microwaves", "internal heating of body cells", "microwave ovens have metal cases and door screens; phones operate at low power"],
        ["infrared", "skin burns", "keep a safe distance from heaters and grills; use guards"],
        ["ultraviolet", "damage to surface cells and eyes, leading to skin cancer and eye conditions (such as cataracts)", "sunscreen, protective clothing, sunglasses; limit sunbed use"],
        ["X-rays and gamma rays", "mutation or damage to cells in the body (can cause cancer)", "lead shielding, minimum exposure time, staff leave the room or wear badges to monitor dose"]]) +
    h3("Communication with satellites") +
    p("Communication with artificial satellites is <strong>mainly by microwaves</strong>, because microwaves pass through the atmosphere (including cloud and rain) with little absorption, and can be sent as a narrow beam from a dish aerial.") +
    ul(["Some <strong>satellite phones</strong> use <strong>low orbit</strong> artificial satellites, a few hundred to about a thousand kilometres up. They orbit the Earth in about 90 minutes or more, so a network of many satellites is needed to keep one overhead; because they are close, the signals are strong and the delay is very short.",
        "Some satellite phones and <strong>direct broadcast satellite television</strong> use <strong>geostationary</strong> satellites, about 36 000 km above the equator. They orbit once every 24 hours in the same direction as the Earth spins, so they stay above the same point on the Earth, and a dish on a house can be pointed at the satellite and left fixed."]) +
    fig("fig29-2-satellites.png", 2, "A low-orbit satellite and a geostationary satellite communicating with ground stations by microwaves (not to scale).",
        "The Earth in the centre with a small dashed green orbit close to it and a large dashed orange orbit further out. A green satellite on the inner orbit is labelled low-orbit satellite, a few hundred kilometres up, orbits in about 90 minutes. An orange satellite on the outer orbit is labelled geostationary satellite, about 36 000 kilometres up, orbits once a day. Dotted lines link each satellite to a point on the Earth.", 640) +
    worked(3, p("A geostationary satellite is 3.6 &times; 10<sup>7</sup> m above a television transmitter. (a) Calculate the time for a microwave signal to travel up to the satellite. (b) Calculate the delay for a signal sent up and back down to a receiver directly below. (c) Suggest why a satellite phone call via a low orbit satellite has less delay."),
           p("(a) t = 3.6 &times; 10<sup>7</sup> &divide; 3.0 &times; 10<sup>8</sup> = <strong>0.12 s</strong>.") +
           p("(b) Up and down: 2 &times; 0.12 = <strong>0.24 s</strong> (at least).") +
           p("(c) A low orbit satellite is much closer (hundreds of km instead of 36 000 km), so the signal travels a much shorter distance.") +
           p("Check: this quarter-second delay is noticeable in conversations, which is why low orbit satellites suit phone calls.", "color:#4A5568;")) +
    note("Take care", "A geostationary satellite stays above the <strong>same point</strong> on the equator because its orbital period is 24 hours; it is not stationary in space."))

s4 = card(h2("4. Communication Systems and Digital Signals (Supplement)") +
    p("Many important systems of communication rely on electromagnetic radiation:") +
    ul(["<strong>Mobile phones (cell phones) and wireless internet (Wi-Fi) use microwaves</strong>, because microwaves can penetrate some walls and only require a short aerial for transmission and reception (a short wavelength needs only a short aerial).",
        "<strong>Bluetooth uses radio waves</strong> (of short range and low power), because radio waves pass through walls, but the signal is weakened on doing so, which limits its range to a room or a house.",
        "<strong>Optical fibres</strong> carry <strong>visible light or infrared</strong> for cable television and high-speed broadband, because glass is transparent to visible light and some infrared, and visible light and short wavelength infrared (high frequency) can carry high rates of data."]) +
    h3("Analogue and digital signals") +
    ul(["An <strong>analogue</strong> signal varies <strong>continuously</strong> and can take any value within a range, like the changing pressure of a sound wave or the voltage from a microphone.",
        "A <strong>digital</strong> signal has only a few set values, usually <strong>two</strong>: high (1) and low (0), sent as a stream of pulses.",
        "A <strong>sound</strong> can be transmitted as either. A microphone produces an analogue signal; an analogue-to-digital converter samples it many thousands of times a second and codes each sample as a binary number, which is sent as a digital signal and converted back to analogue at the receiver."]) +
    fig("fig29-3-analogue-digital.png", 3, "(a) An analogue signal varies continuously; (b) a digital signal has only two values. (c) Noise picked up by an analogue signal cannot be separated from it; (d) a noisy digital signal is still clearly made of 1s and 0s and can be regenerated.",
        "Four graphs. a: a smooth blue curve varying continuously. b: an orange square wave switching between two levels. c: the blue curve with jagged noise added. d: the orange square wave with jagged noise added, but the high and low levels are still clearly different.", 720) +
    p("As any signal travels it becomes weaker and picks up <strong>noise</strong> (random unwanted variations), so it must be amplified (boosted) at intervals. Digital signalling has important benefits:") +
    ul(["<strong>Increased range due to accurate signal regeneration:</strong> at each booster (regenerator) the noisy digital signal is read as 1s and 0s and a clean, exact copy is sent on, so the noise is removed and the signal can travel very long distances without losing quality. An analogue booster amplifies the noise with the signal, so the quality gets worse each time.",
        "<strong>Increased rate of transmission of data:</strong> digital pulses can be sent very rapidly, and many signals can be combined and sent along the same fibre or channel, so more data is carried per second.",
        "Digital data can also be processed and stored by computers, compressed, encrypted for security, and checked for errors."]) +
    note("Take care", "&ldquo;Digital is better quality&rdquo; is not enough. Explain <strong>why</strong>: noise can be removed because the regenerator only needs to tell a 1 from a 0, so an exact copy of the original signal is restored."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;Radio waves are a kind of sound wave.&rdquo;",
     "Radio waves are <strong>electromagnetic</strong> waves, which travel at 3.0 &times; 10<sup>8</sup> m/s and can cross a vacuum. Sound is a longitudinal mechanical wave that needs a medium. A radio receiver turns the radio signal into sound."),
    ("&ldquo;Gamma rays travel faster than radio waves because they have more energy.&rdquo;",
     "All electromagnetic waves travel at the <strong>same speed</strong> in a vacuum. Gamma rays have a higher frequency and a shorter wavelength, not a higher speed.")])

apps = applications([
    ("Space exploration", "Probes send images and data home by radio waves and carry infrared, visible, ultraviolet and radar instruments to study planets and their moons."),
    ("Medicine", "X-ray images find broken bones, gamma rays from tracers locate tumours and gamma beams treat cancer; ultraviolet sterilises equipment and water."),
    ("Everyday communication", "Mobile phones and Wi-Fi use microwaves, Bluetooth uses radio waves, remote controls use infrared and broadband travels along optical fibres."),
    ("Security and retail", "RFID tags track goods and travel cards, ultraviolet reveals security marks on bank notes, and X-ray scanners check luggage.")])

summ = summary([
    "In order of increasing frequency (decreasing wavelength): radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays.",
    "All electromagnetic waves are transverse and travel at the same speed in a vacuum, 3.0 &times; 10<sup>8</sup> m/s (approximately the same in air).",
    "Each region has typical uses, from radio broadcasting and RFID to sterilising food with gamma rays.",
    "Excessive exposure is harmful: microwaves heat body cells internally, infrared burns skin, ultraviolet damages surface cells and eyes, X-rays and gamma rays cause mutation or damage to cells.",
    "Satellite communication is mainly by microwaves, using low orbit satellites (some satellite phones) and geostationary satellites (satellite phones and direct broadcast television).",
    "Analogue signals vary continuously; digital signals have two values. Digital signals can be regenerated accurately, giving greater range and higher data rates."])

prac = practice([
    (p("(a) List the regions of the electromagnetic spectrum in order of increasing frequency. &nbsp;(b) State which region has the longest wavelength. &nbsp;(c) State <strong>two</strong> properties shared by all electromagnetic waves."),
     "(a) Radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays. &nbsp;(b) Radio waves. &nbsp;(c) Any two of: transverse; travel through a vacuum; same speed in a vacuum (3.0 &times; 10<sup>8</sup> m/s); transfer energy; can be reflected, refracted and diffracted."),
    (p("For (a) ultraviolet and (b) infrared, state <strong>one</strong> use and <strong>one</strong> harmful effect of excessive exposure."),
     "(a) Use: security marking, detecting fake bank notes or sterilising water. Harm: damage to surface cells and eyes, leading to skin cancer and eye conditions. &nbsp;(b) Use: electric grills, TV remote controllers, intruder alarms, thermal imaging or optical fibres. Harm: skin burns."),
    (p("A radio station broadcasts at a frequency of 98.5 MHz. The speed of radio waves is 3.0 &times; 10<sup>8</sup> m/s. (a) Calculate the wavelength. (b) A geostationary satellite is 3.6 &times; 10<sup>7</sup> m above the Earth&rsquo;s surface. Calculate the time for a signal to travel from the ground to the satellite. (c) State the region of the spectrum used for satellite communication."),
     "(a) &lambda; = 3.0 &times; 10<sup>8</sup> &divide; 98.5 &times; 10<sup>6</sup> = 3.0 m. &nbsp;(b) t = 3.6 &times; 10<sup>7</sup> &divide; 3.0 &times; 10<sup>8</sup> = 0.12 s. &nbsp;(c) Microwaves."),
    (p("Explain why (a) mobile phones use microwaves (b) Bluetooth headphones use radio waves and only work over a short range (c) high-speed broadband uses optical fibres carrying light or infrared."),
     "(a) Microwaves can penetrate some walls and only need a short aerial for transmission and reception. &nbsp;(b) Radio waves pass through walls, but the signal is weakened on doing so (and the power is low), so the range is short. &nbsp;(c) Glass is transparent to visible light and some infrared, and these high-frequency waves can carry very high rates of data."),
    (p("A phone call is sent as a digital signal along a long cable with regenerators at intervals. (a) State the difference between an analogue signal and a digital signal. (b) Explain <strong>two</strong> benefits of sending the call digitally rather than as an analogue signal."),
     "(a) An analogue signal varies continuously and can have any value; a digital signal has only a few set values, usually two (1 and 0). &nbsp;(b) Increased range: noise picked up on the way can be removed because each regenerator only has to recognise 1s and 0s and sends on an exact clean copy, so the signal can travel further without losing quality (an analogue amplifier also amplifies the noise). Increased rate of transmission of data: digital pulses can be sent very rapidly and many signals can share one cable, so more data is sent per second.")])

book = bookrefs([dict(section="Topic 3.3 <em>Electromagnetic spectrum</em>: regions, properties, uses and dangers, satellite communication, digital and analogue signals", pages="160&ndash;167")])
res = resources(book, "3.3", "26&ndash;27")

parts = [obj, intro, s1, s2, s3, s4, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 30: Sound",
                     "You will learn how vibrations make sound, measure the speed of sound, link loudness and pitch to amplitude and frequency, and explore echoes and ultrasound.")]
HTML = lesson(N, "Electromagnetic Spectrum", "Topic 3: Waves &middot; Lesson 29", parts)
