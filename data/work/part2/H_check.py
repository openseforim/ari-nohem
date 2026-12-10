import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
Z = json.load(open("C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/Kabbalah/Zohar.json", encoding="utf-8"))["text"]
t = Z["Toldot"]
print(type(t), len(t))
def flat(x, p=""):
    if isinstance(x, str):
        yield p, x
    elif isinstance(x, list):
        for k, y in enumerate(x):
            yield from flat(y, f"{p}.{k+1}")
for p, s in flat(t):
    s2 = re.sub("[\u0591-\u05C7]", "", re.sub("<[^>]+>", "", s))
    if "ויזד" in s2 and ("נחמן" in s2 or "יוסף" in s2 or "תרוי" in s2):
        print(p, s2[:900])
        print()
