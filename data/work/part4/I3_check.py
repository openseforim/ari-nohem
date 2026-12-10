import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
units=0; para=False; fns=0
for p in ["p018","p019","p020","p021"]:
    L=open(f"data/he/{p}.txt",encoding="utf-8").read().splitlines()[1:]
    k=[l.strip() for l in L].index("---")
    for l in L[:k]:
        if l.strip(): para=True
        elif para: units+=1; para=False
    fns+=sum(1 for l in L[k+1:] if re.match(r"\d+\)",l))
    print(p,"calls",re.findall(r"(\d+)\)",' '.join(L[:k])),"notes",[re.match(r"(\d+)\)",l).group(1) for l in L[k+1:] if re.match(r"\d+\)",l)])
if para: units+=1
en=[b for b in open("data/work/part4/I3.en.txt",encoding="utf-8").read().split("\n\n") if b.strip()]
fn=[b for b in open("data/work/part4/I3.fn.en.txt",encoding="utf-8").read().split("\n\n") if b.strip()]
print("units",units,"en",len(en),"fn he",fns,"fn en",len(fn))
txt="\n".join(en+fn); marks=[int(x) for x in re.findall(r"⚠(\d+)",txt)]
print("marks",marks, sorted(json.load(open("data/work/part4/I3.notes.json",encoding="utf-8")),key=int))
