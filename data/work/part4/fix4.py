"""Small corrections after the merge check (run once, then merge4.py again)."""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "data" / "work" / "part4"
# one spelling for tsadi, as in the chapters (Matsref, Yetsirah)
n = 0
for f in sorted(W.glob("[INS][1-5].*")):
    if f.suffix not in (".txt", ".json") or "keys" in f.name:
        continue
    t = f.read_text(encoding="utf-8")
    s = t.replace("ẓẓ", "ts").replace("ẓ", "ts").replace("ṣ", "ts").replace("RBẒ", "RBTs")
    s = re.sub(r"[ẒṢ](?=[A-Z])", "TS", s)
    s = s.replace("Ẓ", "Ts").replace("Ṣ", "Ts")
    if f.name == "N4.en.txt":
        s = s.replace("Says So-and-so, an anonymous man [cf. Ruth 4:1].", "Thus says an anonymous man [cf. Ruth 4:1].")
    if s != t:
        f.write_text(s, encoding="utf-8"); n += 1; print("changed", f.name)

b = ROOT / "scripts" / "build_site.py"
t = b.read_text(encoding="utf-8")
old = "    rows, cur = [], None\n    segs = seg_rows(num)\n"
assert old in t
t = t.replace(old, old + "    links, back = note_links(num)\n")
old2 = "        rows.append(f'<div class=\"{cls}\" id=\"u{i}\" data-label=\"{lab}\"><a class=\"ln\" href=\"#u{i}\">{i}</a>'"
assert old2 in t
t = t.replace(old2,
              "        if f\"u{i}\" in links:  # a keyed note of the edition: its key leads to the row of the text\n"
              "            en_html = re.sub(r'\\[(p\\. \\d+, line \\d+)\\]', lambda m: f'[<a href=\"{links[f\"u{i}\"][\"href\"]}\" '\n"
              "                             f'title=\"To this place in the text\">{m.group(1)}</a>]', en_html, count=1)\n"
              "        for href in back.get(i, []):  # a row of the text that a note of the edition is on\n"
              "            en_html += f' <span class=\"ref\">[<a href=\"{href}\">note of the 1840 edition</a>]</span>'\n"
              + old2)
old3 = "def part_page(num):"
t = t.replace(old3, '''def note_links(num):
    """Links between the keyed notes of the edition and the rows of the text (data/en/part-NN.links.json, made by
    scripts/note_links.py): the links of this part's rows, and the notes that are on this part's rows."""
    links, back = {}, {}
    for f in sorted((ROOT / "data" / "en").glob("part-*.links.json")):
        src = int(f.name[5:7])
        d = json.loads(f.read_text(encoding="utf-8"))
        if src == num:
            links = d
        for u, v in d.items():
            if v["part"] == num:
                back.setdefault(v["row"], []).append(f"part-{src:02d}.html#{u}")
    return links, back


''' + old3, 1)
b.write_text(t, encoding="utf-8")

nl = ROOT / "scripts" / "note_links.py"
t = nl.read_text(encoding="utf-8")
t = t.replace('NOTES = 37\n', 'NOTES = 37\n# set by hand: the print\'s key "41, 1" is a misprint for 44, 1; the note on p. 79, line 24 has no lemma\n'
              'MANUAL = {"u57": (16, 14), "u73": (32, 10)}\n')
t = t.replace("    if best[0] >= 2:", "    if f\"u{m.group(1)}\" in MANUAL:\n        best = (99, MANUAL[f\"u{m.group(1)}\"])\n    if best[0] >= 2:")
nl.write_text(t, encoding="utf-8")
print("files changed:", n)
