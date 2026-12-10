import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
base=r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/"
def plain(s): return re.sub(r"<[^>]+>","",s)
d=json.load(open(base+"Jewish Thought/Sefer HaIkkarim.json",encoding="utf-8"))
t=d["text"]; print(list(t.keys()) if isinstance(t,dict) else len(t))
p2=t["Maamar 2"] if isinstance(t,dict) and "Maamar 2" in t else None
if p2 is None:
    for k in t: print(k)
else:
    print(list(p2.keys())[:5] if isinstance(p2,dict) else 0); q=p2[""] if isinstance(p2,dict) else p2
    for c in (8,9): print(c+1, plain(q[c][0])[:200])
d=json.load(open(base+"Kabbalah/Avodat HaKodesh (Ibn Gabbai).json",encoding="utf-8"))
t=d["text"]; t=t[""] if isinstance(t,dict) and "" in t else t
print(type(t), len(t), [len(x) for x in t])
for i,seg in enumerate(t[2][67] if len(t[2])>67 else []):
    s=plain(seg)
    if "הרב" in s or "מורה" in s: print("AH 3.68.%d"%(i+1), s[:300])
