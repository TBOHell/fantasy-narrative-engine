import os
import unittest
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import environments
import habitats
import regions
import stories
import terrain
import ties
from cartography import standalone
from semantics import payload
from studio import Studio
from world import create_brief


def build(seed="reed",fantasy=None,**controls):
    app=Studio(":memory:")
    extra={"fantasy":fantasy} if fantasy else {}
    doc,trace=app.preview(create_brief(seed,"woven","T","The folk",controls=controls,**extra))
    app.db.close()
    return doc,trace,trace["graph"]["atlas"]


class Stories(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc,cls.trace,cls.meta=build()
        cls.web=ties.Web(cls.doc,cls.meta)

    def test_every_region_has_a_story_and_a_lair_on_its_own_ground(self):
        for seed in ("reed","ember","ferry"):
            _,_,meta=build(seed)
            region=terrain.regions(meta["topography"],meta["sites"])
            names=list(environments.BIOMES)
            biomes={p["biome"] for p in meta["sites"]}
            self.assertEqual({t["tale"] for t in meta["stories"]},biomes)
            self.assertEqual(sum(t["main"] for t in meta["stories"]),1)
            places={p["id"]:p for p in meta["wild"]}
            for t in meta["stories"]:
                p=places[t["lair"]]
                cell=min(range(len(region)),key=lambda i:(terrain.xy(i)[0]-p["x"])**2+(terrain.xy(i)[1]-p["y"])**2)
                self.assertEqual(names[region[cell]],t["tale"])
                self.assertGreater(p["elevation"],0)

    def test_marsh_is_lower_than_peaks(self):
        found={"marsh":[],"peaks":[]}
        for seed in "abcde":
            _,_,meta=build(seed,formation="mainland",diversity="mosaic",biome_marsh=True,biome_peaks=True)
            high=terrain.ground(*(meta["topography"][k] for k in ("seed","form","sea")))[0]
            for p in meta["sites"]:
                if p["biome"] in found:
                    found[p["biome"]].append(high[p["cell"]])
        average={k:sum(v)/len(v) for k,v in found.items() if v}
        self.assertEqual(set(average),{"marsh","peaks"})
        self.assertLess(average["marsh"]+.3,average["peaks"])

    def test_grounded_worlds_have_only_plain_creatures(self):
        doc,_,meta=build(fantasy="grounded")
        rows={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
        magical={l["lair"][0] for l in habitats.LAND.values()}|{m[0] for l in habitats.LAND.values() for m in l["more"] if m[3]}
        magical|={t["lair"][0] for t in regions.TALES if t["odd"]}
        magical|={m[0] for m in habitats.ANYWHERE if m[3]}|habitats.UNCANNY
        self.assertFalse(magical&{rows[p["id"]] for p in meta["wild"]+meta["districts"]})
        main=stories.overview(doc,meta,ties.Web(doc,meta))[0]
        self.assertIn(main["title"],{t["title"] for t in regions.TALES if not t["odd"]})

    def test_new_terrain_keeps_the_same_stories_names_and_ties(self):
        app=Studio(":memory:")
        doc,trace=app.preview(create_brief("reed","woven","T","The folk"))
        after,moved=app.action(dict(token=app.token,action="terrain",draft=app.stage(doc,trace)))
        app.db.close()
        a,b=trace["graph"]["atlas"],moved["graph"]["atlas"]
        old,new=ties.Web(doc,a),ties.Web(after,b)
        self.assertNotEqual(a["topography"]["seed"],b["topography"]["seed"])
        self.assertEqual([t["id"] for t in a["stories"]],[t["id"] for t in b["stories"]])
        self.assertEqual([old.name(p["id"]) for p in a["sites"]+a["wild"]],[new.name(p["id"]) for p in b["sites"]+b["wild"]])
        self.assertEqual([old.sentence(e) for e in old.edges],[new.sentence(e) for e in new.edges])

    def test_relationships_are_sound_and_every_discovery_has_a_clue(self):
        web=self.web
        self.assertTrue(all(a!=b and a in web.home and b in web.home for a,_,b,_ in web.edges))
        self.assertEqual(len({frozenset((a,b)) for a,_,b,_ in web.edges}),len(web.edges))
        self.assertLessEqual({p["id"] for p in self.meta["wild"]},{there for _,there,_ in web.clues})
        self.assertTrue(web.plots())
        for plot in web.plots():
            self.assertGreater(len(plot["text"]),30)
            self.assertNotIn("{",plot["text"])

    def test_relationship_density(self):
        count=[len(ties.Web(d,m).edges) for d,_,m in (build(ties=k) for k in ties.DENSITY)]
        self.assertEqual(count,sorted(set(count)))

    def test_browser_page_leads_with_the_story(self):
        html=standalone(self.doc,self.trace,"")
        title=stories.overview(self.doc,self.meta,self.web)[0]["title"]
        self.assertLess(html.index(title),html.index("<svg"))
        self.assertIn("data-area=",html)
        self.assertEqual(html.count('class="trail"'),3)

    def test_older_worlds_stay_as_they_were(self):
        app=Studio(":memory:")
        brief=create_brief("reed","woven","T","The folk")
        del brief["habitats"]
        doc,trace=app.preview(brief)
        meta=trace["graph"]["atlas"]
        self.assertFalse(meta["stories"])
        self.assertIsNone(meta["web"])
        self.assertIn("<svg",standalone(doc,trace,""))
        app.db.close()


if __name__=="__main__":
    unittest.main()
