"""Build one Canvas Common Cartridge (.imscc) holding a single module:
Topic sub-headers, the lesson pages (Canvas wiki pages) and, after each topic, its quiz.

Usage: python3 build_cartridge.py OUT.imscc LESSON_DIR QUIZ_DIR
  LESSON_DIR holds the lesson HTML files (names as in render.FILES)
  QUIZ_DIR holds text2qti sources igcse-quizNN-*-source.md (NN = 01..09, one per topic)
Items that are missing are skipped (and reported), so a partial cartridge can be test-imported.
"""
import sys, os, re, html, hashlib, zipfile, subprocess, tempfile, glob, shutil
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan
MODULE_TITLE = "Cambridge IGCSE Physics (0625)"
TOPICS = [("Topic %d: %s" % (t[0], t[1]), list(range(t[2], t[3] + 1)), t[0]) for t in plan.TOPICS]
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
    resources, org_items, mod_items, report = [], [], [], []
    pos = 0
    def add_item(title, ctype, ref):
        nonlocal pos
        pos += 1
        iid = gid("item", title, pos)
        org_items.append('<item identifier="%s"%s><title>%s</title></item>' % (
            iid, (' identifierref="%s"' % ref) if ref else "", escape(title)))
        mod_items.append(
            "<item identifier=\"%s\"><content_type>%s</content_type><workflow_state>active</workflow_state>"
            "<title>%s</title>%s<position>%d</position><new_tab/><indent>%d</indent><link_settings_json>null</link_settings_json></item>"
            % (iid, ctype, escape(title), ("<identifierref>%s</identifierref>" % ref) if ref else "", pos,
               0 if ctype == "ContextModuleSubHeader" else 1))
    for header, lessons, qn in TOPICS:
        if any(os.path.exists(os.path.join(lesson_dir, FILES[n])) for n in lessons):
            add_item(header, "ContextModuleSubHeader", None)
        for n in lessons:
            src = os.path.join(lesson_dir, FILES[n])
            if not os.path.exists(src):
                report.append("missing lesson %d (%s)" % (n, FILES[n])); continue
            body = open(src, encoding="utf-8").read()
            title = page_title(body)
            rid = gid("page", n)
            fname = "wiki_content/lesson-%02d.html" % n
            page = ('<html>\n<head>\n<meta http-equiv="Content-Type" content="text/html; charset=utf-8">\n'
                    '<title>%s</title>\n<meta name="identifier" content="%s">\n<meta name="editing_roles" content="teachers">\n'
                    '<meta name="workflow_state" content="active">\n</head>\n<body>\n%s\n</body>\n</html>\n'
                    % (escape(title), rid, body))
            open(os.path.join(tmp, fname), "w", encoding="utf-8").write(page)
            resources.append('<resource identifier="%s" type="webcontent" href="%s"><file href="%s"/></resource>' % (rid, fname, fname))
            add_item(title, "WikiPage", rid)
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
    mid = gid("module", MODULE_TITLE)
    module_meta = ('<?xml version="1.0" encoding="UTF-8"?>\n<modules xmlns="http://canvas.instructure.com/xsd/cccv1p0" '
                   'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://canvas.instructure.com/xsd/cccv1p0 '
                   'https://canvas.instructure.com/xsd/cccv1p0.xsd">\n<module identifier="%s"><title>%s</title>'
                   '<workflow_state>unpublished</workflow_state><position>1</position><require_sequential_progress>false</require_sequential_progress>'
                   '<locked>false</locked><items>\n%s\n</items></module>\n</modules>\n' % (mid, escape(MODULE_TITLE), "\n".join(mod_items)))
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
                '<item identifier="%s"><title>%s</title>\n%s\n</item></item></organization></organizations>\n'
                '<resources>\n%s\n</resources>\n</manifest>\n'
                % (gid("manifest"), escape(MODULE_TITLE), mid, escape(MODULE_TITLE), "\n".join(org_items), "\n".join(resources)))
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
