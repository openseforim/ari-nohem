import sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
text = ""
for p in range(131, 136):
    lines = (R / "data" / "he" / f"p{p}.txt").read_text(encoding="utf-8").split("\n")
    lines = [l for l in lines if not l.startswith("@ ")]
    text += "\n".join(lines)
    if not text.endswith("\n"):
        text += "\n"
units = [re.sub(r"\s+", " ", u).strip() for u in re.split(r"\n\s*\n", text) if u.strip()]
en = (R / "data/work/part4/N4.en.txt")
blocks = [b for b in re.split(r"\n\s*\n", en.read_text(encoding="utf-8")) if b.strip()] if en.exists() else []
print("units", len(units), "blocks", len(blocks))
for i, u in enumerate(units):
    b = blocks[i - 1][:90] if i >= 1 and i - 1 < len(blocks) else ""
    print(i, u[:70], "||", b)
