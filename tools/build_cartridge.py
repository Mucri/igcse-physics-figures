"""Build one Canvas Common Cartridge (.imscc) laid out like the IGCSE Maths 0580 course:
an INTRODUCTION module (Welcome!, Course Structure and Content Overview, Syllabus, Assessment overview; built by intro.py),
then one module per topic ("1 Motion, Forces and Energy", ...) holding its lesson pages and, last, its quiz.

Usage: python3 build_cartridge.py OUT.imscc LESSON_DIR QUIZ_DIR
  LESSON_DIR holds the lesson HTML files (names as in render.FILES)
  QUIZ_DIR holds text2qti sources igcse-quizNN-*-source.md (NN = 01..09, one per topic)
Items that are missing are skipped (and reported), so a partial cartridge can be test-imported.
"""
import sys, os, re, html, hashlib, zipfile, subprocess, tempfile, glob, shutil
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan, intro
MODULE_TITLE = "Cambridge IGCSE Physics (0625)"
TOPICS = [("%d %s" % (t[0], t[1]), list(range(t[2], t[3] + 1)), t[0]) for t in plan.TOPICS]
FILES = {n: plan.filename(n) for n in plan.L}

def gid(*parts):
    return "g" + hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()

def page_title(body):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else "Lesson"

def build(out, lesson_dir, quiz_dir):
    tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(tmp, "wiki_content")); os.makedirs(os.path.join(tmp, "course_settings"))
    os.makedirs(os.path.join(tmp, "non_cc_assessments"))
    resources, report = [], []
    modules = []   # (title, org_items, mod_items)
    def new_module(title):
        modules.append((title, [], []))
    def add_item(title, ctype, ref):
        _, org_items, mod_items = modules[-1]
        pos = len(mod_items) + 1
        iid = gid("item", modules[-1][0], title, pos)
        org_items.append('<item identifier="%s" identifierref="%s"><title>%s</title></item>' % (iid, ref, escape(title)))
        mod_items.append(
            "<item identifier=\"%s\"><content_type>%s</content_type><workflow_state>active</workflow_state>"
            "<title>%s</title><identifierref>%s</identifierref><position>%d</position><new_tab/><indent>0</indent><link_settings_json>null</link_settings_json></item>"
            % (iid, ctype, escape(title), ref, pos))
    def add_page(fname, title, body, rid):
        page = ('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8">\n'
                '<title>%s</title>\n<meta name="identifier" content="%s">\n<meta name="editing_roles" content="teachers">\n'
                '<meta name="workflow_state" content="active">\n</head>\n<body>\n%s\n</body>\n</html>\n'
                % (escape(title), rid, body))
        open(os.path.join(tmp, fname), "w", encoding="utf-8").write(page)
        resources.append('<resource identifier="%s" type="webcontent" href="%s"><file href="%s"/></resource>' % (rid, fname, fname))
        add_item(title, "WikiPage", rid)
    new_module("INTRODUCTION")
    for fname, title, body in intro.PAGES:
        add_page("wiki_content/" + fname, title, body, gid("intro", fname))
        report.append("intro %s" % title)
    for header, lessons, qn in TOPICS:
        new_module(header)
        report.append("module %s" % header)
        for n in lessons:
            src = os.path.join(lesson_dir, FILES[n])
            if not os.path.exists(src):
                report.append("missing lesson %d (%s)" % (n, FILES[n])); continue
            body = open(src, encoding="utf-8").read()
            title = page_title(body)
            add_page("wiki_content/lesson-%02d.html" % n, title, body, gid("page", n))
            report.append("page  L%-2d %s" % (n, title))
        qsrc = glob.glob(os.path.join(quiz_dir, "igcse-quiz%02d-*-source.md" % qn))
        if not qsrc:
            report.append("missing quiz %d" % qn); continue
        qt = tempfile.mkdtemp()
        shutil.copy(qsrc[0], qt)
        subprocess.run(["text2qti", os.path.basename(qsrc[0])], cwd=qt, check=True, capture_output=True)
        z = zipfile.ZipFile(glob.glob(os.path.join(qt, "*.zip"))[0])
        qti_name = [x for x in z.namelist() if x.endswith(".xml") and "/" in x and not x.endswith("assessment_meta.xml")][0]
        meta = z.read([x for x in z.namelist() if x.endswith("assessment_meta.xml")][0]).decode()
        qti = z.read(qti_name).decode()
        old = qti_name.split("/")[0]
        qid = gid("quiz", qn)
        meta, qti = meta.replace(old, qid), qti.replace(old, qid)
        title = html.unescape(re.search(r"<title>(.*?)</title>", meta, re.S).group(1))
        os.makedirs(os.path.join(tmp, qid))
        open(os.path.join(tmp, qid, "assessment_meta.xml"), "w", encoding="utf-8").write(meta)
        open(os.path.join(tmp, qid, "assessment_qti.xml"), "w", encoding="utf-8").write(qti)
        open(os.path.join(tmp, "non_cc_assessments", qid + ".xml.qti"), "w", encoding="utf-8").write(qti)
        dep = qid + "_meta"
        resources.append('<resource identifier="%s" type="imsqti_xmlv1p2/imscc_xmlv1p1/assessment"><file href="%s/assessment_qti.xml"/>'
                         '<dependency identifierref="%s"/></resource>' % (qid, qid, dep))
        resources.append('<resource identifier="%s" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="%s/assessment_meta.xml">'
                         '<file href="%s/assessment_meta.xml"/><file href="non_cc_assessments/%s.xml.qti"/></resource>' % (dep, qid, qid, qid))
        add_item(title, "Quizzes::Quiz", qid)
        report.append("quiz  Q%d  %s (%s points)" % (qn, title, re.search(r"<points_possible>(.*?)<", meta).group(1)))
    mods, orgs = [], []
    for k, (mtitle, org_items, mod_items) in enumerate(modules):
        mid = gid("module", mtitle)
        mods.append('<module identifier="%s"><title>%s</title><workflow_state>active</workflow_state><position>%d</position>'
                    '<require_sequential_progress>false</require_sequential_progress><locked>false</locked><items>\n%s\n</items></module>\n'
                    % (mid, escape(mtitle), k + 1, "\n".join(mod_items)))
        orgs.append('<item identifier="%s"><title>%s</title>\n%s\n</item>' % (mid, escape(mtitle), "\n".join(org_items)))
    module_meta = ('<?xml version="1.0" encoding="UTF-8"?>\n<modules xmlns="http://canvas.instructure.com/xsd/cccv1p0" '
                   'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 '
                   'https://canvas.instructure.com/xsd/cccv1p0.xsd">\n%s</modules>\n' % "".join(mods))
    open(os.path.join(tmp, "course_settings", "module_meta.xml"), "w", encoding="utf-8").write(module_meta)
    open(os.path.join(tmp, "course_settings", "canvas_export.txt"), "w").write("Canvas-format Common Cartridge built for Empiras Global Academy.\n")
    sid = gid("settings")
    resources.append('<resource identifier="%s" type="associatedcontent/imscc_xmlv1p1/learning-application-resource" href="course_settings/canvas_export.txt">'
                     '<file href="course_settings/module_meta.xml"/><file href="course_settings/canvas_export.txt"/></resource>' % sid)
    manifest = ('<?xml version="1.0" encoding="UTF-8"?>\n<manifest identifier="%s" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1" '
                'xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource" xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest" '
                'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 '
                'http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_imscp_v1p2_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource '
                'http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lomresource_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest '
                'http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lommanifest_v1p0.xsd">\n'
                '<metadata><schema>IMS Common Cartridge</schema><schemaversion>1.1.0</schemaversion>'
                '<lomimscc:lom><lomimscc:general><lomimscc:title><lomimscc:string>%s</lomimscc:string></lomimscc:title></lomimscc:general></lomimscc:lom></metadata>\n'
                '<organizations><organization identifier="org_1" structure="rooted-hierarchy"><item identifier="LearningModules">'
                '%s\n</item></organization></organizations>\n'
                '<resources>\n%s\n</resources>\n</manifest>\n'
                % (gid("manifest"), escape(MODULE_TITLE), "\n".join(orgs), "\n".join(resources)))
    open(os.path.join(tmp, "imsmanifest.xml"), "w", encoding="utf-8").write(manifest)
    # zip with imsmanifest.xml first
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(os.path.join(tmp, "imsmanifest.xml"), "imsmanifest.xml")
        for root, _, files in os.walk(tmp):
            for f in files:
                p = os.path.join(root, f); a = os.path.relpath(p, tmp)
                if a != "imsmanifest.xml":
                    zf.write(p, a)
    return report

if __name__ == "__main__":
    for line in build(*sys.argv[1:4]):
        print(line)
