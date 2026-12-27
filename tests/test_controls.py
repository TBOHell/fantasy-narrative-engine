import unittest
import themes
from direction import THREADS,display
from studio import Studio
from world import create_brief,reroll,project,OPTIONS


class ControlTests(unittest.TestCase):
    def setUp(self):
        self.app=Studio(":memory:")
        self.addCleanup(self.app.db.close)

    def test_mix_and_reopen(self):
        doc,trace=self.app.action(dict(token=self.app.token,action="new",seed="reed",mode="woven",
            people="The wanderers",title="My home",thread_adventure="on",thread_intrigue="on",
            government="guild",technology="steam",price="memory",landscape="forest",belief="many",
            tension="uneasy",notes="<My premise>",pick_practice=OPTIONS["practice"][2],
            fantasy="high",era="after",fall="sea",tone="bleak"))
        self.assertIn("The Ninth Tide",themes.render(doc)["local.fall"])
        self.assertEqual(len(display(doc,trace["brief"])),9)
        self.assertIn("&lt;My premise&gt;",self.app.render(doc,trace))
        self.assertEqual(trace["brief"]["locked"],["practice"])
        with self.assertRaisesRegex(ValueError,"locked"):
            reroll(doc,trace,"practice")
        self.app.action(dict(token=self.app.token,action="save",draft=self.app.stage(doc,trace)))
        loaded,t=self.app.action(dict(token=self.app.token,action="open",project=doc["project"]))
        self.assertEqual(display(doc,trace["brief"]),display(loaded,t["brief"]))
        self.assertEqual(themes.render(doc),themes.render(loaded))
        new,_=reroll(loaded,t,"market")
        self.assertEqual(project(doc)["practice"],project(new)["practice"])

    def test_axes(self):
        for mode in ("woven","mythic","quiet","mystery"):
            for magic in themes.CONTROLS["fantasy"][1]:
                brief=create_brief("b",mode,"R","P",fantasy=magic,era="after",controls={"threads":list(THREADS)})
                doc,t=self.app.preview(brief)
                self.assertEqual(len(display(doc,brief)),len(THREADS))
                if magic=="grounded":
                    self.assertFalse(set(project(doc)) & {"shape","gift","craft"})
                    self.assertNotIn("local.high",themes.render(doc))
                self.app.render(doc,t)
                reroll(doc,t,"market")

    def test_eras(self):
        for era in themes.CONTROLS["era"][1]:
            brief=create_brief("b","woven","R","P",era=era,fall="ash")
            doc,t=self.app.preview(brief)
            self.assertEqual("local.fall" in themes.render(doc),era=="after")
            if era not in ("after","open"):
                self.assertEqual(len(display(doc,brief)),1)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            create_brief("b","woven","R","P",controls={"threads":["bad"]})
