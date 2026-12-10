import json,sys
sys.stdout.reconfigure(encoding="utf-8")
d=json.load(open(r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/Jewish Thought/Guide for the Perplexed.json",encoding="utf-8"))
p1=d["text"]["Part 1"]
print(type(p1), list(p1.keys())[:5] if isinstance(p1,dict) else len(p1))
if isinstance(p1,dict): p1=p1[""]
for c in (25,55,56,57,58):
    seg=p1[c]
    print(c+1, str(seg[0] if isinstance(seg,list) else seg)[:250])
p2=d["text"]["Part 2"]
if isinstance(p2,dict): p2=p2[""] if "" in p2 else p2[list(p2.keys())[-1]]
print("II 26", str(p2[25][0])[:400])
p3=d["text"]["Part 3"]
if isinstance(p3,dict): p3=p3[""] if "" in p3 else p3[list(p3.keys())[-1]]
print("III 51", str(p3[50][0])[:200])
