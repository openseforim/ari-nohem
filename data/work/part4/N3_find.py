import sys, json, re, glob, os
sys.stdout.reconfigure(encoding="utf-8")
folder, phrase = sys.argv[1], sys.argv[2]
base = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria"

def plain(s):
    s = re.sub(r"<[^>]+>|&nbsp;|&thinsp;", " ", s)
    s = re.sub(r"[\u05BE\u05C0\u05C3]", " ", s)
    s = re.sub(r"[\u0591-\u05C7]", "", s)
    s = re.sub(r"[^\u05D0-\u05EA ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def walk(node, path):
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, list):
        for i, x in enumerate(node):
            yield from walk(x, path + [str(i + 1)])
    elif isinstance(node, dict):
        for k, x in node.items():
            yield from walk(x, path + [k])

for f in glob.glob(os.path.join(base, folder, "*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for p, s in walk(d.get("text"), []):
        t = plain(s)
        i = t.find(phrase)
        if i >= 0:
            print(os.path.basename(f), ".".join(p), ":", t[max(0, i - 150): i + 150])
