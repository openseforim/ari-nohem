import json
p="I3.notes.json"; d=json.load(open(p,encoding="utf-8"))
d["11"]={"he":"בליל חמץ לר' יוסף רומים","note":"So I4's text; the scan seems to read בליל קמץ (in Rashi script ק and ח are close). The title and the name are not identified."}
d["12"]={"he":"באסתר לדה ריאיטי. בברכי נפשי לנזכרת","note":"The print has לדה ריאיטי, \"of da Rieti\" (the first name is not given), and לנזכרת, \"for the said [lady]\"; to whom it refers is not clear."}
d["13"]={"he":"משל הקדמוני בלשון לעז. מקודש","note":"The words are not clear: perhaps an Italian work called \"the ancient\" parable; מקודש is left untranslated in its sense."}
d["14"]={"he":"דבר סועה","note":"The print reads סועה; the translation takes it as סרה, \"rebellion\" (Deut 13:6)."}
json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
