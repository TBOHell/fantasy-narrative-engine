import os
import unittest
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import districts
import environments
import sidestories
from cartography import standalone
from studio import Studio
from world import create_brief


def build(seed="reed",godless=False,fantasy=None,brief=None,**controls):
    app=Studio(":memory:")
    extra={"fantasy":fantasy} if fantasy else {}
    doc,trace=app.preview(brief or create_brief(seed,"woven","T","The folk",godless=godless,controls=controls,**extra))
    app.db.close()
    return doc,trace,trace["graph"]["atlas"],{r["record_id"]:r for r in doc["record_snapshot"]}


class SideStories(unittest.TestCase):
    def test_collection_is_complete(self):
        names=[t["name"] for t in sidestories.TALES]
        self.assertEqual(len(names),len(set(names)))
        for t in sidestories.TALES:
            self.assertEqual(len(t),len(sidestories.FIELDS),t["name"])
            self.assertIn(t["kind"],districts.SHAPES)
            self.assertIn(t["ground"],["",*environments.BIOMES])
            self.assertIn("{who}",t["ask"],t["name"])
            self.assertEqual(t["kind"]=="cave",t["name"] in sidestories.ROOMS)
            for k in ("story","truth","either","other","grows"):
                self.assertGreater(len(t[k]),15,t["name"])
                self.assertNotIn("{",t[k].replace("{who}",""))

    def test_each_world_tells_a_story_once_and_on_its_own_ground(self):
        tales={t["name"]:t for t in sidestories.TALES}
        for density,least in (("light",1),("dense",2),("packed",4)):
            for scale in ("local","frontier"):
                doc,_,meta,rows=build(density=density,scale=scale)
                biome={p["id"]:p["biome"] for p in meta["sites"]}
                found=[p for p in meta["districts"] if p.get("aside")]
                count=Counter(rows[p["id"]]["label"] for p in found)
                self.assertEqual(set(count.values()),{1})
                per=Counter(p["parent"] for p in found)
                self.assertTrue(all(per[k]>=least for k in biome),per)
                for p in found:
                    self.assertIn(tales[rows[p["id"]]["label"]]["ground"],("",biome[p["parent"]]))

    def test_no_site_name_repeats_in_a_default_world(self):
        for seed in ("reed","ember","ferry"):
            _,_,meta,rows=build(seed)
            names=[rows[p["id"]]["label"] for p in meta["districts"]]
            self.assertEqual(len(names),len(set(names)))

    def test_small_stories_stay_out_of_the_main_story_and_objectives(self):
        doc,_,meta,_=build(density="packed")
        asides={p["id"] for p in meta["districts"] if p.get("aside")}
        used={p for t in meta["stories"] for p in [t["lair"],*t["places"]]}
        self.assertFalse(asides&used)
        self.assertFalse([e for e in doc["record_link"] if e["from_record_id"] in asides and e["link_kind"]=="support"])

    def test_grounded_and_godless_worlds(self):
        odd={t["name"] for t in sidestories.TALES if t["odd"]}
        for seed in ("reed","ember"):
            _,_,meta,rows=build(seed,fantasy="grounded",density="packed",scale="frontier")
            self.assertFalse(odd&{rows[p["id"]]["label"] for p in meta["districts"]})
            _,_,meta,rows=build(seed,godless=True,density="packed",scale="frontier")
            self.assertFalse(sidestories.GODS&{rows[p["id"]]["label"] for p in meta["districts"]})

    def test_page_names_the_resident_and_keeps_the_truth_folded(self):
        doc,trace,meta,rows=build()
        html=standalone(doc,trace,"")
        self.assertFalse("{who}" in html)
        p=next(p for p in meta["districts"] if p.get("aside"))
        shown,kept=districts.aside(p,rows)
        self.assertIn(rows[p["contact"]]["label"],shown[0][1])
        self.assertEqual(len(kept),4)
        self.assertTrue("It could end this way" in html)

    def test_worlds_from_before_are_unchanged(self):
        brief=create_brief("reed","woven","T","The folk")
        del brief["sidestories"]
        _,_,meta,_=build(brief=brief)
        self.assertFalse([p for p in meta["districts"] if p.get("aside")])


if __name__=="__main__":
    unittest.main()
