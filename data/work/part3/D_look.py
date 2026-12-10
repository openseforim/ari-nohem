import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
base=r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/"
def plain(s): return re.sub(r"<[^>]+>","",s)
d=json.load(open(base+"Responsa/Teshuvot HaRivash.json",encoding="utf-8"))
t=d["text"]
t= t[""] if isinstance(t,dict) and "" in t else t
for seg in t[156]:
    s=plain(seg)
    for m in re.finditer("שלוש|שילוש|עשיריות",s):
        print("RIVASH", s[max(0,m.start()-200):m.start()+120]); print()
d=json.load(open(base+"Jewish Thought/Akeidat Yitzchak.json",encoding="utf-8"))
t=d["text"]; t=t[""] if isinstance(t,dict) else t
s=plain(t[2][0][6]); i=s.find("אבל"); print("AKEIDAH", s[:900])
