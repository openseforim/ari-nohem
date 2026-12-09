"""Notes corrected after the Zohar, Akedat Yitshak, Hovot ha-Levavot, Ramban on Genesis, Tikkunei Zohar were put on disk."""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[3]
EDITS = [
    ("03", "11", "Its source is not checked: the *Zohar* is not among the texts on disk.",
     "The words were not found in the Sefaria texts of the *Zohar* and the *Tikkunei Zohar* (searched 09-Dec-2026)."),
    ("05", "4", "Not checked: that text is not among the texts on disk.",
     "There the words are והסברא בהן אולת (Sefaria: Ramban on Genesis, Foreword, paragraph 17)."),
    ("05", "6", "The quotation was not compared with *Tola'at Ya'akov* or with the *Zohar*: these are not among the texts on disk.",
     "The passage is in the *Zohar*, Yitro (Sefaria: Zohar, Yitro 24:2), which reads על פתגמי אורייתא and זמין לאתפרעא "
     "מניה. The quotation was not compared with *Tola'at Ya'akov*, which is not among the texts on disk."),
    ("06", "6", "The reference and the two quotations were not checked: the *Zohar* is not among the texts on disk.",
     "The two quotations are in the *Zohar*, Beha'alotekha (Sefaria: Zohar, Beha'alotcha 3:3 and 12:3), with nearly the "
     "same words: קאתי for קאתא, ווי לההוא בר נש for ווי ליה לבר נש. Beha'alotekha is in the Book of Numbers, which "
     "the prints of the *Zohar* put in the third volume."),
    ("07", "7", "Not compared with *Akedat Yitzḥak*.",
     "Isaac Arama, *Akedat Yitsḥak*, Gate 16 (Sefaria: Akeidat Yitzchak 16:1, paragraph 6), which has these words: "
     "שלא היתה בידו אמונה זו מקובלת מאבותיו כי תרח אבי אברהם ואבי נחור ויעבדו אלהים אחרים ... אבל הוא החל בתחלת "
     "ענינו לבא בתורת חקירה. The author shortens it."),
    ("07", "8", "Not compared with that book or with *Tola'at Ya'akov*.",
     "The chapter is in the Sefaria text (Avodat HaKodesh 3:21): it says that Abraham did not anger his Creator "
     "\"even one moment\", that the verse \"and they served other gods\" speaks of Terah and Nahor, and that the "
     "teacher of Shem was Yofiel. Not compared with *Tola'at Ya'akov*, which is not among the texts on disk."),
    ("08", "3", "The definition of the unity is from *Ḥovot ha-Levavot*, the Gate of Unity; not compared with that book.",
     "The definition of the unity is in *Ḥovot ha-Levavot*, Gate of Unity, chapter 1 (Sefaria: Duties of the Heart, "
     "First Treatise on Unity 1:7): השואת הלב והלשון ביחוד הבורא אחר שידע להביא ראיה עליו ולדעת אפני אמתת אחדותו מדרך "
     "העיון. The quotation ends there, with מדרך העיון, \"by way of speculation\"; the words that follow are the "
     "author's own."),
    ("11", "10", "The leaf number is that of an old print of *Pardes* and is not checked.",
     "The words on the Tannaim and the Amoraim are in the *Tikkunei Zohar* (Sefaria: Tikkunei Zohar 86:18–20). The leaf "
     "number is that of an old print of *Pardes* and is not checked."),
    ("11", "14", "It is not checked against a text on disk.",
     "Naḥmanides has כל התורה כלה שמותיו של הקב\"ה (Sefaria: Ramban on Genesis, Foreword, paragraph 14)."),
]
for part, key, old, new in EDITS:
    p = R / "data" / "en" / f"part-{part}.notes.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    n = d[key]["note"]
    if old not in n:
        sys.exit(f"part {part} note {key}: text not found")
    d[key]["note"] = n.replace(old, new)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("part", part, "note", key, "ok")
