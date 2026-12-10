import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
D = r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/data/work/part4/"
notes = {
 "1": ("והנה רואה אדם כזה. הוא מורי",
       "The rendering of רואה, \"one sees\", is not certain; the sense may be \"behold, see such a man\"."),
 "2": ("41,1: וקצתם אמרו בהפך. שהיא ממש דעת הפילוסופים",
       "The key is printed 41,1. The lemma is not on p. 41: in the text it stands at the end of p. 43 (וקצתם אמרו בהפך. שהיא) and the start of p. 44 (ממש דעת הפילוסופים). The key is probably a misprint for 44,1."),
 "3": ("כי גנוב גנבוהו מארץ העברים",
       "Gen 40:15 reads כי גנב גנבתי מארץ העברים, \"for indeed I was stolen away out of the land of the Hebrews\"; here in the plural: the Greeks stole the wisdom from the Hebrews. The quotation from *Beit Elohim* is not checked: the book is not among the texts on disk."),
 "4": ("79,17: למען תשכיל היות המצאתה מאנשים באו. לא קבלת הנביאים",
       "The text, p. 79, line 17, reads אך למען תשכיל להיות המצאתה מאנשים באו. לא קבלת נביאים; the lemma leaves out אך and reads היות and הנביאים."),
 "5": ("דבגוניה אתמר האי קרא",
       "The print has דבגוניה (\"in whose colour\"?). The *Tikkunei Zohar* on disk reads דבגיניה, \"because of whom\", and the translation follows it."),
 "6": ("שאינו משגיח עליהם",
       "Literally \"which he does not heed\"; the rendering is not certain. The quotations from *Shomer Emunim*, *Yosher Levav* and *Ha-Ḥoker ve-ha-Mekubbal* are not checked: these books are not among the texts on disk."),
 "7": ("ואם צמצם עצמו באמצע האויר שלו",
       "The print has ואם, \"and if\"; the sense may need ואז, \"and then\". The quotation from *Sha'ar ha-Hakdamot* is not checked: the book is not on disk."),
 "8": ("79,24: עתה יצאתי על תלמי שדי",
       "This note has no lemma. Line 24 of p. 79 is the end of the list of kabbalistic terms (עתיקא דעתיקין) and the words ולמען י\"י לא אזכיר אחד למאה ההם, \"and for the Lord's sake I will not mention one in a hundred of them\"; the note gives some of those places. In 2 Kgs 4:39 the man went out to gather ארת, \"herbs\", and found פקעת שדה, \"wild gourds\", which were poison in the pot."),
 "9": ("בתקונים דף צ\"ג",
       "The passage in the *Tikkunim* is not found on disk; the reference is not checked. The words that follow are Hos 14:10."),
 "10": ("אלא תלת צדדין. אינון עלאין קדישין",
       "The *Zohar*, Shemini, on disk reads: \"Two roofs, and one that holds them. What is it speaking of? Rather, one to heaven and one to earth, and the Holy One, blessed be he, holds and receives them.\" The words \"three sides ... knots of the faith\" are not found there."),
 "11": ("תרין אינון דאשתתף בהו. ואינון תלת. וכד הוו תלת. אינון חד",
       "These words are not found in the *Zohar* on disk; the reference is not checked."),
 "12": ("אמאי בתלת דוכתא דפתקא. אלא וכו'. דחדא בפתקיהו",
       "The print has דפתקא and בפתקיהו. The *Zohar*, Bo, on disk reads ואמאי בתלת דוכתי דפתחא, \"and why in three places of the doorway\", and the translation follows it. The words דחדא בפתקיהו are not found there; the rendering is not certain."),
 "13": ("הא תלת שמהן אינון חד. אף על גב דקריין אחד. אינון חד אלא בחזיונא דרוח קדישא וכו'. אוף הכא ד' אלהיני ד'",
       "The print has אלהיני, a misprint for אלהינו. The *Zohar*, Bo, on disk reads הא תלת שמהן אינון, היך אינון חד, \"behold, they are three names: how are they one?\"; the print makes it a statement."),
 "14": ("אל חסד. אלהים גבורה. ה' שלימא דכולהון",
       "These words are not found in the *Zohar* on disk; the reference is not checked."),
 "15": ("וירא אלהים אליו בלבת אש ... יסתכן בשלהובא. כי כר אחד וג' גוונין",
       "Exod 3:2 reads וירא מלאך ה' אליו, \"and the angel of the Lord appeared to him\"; the print has אלהים. The print has יסתכן, a misprint for יסתכל, \"let him gaze\" (so the *Zohar*, Bereshit, on disk). The words כי כר are not clear; the translation reads \"for [it is]\"."),
 "16": ("והוא המוזכיר בארטאלאקקי",
       "The print has המוזכיר (with points on the name בַּארְטָאלָאקְקִי). It is read as המוזכר, \"the said\"; it may also be המזכיר, \"who records [it]\". The name is the Christian Hebraist Giulio Bartolocci."),
 "17": ("אברהם אבן-עזרא [ראשית י\"ד]",
       "The two quotations from Ibn Ezra (on Gen 14 and on Dan 11:31) are not checked: his commentaries are not among the texts on disk."),
 "18": ("וזה לשונו לשון חן",
       "The print has a small mark between לשון and חן; it is read as לשון חן, \"a graceful language\". The two quotations from the *Guide* are in the translation of Ibn Tibbon; they agree in content with the Hebrew text of *Guide* 1:62 and 1:61 on disk, which is a different translation."),
 "19": ("ושמו של יהודי היה ר' דוד צייר",
       "These words are on p. 89 (file p127, line 1). צייר means \"painter\"; it is kept as a name."),
}
json.dump({k: {"he": v[0], "note": v[1]} for k, v in notes.items()},
          open(D + "N2.notes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
en = open(D + "N2.en.txt", encoding="utf-8").read()
blocks = en.strip().split("\n\n")
print("blocks", len(blocks))
calls = [int(x) for x in re.findall("⚠(\\d+)", en)]
print("calls", calls, calls == list(range(1, len(notes) + 1)))
units = 0
for p in range(123, 127):
    t = open(rf"C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/data/he/p{p}.txt", encoding="utf-8").read()
    body = t.split("\n", 1)[1]
    n = len([b for b in body.split("\n\n") if b.strip()])
    starts_cont = p != 123
    units += n - (1 if starts_cont else 0)
    print(p, n)
print("units", units)
