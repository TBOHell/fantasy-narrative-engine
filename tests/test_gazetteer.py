import unittest
from atlas import resolve
from studio import Studio,STYLE
from cartography import standalone
from world import create_brief,reroll


class GazetteerTests(unittest.TestCase):
    def setUp(self):
        self.app=Studio(":memory:")
        self.addCleanup(self.app.db.close)

    def test_layouts_and_population(self):
        for layout in ("islands","neck","pass","plain"):
            for scale in ("local","region","frontier"):
                doc,t=self.app.preview(create_brief("meadow","woven","Shore","The villagers",
                    controls=dict(layout=layout,scale=scale,population="five")))
                atlas=t["graph"]["atlas"]
                sites,_=resolve(doc,atlas)
                labels={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
                self.assertEqual(atlas["layout"],layout)
                seen={next(iter(sites))}
                for _ in sites:
                    seen.update([x for k in seen for x in sites[k]["exits"]])
                self.assertEqual(seen,set(sites))
                for site in sites.values():
                    self.assertEqual(len(site["characters"]),5)
                    names=[labels[site["cast"][0]].removeprefix("The "),*(sites[other]["name"].removeprefix("The ") for other in site["exits"])]
                    self.assertTrue(any(name in site["opening"] for name in names),site["opening"])
                if layout in ("pass","neck"):
                    center=atlas["sites"][4]["id"]
                    seen={atlas["sites"][0]["id"]}
                    for _ in sites:
                        seen.update([x for k in seen for x in sites[k]["exits"] if x!=center])
                    self.assertNotIn("landing",seen)

    def test_revisioned_writing(self):
        doc,t=self.app.preview(create_brief("test","woven","Sea","The villagers"))
        def act(action,doc,t,**data):
            return self.app.action(dict(action=action,draft=self.app.stage(doc,t),token=self.app.token,**data))
        doc,t=act("save",doc,t)
        old=doc["revision"]
        fields={"page.0.prose":"First line.\n<second>","page.1.cast":"Mira, an explorer."}
        doc,t=act("market",doc,t,**fields)
        doc,t=act("save",doc,t)
        loaded,trace=self.app.action(dict(action="open",token=self.app.token,project=doc["project"]))
        page=standalone(loaded,trace,STYLE)
        self.assertIn("First line.\n&lt;second&gt;",page)
        self.assertIn("Mira, an explorer.",page)
        self.assertNotIn("First line.",str(self.app.db.export(doc["project"],old)))
