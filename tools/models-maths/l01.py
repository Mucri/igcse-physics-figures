import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from builder import *
from plan import folder
N = 1
FOLD = folder(N)
def fig(f, k, cap, alt, width=640): return figure(FOLD, f, "Figure 1.%d" % k, cap, alt, width)

obj = objectives([dict(
    code="1.1", name="Types of number", page="12 (Core) and 32 (Extended)",
    core=[("Identify and use: natural numbers; integers (positive, zero and negative); prime numbers; square numbers; cube numbers; common factors; common multiples; rational and irrational numbers; reciprocals.",
           "Example tasks include: convert between numbers and words, e.g. six billion is 6 000 000 000, 10 007 is ten thousand and seven; express 72 as a product of its prime factors; find the highest common factor (HCF) of two numbers; find the lowest common multiple (LCM) of two numbers.")],
    ext=[],
    extra_note="E1.1 has exactly the same wording as C1.1, so this lesson is the same for Core and Extended candidates. Extended questions often combine these ideas with indices and surds (Lessons 7 and 17).")],
    p("This is the first lesson of the course. You need:") +
    ul(["your multiplication tables up to 12 × 12, and short division",
        "place value for whole numbers and decimals",
        "the meaning of a fraction such as 3/4, and of a negative number on a number line"]))

intro = card(h2("Introduction") +
    p("Every number you will ever use in this course belongs to one or more <strong>families</strong>. The number 9 is a natural number, an integer, a square number and a rational number all at once; √2 belongs to none of the first three families and is not rational either.") +
    p("Knowing the families matters because exam questions use the names without explanation: &ldquo;write down a prime number from this list&rdquo;, &ldquo;find the lowest common multiple&rdquo;, &ldquo;give an irrational number between 4 and 5&rdquo;. A wrong idea about one word (for example, thinking 1 is prime) costs marks on easy questions.") +
    p("In this lesson you will meet each type of number, write numbers in words and figures, break numbers into <strong>prime factors</strong>, and use prime factors to find the <strong>HCF</strong> and <strong>LCM</strong>, which solve many real problems about sharing and timing."))

s1 = card(h2("1. Number Families") +
    p("The table gives the definitions you must know. Notice that the families are <strong>nested</strong>: every natural number is an integer, every integer is rational, and every rational number is real (Figure 1.1).") +
    table(["Type of number", "Meaning", "Examples"], [
        ["Natural number", "A positive counting number", "1, 2, 3, 4, &hellip;"],
        ["Integer", "A whole number that is positive, zero or negative", "&hellip;, −3, −2, −1, 0, 1, 2, 3, &hellip;"],
        ["Prime number", "A natural number with <strong>exactly two</strong> factors: 1 and itself", "2, 3, 5, 7, 11, 13, 17, 19, 23, 29"],
        ["Square number", "The result of multiplying an integer by itself", "1, 4, 9, 16, 25, 36, &hellip; (e.g. 49 = 7 × 7)"],
        ["Cube number", "The result of multiplying an integer by itself three times", "1, 8, 27, 64, 125, &hellip; (e.g. 1000 = 10 × 10 × 10)"],
        ["Rational number", "A number that can be written as a fraction a/b, where a and b are integers and b ≠ 0", "7 = 7/1, −0.75 = −3/4, 0.333&hellip; = 1/3"],
        ["Irrational number", "A number that <strong>cannot</strong> be written as a fraction; its decimal never ends and never repeats", "√2, √7, π, 3√5"],
        ["Reciprocal", "The reciprocal of a number x is 1/x; a number times its reciprocal is 1", "reciprocal of 4 is 1/4; of 2/3 is 3/2"]]) +
    fig("fig1-1-number-sets.png", 1, "The number families are nested inside each other. Irrational numbers are real numbers that are outside the rational numbers.",
        "Nested rounded rectangles. Natural numbers 1, 2, 3, 17, 100 sit inside Integers, which also contain 0, -4 and -25. Integers sit inside Rational numbers, which also contain one half, -0.75, 0.333 recurring and 22/7. Rational numbers sit inside Real numbers, which also contain the irrational numbers root 2, pi, root 7 and 3 root 5.", 700) +
    note("Take care", "1 is <strong>not</strong> a prime number: it has only one factor. 2 is the only even prime. The square root of a square number is rational (√49 = 7), but the square root of any other natural number is irrational (√50 is irrational).") +
    worked(1, p("Here is a list of numbers.") +
              p("−8 &nbsp;&nbsp; 0 &nbsp;&nbsp; 1 &nbsp;&nbsp; 2 &nbsp;&nbsp; 3/5 &nbsp;&nbsp; √16 &nbsp;&nbsp; √20 &nbsp;&nbsp; 27 &nbsp;&nbsp; 51 &nbsp;&nbsp; π", "text-align:center;font-weight:700;") +
              p("From the list, write down (a) the integers, (b) a prime number, (c) a cube number, (d) the irrational numbers, (e) the reciprocal of 3/5."),
           p("Simplify first: √16 = 4, so √16 is an integer.") +
           p("(a) <strong>−8, 0, 1, 2, √16, 27, 51</strong>.") +
           p("(b) <strong>2</strong>. (51 is not prime: 5 + 1 = 6 is divisible by 3, and 51 = 3 × 17.)") +
           p("(c) <strong>1</strong> (1 × 1 × 1) or <strong>27</strong> (3 × 3 × 3). Also −8 = (−2)<sup>3</sup> is a cube of an integer.") +
           p("(d) <strong>√20 and π</strong>. 20 is not a square number, so √20 is irrational.") +
           p("(e) 1 ÷ 3/5 = <strong>5/3</strong>.") +
           p("Check: every number appears at least once across (a) and (d), or is the fraction 3/5, which is rational but not an integer.", "color:#4A5568;")) +
    h3("Numbers in words and figures") +
    p("Group the digits in threes from the right: units, thousands, millions, billions. One <strong>billion</strong> is 1 000 000 000 (a thousand million). Write a zero for every empty place.") +
    worked(2, p("(a) Write 4 060 017 in words. &nbsp;(b) Write six billion, forty thousand and nine in figures."),
           p("(a) 4 | 060 | 017 is four million, sixty thousand and seventeen: <strong>four million, sixty thousand and seventeen</strong>.") +
           p("(b) 6 billion = 6 000 000 000; forty thousand = 40 000; nine = 9. Total: <strong>6 000 040 009</strong>.") +
           p("Check: the answer has 10 digits, as every number in the billions must.", "color:#4A5568;")))

s2 = card(h2("2. Factors, Multiples and Prime Factors") +
    p("A <strong>factor</strong> of a number divides it exactly; a <strong>multiple</strong> of a number is in its times table. The factors of 12 are 1, 2, 3, 4, 6, 12; the multiples of 12 are 12, 24, 36, &hellip;. A <strong>common factor</strong> divides two numbers, and a <strong>common multiple</strong> is in both times tables.") +
    p("Every natural number greater than 1 can be written as a product of primes in exactly one way. To find it, split the number into any two factors and keep splitting until every branch ends in a prime: this is a <strong>factor tree</strong>.") +
    fig("fig1-2-factor-tree-72.png", 2, "A factor tree for 72. The primes at the ends of the branches (circled) multiply to give 72.",
        "Factor tree: 72 splits into 8 and 9; 8 splits into 2 and 4; 4 splits into 2 and 2; 9 splits into 3 and 3. The circled primes are 2, 2, 2, 3, 3, and 72 = 2 cubed times 3 squared.", 520) +
    formula("72 = 2 × 2 × 2 × 3 × 3 = 2<sup>3</sup> × 3<sup>2</sup>", "Write the primes in increasing order and use index notation. Any first split (2 × 36 or 6 × 12) gives the same answer.") +
    p("Divisibility tests speed this up: a number is divisible by <strong>2</strong> if it is even, by <strong>3</strong> if its digit sum is divisible by 3, by <strong>5</strong> if it ends in 0 or 5, and by <strong>9</strong> if its digit sum is divisible by 9.") +
    h3("HCF and LCM from prime factors") +
    p("The <strong>highest common factor (HCF)</strong> is the largest number that divides both numbers. The <strong>lowest common multiple (LCM)</strong> is the smallest number that both divide into. Put the prime factors in a Venn diagram, with shared primes in the overlap.") +
    fig("fig1-3-venn-hcf-lcm.png", 3, "72 = 2<sup>3</sup> × 3<sup>2</sup> and 60 = 2<sup>2</sup> × 3 × 5. The HCF multiplies the overlap; the LCM multiplies every prime in the diagram.",
        "Venn diagram. Left circle prime factors of 72 holds 2 and 3 on its own. The overlap holds 2, 2 and 3. Right circle prime factors of 60 holds 5 on its own. HCF = 2 x 2 x 3 = 12 and LCM = 2 x 2 x 2 x 3 x 3 x 5 = 360.", 600) +
    formula("HCF: lowest power of each shared prime &nbsp;&nbsp; LCM: highest power of every prime",
            "For 72 = 2<sup>3</sup> × 3<sup>2</sup> and 60 = 2<sup>2</sup> × 3 × 5: HCF = 2<sup>2</sup> × 3 = 12 and LCM = 2<sup>3</sup> × 3<sup>2</sup> × 5 = 360. Check: HCF × LCM = 12 × 360 = 4320 = 72 × 60.") +
    worked(3, p("(a) Write 180 as a product of its prime factors. &nbsp;(b) Find the highest common factor of 180 and 84. &nbsp;(c) Find the lowest common multiple of 180 and 84."),
           p("(a) 180 = 2 × 90 = 2 × 2 × 45 = 2 × 2 × 3 × 15 = 2 × 2 × 3 × 3 × 5, so <strong>180 = 2<sup>2</sup> × 3<sup>2</sup> × 5</strong>.") +
           p("(b) 84 = 2 × 2 × 3 × 7 = 2<sup>2</sup> × 3 × 7. Shared primes, lowest powers: 2<sup>2</sup> × 3 = <strong>12</strong>.") +
           p("(c) Every prime, highest powers: 2<sup>2</sup> × 3<sup>2</sup> × 5 × 7 = <strong>1260</strong>.") +
           p("Check: 1260 ÷ 180 = 7 and 1260 ÷ 84 = 15, both whole numbers; and 12 × 1260 = 15 120 = 180 × 84.", "color:#4A5568;")) +
    worked(4, p("Bus A leaves the station every 12 minutes and bus B every 18 minutes. Both leave together at 07 45. At what time do they next leave together?") +
              p("A rectangular floor measures 3.6 m by 2.4 m. It is covered exactly by square tiles, all the same size, with no cutting. Find the largest possible tile side, and the number of tiles needed."),
           p("<strong>Buses.</strong> They meet again after a time that is a multiple of both 12 and 18: the LCM. 12 = 2<sup>2</sup> × 3 and 18 = 2 × 3<sup>2</sup>, so LCM = 2<sup>2</sup> × 3<sup>2</sup> = 36. Next together at 07 45 + 36 min = <strong>08 21</strong>.") +
           p("<strong>Tiles.</strong> Work in centimetres: 360 cm and 240 cm. The tile side must divide both, and be as large as possible: the HCF. 360 = 2<sup>3</sup> × 3<sup>2</sup> × 5 and 240 = 2<sup>4</sup> × 3 × 5, so HCF = 2<sup>3</sup> × 3 × 5 = 120. Tiles of side <strong>120 cm</strong>; 360 ÷ 120 = 3 and 240 ÷ 120 = 2, so <strong>6 tiles</strong>.") +
           p("Check: &ldquo;next time together&rdquo; and &ldquo;repeating events&rdquo; mean LCM; &ldquo;largest equal pieces&rdquo; or &ldquo;sharing exactly&rdquo; mean HCF.", "color:#4A5568;")) +
    note("Take care", "Do not multiply the two numbers to get the LCM: 12 × 18 = 216 is a common multiple, but not the <strong>lowest</strong>. In a &ldquo;product of prime factors&rdquo; answer, write a product (2<sup>2</sup> × 3<sup>2</sup> × 5), not a list of primes or a factor tree."))

s3 = card(h2("3. Rational Numbers, Irrational Numbers and Reciprocals") +
    p("A number is <strong>rational</strong> if it can be written as a/b with a and b integers and b ≠ 0. Every integer, every terminating decimal (0.375 = 3/8) and every recurring decimal (0.181818&hellip; = 2/11) is rational.") +
    p("A number is <strong>irrational</strong> if it cannot be written as a fraction. Its decimal goes on for ever without repeating. The ones you will meet most are square roots of non-square numbers (√3, √10), cube roots of non-cube numbers, and π.") +
    table(["Number", "Rational or irrational?", "Reason"], [
        ["√81", "Rational", "√81 = 9 = 9/1"],
        ["0.4545&hellip; (recurring)", "Rational", "Recurring decimal: 0.4545&hellip; = 5/11"],
        ["22/7", "Rational", "Already a fraction (it is only an approximation to π)"],
        ["π", "Irrational", "Its decimal never ends or repeats"],
        ["√12", "Irrational", "12 is not a square number"],
        ["∛27", "Rational", "∛27 = 3"]]) +
    p("The <strong>reciprocal</strong> of a number is 1 divided by that number. To find the reciprocal of a fraction, turn it upside down; write a mixed number as an improper fraction first. Zero has no reciprocal.") +
    worked(5, p("(a) Write down an irrational number between 6 and 7. &nbsp;(b) Find the reciprocal of 0.8, and of 2 3/4. &nbsp;(c) Show that 0.125 is rational."),
           p("(a) 6<sup>2</sup> = 36 and 7<sup>2</sup> = 49, so any √n with 36 &lt; n &lt; 49 and n not a square works, e.g. <strong>√40</strong>. (π + 3 ≈ 6.14 also works.)") +
           p("(b) 0.8 = 4/5, so its reciprocal is <strong>5/4 = 1.25</strong>. 2 3/4 = 11/4, so its reciprocal is <strong>4/11</strong>.") +
           p("(c) 0.125 = 125/1000 = <strong>1/8</strong>, a fraction of two integers, so it is rational.") +
           p("Check: 0.8 × 1.25 = 1 and 11/4 × 4/11 = 1.", "color:#4A5568;")))

vids = "__VIDEOS__"

mis = misconceptions([
    ("&ldquo;1 is a prime number because it only divides by 1 and itself.&rdquo;",
     "A prime has <strong>exactly two</strong> different factors. 1 has only one factor, so it is not prime. The smallest prime is 2."),
    ("&ldquo;Every square root is irrational.&rdquo;",
     "The square root of a <strong>square number</strong> is an integer, so it is rational: √64 = 8. Only square roots of non-square numbers (√2, √50) are irrational.")])

apps = applications([
    ("Internet security", "Online banking uses codes built from two very large primes multiplied together. Multiplying is quick, but splitting the product back into its prime factors would take computers thousands of years."),
    ("Timetables and gears", "Two buses, traffic lights or machine parts with different cycle times line up again after the LCM of their cycles: cycles of 40 s and 60 s line up every 120 s."),
    ("Packing and sharing", "A shop with 84 pens and 180 pencils can make at most HCF(84, 180) = 12 identical packs, each with 7 pens and 15 pencils."),
    ("Measurement", "A square tile of side 1 m has a diagonal of √2 m. Because √2 is irrational, any ruler reading of the diagonal (1.414 m) is an approximation.")])

summ = summary([
    "Natural numbers 1, 2, 3, &hellip; sit inside the integers, which sit inside the rational numbers, which sit inside the real numbers.",
    "A prime has exactly two factors; 1 is not prime and 2 is the only even prime.",
    "Square numbers are n × n and cube numbers are n × n × n for an integer n.",
    "Every natural number greater than 1 is a unique product of primes: <strong>72 = 2<sup>3</sup> × 3<sup>2</sup></strong>.",
    "<strong>HCF</strong>: lowest power of each shared prime. <strong>LCM</strong>: highest power of every prime. HCF × LCM = the product of the two numbers.",
    "Rational numbers can be written as a/b; terminating and recurring decimals are rational. √(non-square) and π are irrational.",
    "The reciprocal of x is 1/x; the reciprocal of a/b is b/a."])

prac = practice([
    (p("Here is a list of numbers.") +
     p("−5 &nbsp;&nbsp; 1 &nbsp;&nbsp; 9 &nbsp;&nbsp; 15 &nbsp;&nbsp; 23 &nbsp;&nbsp; 27 &nbsp;&nbsp; √11 &nbsp;&nbsp; 0.6", "text-align:center;font-weight:700;") +
     p("From the list, write down (a) a prime number, (b) a square number, (c) a cube number, (d) an irrational number, (e) the reciprocal of 9."),
     "(a) 23 &nbsp;(b) 1 or 9 &nbsp;(c) 1 or 27 &nbsp;(d) √11 &nbsp;(e) 1/9"),
    (p("(a) Write the number 8 305 060 in words.") +
     p("(b) Write three billion, seven million and twelve in figures."),
     "(a) Eight million, three hundred and five thousand and sixty. &nbsp;(b) 3 007 000 012"),
    (p("(a) Write 252 as a product of its prime factors.") +
     p("(b) Find the highest common factor (HCF) of 252 and 120.") +
     p("(c) Find the lowest common multiple (LCM) of 252 and 120."),
     "(a) 2<sup>2</sup> × 3<sup>2</sup> × 7 &nbsp;(b) 12 &nbsp;(c) 2520 &nbsp;(120 = 2<sup>3</sup> × 3 × 5)"),
    (p("A red light flashes every 15 seconds and a green light flashes every 25 seconds. They flash together at 21 00 00 (hours, minutes, seconds).") +
     p("Find the next time at which they flash together, and how many times they flash together in the following 10 minutes (after 21 00 00)."),
     "LCM(15, 25) = 75 s, so next at 21 01 15. In 600 s: 600 ÷ 75 = 8 times."),
    (p("(a) Write 540 as a product of its prime factors.") +
     p("(b) Find the smallest positive integer k such that 540k is a square number.") +
     p("(c) Find the smallest positive integer m such that 540m is a cube number."),
     "(a) 540 = 2<sup>2</sup> × 3<sup>3</sup> × 5 &nbsp;(b) k = 15 (540 × 15 = 8100 = 90<sup>2</sup>) &nbsp;(c) m = 50 (540 × 50 = 27 000 = 30<sup>3</sup>)")])

book = bookrefs([dict(section="Chapter 1 <em>Number</em>: types of number, factors, multiples, prime numbers, HCF and LCM", pages="2&ndash;6")])
res = resources(book, "C1.1 / E1.1", "12 (Core) and 32 (Extended)")

parts = [obj, intro, s1, s2, s3, vids, mis, apps, summ, prac, res, end_badge(N),
         coming_next("Lesson 2: Sets",
                     "You will describe sets with set notation, draw Venn diagrams for two and three sets, and use them to solve problems.")]
HTML = lesson(N, "Types of Number", "Topic 1: Number &middot; Lesson 1", parts)
