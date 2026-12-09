import sys
sys.stdout.reconfigure(encoding="utf-8")
src=open("data/work/part1/ctxC.py",encoding="utf-8").read().split("A = ")[0]
exec(src)
ctx("Midrash Aggadah/Pirkei DeRabbi Eliezer.json", "מאור לבושו", None, 150)
ctx("Bavli/Rosh Hashanah.json", "עשרה הלולים", None, 200)
ctx("Bavli/Berakhot.json", "מנין שהקדוש ברוך הוא מניח תפילין", None, 150)
ctx("Mishnah/Pirkei Avot.json", "בעשרה מאמרות", None, 30)
ctx("Kabbalah/Pardes Rimmonim.json", "חולפים", None, 300)
