import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import note_links as N  # noqa

for f in sorted((ROOT / "data" / "en").glob("part-3[4-8].*")):
    t = f.read_text(encoding="utf-8")
    w = sorted(set(re.findall(r"\w*[ṣẓṢẒ]\w*", t)))
    if w:
        print(f.name, w)
print()
for n, i in [(6, 13), (32, 10), (32, 11), (32, 12), (32, 13)]:
    r = [x for x in N.text[n] if x[0] == i][0]
    print(n, i, r[1], " ".join(r[2])[:260])
print()
for n in (15, 16, 17):
    for i, lab, words in N.text[n]:
        s = " ".join(words)
        if "בהפך" in s or "דעת הפילוס" in s:
            print(n, i, lab, s[:200])
