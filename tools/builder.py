"""Canvas Lite lesson builder for Cambridge IGCSE Physics 0625 (Empiras Global Academy).
Ported from the 9709 Paper 2 builder; same house style and checks.

Follows the project doc "Lesson Brief" (4 Dec 2026): inline styles only, no
<style>/class/script/svg/grid/flex, pure ASCII output, <details> answer buttons.
Write lesson content with Unicode maths symbols; asc() converts every
non-ASCII character to an HTML entity.
"""
import html, re

NAVY = "#141033"; ORANGE = "#E67E22"; TEXT = "#2C3E50"; BG = "#F4F7F9"
GREEN = "#2F855A"; RED = "#C0392B"; GREY = "#718096"
from plan import REPO_RAW, SYLLABUS_URL

NAMED = {
    "−": "&minus;", "≤": "&le;", "≥": "&ge;", "√": "&radic;",
    "×": "&times;", "÷": "&divide;", "θ": "&theta;", "α": "&alpha;",
    "β": "&beta;", "π": "&pi;", "°": "&deg;", "→": "&rarr;",
    "⇔": "&hArr;", "⇒": "&rArr;", "≠": "&ne;", "≈": "&asymp;",
    "≡": "&equiv;", "∈": "&isin;", "ℝ": "&#8477;", "–": "&ndash;",
    "—": "&mdash;", "·": "&middot;", "‘": "&lsquo;", "’": "&rsquo;",
    "“": "&ldquo;", "”": "&rdquo;", "½": "&frac12;", "±": "&plusmn;",
    "∞": "&infin;", "…": "&hellip;", " ": "&nbsp;", "•": "&bull;",
    "∫": "&int;", "∴": "&there4;", "λ": "&lambda;", "′": "&prime;",
}

def asc(s):
    out = []
    for ch in s:
        if ord(ch) < 128:
            out.append(ch)
        elif ch in NAMED:
            out.append(NAMED[ch])
        else:
            out.append("&#%d;" % ord(ch))
    return "".join(out)

# ---------------------------------------------------------------- components
# House style copied from the AS Maths 9709 Lesson 11 reference page (5 Dec 2026):
# sections sit directly on the page background; only the objectives, worked examples,
# figures, videos, practice questions and resources are framed.
H2 = "color:%s;font-size:22px;border-bottom:2px solid #E2E8F0;padding-bottom:6px;margin:32px 0 14px 0;" % NAVY

def wrapper(inner):
    return ('<div style="font-family:\'Segoe UI\',Tahoma,Geneva,Verdana,sans-serif;background:%s;color:%s;'
            'line-height:1.7;font-size:16px;max-width:900px;margin:0 auto;padding:16px;box-sizing:border-box;">\n%s\n</div>\n'
            % (BG, TEXT, inner))

def header(n, title, subtitle):
    return ('<div style="background:%s;border-radius:8px;padding:32px 24px;text-align:center;">'
            '<h1 style="font-family:Georgia,\'Times New Roman\',serif;color:#FFFFFF;font-size:30px;line-height:1.3;margin:0;">Lesson %d: %s</h1>'
            '<p style="color:#E2E8F0;font-size:17px;margin:10px 0 0 0;">%s</p></div>' % (NAVY, n, title, subtitle))

def body_open():
    return ''

def body_close():
    return ''

def card(inner, extra=""):
    """A plain section (no frame), as in the reference lesson."""
    return '<div style="margin:0;%s">%s</div>' % (extra, inner)

def h2(text):
    return '<h2 style="%s">%s</h2>' % (H2, text)

def h3(text):
    return '<h3 style="color:%s;font-size:18px;margin:22px 0 10px 0;">%s</h3>' % (NAVY, text)

def p(text, extra=""):
    return '<p style="margin:0 0 14px 0;%s">%s</p>' % (extra, text)

def ul(items):
    return ('<ul style="margin:0 0 14px 0;padding-left:22px;">' +
            "".join('<li style="margin-bottom:6px;">%s</li>' % i for i in items) + '</ul>')

def objectives(sections, prior):
    """sections: list of dict(code, name, core=[(bullet, note)], ext=[(bullet, note)], page, extra_note).
    Core rows are tagged C, Extended-only rows E (the Extended tier contains all Core content)."""
    out = ['<h2 style="color:%s;font-size:20px;margin:0 0 6px 0;">Learning Objectives</h2>' % NAVY]
    for s in sections:
        def rows(lst, tag, col):
            return "".join(
                '<tr><td style="vertical-align:top;padding:7px 10px;padding-left:24px;text-indent:-14px;border-top:1px solid #EDF2F7;">'
                '&bull;&nbsp;&nbsp;<strong style="color:%s;">%s</strong>&nbsp; %s</td>'
                '<td style="vertical-align:top;padding:7px 10px;border-top:1px solid #EDF2F7;color:#4A5568;">%s</td></tr>' % (col, tag, b, n)
                for b, n in lst)
        out.append('<table style="width:100%%;border-collapse:collapse;table-layout:fixed;font-size:15px;margin:0 0 8px 0;">'
                   '<tr><td colspan="2" style="background:#FCE8EA;color:%s;font-weight:bold;padding:8px 10px;">%s %s</td></tr>'
                   '<tr><td style="vertical-align:top;padding:7px 10px;width:56%%;color:%s;">Candidates should be able to:</td>'
                   '<td style="vertical-align:top;padding:7px 10px;color:%s;">Notes and examples</td></tr>%s%s</table>'
                   % (NAVY, s["code"], s["name"], NAVY, NAVY, rows(s.get("core", []), "C", NAVY), rows(s.get("ext", []), "S", ORANGE)))
        extra = (" " + s["extra_note"]) if s.get("extra_note") else ""
        out.append('<p style="font-size:14px;color:%s;margin:0 0 4px 0;"><strong style="color:%s;">C</strong> Core &nbsp;&middot;&nbsp; '
                   '<strong style="color:%s;">S</strong> Supplement (Extended candidates only).</p>' % (GREY, NAVY, ORANGE))
        out.append('<p style="font-size:14px;color:%s;margin:0;">Cambridge IGCSE Physics 0625 syllabus for 2026, 2027 and 2028, subject content %s, page %s.%s</p>'
                   % (GREY, s["code"], s["page"], extra))
    out.append('<hr style="border:none;border-top:1px dashed #CBD5E0;margin:16px 0;">')
    out.append('<p style="font-weight:bold;color:%s;margin:0 0 6px 0;">Prior Knowledge</p>' % NAVY)
    out.append(prior)
    return ('<div style="background:#FFFFFF;border-left:5px solid %s;border-radius:8px;padding:20px 24px;margin:24px 0;">%s</div>'
            % (ORANGE, "".join(out)))

def formula(text, sub=""):
    s = ('<div style="background:#FFFFFF;border:1px solid #E2E8F0;border-left:5px solid %s;border-radius:6px;padding:14px 18px;'
         'margin:14px 0;text-align:center;font-weight:bold;font-size:18px;color:%s;">%s' % (ORANGE, NAVY, text))
    if sub:
        s += '<div style="font-weight:normal;font-size:15px;color:#4A5568;margin-top:6px;">%s</div>' % sub
    return s + '</div>'

def note(title, text):
    return ('<div style="background:#FFF4E6;border-left:5px solid %s;border-radius:6px;padding:12px 16px;margin:14px 0;">'
            '<p style="color:%s;font-weight:bold;text-transform:uppercase;letter-spacing:0.5px;font-size:14px;margin:0 0 4px 0;">%s</p>'
            '<p style="margin:0;">%s</p></div>' % (ORANGE, ORANGE, title, text))

def table(headers, rows, widths=None):
    th = "".join('<td style="padding:10px 12px;background:%s;color:#FFFFFF;font-weight:bold;">%s</td>' % (NAVY, h) for h in headers)
    trs = ""
    for k, r in enumerate(rows):
        last = (k == len(rows) - 1)
        bg = "background:#F8FAFC;" if k % 2 else ""
        bd = "" if last else "border-bottom:1px solid #E2E8F0;"
        cells = []
        for j, c in enumerate(r):
            first = "font-weight:bold;color:%s;" % NAVY if j == 0 else ""
            cells.append('<td style="padding:10px 12px;%s%svertical-align:top;%s">%s</td>' % (bd, bg, first, c))
        trs += "<tr>" + "".join(cells) + "</tr>"
    return ('<div style="overflow-x:auto;margin:0 0 14px 0;"><table style="width:100%%;border-collapse:collapse;background:#FFFFFF;font-size:15px;">'
            '<tr>%s</tr>%s</table></div>' % (th, trs))

def figure(folder, fname, label, caption, alt, width=640):
    url = "%s/%s/%s" % (REPO_RAW, folder, fname)
    return ('<div style="background:#FFFFFF;border:1px solid #E2E8F0;border-radius:8px;padding:12px;margin:0 0 6px 0;text-align:center;">'
            '<img src="%s" alt="%s" style="display:block;width:100%%;max-width:%dpx;height:auto;margin:0 auto;"></div>'
            '<p style="font-size:14px;color:%s;text-align:center;margin:0 0 16px 0;"><strong>%s</strong> %s</p>'
            % (url, html.escape(alt, quote=True), width, GREY, label, caption))

def worked(n, question, steps):
    return ('<div style="background:#FFFFFF;border-top:4px solid %s;border-radius:6px;padding:18px 22px;margin:16px 0;">'
            '<p style="margin:0 0 10px 0;"><span style="display:inline-block;background:%s;color:#FFFFFF;font-size:13px;font-weight:bold;'
            'letter-spacing:0.8px;text-transform:uppercase;padding:3px 10px;border-radius:4px;">Worked Example %d</span></p>'
            '%s<div style="border-top:1px dashed #CBD5E0;padding-top:10px;">'
            '<p style="font-weight:bold;color:%s;margin:0 0 6px 0;">Solution</p>%s</div></div>'
            % (NAVY, NAVY, n, question, ORANGE, steps))

def videos(vlist):
    """vlist: dict(id, title, channel, length, section, look)"""
    out = [h2("Watch and Learn")]
    for v in vlist:
        desc = " ".join(x for x in [v.get("look", ""), "Use it with Section %s." % v["section"]] if x)
        out.append('<div style="background:#FFFFFF;border-radius:8px;padding:16px;margin:0 0 16px 0;">'
                   '<iframe width="100%%" height="360" src="https://www.youtube.com/embed/%s?start=0&amp;end=600" title="%s" '
                   'style="border:0;border-radius:6px;max-width:100%%;" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>'
                   '<p style="font-size:15px;margin:10px 0 0 0;"><strong style="color:%s;">%s</strong><br>'
                   '<span style="color:%s;">%s &middot; %s. %s</span></p></div>'
                   % (v["id"], html.escape(v["title"], quote=True), NAVY, v["title_html"], GREY, v["channel"], v["length"], desc))
    return "".join(out)

def misconceptions(pairs):
    out = [h2("Misconceptions")]
    for k, (wrong, right) in enumerate(pairs):
        out.append('<div style="background:#FDECEA;color:%s;border-left:4px solid %s;border-radius:6px;padding:10px 14px;margin:0 0 8px 0;">&#10060; %s</div>' % (RED, RED, wrong))
        out.append('<div style="background:#EAF7EF;color:%s;border-left:4px solid %s;border-radius:6px;padding:10px 14px;margin:0 0 %dpx 0;">&#10004; %s</div>'
                   % (GREEN, GREEN, 20 if k < len(pairs) - 1 else 14, right))
    return "".join(out)

def applications(items):
    assert len(items) == 4
    def cell(t, d):
        return ('<td style="background:#FFFFFF;border:1px solid #E2E8F0;border-radius:6px;padding:14px;vertical-align:top;">'
                '<p style="color:%s;font-weight:bold;text-transform:uppercase;letter-spacing:0.5px;font-size:14px;margin:0 0 6px 0;">%s</p>'
                '<p style="margin:0;font-size:15px;">%s</p></td>' % (ORANGE, t, d))
    return (h2("Real-World Applications") +
            '<table style="width:100%%;border-collapse:separate;border-spacing:8px;table-layout:fixed;margin:0 0 4px 0;">'
            '<tr>%s%s</tr><tr>%s%s</tr></table>' % (cell(*items[0]), cell(*items[1]), cell(*items[2]), cell(*items[3])))

def summary(items):
    return h2("Summary") + ul(items)

def key_terms(topic, rows):
    return h2("Key Terms for Topic %s" % topic) + table(["Term", "Meaning"], rows)

def practice(qs):
    """qs: list of (question_html, answer_html)"""
    assert len(qs) == 5
    out = [h2("Practice Questions"),
           '<p style="font-size:14px;color:#4A5568;margin:0 0 12px 0;">Attempt each question fully before you open its answer. '
           'If your answer differs, go back to the matching worked example and find where your working changed.</p>']
    for k, (q, a) in enumerate(qs, 1):
        out.append('<div style="background:#FFFFFF;border:1px solid #E2E8F0;border-radius:6px;padding:14px 18px;margin:0 0 12px 0;">'
                   '<p style="font-weight:bold;color:%s;margin:0 0 6px 0;">Question %d</p>%s'
                   '<details style="margin:10px 0 0 0;"><summary style="display:inline-block;cursor:pointer;background:%s;color:#FFFFFF;'
                   'font-size:14px;font-weight:bold;padding:5px 14px;border-radius:4px;">See the answer</summary>'
                   '<div style="background:#EAF7EF;border-left:4px solid %s;border-radius:4px;padding:8px 12px;margin:8px 0 0 0;color:%s;">%s</div>'
                   '</details></div>' % (NAVY, k, q, GREEN, GREEN, TEXT, a))
    return "".join(out)

TEXTBOOK = ("Kennett, H. and Duncan, T. (2021). <em>Cambridge IGCSE Physics</em> "
            "(4th edition). Hodder Education.")

def resources(book_html, syl_codes, syl_page, extra_links=()):
    """book_html: the textbook sections and pages for this lesson (from bookrefs()). Cite the textbook and syllabus only."""
    box = '<div style="background:#F8FAFC;border-left:5px solid %s;border-radius:6px;padding:14px 18px;margin:0 0 12px 0;"><p style="margin:0;">%s</p></div>'
    out = [h2("Additional Resources"),
           box % (ORANGE, '<strong style="color:%s;">Textbook</strong><br>%s<br>%s' % (NAVY, TEXTBOOK, book_html)),
           box % (ORANGE, '<strong style="color:%s;">Syllabus</strong><br><a href="%s" style="color:#3182CE;font-weight:600;" target="_blank" rel="noopener">'
                  'Cambridge IGCSE Physics 0625 syllabus for 2026, 2027 and 2028</a><br>Subject content %s, page %s.'
                  % (NAVY, SYLLABUS_URL, syl_codes, syl_page))]
    return "".join(out)

def end_badge(n):
    return ('<p style="text-align:center;margin:28px 0;"><span style="display:inline-block;background:%s;color:#FFFFFF;font-weight:bold;'
            'letter-spacing:0.5px;text-transform:uppercase;font-size:14px;padding:9px 24px;border-radius:30px;">&#10004; End of Lesson %d</span></p>' % (GREEN, n))

def coming_next(title, sentence):
    return ('<div style="background:%s;border-radius:8px;padding:20px 24px;margin:0 0 16px 0;">'
            '<p style="color:%s;font-size:13px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;margin:0 0 6px 0;">Coming Next</p>'
            '<p style="color:#FFFFFF;font-family:Georgia,\'Times New Roman\',serif;font-size:20px;margin:0 0 6px 0;">%s</p>'
            '<p style="color:#E2E8F0;margin:0;">%s</p></div>' % (NAVY, ORANGE, title, sentence))

def footer():
    return ('<p style="background:%s;color:#E2E8F0;text-align:center;font-size:13px;border-radius:8px;padding:14px;margin:16px 0 0 0;">'
            'Empiras Global Academy &middot; Cambridge IGCSE Physics (0625)</p>' % NAVY)

def lesson(n, title, subtitle, parts):
    inner = header(n, title, subtitle) + "\n" + "\n".join(parts) + "\n" + footer()
    return asc(wrapper(inner))

# ---------------------------------------------------------------- checks
FORBIDDEN = [r"<style", r"\sclass=", r"<script", r"<svg", r"display\s*:\s*(grid|flex)", r"grid-template",
             r"data:image", r"min-width", r"<blockquote", r"Did You Know", r"Think About It", r"Exam Tip",
             r"Beyond This Lesson", r"<ol\s+start", r"wix", r"savemyexams"]

def check(htmltext, expect_key_terms=False):
    errs = []
    if any(ord(c) > 127 for c in htmltext):
        errs.append("non-ASCII characters present")
    for pat in FORBIDDEN:
        if re.search(pat, htmltext, re.I):
            errs.append("forbidden: " + pat)
    from html.parser import HTMLParser
    VOID = {"br", "img", "hr", "meta", "input", "link", "source", "wbr"}
    class P(HTMLParser):
        def __init__(s):
            super().__init__(); s.stack = []; s.bad = []
        def handle_starttag(s, t, a):
            if t not in VOID: s.stack.append(t)
        def handle_startendtag(s, t, a): pass
        def handle_endtag(s, t):
            if t in VOID: return
            if not s.stack or s.stack[-1] != t: s.bad.append((t, list(s.stack[-3:])));
            else: s.stack.pop()
    pr = P(); pr.feed(htmltext)
    if pr.bad or pr.stack:
        errs.append("unbalanced tags: %s / open %s" % (pr.bad[:3], pr.stack[-3:]))
    nq = len(re.findall(r">Question \d</p>", htmltext))
    na = htmltext.count(">See the answer</summary>")
    if nq != 5 or na != 5:
        errs.append("questions %d answers %d" % (nq, na))
    nm = htmltext.count("&#10060;")
    if nm != 2:
        errs.append("misconception pairs %d" % nm)
    kt = "Key Terms for Topic" in htmltext
    if kt != expect_key_terms:
        errs.append("key terms presence %s, expected %s" % (kt, expect_key_terms))
    if len(re.findall(r"<iframe", htmltext)) > 3:
        errs.append("more than 3 videos")
    if re.search(r"\[\s*\]|PASTE_|TBC|TODO", htmltext):
        errs.append("placeholder present")
    return errs

def bookrefs(items):
    """items: list of dict(section, pages, examples, exercise) -> lines for the Textbook resources box."""
    out = []
    for it in items:
        bits = ["%s, pages %s" % (it["section"], it["pages"])]
        if it.get("examples"): bits.append(it["examples"])
        if it.get("exercise"): bits.append("Extra practice: <strong>%s</strong>" % it["exercise"])
        out.append(". ".join(bits) + ".")
    return "<br>".join(out)
