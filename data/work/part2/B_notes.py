import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
N = [
    ("""במאד מאוד לא ידעו בקבלה דבר מזה""",
     """The Jerusalem 1929 edition reads ובמאד מאד לא ידעו דבר מהקבלה הזאת, "they knew nothing at all of this Kabbalah"."""),
    ("""ואמנם דבריהם בלתי מסכימים אתם""",
     """The rendering is not certain: "them" may be the kabbalists. The Jerusalem 1929 edition begins the quotation earlier: אנחנו נמצא כל הגאונים או רובם לא הלכו בדרך ההוא, "we find that all the Geonim, or most of them, did not go in that way". Delmedigo's book is not among the texts on disk."""),
    ("""ע"ש כ' ע"ב""",
     """The Jerusalem 1929 edition reads ע"ש ה' ע"ב, "see there, leaf 5b". It also reads ידיעה זו, "this lore"."""),
    ("""שעל פיהם אנו חיים""",
     """The second letter of חיים can also be read as ק in the Rashi type (קיים, "we exist"). The reading follows the sense and the Jerusalem 1929 edition (חיים). Before this, the 1929 edition reads להחכים בה [בידיעת] יסודותיה, without בלתי אם לא."""),
    ("""והכלימוה. ועזבו אותה""",
     """The Jerusalem 1929 edition reads וההבילוה ותיעבוה, "and made it vanity and abhorred it"."""),
    ("""שלא תחשוב אצלך כאצל המוניים""",
     """The rendering is not certain. The Jerusalem 1929 edition reads מאמר ראשון בשער חדוש שלו, החשוב אצלך כאצלי, "the first treatise, in his section on creation, who is esteemed by you as by me", and then אם הדעת השני, "if the second opinion"."""),
    ("""בחידוש הדעת השני""",
     """The first letter after ב can also be read as ק in the Rashi type (בקידוש). The reading חידוש, "creation", follows the sense and the Jerusalem 1929 edition. Where the 1840 print has נקודות קטנות, "small points", the 1929 edition has מורכבים קטנים, "small compounds". הראקלוס is taken as Heraclitus; Saadiah's book is not among the texts on disk."""),
    ("""אלהים הבין דרכה וכו'""",
     """The 1840 print leaves out a line. The Jerusalem 1929 edition reads: "... the beginning of his way, before his works of old [Prov 8:22], and the rest of the section, is the matter of these spiritual [beings]" etc. "And it has reached me that others thought that the section *But wisdom, where shall it be found, and where is the place of understanding?* [Job 28:12] and the rest of the matter is a description of the spiritual [beings], because it says at the end, *God understands its way, and he knows its place* [Job 28:23]." The translation follows 1840."""),
    ("""אלא וודאי מפני שלא היה מאמין בה. רק כי אז היו""",
     """The Jerusalem 1929 edition reads לא היה מפני שלא ידעו ממנה או שלא היה מאמין בה, רק כי אז היו מדברים בדרך פילוזופית, "it was not because they did not know of it, or because he did not believe in it, but only because at that time they spoke in a philosophical way": that is, Yashar's claim, which Modena rejects. In the 1840 print the letter after או is read as ז (אז), as in 1929."""),
    ("""וכאלה הדברים אומר ישר עצמו""",
     """The Jerusalem 1929 edition reads וכמתלהלה אמר יש"ר עצמו, "and like a madman [Prov 26:18] Yashar himself said"."""),
    ("""אלא כפי העולה הטעם על מחשבתו מקולקלת. א"כ""",
     """The rendering is not certain. The Jerusalem 1929 edition does not have these words; it reads לא מלבו ומסברתו היה. כי רבינו סעדיה, "it was not from his heart and his reasoning. For our master Saadiah ..."."""),
    ("""סוף מאמר ו' פ"ז""",
     """The Jerusalem 1929 edition reads סוף מאמר ו' בשער מהות הנפש, "the end of treatise 6, in the section on the nature of the soul". The quotation is not compared with Saadiah's book, which is not among the texts on disk."""),
    ("""העת יאמר להם""",
     """The 1840 print has העת, "the time"; the Jerusalem 1929 edition reads כעת, "now", and the translation follows it."""),
    ("""ואם רק בקוצר פ"א""",
     """פ"א may also be read as פעם אחת, "once". The Jerusalem 1929 edition reads ואם בקיצור בפרק אחד, "even if briefly, in one chapter"."""),
    ("""ועוכר ש"ש""",
     """The third letter of the first word is not clear in the scan (ב or כ); it is read as כ, "troubling" [cf. 1 Kgs 18:17]. The Jerusalem 1929 edition reads ועכר ישראל, "and troubled Israel", and לפי שנמשכו רבים אחריו, "since many were drawn after him"."""),
    ("""צרה ויגון מצאתי""",
     """The Jerusalem 1929 edition reads מצאו, "they found"."""),
    ("""ר"ל לעד שמורה על עצמותו""",
     """The 1840 print has לעד (checked in the enlarged scan), which gives no sense here; the Jerusalem 1929 edition reads לבד, "alone", and the translation follows it."""),
    ("""חברו משמות. לא יורו על ענין בשום פנים""",
     """The Jerusalem 1929 edition fills the quotation from the *Guide* in square brackets: "[and what you hear from them or find in their strange books] and names that they composed do not indicate any matter in any way" etc. "[None of these things is fit for a perfect man to hear]"."""),
    ("""ר' אליה בן-חיים מארציאנוס""",
     """The print has vowel points on the name. The author of *Iggeret Ḥamudot* is known as Elijah Ḥayyim ben Benjamin of Genazzano. The Jerusalem 1929 edition reads ר' אליה חיים מארציאנו."""),
    ("""וזכור אזכרנו בפרק שאחר זה""",
     """The first letter is read as ז (the OCR read ו). The Jerusalem 1929 edition reads זכור אזכרנו לגנאי, "I will surely remember him to his disgrace"."""),
    ("""שפזרו""",
     """The third letter is read as ז, as in the Jerusalem 1929 edition (שפזרו); in the scan it looks like ו."""),
    ("""אלא חזר בו בבוא אותו הזקן""",
     """The rendering is not certain: הזקן is taken as "old age". The Jerusalem 1929 edition reads ואלו חזר בו בדא, אותו זקן, מכח טעם השכל, with ואלו, "and if", for אלא."""),
    ("""ואינה זה עולה כדבריהם""",
     """The Jerusalem 1929 edition emends to ואינה בה אולת כדבריהם, "and there is no folly in it, as they say"; its footnote says that the printed text reads ואינה זה עולה כדבריהם."""),
]
out = {str(i + 1): {"he": h, "note": n} for i, (h, n) in enumerate(N)}
p = Path(__file__).resolve().parents[2] / "en" / "part-13.notes.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
(p.parent / "part-13.fn.en.txt").write_text("", encoding="utf-8")
print(len(out))
