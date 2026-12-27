import unittest

from chronicle import HISTORIES, render
from composer import link, record
from semantics import payload, roles, validate
from studio import Studio
from world import create_brief, reroll


class ChronicleTests(unittest.TestCase):
    def setUp(self):
        self.app = Studio(":memory:")
        self.addCleanup(self.app.db.close)
        self.brief = create_brief("reed","woven","The Hollow Sea","The growers")
        self.doc,self.trace = self.app.preview(self.brief)

    def test_history_and_reform_matrix(self):
        events, rules = set(),set()
        doc,t = self.doc,self.trace
        for _ in HISTORIES:
            a = render(doc)
            other,other_t = reroll(doc,t,"charter")
            b = render(other)
            self.assertEqual({k for k in a if a[k]!=b[k]},
                {"local.reform","local.duty","local.sowing","local.delivery"})
            events.add(a["local.incident"])
            rules.update([a["local.reform"],b["local.reform"]])
            self.assertEqual(render(reroll(other,other_t,"charter")[0]),a)
            doc,t = reroll(doc,t,"history")
        self.assertEqual(len(events),4)
        self.assertEqual(len(rules),8)
        self.assertEqual(render(doc),render(self.doc))

    def test_explanations_are_only_claims(self):
        rows = {r["record_id"]:r for r in self.doc["record_snapshot"]}
        explanations = {k:v for k,v in roles(self.doc).items() if v.get("property")=="explanation"}
        self.assertEqual(len(explanations),2)
        self.assertEqual(len({v["value"] for v in explanations.values()}),2)
        for k,v in explanations.items():
            self.assertEqual(rows[k]["kind"],"claim")
            self.assertEqual(v["subject"],"local.incident")
            speaker, = [e["to_record_id"] for e in self.doc["record_link"]
                        if e["from_record_id"]==k and e["link_kind"]=="claimant"]
            self.assertEqual(rows[speaker]["label"],payload(rows[k])["attribution"])
        link(self.doc,"local.founding","derived_from","local.traders")
        with self.assertRaisesRegex(ValueError,"attribution"):
            validate(self.doc)

    def test_calendar(self):
        rows = {r["record_id"]:r for r in self.doc["record_snapshot"]}
        a,b,c = [rows[k] for k in ("local.incident","local.founding","local.reform")]
        self.assertTrue(a["start_tick"]<b["start_tick"]<c["start_tick"]<payload(rows["fair.years"])["present"])
        c["start_tick"] = a["start_tick"]
        with self.assertRaisesRegex(ValueError,"chronology"):
            validate(self.doc)

    def test_lock_reaches_reform(self):
        record(self.doc,"lock","type.constraint","Protect custom","home",{"policy":"lock"})
        link(self.doc,"lock","targets","local.sowing")
        with self.assertRaisesRegex(ValueError,"locked"):
            reroll(self.doc,self.trace,"charter")

    def test_reopen_and_change_history(self):
        app = self.app
        def save(doc,t):
            return app.action(dict(action="save",token=app.token,draft=app.stage(doc,t)))
        first,t = save(self.doc,self.trace)
        second,t = save(*reroll(first,t,"history"))
        self.assertNotEqual(render(first)["local.incident"],render(second)["local.incident"])
        loaded,trace = app.action(dict(token=app.token,action="open",project=second["project"]))
        self.assertEqual(render(second),render(loaded))
        self.assertEqual(render(first),render(app.db.export(first["project"],first["revision"])))
        market,_ = reroll(loaded,trace,"market")
        self.assertNotEqual(render(loaded)["local.traders"],render(market)["local.traders"])
        self.assertEqual(render(loaded)["local.reform"],render(market)["local.reform"])

    def test_legacy_and_quiet(self):
        del self.brief["chronicle"]
        doc,t = self.app.preview(self.brief)
        self.assertEqual(render(doc),{})
        self.assertEqual(render(reroll(doc,t,"shape")[0]),{})
        quiet,_ = self.app.preview(create_brief("reed","quiet","Home","The growers"))
        self.assertEqual(render(quiet),{})
