import sys
sys.stdout.reconfigure(encoding="utf-8")
exec(open(sys.argv[1], encoding="utf-8").read().split("calls =")[0].replace('print("he units"', 'pass #'))
for i,(h,e) in enumerate(zip(units,en),1):
    print(i, h[:35], "|", e[:45])
