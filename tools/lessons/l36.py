import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 36
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 36.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="4.2.5", name="Electrical energy and electrical power", page="30",
    core=[("Understand that electric circuits transfer energy from a source of electrical energy, such as an electrical cell or mains supply, to the circuit components and then into the surroundings", ""),
          ("Recall and use the equation for electrical power P = IV", ""),
          ("Recall and use the equation for electrical energy E = IVt", ""),
          ("Define the kilowatt-hour (kWh) and calculate the cost of using electrical appliances where the energy unit is the kWh", "")],
    ext=[],
    extra_note="This subtopic has no Supplement statements: all of it is for Core and Extended candidates.")],
    p("From Lessons 9, 12, 34 and 35 you need:") +
    ul(["power is the rate of energy transfer: P = E/t, measured in watts (1 W = 1 J/s)",
        "energy stores and transfers, and the conservation of energy",
        "current I (in A), p.d. V (in V) and resistance R = V/I"]))

intro = card(h2("Introduction") +
    p("Electricity is the way we move energy from where it is released (a power station, a solar farm, a battery) to where we want it: the kettle, the phone, the street lights. Whole countries use electrical energy measured in <strong>terawatt-hours</strong> (TWh) each year, and every home has a meter that records the energy used so that it can be paid for.") +
    p("How quickly an appliance transfers energy is its <strong>power</strong>. A 2.2 kW kettle transfers energy more than two hundred times as fast as a 10 W LED lamp. The total energy used depends on both the power and how long the appliance is switched on.") +
    p("In this lesson you will describe how circuits transfer energy, calculate electrical power with P = IV and energy with E = IVt, and use the kilowatt-hour to work out the cost of running appliances."))

s1 = card(h2("1. Energy Transfer in Circuits and Electrical Power") +
    p("Electric circuits transfer energy <strong>from a source</strong> of electrical energy, such as a cell or the mains supply, <strong>to the circuit components</strong>, and then <strong>into the surroundings</strong>. In a torch the chemical store of the battery is the source; the current transfers energy electrically to the lamp, which transfers it to the surroundings as light and by heating. A heater transfers it to the thermal store of the surroundings, a motor to kinetic energy, and a speaker as sound. When the energy ends up in the surroundings, usually as thermal energy, we say the power is <strong>dissipated</strong>.") +
    fig("fig36-1-energy-transfer.png", 1, "Electric circuits transfer energy from the source to the components and then into the surroundings.",
        "Three boxes joined by arrows: source (cell or mains supply), then components (lamp, heater, motor), then surroundings (light, thermal, sound). The first arrow is labelled electrical work done; the second energy transferred. Text: power P equals IV is the rate of this energy transfer.", 720) +
    h3("Electrical power") +
    p("The p.d. V is the energy transferred per coulomb, and the current I is the number of coulombs per second, so V &times; I is the energy transferred per second: the power.") +
    formula("P = IV", "P = power in watts (W); I = current in amperes (A); V = p.d. in volts (V).") +
    worked(1, p("(a) A kettle connected to the 230 V mains takes a current of 9.6 A. Calculate its power in kW. (b) Calculate the current in a 60 W lamp on the same supply."),
           p("(a) P = IV = 9.6 &times; 230 = 2208 W &asymp; <strong>2.2 kW</strong>.") +
           p("(b) I = P/V = 60 &divide; 230 = <strong>0.26 A</strong>.") +
           p("Check: higher-power appliances on the same supply take larger currents.", "color:#4A5568;")) +
    worked(2, p("A heater of resistance 2.2 k&Omega; is connected to a 12 V supply. Calculate (a) the current (b) the power."),
           p("(a) I = V/R = 12 &divide; 2200 = 0.005 45 A (5.45 mA).") +
           p("(b) P = IV = 0.005 45 &times; 12 = 0.065 W.") +
           p("Check: keep the unrounded current in your calculator. Rounding I to 0.0055 A first would give 0.066 W, a small rounding error in the final figure.", "color:#4A5568;")) +
    p("Combining P = IV with V = IR gives P = I<sup>2</sup>R and P = V<sup>2</sup>/R. These are useful shortcuts (for example 12<sup>2</sup> &divide; 2200 = 0.065 W above) but you do not need to learn them for this course.") +
    note("Take care", "Convert kW to W, kilohms to ohms and mA to A before using P = IV and R = V/I."))

s2 = card(h2("2. Electrical Energy: E = IVt") +
    p("Since energy = power &times; time (E = Pt) and P = IV:") +
    formula("E = IVt", "E = energy transferred in joules (J); I in A; V in V; t = time in seconds (s).") +
    worked(3, p("A lamp has a current of 0.50 A and a p.d. of 24 V across it. Calculate the energy transferred in (a) 5.0 s (b) 2.0 hours."),
           p("(a) E = IVt = 0.50 &times; 24 &times; 5.0 = <strong>60 J</strong>.") +
           p("(b) t = 2.0 &times; 3600 = 7200 s; E = 0.50 &times; 24 &times; 7200 = 86 400 J &asymp; <strong>8.6 &times; 10<sup>4</sup> J</strong>.") +
           p("Check: the power is 12 W, so 12 J every second.", "color:#4A5568;")) +
    fig("fig36-3-power-ratings.png", 2, "Typical power ratings of household appliances. Appliances that heat (kettles, irons, electric showers) have the highest powers.",
        "A horizontal bar chart of typical power in kilowatts: LED lamp 0.01, laptop 0.06, TV 0.1, fridge 0.15, microwave 0.8, iron 1.2, kettle 2.2, electric shower 8.5.", 680) +
    note("Take care", "In E = IVt the time must be in <strong>seconds</strong> to give joules. For bills, use the kilowatt-hour instead (Section 3)."))

s3 = card(h2("3. The Kilowatt-hour and the Cost of Electricity") +
    p("The joule is a very small unit for household use: an average home might use about 200 000 000 J (2 &times; 10<sup>8</sup> J) in one day. Electricity companies therefore measure energy in <strong>kilowatt-hours</strong>.") +
    formula("energy (kWh) = power (kW) &times; time (h)", "One kilowatt-hour (1 kWh) is the energy transferred by a 1 kW appliance in 1 hour. 1 kWh = 1000 W &times; 3600 s = 3.6 &times; 10<sup>6</sup> J.") +
    fig("fig36-2-kwh-conversions.png", 3, "Unit conversions for kilowatt-hour calculations: convert power to kW and time to hours, then multiply.",
        "Flow chart: power in W, divide by 1000, gives power in kW. Time in seconds divided by 3600, or minutes divided by 60, gives time in hours. Power in kW and time in hours combine to give energy in kWh. Notes: E equals P times t; 1 kWh equals 3.6 times 10 to the 6 joules; cost equals kWh times price per kWh.", 720) +
    formula("cost = number of kWh &times; cost per kWh", "The answer is in the same money unit as the price per kWh (cents in, cents out).") +
    worked(4, p("A water-cooled gaming computer rated at 1.4 kW runs for 10 hours. One kWh costs 15 cents. Calculate (a) the energy used in kWh (b) the cost in dollars (c) the energy in joules."),
           p("(a) E = 1.4 kW &times; 10 h = <strong>14 kWh</strong>.") +
           p("(b) Cost = 14 &times; 15 = 210 cents = <strong>$2.10</strong>.") +
           p("(c) 14 &times; 3.6 &times; 10<sup>6</sup> = <strong>5.0 &times; 10<sup>7</sup> J</strong>.") +
           p("Check: 2 &times; 10<sup>8</sup> J in a day is 2 &times; 10<sup>8</sup> &divide; 3.6 &times; 10<sup>6</sup> &asymp; 56 kWh, so 14 kWh is a large part of a day&rsquo;s use.", "color:#4A5568;")) +
    worked(5, p("A 2.0 kW kettle is used for a total of 15 minutes each day for 30 days. Electricity costs 20 cents per kWh. Calculate the cost."),
           p("Time per day = 15 &divide; 60 = 0.25 h. Energy = 2.0 &times; 0.25 &times; 30 = <strong>15 kWh</strong>.") +
           p("Cost = 15 &times; 20 = 300 cents = <strong>$3.00</strong>.") +
           p("Check: convert minutes to hours first, and power to kW.", "color:#4A5568;")) +
    p("Large amounts of energy are given in megawatt-hours (1 MWh = 1000 kWh), gigawatt-hours and terawatt-hours (1 TWh = 10<sup>9</sup> kWh), for example the yearly electricity use of a country.") +
    note("Take care", "The kilowatt-hour is a unit of <strong>energy</strong>, not power. A kW is a rate; a kWh is an amount."))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;A kilowatt-hour is a unit of power.&rdquo;",
     "A kilowatt-hour is a unit of <strong>energy</strong>: the energy transferred by a 1 kW appliance in 1 hour, equal to 3.6 &times; 10<sup>6</sup> J."),
    ("&ldquo;An appliance with a higher power always costs more to run.&rdquo;",
     "The cost depends on the <strong>energy</strong> used, power &times; time. A 2 kW kettle used for 3 minutes uses less energy than a 100 W TV left on for 5 hours.")])

apps = applications([
    ("Electricity bills", "Meters record the energy used in kWh; the bill is the number of kWh multiplied by the price per kWh."),
    ("Energy labels", "Appliance labels give the power in W or kW and the yearly energy use in kWh, so buyers can compare running costs."),
    ("Saving energy", "Replacing filament lamps with LED lamps of the same brightness cuts the power by about 80%, and the cost by the same amount."),
    ("Solar home systems", "Small solar panels and batteries are rated in watts and watt-hours, so families can work out how long lights and phones can run each evening.")])

summ = summary([
    "Electric circuits transfer energy from a source (cell or mains) to the components and then into the surroundings.",
    "Electrical power P = IV, in watts (1 W = 1 J/s).",
    "Electrical energy E = IVt, in joules, with t in seconds.",
    "One kilowatt-hour is the energy transferred by a 1 kW appliance in 1 hour: 1 kWh = 3.6 &times; 10<sup>6</sup> J.",
    "Energy (kWh) = power (kW) &times; time (h); cost = number of kWh &times; cost per kWh."])

prac = practice([
    (p("(a) State the equation for electrical power in terms of current and p.d. &nbsp;(b) A 12 V car headlamp takes a current of 3.0 A. Calculate its power."),
     "(a) P = IV. &nbsp;(b) P = 3.0 &times; 12 = 36 W."),
    (p("A battery-powered torch is switched on. Describe how energy is transferred from the battery to the surroundings."),
     "Energy is transferred from the chemical store of the battery electrically, by the current, to the lamp. The lamp transfers the energy to the surroundings as light and by heating (thermal energy), so the energy ends up in the thermal store of the surroundings."),
    (p("A television connected to the 230 V mains takes a current of 0.50 A. Calculate the energy it transfers in 2.0 hours, in joules."),
     "t = 2.0 &times; 3600 = 7200 s; E = IVt = 0.50 &times; 230 &times; 7200 = 828 000 J &asymp; 8.3 &times; 10<sup>5</sup> J."),
    (p("(a) Define the kilowatt-hour. &nbsp;(b) A 3.0 kW heater is used for 4.0 hours a day for 7 days. Electricity costs 18 cents per kWh. Calculate the cost of using the heater, in dollars."),
     "(a) The energy transferred by an appliance of power 1 kW in 1 hour (3.6 &times; 10<sup>6</sup> J). &nbsp;(b) Energy = 3.0 &times; 4.0 &times; 7 = 84 kWh; cost = 84 &times; 18 = 1512 cents = $15.12."),
    (p("A 1200 W hair dryer is connected to the 230 V mains and used for 10 minutes.") +
     p("(a) Calculate the current in the hair dryer. &nbsp;(b) Calculate the energy transferred in kWh. &nbsp;(c) Convert your answer to (b) into joules and check it using E = Pt."),
     "(a) I = P/V = 1200 &divide; 230 = 5.2 A. &nbsp;(b) E = 1.2 kW &times; (10/60) h = 0.20 kWh. &nbsp;(c) 0.20 &times; 3.6 &times; 10<sup>6</sup> = 7.2 &times; 10<sup>5</sup> J; check: E = Pt = 1200 &times; 600 = 720 000 J = 7.2 &times; 10<sup>5</sup> J.")])

book = bookrefs([dict(section="Topic 4.2 <em>Electrical quantities</em>, 4.2.5 Electrical energy and electrical power: energy transfer in circuits, P = IV, E = IVt, the kilowatt-hour and the cost of electricity", pages="184&ndash;208")])
res = resources(book, "4.2.5", "30")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 37: Circuit Diagrams and Circuit Components",
                     "You will learn the standard symbols for circuit components and draw and interpret circuit diagrams.")]
HTML = lesson(N, "Electrical Energy and Electrical Power", "Topic 4: Electricity and Magnetism &middot; Lesson 36", parts)
