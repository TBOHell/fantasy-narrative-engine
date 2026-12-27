import unittest
from collections import Counter
import naming
from atlas import resolve
from environments import BIOMES
from semantics import payload
from test_stories import build
from world import create_brief
from studio import Studio

INVENTED="Senn Orla Kes Ira Orr Tarn Windglass Dagny Halvard Ilvane Teshet Torvald Ysolde Ysanne Yeo Odo Quill Ruddock Vash".split()


class Names(unittest.TestCase):
    def test_people_and_places_are_described_and_never_named(self):
        for seed,controls in (("reed",{}),("b",dict(layout="islands",density="packed",scale="frontier")),("c",dict(layout="neck"))):
            doc,_,meta=build(seed,**controls)
            rows={r["record_id"]:r for r in doc["record_snapshot"]}
            for site in meta["sites"]:
                self.assertTrue(rows[site["id"]]["label"].startswith("The "),rows[site["id"]]["label"])
                for person in site["cast"]:
                    self.assertRegex(rows[person]["label"],r"^The [a-z]")
            for r in rows.values():
                self.assertFalse(set(r["label"].replace("’"," ").split())&set(INVENTED),r["label"])

    def test_people_and_settlements_can_be_told_apart(self):
        doc,_,meta=build("b",density="packed",scale="frontier",population="five")
        rows={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
        for ids in ([s["id"] for s in meta["sites"]],[p for s in meta["sites"] for p in s["cast"]]):
            self.assertEqual(Counter(rows[i] for i in ids).most_common(1)[0][1],1)

    def test_a_name_inside_a_sentence_has_a_small_article(self):
        self.assertEqual(naming.tidy("The baker of The Reed Mill, The old one. The End."),"The baker of the Reed Mill, the old one. The End.")
        doc,_,meta=build()
        places,_=resolve(doc,meta)
        for p in places.values():
            self.assertNotRegex(p["description"],r"[a-z] The ")

    def test_every_environment_has_words_and_work(self):
        for biome in BIOMES:
            words,trades=naming.LANDS[biome]
            self.assertGreaterEqual(len(words),4)
            self.assertEqual(len(set(trades)),6)

    def test_a_world_saved_earlier_keeps_its_names(self):
        app=Studio(":memory:")
        self.addCleanup(app.db.close)
        brief=create_brief("reed","woven","T","The folk")
        del brief["plain"]
        doc,_=app.preview(brief)
        names={r["label"] for r in doc["record_snapshot"]}
        self.assertIn("Orr of the Long Sleep",names)
