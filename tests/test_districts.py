import unittest
from collections import Counter
import districts, terrain
from atlas import resolve
from cartography import standalone
from studio import Studio,STYLE
from world import create_brief


class DistrictTests(unittest.TestCase):
    def setUp(self):
        self.app=Studio(":memory:")
        self.addCleanup(self.app.db.close)

    def world(self,**controls):
        return self.app.preview(create_brief("reed","woven","Test","People",controls=controls))

    def act(self,doc,trace,action,**fields):
        return self.app.action(dict(action=action,token=self.app.token,draft=self.app.stage(doc,trace),**fields))

    def test_every_place_has_its_sites(self):
        for density,n in (("light",3),("dense",5),("packed",8)):
            for form in ("mainland","chain"):
                doc,t=self.world(density=density,formation=form,scale="frontier")
                a=t["graph"]["atlas"]
                self.assertEqual(Counter(p["parent"] for p in a["districts"]),{s["id"]:n for s in a["sites"]})
                rows={r["record_id"]:r for r in doc["record_snapshot"]}
                _,groups=resolve(doc,a)
                for p in a["districts"]:
                    self.assertGreater(p["elevation"],0)
                    self.assertIn(p["owner"],groups)
                    self.assertIn(p["kind"],districts.SHAPES)
                    self.assertTrue(districts.context(p,rows) or districts.aside(p,rows)[0])

    def test_roads_leave_only_continents(self):
        for form,sides in (("mainland",4),("coast",3),("chain",0)):
            _,t=self.world(formation=form)
            a=t["graph"]["atlas"]
            self.assertEqual(len(a["beyond"]),sides)
            for road in a["beyond"]:
                x,y=road["path"][-1]
                self.assertTrue(x in (0,terrain.xy(terrain.W-1)[0]) or y in (0,terrain.xy(terrain.W*(terrain.H-1))[1]))

    def test_default_land(self):
        for controls,form in ((None,"mainland"),({"layout":"islands"},"chain"),({"formation":"auto","layout":"pass"},"massif")):
            _,t=self.app.preview(create_brief("reed","woven","Test","People",controls=controls))
            self.assertEqual(t["graph"]["atlas"]["topography"]["form"],form)

    def test_writing_survives_and_renders(self):
        doc,t=self.world(density="packed",scale="frontier")
        # The densest form carries more fields than the old request limit allowed.
        fields={"notes.district.0.1.prose":"Under the <hill>"}
        doc,t=self.act(doc,t,"terrain",**fields)
        doc,t=self.act(doc,t,"market")
        doc,t=self.act(doc,t,"save")
        doc,t=self.app.action(dict(action="open",token=self.app.token,project=doc["project"]))
        page=standalone(doc,t,STYLE)
        self.assertIn("Under the &lt;hill&gt;",page)
        self.assertIn('data-extra="district.0.1"',page)
        self.assertIn("showsub",page)

    def test_older_brief_has_no_sites(self):
        brief=create_brief("reed","woven","Old","People",controls={"formation":"chain"})
        del brief["districts"]
        doc,t=self.app.preview(brief)
        self.assertEqual(t["graph"]["atlas"]["districts"],[])
        self.app.render(doc,t)
