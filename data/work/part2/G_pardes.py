import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
P = r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/Kabbalah/Pardes Rimmonim.json"
d = json.load(open(P, encoding="utf-8"))["text"][""]
ch = d[5][2]
for i, t in enumerate(ch):
    t2 = re.sub("<[^>]+>", "", t)
    for w in ("כפשוטו", "כפשטו", "נתברר", "ארצות", "כדור", "שבעה"):
        if w in t2:
            j = t2.find(w)
            print(i + 1, w, "...", t2[max(0, j - 250):j + 200])
