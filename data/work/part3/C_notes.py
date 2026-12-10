import json
from pathlib import Path

N = [
 ("בחכמה מה. נחשבת מכם חכמת הקבלה",
  "The 1840 print separates מה and נחשבת by a point. The Jerusalem 1929 edition reads מהנחשבת מכם, \"of what is reckoned among you\"; the sense of both is that the wisdom tested is the Kabbalah. The rendering is not certain."),
 ("אם לא יישרו בעיניך ... להיות לקוצים בעיניכם",
  "The rendering of the sentence is not certain. The Jerusalem 1929 edition reads כי אם לא יישרו, ויהיו לקוצים בעיניכם, \"and they will be thorns in your eyes\", and אשר הסברא תביאני, \"for reason will bring me\"."),
 ("ולא אנחנו בכל",
  "So printed in 1840 (checked in the enlarged scan); read as אַנְחֶנּוּ, \"I will lead it\". The rendering is not certain. The Jerusalem 1929 edition reads ולא אנחם בכל, \"and I will not relent in all\"."),
 ("היותם שלמים ... בפילוסופים ותורניים",
  "The Jerusalem 1929 edition reads היותם כולם יראי שמים, \"that they are all fearers of Heaven\", without שלמים, and בפילוסופים התורניים, \"the Torah-learned philosophers\". It also adds עליו after איך יפול בלב אדם."),
 ("ואם גדול התלמוד שמביא לידי מעשה",
  "The Jerusalem 1929 edition reads המביאה אל תכלית חכמה ומע\"ט, without תורה, and שמביא לידי תשובה והוא מעשה, \"that brings to repentance, and that is deed\"."),
 ("ישפילו השכל ומדע הולכי תום. ושכלם נבדלים מהשכל",
  "So printed in 1840 (checked in the enlarged scan). The Jerusalem 1929 edition reads שפלי השכל והמדע, \"low in intellect and knowledge\", and ושכלים נבדלים מהשכל, \"and separate intellects, [separated] from the intellect\", a play on the philosophers' term \"separate intellects\". It also reads בנקודתה לבד היא יסודתה and אולת בדברי גדוליהם, \"folly in the words of their great men\"."),
 ("וזו נקרא ליודעים כסילות קדושה",
  "The Jerusalem 1929 edition adds the Italian term: (בלע\"ז פאציאה סקרא), pazzia sacra, \"holy folly\". It also reads זכאה חולקהון דצדיקייא, ולהרעישם, \"and to make them tremble\". The two Aramaic phrases are formulas of the *Zohar* (for example, Noaḥ and Vayera), not one passage."),
 ("יותיר מן הראשון",
  "So printed in 1840 (checked in the enlarged scan), for יותר, \"more\". The Jerusalem 1929 edition reads יותר."),
 ("[ומדררא דממונא. למה אדבר דרך כבוד]",
  "The Jerusalem 1929 edition reads [ובדרא דממונא, למען אדבר דרך כבוד], \"so that I may speak in a respectful way\", and ואומרים הצדיקים חסים על ממונם, \"and they say: the righteous spare their money\". After אשר לא כן it adds: כי כל כלל, יאמר בו חוץ — אך דרור אחד לא יעשה קיץ, \"for of every rule one says 'except'; but one swallow does not make a summer\"."),
 ("אלא אדרבה להעבר ממנה",
  "The Jerusalem 1929 edition reads להעדרם ממנה, \"to be absent from it\"."),
 ("בפרדסו דף ד' ע\"ד",
  "The reference is not checked. The Jerusalem 1929 edition reads דף ד' מ\"ד."),
 ("שאלו ידרוש פי שנים לא יגיד",
  "The 1840 print has פי שנים, \"a double portion\" (checked in the enlarged scan). The passage quoted above in Chapter 25 reads פ' שנים רצופים, \"eighty years in a row\", and so does the Jerusalem 1929 edition here; the translation follows it."),
 ("עם שאין להחריש ג\"כ מר' משה באסולה ז\"ל",
  "The Jerusalem 1929 edition reads differently: עם שאין להחריש גם כן הטוב מהטוב, כי הוא בפרטותו הרב קורדווירו ז\"ל היה עניו ושפל רוח מאד. ושמעתי כי מהר\"ר משה בסולה ז\"ל, אביו של מורי רבי עזריאל בסולה ז\"ל, ואבי אמו של מורי ר' משה מלרוקה ז\"ל, שכנה עצמו באסולה בהדפסת ספר אור נערב, \"one must not keep silent also about the best of the good: for he individually, the master Cordovero, was humble and very lowly of spirit. And I have heard that R. Moses Basola, father of my teacher R. Azriel Basola, and maternal grandfather of my teacher R. Moses Malrucca, who called himself Basola in the printing of *Or Ne'erav* ...\". In this reading the story is told for Cordovero's humility, as the next sentence of the chapter assumes."),
 ("ושאלו הרב באסולה. מי יהיה אל עבדיך משה קורדווירו? אמר ליה. הרב באסולה",
  "So printed in 1840 (checked in the enlarged scan); the words do not give a clear sense. The Jerusalem 1929 edition reads ושאלו מי היה, אמר ליה עבדך משה קורדווירו. אמר ליה הרב באסולה, and the translation follows it."),
 ("ולא הגעת לרועה בקר",
  "The sense is not certain: perhaps \"you have the name of Moses the shepherd, but you have not reached even a herdsman\". The Jerusalem 1929 edition reads ועדיין לא הגעת, \"and you have not yet reached\", and does not have אמר בסולא."),
 ("והמארציאנוס באגרת החמודות",
  "The author of *Iggeret Ḥamudot* is known as Elijah Ḥayyim ben Benjamin of Genazzano. The Jerusalem 1929 edition reads והציאנציאנו, and its footnote says that the print reads והמארציאנוס. It also reads כאלו הם משה רבינו, \"as if they were Moses our master\", and בהצותם על ה', \"when they strove against the Lord\", as in the verse."),
 ("ואח\"כ אכל עם הקליפה ממה שהיה עליו",
  "The rendering is not certain. The Jerusalem 1929 edition has the same words and adds [!] after them."),
 ("לדבר רק בכבוד חכמים [כמוני]",
  "So printed in 1840; the Jerusalem 1929 edition also has [כמוני]. The sense of the bracket is not clear."),
]
out = {str(i + 1): {"he": he, "note": note} for i, (he, note) in enumerate(N)}
Path(__file__).resolve().parents[2].joinpath("en", "part-27.notes.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
Path(__file__).resolve().parents[2].joinpath("en", "part-27.fn.en.txt").write_text("", encoding="utf-8")
print(len(out))
