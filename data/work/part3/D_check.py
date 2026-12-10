import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
W="data/work/part3/"; H="data/he/"
def body(path,skip_at=True):
    L=open(path,encoding="utf-8").read().split("\n")
    return [l for l in L if not l.startswith("@ ")]
lines = body(W+"p108.D.txt")+body(H+"p109.txt")+body(H+"p110.txt")+body(H+"p111.txt")+body(W+"p112.D.txt")
txt="\n".join(lines)
parts=re.split(r"\n(?=# )",txt)
units=[]
for p in parts:
    blocks=[b for b in re.split(r"\n\s*\n",p) if b.strip()]
    units.append(len(blocks))
    # colon check
    for b in blocks:
        s=b.strip()
        if s.startswith("#"): continue
        inner=s[:-1]
        if ":" in inner: print("COLON INSIDE ROW:", s[:60])
        if not s.endswith(":") and b is not blocks[-1]: print("ROW W/O COLON:", s[-40:])
print("units",units)
for n in (28,29):
    en=open(f"data/en/part-{n}.en.txt",encoding="utf-8").read().strip()
    bl=[b for b in re.split(r"\n\s*\n",en) if b.strip()]
    calls=[int(x) for x in re.findall(r"⚠(\d+)",en)]
    notes=json.load(open(f"data/en/part-{n}.notes.json",encoding="utf-8"))
    print(n,"blocks",len(bl),"calls",calls,"notes",sorted(map(int,notes)))
