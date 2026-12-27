import unittest
import terrain
from studio import Studio
from world import create_brief,reroll


class TerrainTests(unittest.TestCase):
    def setUp(self):
        self.app=Studio(":memory:")
        self.addCleanup(self.app.db.close)

    def test_regions_and_routes(self):
        for mode,count in (("single",1),("regional",3),("mosaic",8)):
            doc,t=self.app.preview(create_brief("reed","woven","Test","People",controls={
                "landscape":"desert","diversity":mode,"formation":"chain","sea":"high"}))
            a=t["graph"]["atlas"]
            self.assertEqual(len(set(p["biome"] for p in a["sites"])),count)
            self.assertEqual(a["sites"][0]["biome"],"desert")
            self.assertTrue(all(p["elevation"]>0 for p in a["sites"]+a["wild"]))
            self.assertEqual(len(a["roads"]),len(a["stops"]))
            for p in a["stops"]:
                self.assertIn((p["x"],p["y"]),p["path"])

    def test_notes_survive_new_relief(self):
        d,t=self.app.preview(create_brief("reed","woven","Test","People"))
        a=t["graph"]["atlas"]
        def act(d,t,action,**fields):
            return self.app.action(dict(action=action,token=self.app.token,draft=self.app.stage(d,t),**fields))
        d,t=act(d,t,"terrain",**{"notes.wild.0.prose":"A memory","notes.waypoint.0.prose":"A route"})
        d,t=act(d,t,"save")
        self.assertNotEqual(a["topography"],t["graph"]["atlas"]["topography"])
        loaded=self.app.db.load(d["project"])
        self.assertIn("A memory",str(loaded))
        self.assertIn("A route",str(loaded))
        self.assertIn('data-colors="',self.app.render(d,t))

    def test_relief(self):
        for form in terrain.FORMS:
            _,z=terrain.grid("example",form,"normal")
            self.assertLess(min(z),0)
            self.assertGreater(max(z),1000)
            self.assertEqual(len(z),terrain.W*terrain.H)
            self.assertTrue(any(terrain.drainage("example",form,"normal")))
