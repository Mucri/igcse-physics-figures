"""Render lessons: python3 render.py 1 2 3 ... -> ../out/<file>.html and run the format checks.
Each lesson lives in lessons/lNN.py (defines HTML with a __VIDEOS__ placeholder);
its checked videos are in videos.py (V[n] = list of dicts)."""
import sys, os, importlib, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "lessons"))
from builder import videos, asc, check
from plan import filename, LAST_OF_TOPIC
from videos import V
OUT = os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)
if __name__ == "__main__":
    for a in sys.argv[1:]:
        n = int(a)
        mod = importlib.import_module("l%02d" % n)
        vl = []
        for v in V.get(n, []):
            v = dict(v); v["title_html"] = H.escape(v["title"]); vl.append(v)
        out = mod.HTML.replace("__VIDEOS__", asc(videos(vl)) if vl else "")
        path = os.path.join(OUT, filename(n))
        open(path, "w").write(out)
        errs = check(out, expect_key_terms=(n in LAST_OF_TOPIC))
        print(n, filename(n), len(out), "OK" if not errs else errs)
