import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
C="C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/"
def show(f,path,n=300):
    d=json.load(open(C+f,encoding="utf-8"))["text"]
    x=d
    for p in path:
        try: x=x[p]
        except Exception as e: print(f,path,"ERR",e); return
    s=json.dumps(x,ensure_ascii=False)
    print(f,path,re.sub("<[^>]+>","",s)[:n])
show("Responsa/Teshuvot HaRivash.json",[156])
show("Responsa/Teshuvot haRashba part I.json",[412])
show("Responsa/Teshuvot haRashba Meyuchas LehaRamban.json",[282])
d=json.load(open(C+"Bavli/Shabbat.json",encoding="utf-8"))["text"]
print(re.sub("<[^>]+>","",json.dumps(d[70],ensure_ascii=False))[:1200])
