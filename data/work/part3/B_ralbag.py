import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/Jewish Thought/The Wars of the Lord.json", encoding="utf-8"))
t = d["text"]
def walk(x, path):
    if isinstance(x, str):
        s = re.sub(r"<[^>]+>", " ", x)
        if path and path[0]=="Second Treatise" and "נער" in s:
            print(path, s[:500]); print()
    elif isinstance(x, list):
        for i, y in enumerate(x): walk(y, path + [i + 1])
    elif isinstance(x, dict):
        for k, y in x.items(): walk(y, path + [k])
walk(t, [])
