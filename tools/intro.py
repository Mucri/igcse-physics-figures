"""Build the four INTRODUCTION pages of the Canvas course (same layout as the IGCSE Maths 0580 introduction module).
Run: python3 tools/intro.py   -> out/intro/intro-01-welcome.html ... intro-04-assessment-overview.html
Facts are from the 0625 syllabus 2026-2028 (checked 6 Dec 2026): contents pages, assessment overview (p. 9),
assessment objectives (pp. 10-11), details of the assessment (pp. 42-45), mathematical requirements (p. 52)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan

OUT = os.path.join(HERE, "..", "out", "intro")
NAVY, ORANGE = "#141033", "#E67E22"
TAG = "Cambridge IGCSE Physics (0625) &middot; Syllabus 2026&ndash;2028"
SYL = "https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf"
H2 = "font-family:Georgia, 'Times New Roman', serif; color:%s; border-bottom:2px solid #E2E8F0; padding-bottom:8px; margin-top:0; font-size:1.5rem;" % NAVY
TH = "background:%s; color:#FFFFFF; border:1px solid #E2E8F0; padding:9px 12px; text-align:left;" % NAVY
TD = "border:1px solid #E2E8F0; padding:9px 12px; text-align:left; vertical-align:top;"

def S(t): return '<strong style="color:%s;">%s</strong>' % (NAVY, t)

def hero(title):
    return ('<div style="background:%s; color:#FFFFFF; padding:34px 22px 28px 22px; text-align:center; border-radius:8px; margin-bottom:24px;">'
            '<h1 style="font-family:Georgia, \'Times New Roman\', serif; color:#FFFFFF; font-size:2rem; margin:0 0 8px 0;">%s</h1>'
            '<p style="margin:0; color:#E2E8F0; font-size:1.05rem;">%s</p></div>' % (NAVY, title, TAG))

def lead(*paras):
    ps = "".join('<p style="margin:0 0 %dpx 0; font-size:1.05rem;">%s</p>' % (16 if i < len(paras) - 1 else 0, p) for i, p in enumerate(paras))
    return ('<div style="background:#FFFFFF; border:1px solid #E2E8F0; border-radius:8px; padding:24px 26px; margin-bottom:24px; border-left:5px solid %s;">%s</div>'
            % (ORANGE, ps))

def card(title, inner):
    return ('<div style="background:#FFFFFF; border:1px solid #E2E8F0; border-radius:8px; padding:24px 26px; margin-bottom:24px;">\n'
            '<h2 style="%s">%s</h2>\n%s\n</div>\n' % (H2, title, inner))

def p(t, last=False): return '<p style="margin:0;">%s</p>' % t if last else '<p>%s</p>' % t

def ul(items):
    return ('<ul style="padding-left:22px; margin:0 0 12px 0;">%s</ul>'
            % "".join('<li style="margin-bottom:4px;">%s</li>' % i for i in items))

def table(head, rows, minw=260):
    th = "".join('<th style="%s">%s</th>' % (TH, h) for h in head)
    trs = ""
    for k, r in enumerate(rows):
        bg = "background:#F8FAFC;" if k % 2 else ""
        trs += "<tr>" + "".join('<td style="%s%s">%s</td>' % (TD, bg, c) for c in r) + "</tr>"
    return ('<div style="overflow-x:auto;"><table style="border-collapse:collapse; width:100%%; min-width:%dpx; margin:12px 0; font-size:0.97rem;">'
            '<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (minw, th, trs))

def trait(name, text):
    return ('<div style="background:#F8FAFC; border:1px solid #E2E8F0; border-left:4px solid %s; border-radius:6px; padding:12px 16px; margin-bottom:10px;">'
            '<p style="margin:0 0 2px 0; color:%s;">%s</p><p style="margin:0;">%s</p></div>' % (ORANGE, ORANGE, name, text))

def nxt(label, title, text):
    return ('<div style="background:%s; color:#FFFFFF; border-radius:8px; padding:22px 26px; margin-bottom:24px;"><p style="margin:0; color:%s; font-size:0.85rem;">%s</p>'
            '<p style="margin:8px 0 0 0; color:#FFFFFF; font-size:1.05rem;"><strong style="color:#FFFFFF;">%s</strong> %s</p></div>' % (NAVY, ORANGE, label, title, text))

def page(title, parts):
    return ('<div style="font-family:\'Segoe UI\', Tahoma, Geneva, Verdana, sans-serif; line-height:1.7; color:#2C3E50; background:#F4F7F9; padding:16px; max-width:900px; margin:0 auto;">\n'
            + "\n".join(parts) +
            '<div style="background:%s; color:#ECF0F1; text-align:center; padding:18px; font-size:0.9rem; border-radius:8px;">%s</div></div>' % (NAVY, TAG))

PAGES = []

# ---------------------------------------------------------------- 1 Welcome
PAGES.append(("intro-01-welcome.html", "Welcome!", page("Welcome!", [
    hero("Welcome to IGCSE Physics"),
    lead("Welcome to the " + S("Cambridge IGCSE Physics course (0625)") + ". Physics is the study of matter, energy and forces, from the particles inside an atom to the galaxies of the Universe. In this course you will learn how things move, how energy is transferred, how waves, electricity and magnetism behave, what happens inside the nucleus, and how the Earth, the Sun and the stars fit into the Universe. It is a strong foundation for further study in physics, engineering, medicine, technology and many other fields.",
         "The course is designed for " + S("independent learning") + ". Each lesson takes you through new ideas step by step, so you can study at your own pace while building confidence in scientific reasoning, calculation and problem-solving."),
    card("What You Will Develop",
         ul(["scientific knowledge and understanding of the theories and practice of physics",
             "experimental skills, including planning, handling variables and working safely",
             "the ability to use data and evidence to solve problems and to judge the limits of scientific methods",
             "the skill of communicating clearly, using correct scientific terms, quantities, units and symbols",
             "an understanding of how physics is used to benefit people and the environment"]) +
         p("The topics you will study and how the course is organised are set out on the next page, <em>Course Structure</em>.", True)),
    card("How Each Lesson Works",
         p("Every lesson follows the same layout, so you always know where to find things. Each one includes:") +
         ul(["the syllabus objectives it covers, numbered and worded as in the syllabus and marked Core (C) or Supplement (S)",
             "the prior knowledge it builds on",
             "clear explanations with labelled figures and diagrams",
             "worked examples with full solutions, and &lsquo;Take care&rsquo; notes on common slips",
             "short videos to watch, where available",
             "two common misconceptions and how to correct them",
             "four real-world applications of the physics",
             "a summary of the key points, and the key terms at the end of each topic",
             "five examination-style practice questions, from easier to more challenging, with answers",
             "the matching textbook pages and syllabus page"]) +
         p("Try each worked example yourself before reading the solution, and attempt every practice question before you open its answer. These are the best ways to check your understanding and to find the areas you need to revisit.", True)),
    card("Core and Supplement",
         p("The syllabus is set out in two columns. " + S("Core") + " content is studied by everyone. " + S("Extended") + " candidates study the Core " + S("and") + " the Supplement content. Candidates who study only the Core can achieve a maximum of grade C; the Extended papers lead to grades A* to G. Supplement objectives, sections, worked examples and questions are marked &lsquo;(Supplement)&rsquo; in every lesson, so Core learners know which parts they can leave out.", True)),
    card("By the End of the Course",
         p("You will have a secure command of the physics in the syllabus, stronger skills in calculation, explanation and practical work, and the confidence to tackle unfamiliar questions. These abilities are an excellent foundation for AS &amp; A Level Physics and for future study and careers in science, engineering, medicine and technology.", True)),
    nxt("Next", "Course Structure and Content Overview:", "the six IGCSE Physics topics and how the course is organised.")])))

# ---------------------------------------------------------------- 2 Course structure
rows = [[str(n), name, "%d&ndash;%d" % (a, b), "after Lesson %d" % b] for n, name, a, b in plan.TOPICS]
PAGES.append(("intro-02-course-structure.html", "Course Structure and Content Overview", page("Course Structure and Content Overview", [
    hero("Course Structure and Content Overview"),
    lead("This page shows " + S("what") + " you will study in IGCSE Physics and " + S("how") + " the course is organised. Every lesson is built on the objectives of the Cambridge syllabus."),
    card("Our Learning Approach",
         p("The course aims to help you become:") +
         trait("Confident", "secure in your knowledge of physics, able to apply equations accurately and willing to try different approaches to a problem.") +
         trait("Responsible", "working carefully and safely, checking units and answers, and taking ownership of your own learning and progress.") +
         trait("Reflective", "reviewing your methods, learning from mistakes, and judging whether an answer or a measurement is sensible.") +
         trait("Innovative", "applying ideas to unfamiliar situations, spotting patterns in data, and designing ways to test them.") +
         trait("Engaged", "curious about the physical world and ready to see physics at work in technology, medicine, energy and space.")),
    card("Content Overview",
         p("IGCSE Physics consists of six topics, numbered as in the syllabus (Content overview, page 8; subject content, Core and Supplement, on pages 12&ndash;41). There are 58 lessons, one for each sub-topic, and each topic ends with a 15-question quiz.") +
         table(["Topic", "Title", "Lessons", "Quiz"], rows) +
         p("Alongside the topics you will develop the skills that run through every paper: recalling and using equations, working with units and standard form, drawing and interpreting graphs and diagrams, and describing experiments. These are not a separate topic; they are built up through the course.", True)),
    card("How the Course Is Organised",
         ul(["The course works through the topics in syllabus order, starting with Topic 1: Motion, Forces and Energy.",
             "Each lesson covers one sub-topic of the syllabus, such as 1.1 Physical quantities and measurement techniques. The objectives box at the top of every lesson lists the syllabus statements it covers, word for word, so every statement in the syllabus is taught.",
             "Each lesson builds on the ones before and ends by naming the next, so there are no gaps.",
             "Core and Extended learners follow the same lessons. Supplement objectives, sections and questions are clearly marked.",
             "The last lesson of each topic includes a Key Terms table for the whole topic, ready for revision before the topic quiz."])),
    nxt("Next", "The Syllabus:", "the official document behind every lesson, and how to use it as your study guide.")])))

# ---------------------------------------------------------------- 3 Syllabus
PAGES.append(("intro-03-syllabus.html", "Syllabus", page("Syllabus", [
    hero("The Cambridge Syllabus"),
    lead("The " + S("Cambridge IGCSE Physics (0625) syllabus for 2026, 2027 and 2028") + " sets out exactly what you are expected to know, understand and be able to do. It is the official document behind every lesson in this course, and it is your " + S("roadmap") + " for the year.",
         '<a href="%s" target="_blank" style="color:#1565C0;">Download the syllabus (PDF)</a>' % SYL),
    card("What Is in the Syllabus",
         p("The syllabus is long, but you will use a few parts far more than the rest:") +
         table(["Section", "Pages"], [
             ["Aims", "7"],
             ["Content overview (list of topics)", "8"],
             ["Assessment overview and assessment objectives", "9&ndash;11"],
             ["<strong>Subject content</strong> (every Core and Supplement statement)", "<strong>12&ndash;41</strong>"],
             ["Details of the assessment, including the practical papers", "42&ndash;45"],
             ["Apparatus and safety in the laboratory", "46&ndash;48"],
             ["Electrical symbols", "49"],
             ["Symbols and units for physical quantities", "50&ndash;51"],
             ["Mathematical requirements, presentation of data and conventions", "52&ndash;54"],
             ["Command words", "55"]])),
    card("How to Use It",
         ul(["<strong>Read the subject content early</strong> (pages 12&ndash;41). Each sub-topic, such as 4.2.4 Resistance, lists numbered statements in a Core column and a Supplement column. These are precisely what the examinations test.",
             "<strong>Match lessons to objectives.</strong> Every lesson shows the syllabus code and page it covers. After each lesson, find those statements and tick them off.",
             "<strong>Learn your equations.</strong> No list of equations is given in the examination. Whenever a statement says <em>recall and use</em> an equation, you must learn it, with its symbols and units (pages 50&ndash;51).",
             "<strong>Know the electrical symbols (page 49)</strong> so you can read and draw circuit diagrams.",
             "<strong>Learn the command words (page 55).</strong> Words such as <em>state</em>, <em>describe</em>, <em>explain</em>, <em>calculate</em> and <em>suggest</em> tell you how much an examination answer needs.",
             "<strong>Track your progress.</strong> Return to the syllabus regularly to find statements you are unsure of and revisit those lessons before the examinations."])),
    nxt("Next", "Assessment Overview:", "the papers you will sit and what each one tests.")])))

# ---------------------------------------------------------------- 4 Assessment overview
PAGES.append(("intro-04-assessment-overview.html", "Assessment overview", page("Assessment overview", [
    hero("Assessment Overview"),
    lead("The IGCSE Physics examinations test your knowledge and understanding of physics, your ability to handle information and solve problems, and your experimental skills. All papers are set and marked externally by Cambridge International."),
    card("Your Three Papers",
         p("All candidates take three papers: a multiple-choice paper and a theory paper for their tier, and one practical paper (syllabus pages 9 and 42&ndash;45):") +
         table(["Paper", "Tier", "Time", "Marks", "Share of IGCSE", "Format"], [
             ["<strong>Paper 1</strong> Multiple Choice", "Core", "45 min", "40", "30%", "40 four-option multiple-choice questions"],
             ["<strong>Paper 2</strong> Multiple Choice", "Extended", "45 min", "40", "30%", "40 four-option multiple-choice questions"],
             ["<strong>Paper 3</strong> Theory", "Core", "1 h 15 min", "80", "50%", "short-answer and structured questions"],
             ["<strong>Paper 4</strong> Theory", "Extended", "1 h 15 min", "80", "50%", "short-answer and structured questions"],
             ["<strong>Paper 5</strong> Practical Test", "Core or Extended", "1 h 15 min", "40", "20%", "experiments in a laboratory"],
             ["<strong>Paper 6</strong> Alternative to Practical", "Core or Extended", "1 h", "40", "20%", "written questions on experiments"]], 600) +
         p("Core candidates take Papers 1 and 3, and are eligible for grades C to G. Extended candidates take Papers 2 and 4, which test the Core and Supplement content, and are eligible for grades A* to G. Every candidate also takes either Paper 5 or Paper 6; both test the same experimental skills.", True)),
    card("Assessment Objectives",
         p("Every question is written to test one of three assessment objectives (syllabus pages 10&ndash;11):") +
         table(["Assessment objective", "Whole qualification", "Papers 1&ndash;4", "Papers 5 and 6"], [
             ["<strong>AO1</strong> Knowledge with understanding", "50%", "63%", "&ndash;"],
             ["<strong>AO2</strong> Handling information and problem-solving", "30%", "37%", "&ndash;"],
             ["<strong>AO3</strong> Experimental skills and investigations", "20%", "&ndash;", "100%"]], 520) +
         ul(["<strong>AO1</strong>: recalling and explaining facts, laws, definitions, equations, quantities and units, and how physics is applied in everyday life and technology.",
             "<strong>AO2</strong>: selecting, organising and presenting information, translating between words, tables, graphs and equations, calculating, spotting patterns, and explaining unfamiliar situations.",
             "<strong>AO3</strong>: planning experiments, using apparatus safely, making and recording measurements, interpreting and evaluating results, and suggesting improvements."]) +
         p("Practical skills make up a fifth of the qualification, so pay close attention to the experiments described in the lessons: what is measured, with what instrument, and how errors are reduced.", True)),
    card("In the Examination Room",
         ul(["Calculators may be used in all parts of the examination (syllabus page 52).",
             "No list of equations is provided: learn every equation that the syllabus asks you to recall and use.",
             "Show your working in calculations, give the unit with every answer, and give answers to a sensible number of significant figures.",
             "Command words such as <em>state</em>, <em>describe</em>, <em>explain</em> and <em>calculate</em> are defined on syllabus page 55 and tell you what kind of answer is expected."])),
    card("Quizzes and Grading",
         p("After each of the six topics there is a 15-question quiz in this course, written at Extended level in the style of the examination papers. Use the quizzes to check your progress before moving on.") +
         p("Cambridge IGCSE results are reported as grades " + S("A*, A, B, C, D, E, F or G") + ", where A* is the highest.", True)),
    nxt("Start Here", "Lesson 1: Physical Quantities and Measurement Techniques", "(1.1). You will learn to measure length, volume and time accurately, and to tell scalar quantities from vector quantities.")])))

def build():
    os.makedirs(OUT, exist_ok=True)
    for fname, title, body in PAGES:
        assert "wix" not in body.lower()
        open(os.path.join(OUT, fname), "w", encoding="utf-8").write(body)
        print("intro", fname, title, len(body))
    return PAGES

if __name__ == "__main__":
    build()
