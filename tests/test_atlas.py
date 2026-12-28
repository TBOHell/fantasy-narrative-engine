import unittest
import atlas
from cartography import standalone
from studio import Studio,STYLE
from world import create_brief,reroll,MODES


class AtlasTests(unittest.TestCase):
    def setUp(self):
        self.app=Studio(":memory:")
        self.addCleanup(self.app.db.close)

    def world(self,mode="woven",scale="region",**extra):
        return self.app.preview(create_brief("reed",mode,"The Hollow Sea","The coast dwellers",
            controls={"scale":scale,**extra}))

    def test_all_sizes_connected(self):
        for mode in MODES:
            for scale,n in zip(atlas.SCALES,(5,8,11)):
                doc,t=self.world(mode,scale)
                data=t["graph"]["atlas"]
                sites,owners=atlas.resolve(doc,data)
                self.assertEqual(len(sites),n)
                self.assertEqual(len(data["goals"]),len(set(data["goals"])))
                seen={next(iter(sites))}
                for _ in sites:
                    seen.update([k for s in seen for k in sites[s]["exits"]])
                self.assertEqual(seen,set(sites))
                for site in sites.values():
                    self.assertTrue(site["goals"])
                    for g in site["goals"]:
                        self.assertIn(g["owner"],owners)

    def test_replay_and_persistence(self):
        d,t=self.world()
        draft=t["graph"]["atlas"]
        self.assertEqual(self.world()[1]["graph"]["atlas"],draft)
        key=draft["goals"][1]
        def act(action,d,t):
            return self.app.action(dict(token=self.app.token,draft=self.app.stage(d,t),action=action))
        d,t=act("toggle."+key,d,t)
        d,t=act("save",d,t)
        loaded,u=self.app.action(dict(action="open",token=self.app.token,project=d["project"]))
        self.assertEqual(atlas.resolve(loaded,u["graph"]["atlas"]),atlas.resolve(d,t["graph"]["atlas"]))
        d,t=reroll(loaded,u,"gift")
        self.assertEqual(t["graph"]["atlas"]["complete"],[key])
        d,t=reroll(d,t,"market")
        self.assertNotIn("complete",t["graph"]["atlas"])
        d,t=act("save",d,t)
        self.assertEqual(self.app.db.export(d["project"],loaded["revision"]),loaded)

    def test_cross_faction(self):
        d,t=self.world(tension="rivals",threads=["horror","heist"])
        sites,owners=atlas.resolve(d,t["graph"]["atlas"])
        goals=[g for s in sites.values() for g in s["goals"]]
        self.assertEqual(len([g for g in goals if g["title"].startswith("Investigate")]),2)
        self.assertEqual(sum(e["relation"]=="Competes with" for g in goals for e in g["related"]),2)
        self.assertIn("see whether it is true",sites["gen.ruin.ruin"]["goals"][0]["reason"])
        self.assertEqual(len(owners),5)

    def test_legacy(self):
        brief=create_brief("reed","quiet","Sea","The growers")
        del brief["atlas"]
        doc,t=self.app.preview(brief)
        self.assertNotIn("Download map",self.app.render(doc,t))
        self.assertNotIn("atlas",reroll(doc,t,"practice")[1]["graph"])

    def test_html(self):
        d,t=self.app.preview(create_brief("reed","woven","<Title>","<People>"))
        page=standalone(d,t,STYLE)
        self.assertIn("&lt;Title&gt;",page)
        self.assertNotIn("<People>",page)
        self.assertNotIn('name="action"',page)
        self.assertEqual(page.count('class="pin"'),8)
