import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 12
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 12.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.7.4", name="Power", page="18",
    core=[("Define power as work done per unit time and also as energy transferred per unit time; recall and use the equations (a) P = W/t (b) P = &Delta;E/t", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("From Lessons 9, 10 and 11 you need:") +
    ul(["energy stores and transfers, measured in joules (J)",
        "work done = energy transferred, W = Fd = &Delta;E",
        "weight W = mg (g = 9.8 N/kg) and gravitational potential energy &Delta;E<sub>p</sub> = mg&Delta;h",
        "efficiency compares useful output with total input (Lesson 11)"]))

intro = card(h2("Introduction") +
    p("Two athletes in training pull identical heavy blocks along the same 20 m track with the same force. They do exactly the same amount of work. Yet one of them finishes in 15 seconds and the other takes 20 seconds. Something is different about them, and physics has a word for it: <strong>power</strong>.") +
    p("Power tells us <strong>how quickly</strong> energy is transferred. A 2400 W kettle and a 1200 W kettle can heat the same water to boiling, but the first one does it in half the time. Every electrical appliance in your home has a power rating printed on it, and engines, motors and power stations are compared by their power output.") +
    p("In this lesson you will define power, use P = W/t and P = &Delta;E/t, work with watts, kilowatts and megawatts, and measure your own power."))

s1 = card(h2("1. What Is Power?") +
    p("<strong>Power</strong> is the work done per unit time. Because work done is equal to the energy transferred, power is also the <strong>energy transferred per unit time</strong>. In other words, power is the <strong>rate</strong> at which work is done or energy is transferred.") +
    formula("power = work done &divide; time taken &nbsp;&nbsp;&nbsp; P = W/t",
            "P in watts (W), W in joules (J), t in seconds (s)") +
    formula("power = energy transferred &divide; time taken &nbsp;&nbsp;&nbsp; P = &Delta;E/t",
            "Rearranged: &Delta;E = Pt and t = &Delta;E &divide; P") +
    p("The unit of power is the <strong>watt (W)</strong>. <strong>1 watt is 1 joule transferred per second</strong> (1 W = 1 J/s). A 2000 W kettle transfers 2000 J of energy every second from the electrical supply to the internal (thermal) store of the water and kettle. Larger powers are measured in kilowatts and megawatts:") +
    table(["Unit", "Value", "Typical example"],
          [["watt (W)", "1 J/s", "a phone charger, about 10 W; an LED lamp, about 9 W"],
           ["kilowatt (kW)", "1 kW = 1000 W = 10<sup>3</sup> W", "an electric kettle, 2&ndash;3 kW; a small car engine, about 50 kW"],
           ["megawatt (MW)", "1 MW = 1 000 000 W = 10<sup>6</sup> W", "a large wind turbine, 2&ndash;5 MW; a power station, hundreds of MW"]]) +
    fig("fig12-1-athletes-power.png", 1, "Two athletes pull identical blocks 20 m with a force of 500 N. They do the same work, but athlete B takes less time, so B is more powerful.",
        "Two rows. In each, a stick-figure athlete pulls a grey block along the ground with a rope; a red arrow shows a force of 500 newtons and a blue arrow shows a distance of 20 metres. Athlete A, in blue, takes 20 seconds. Athlete B, in green, takes 15 seconds. Caption: same work, 10 000 joules; B does it in less time, so B has the greater power.", 660) +
    worked(1, p("In Figure 12.1, both athletes pull with a force of 500 N through 20 m. Athlete A takes 20 s and athlete B takes 15 s. Calculate the power of each athlete."),
           p("Work done by each athlete: W = Fd = 500 &times; 20 = 10 000 J.") +
           p("Athlete A: P = W/t = 10 000 &divide; 20 = <strong>500 W</strong>.") +
           p("Athlete B: P = W/t = 10 000 &divide; 15 = 666.7 &asymp; <strong>670 W</strong>.") +
           p("Check: the same work in less time means more power, so B&rsquo;s answer should be the larger.", "color:#4A5568;")) +
    note("Take care", "The SI unit of time is the second. If a time is given in minutes or hours, convert it to seconds before using P = W/t (1 min = 60 s; 1 h = 3600 s). Convert kW to W and kJ to J as well."))

s2 = card(h2("2. Calculating Energy and Time from Power") +
    p("Rearranging P = &Delta;E/t gives <strong>&Delta;E = Pt</strong>: the energy transferred by an appliance is its power multiplied by the time it is switched on. A more powerful appliance transfers more energy in the same time, and a graph of energy transferred against time is a straight line whose <strong>gradient is the power</strong> (Figure 12.2).") +
    fig("fig12-2-energy-time-graph.png", 2, "Energy transferred against time for two kettles. The gradient of each line is the power.",
        "A graph of energy transferred in kilojoules (0 to 300) against time in seconds (0 to 120). A steep red straight line through the origin is labelled 2.4 kilowatt kettle and passes through 240 kilojoules at 100 seconds. A shallower blue line is labelled 1.2 kilowatt kettle and passes through 120 kilojoules at 100 seconds.", 620) +
    worked(2, p("A 2.4 kW kettle is switched on for 3.0 minutes. Calculate the energy it transfers."),
           p("P = 2.4 kW = 2400 W; t = 3.0 &times; 60 = 180 s.") +
           p("&Delta;E = Pt = 2400 &times; 180 = 432 000 J &asymp; <strong>4.3 &times; 10<sup>5</sup> J</strong> (430 kJ).") +
           p("Check: Figure 12.2 gives 240 kJ after 100 s for this kettle; 180 s is a little under twice as long, so about 430 kJ is sensible.", "color:#4A5568;")) +
    worked(3, p("Use Figure 12.2. (a) Read the energy transferred by the 1.2 kW kettle in 100 s and use it to confirm its power. (b) Calculate how long the 2.4 kW kettle takes to transfer 300 kJ."),
           p("(a) From the graph, &Delta;E = 120 kJ = 120 000 J in 100 s. P = &Delta;E/t = 120 000 &divide; 100 = 1200 W = <strong>1.2 kW</strong>.") +
           p("(b) t = &Delta;E &divide; P = 300 000 &divide; 2400 = <strong>125 s</strong>.") +
           p("Check: 2400 J every second for 125 s is 300 000 J.", "color:#4A5568;")) +
    worked(4, p("A 60 W lamp is left on for 2.0 hours. Calculate the energy transferred."),
           p("t = 2.0 &times; 3600 = 7200 s. &Delta;E = Pt = 60 &times; 7200 = 432 000 J &asymp; <strong>4.3 &times; 10<sup>5</sup> J</strong>.") +
           p("Check: a low-power lamp on for a long time can transfer as much energy as a kettle for a few minutes (Worked Example 2).", "color:#4A5568;")) +
    note("Take care", "Power and energy are not the same thing. The power rating (W) tells you how fast energy is transferred; the energy (J) also depends on how long the appliance is used."))

s3 = card(h2("3. Measuring Your Own Power") +
    p("Whenever energy is transferred, work is done, and the work done per second is the power. So if you can calculate the energy transferred and measure the time taken, you can find a power. A simple way to measure your own power is to run up a flight of stairs:") +
    ul(["Find your mass m with bathroom scales and calculate your weight, mg.",
        "Measure the height of one step with a metre rule and count the steps, to find the vertical height h of the stairs.",
        "Use a stopwatch to time how long, t, it takes you to run up the stairs.",
        "Calculate the work done against gravity, W = mgh, and then your power P = W/t."]) +
    worked(5, p("A student of mass 60 kg runs up a flight of stairs of vertical height 4.5 m in 5.0 s. Calculate (a) the work she does against gravity (b) her power."),
           p("(a) W = Fd = mgh = 60 &times; 9.8 &times; 4.5 = 2646 J &asymp; <strong>2600 J</strong>.") +
           p("(b) P = W/t = 2646 &divide; 5.0 = 529 W &asymp; <strong>530 W</strong>.") +
           p("Check: this is a sensible power for a person; a fit athlete can manage over 1 kW for a few seconds.", "color:#4A5568;")) +
    worked(6, p("An electric motor lifts a load of mass 200 kg through a height of 15 m in 30 s at a steady speed. Calculate the useful power output of the motor."),
           p("Energy transferred to the load: &Delta;E = mg&Delta;h = 200 &times; 9.8 &times; 15 = 29 400 J.") +
           p("P = &Delta;E/t = 29 400 &divide; 30 = <strong>980 W</strong>.") +
           p("Check: this is the <em>useful</em> power output; the motor takes in more electrical power than this because some energy is wasted heating the motor.", "color:#4A5568;")) +
    note("Take care", "Use the <strong>vertical</strong> height of the stairs, not the distance along them, because the work against gravity depends on the height risen. Your measured power is the useful power; your body transfers much more energy than this, mostly as heat."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A more powerful machine always does more work.&rdquo;",
     "Power is the <strong>rate</strong> of doing work. A less powerful machine can do the same amount of work, or more, if it runs for longer. The athletes in Figure 12.1 do the same work at different powers."),
    ("&ldquo;Watts and joules are the same thing.&rdquo;",
     "The joule is the unit of energy (and work); the watt is the unit of power. <strong>1 W = 1 J/s</strong>, so energy = power &times; time.")])

apps = applications([
    ("Household appliances", "Every appliance has a power rating. A 3 kW kettle boils water faster than a 1.5 kW one, and high-power appliances such as heaters cost the most to run."),
    ("Low-energy lighting", "A 9 W LED lamp gives as much light as an old 60 W filament lamp, so it transfers far less energy each hour it is on."),
    ("Vehicles and machines", "Car engines, lifts and cranes are rated by their power output: a more powerful lift raises the same load to the top floor in less time."),
    ("Sport science", "Coaches measure an athlete&rsquo;s power output on rowing and cycling machines, or in stair-run and jump tests, to track fitness.")])

summ = summary([
    "Power is the work done per unit time, and also the energy transferred per unit time.",
    "<strong>P = W/t</strong> and <strong>P = &Delta;E/t</strong>; power is measured in watts: 1 W = 1 J/s.",
    "1 kW = 1000 W and 1 MW = 1 000 000 W; always convert times to seconds.",
    "Energy transferred = power &times; time, &Delta;E = Pt; on an energy&ndash;time graph the gradient is the power.",
    "You can measure your own power by timing yourself running up stairs and using P = mgh/t."])

prac = practice([
    (p("(a) Define power. &nbsp;(b) State the unit of power in terms of joules and seconds."),
     "(a) The work done per unit time, or the energy transferred per unit time. &nbsp;(b) watt: 1 W = 1 J/s"),
    (p("A 1.5 kW hairdryer is used for 4.0 minutes. Calculate the energy it transfers."),
     "t = 240 s; &Delta;E = Pt = 1500 &times; 240 = 360 000 J (3.6 &times; 10<sup>5</sup> J)"),
    (p("A weightlifter lifts a bar of weight 1500 N through a height of 2.0 m in 0.80 s.") +
     p("(a) Calculate the work done on the bar. &nbsp;(b) Calculate the power of the weightlifter during the lift."),
     "(a) W = Fd = 1500 &times; 2.0 = 3000 J &nbsp;(b) P = W/t = 3000 &divide; 0.80 = 3750 W &asymp; 3.8 kW"),
    (p("A 9.0 W LED lamp replaces a 60 W filament lamp that gives the same amount of light. Both are used for 5.0 hours.") +
     p("(a) Calculate the energy transferred by each lamp. &nbsp;(b) Suggest why the LED lamp is the better choice."),
     "(a) t = 18 000 s. LED: 9.0 &times; 18 000 = 162 000 J (1.6 &times; 10<sup>5</sup> J); filament: 60 &times; 18 000 = 1 080 000 J (1.1 &times; 10<sup>6</sup> J) &nbsp;(b) It transfers about 9.2 &times; 10<sup>5</sup> J less energy for the same light, so it costs less to run and less energy is wasted heating the surroundings."),
    (p("An electric motor lifts a mass of 50 kg through a height of 12 m in 8.0 s at a steady speed. The electrical power input to the motor is 1.2 kW.") +
     p("(a) Calculate the gain in gravitational potential energy of the mass. &nbsp;(b) Calculate the useful power output of the motor. &nbsp;(c) Calculate the efficiency of the motor and explain why it is less than 100%."),
     "(a) mg&Delta;h = 50 &times; 9.8 &times; 12 = 5880 J (5900 J) &nbsp;(b) P = 5880 &divide; 8.0 = 735 W (740 W) &nbsp;(c) 735 &divide; 1200 &times; 100% = 61%. Some of the input energy is wasted, mainly heating the motor&rsquo;s wires and moving parts (friction) and as sound.")])

book = bookrefs([dict(section="Topic 1.7 <em>Energy, work and power</em>, 1.7.4 Power: power, the watt and measuring power", pages="60&ndash;77")])
res = resources(book, "1.7.4", "18")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 13: Pressure",
                     "You will define pressure as force per unit area, see how it changes with force and area in everyday examples, and find out how the pressure in a liquid depends on depth and density.")]
HTML = lesson(N, "Power", "Topic 1: Motion, Forces and Energy &middot; Lesson 12", parts)
