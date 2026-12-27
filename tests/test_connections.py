import json
import unittest
from copy import deepcopy

from composer import link, record
from connections import CRAFTS, NEIGHBORS, RESPONSES, closure, connections, impact
from graph_view import graph_html
from semantics import validate, roles
from studio import Studio
from world import create_brief, MODES, OPTIONS, project, reroll


class ConnectionsTests(unittest.TestCase):
    def setUp(self):
        self.app = Studio(":memory:")
        self.addCleanup(self.app.db.close)
        self.brief = create_brief("reed","woven","The Hollow Sea","The coast dwellers")
        self.doc,self.trace = self.app.preview(self.brief)

    def test_coverage(self):
        self.assertEqual(set(RESPONSES),{value for key,values in OPTIONS.items()
                                        if key != "maker" for value in values})
        self.assertTrue(all(len(set(options))==3 for options in RESPONSES.values()))
        self.assertEqual(set(CRAFTS),{r[2] for r in NEIGHBORS})
        self.assertTrue(all(len(set(options))==len(OPTIONS["practice"]) for options in CRAFTS.values()))

    def test_full_matrix(self):
        outputs = set()
        for market in range(len(NEIGHBORS)):
            for practice in range(4):
                brief = deepcopy(self.brief)
                brief["market"] = market
                brief["turns"]["practice"] = practice
                doc,trace = self.app.preview(brief)
                outputs.add(connections(doc)["local.use"])
        self.assertEqual(len(outputs),24)

    def test_impact(self):
        paths = impact(self.doc)
        self.assertEqual(paths["maker"],[])
        self.assertEqual(paths["weather"],[["local.fair","local.response.weather"],
            ["local.millers","local.sample"],["local.incident"],["fair.council","local.growers","local.traders"],
            ["local.founding"],["local.reform"],["local.delivery","local.duty","local.sowing"]])
        self.assertIn("local.use",paths["shape"][2])
        self.assertIn("local.route",paths["market"][0])
        self.assertIn("Explore the world graph",graph_html(self.doc))

    def test_chain(self):
        for mode in MODES:
            doc,t = self.app.preview(create_brief("mist",mode,"M","The residents"))
            driver = "shape" if "shape" in MODES[mode] else "weather"
            changed,_ = reroll(doc,t,driver)
            a,b = roles(doc),roles(changed)
            self.assertNotEqual(a["local.route"]["condition"],b["local.route"]["condition"])
            self.assertEqual(b["local.route"]["condition"],b["local.exchange"]["condition"])
            self.assertNotEqual(a["local.journey"],b["local.journey"])
            self.assertEqual(a["local.response.practice"],b["local.response.practice"])

    def test_belief_has_no_objective_effect(self):
        doc,t = reroll(self.doc,self.trace,"maker")
        self.assertEqual(connections(doc),connections(self.doc))
        link(doc,"local.journey","derived_from","gen.maker.0")
        with self.assertRaisesRegex(ValueError,"attribution"):
            validate(doc)

    def test_cycle(self):
        link(self.doc,"local.route","derived_from","local.journey")
        with self.assertRaisesRegex(ValueError,"cyclic"):
            validate(self.doc)

    def test_lock_on_consequence(self):
        record(self.doc,"keep","type.constraint","Keep this route","home",{"policy":"lock"})
        link(self.doc,"keep","targets","local.route")
        with self.assertRaisesRegex(ValueError,"locked"):
            reroll(self.doc,self.trace,"shape")
        reroll(self.doc,self.trace,"gift")

    def test_manual_edit_survives(self):
        for r in self.doc["fact_role"]:
            if r["fact_id"]=="local.journey" and r["role_key"]=="practice":
                r["scalar_json"] = '"send an apprentice"'
        with self.assertRaisesRegex(ValueError,"manual change"):
            reroll(self.doc,self.trace,"shape")
        other,_ = reroll(self.doc,self.trace,"gift")
        self.assertEqual(roles(other)["local.journey"]["practice"],"send an apprentice")

    def test_old_brief(self):
        del self.brief["connections"]
        self.brief["mode"] = "mythic"
        del self.brief["turns"]["weather"]
        doc,t = self.app.preview(self.brief)
        self.assertEqual(connections(doc),{})
        updated,_ = reroll(doc,t,"shape")
        self.assertEqual(connections(updated),{})

    def test_market_save_and_reopen(self):
        pid = self.doc["project"]
        db = self.app.db
        db.create_from_preview("Test","initial",self.doc,self.trace)
        original = db.load(pid)
        doc,t = reroll(original,self.trace,"market")
        self.assertEqual(project(original),project(doc))
        self.assertNotEqual(connections(original)["local.use"],connections(doc)["local.use"])
        db.edit(pid,"main","market",doc,trace=t)
        saved = db.load(pid)
        self.assertEqual(connections(doc),connections(saved))
        self.assertEqual(db.export(pid,original["revision"]),original)
        reroll(saved,db.trace(pid,saved["revision"]),"practice")

    def test_all_nodes_reachable(self):
        # Ignore scope metadata. Every local entity should have an explicit path to the realm.
        for mode in MODES:
            doc,_ = self.app.preview(create_brief("sea",mode,"Realm","The neighbours"))
            seen = {"realm"}
            edges = [(r["fact_id"],r["target_record_id"]) for r in doc["fact_role"] if r["target_record_id"]]
            edges.extend((r["record_id"],r["time_domain_id"]) for r in doc["record_snapshot"] if r["time_domain_id"])
            edges.extend((r["from_record_id"],r["to_record_id"]) for r in doc["record_link"])
            for _ in range(len(edges)):
                for a,b in edges:
                    if a in seen or b in seen:
                        seen.update([a,b])
            self.assertEqual(seen,{r["record_id"] for r in doc["record_snapshot"] if r["kind"]!="scope"}-{"progress"})
