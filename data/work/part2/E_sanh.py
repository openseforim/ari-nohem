import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = json.load(open(sys.argv[1], encoding="utf-8"))["text"]
for seg in t[180]:
    s = re.sub("[֑-ׇ]", "", seg)
    if "טומא" in s and "מתנות" in s or "שם הטומאה" in s:
        print(s[:400])
