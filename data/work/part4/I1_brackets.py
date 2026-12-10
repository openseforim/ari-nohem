import re
from pathlib import Path

p = Path(__file__).with_name("I1.fn.en.txt")
t = p.read_text(encoding="utf-8")
keep = ["[2 Sam 23:1]", "[cf. Obad 1:12]", "[Isa 51:1]", "[Num 12:8]"]
for i, k in enumerate(keep):
    t = t.replace(k, f"@@{i}@@")
t = t.replace("[", "(").replace("]", ")")
for i, k in enumerate(keep):
    t = t.replace(f"@@{i}@@", k)
p.write_text(t, encoding="utf-8")
print(t.count("("), t.count(")"), re.findall(r"\[[^\]]*\]", t))
