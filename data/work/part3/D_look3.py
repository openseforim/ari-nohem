import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
base=r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/"
d=json.load(open(base+"Kabbalah/Ma'arekhet HaElokut.json",encoding="utf-8"))
t=d["text"]; t=t[""] if isinstance(t,dict) and "" in t else t
for i,c in enumerate(t):
    print(i+1, re.sub(r"<[^>]+>","",c[0])[:120])
for i,c in enumerate(t):
    for j,s in enumerate(c):
        if "להחלי" in s or "משפטם" in s or "לשטוח" in s or "לרבות כדי" in s: print("HIT",i+1,j+1,re.sub(r"<[^>]+>","",s)[:400])
