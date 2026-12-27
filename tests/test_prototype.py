import sqlite3
from copy import deepcopy
from io import BytesIO
import json
from types import SimpleNamespace
import unittest
from urllib.parse import urlencode

from composer import PATTERNS, compose, draw, link, record
from repository import Repository, encode
from semantics import validate
from studio import Studio, Handler
from world import create_brief, build, project, reroll, MODES


class PrototypeTests(unittest.TestCase):
    def setUp(self):
        self.app = Studio(":memory:")
        self.repo = self.app.db
        self.addCleanup(self.repo.close)
        self.repo.create("p","World","init")
        self.blank = self.repo.load("p")
        self.doc = deepcopy(self.blank)
        record(self.doc,"outer","type.scope","Outer")
        record(self.doc,"home","type.scope","Here")
        link(self.doc,"home","scope_parent","outer")
        record(self.doc,"a","type.realm","A","home")
        record(self.doc,"b","type.realm","B","home")

    def world(self,mode="mythic"):
        return build(self.blank,create_brief("reed",mode,"Harbor","The elders",True))

    def pattern(self, name, values, grants=(), **extras):
        task = dict(slot=name,patterns=[name],intent=PATTERNS[name]["intents"][0],values=values,**extras)
        return compose(self.doc,"home",[task],"seed",grants)

    def test_briefs_and_replay(self):
        seen = set()
        for mode in MODES:
            doc,trace = self.world(mode)
            self.assertEqual((doc,trace),self.world(mode))
            seen.update(t["selected"] for t in trace["choices"])
            self.assertEqual(trace["views"],["realm"])
            if mode == "quiet":
                self.assertEqual(set(project(doc)),{"practice","weather"})
                self.assertFalse(any(r["kind"] == "event" for r in doc["record_snapshot"]))
        self.assertEqual(set(PATTERNS)-seen,{"society.unequal_access","history.catastrophe_state",
                                             "topology.conditional_route","control.hold_open"})

    def test_other_patterns(self):
        record(self.doc,"clock","type.time_domain","Now","home",{"mode":"linear","present":5})
        for name, inputs in [
            ("topology.conditional_route",dict(origin="a",destination="b",condition="at dusk")),
            ("society.unequal_access",dict(actor="a",target="b",treatment="welcome")),
            ("history.catastrophe_state",dict(subject="a",name="Flood",phase="during",start=4,end=6,domain="clock"))
        ]:
            result = self.pattern(name,inputs,["catastrophe_phase_and_effect_authorized"])
            self.assertEqual(result["outcome"],"ready",result)
            self.doc = result["snapshot"]
        self.repo.edit("p","main","all",self.doc)
        self.assertEqual(self.pattern("control.hold_open",{},optional=True)["outcome"],"no_op")
        self.assertEqual(self.pattern("control.hold_open",{})["outcome"],"unresolved")

    def test_timing(self):
        record(self.doc,"clock","type.time_domain","Now","home",{"mode":"linear","present":6})
        values = dict(subject="a",name="Flood",phase="during",start=4,end=6,domain="clock")
        def run():
            return self.pattern("history.catastrophe_state",values,["catastrophe_phase_and_effect_authorized"])
        self.assertEqual(run()["outcome"],"unresolved")
        values["phase"] = "after"
        self.assertEqual(run()["outcome"],"ready")

    def test_ineligible(self):
        self.assertEqual(self.pattern("divinity.explicit_absence_policy",{})["outcome"],"unresolved")
        self.assertEqual(self.pattern("society.shared_practice",dict(community="a",practice="greet"))["outcome"],"unresolved")
        self.assertEqual(self.pattern("narrative.quiet_observation",dict(subject="a"))["outcome"],"unresolved")
        task = dict(slot="x",intent="realm_expansion",values=dict(realm="a",shape="round"))
        self.assertIsNone(compose(self.doc,"home",[task],"seed",allowed=[])["snapshot"])
        result = compose(self.doc,"home",[task,dict(slot="y",intent="unknown")],"seed")
        self.assertIsNone(result["snapshot"])

    def test_weighting(self):
        self.assertEqual(draw("example","slot","family",{"a":3,"b":5}),"b")
        task = dict(slot="x",intent="world_brief",values=dict(name="Cloud",capacity="sleep"),
                    families={"divinity":0})
        result = compose(self.doc,"home",[task],"seed",["explicit_author_policy_authorization"])
        self.assertEqual(result["trace"][0]["selected"],"power.indifferent_colossus")
        task["weights"] = {"power.indifferent_colossus":0}
        self.assertEqual(compose(self.doc,"home",[task],"seed")["outcome"],"unresolved")

    def test_scoped_rule(self):
        record(self.doc,"rule","type.constraint","No gods","outer",dict(policy="forbid_type",target_type="type.deity"))
        record(self.doc,"far","type.scope","Elsewhere")
        god = record(self.doc,"god","type.deity","Star","far")
        validate(self.doc)
        god["scope_id"]="home"
        with self.assertRaisesRegex(ValueError,"deity"):
            self.repo.edit("p","main","bad",self.doc)
        self.assertEqual(self.repo.load("p"),self.blank)

    def test_reserved_claim(self):
        doc,trace = self.world()
        self.repo.edit("p","main","first",doc,trace=trace)
        doc = self.repo.load("p")
        claim = next(r for r in doc["record_snapshot"] if r["kind"] == "claim")
        claim["kind"]="assertion"
        with self.assertRaisesRegex(ValueError,"reserved"):
            validate(doc)

    def test_lock(self):
        record(self.doc,"lock","type.constraint","Fixed","home",{"policy":"lock"})
        link(self.doc,"lock","targets","a")
        self.repo.edit("p","main","first",self.doc)
        doc = self.repo.load("p")
        next(r for r in doc["record_snapshot"] if r["record_id"]=="a")["label"]="Changed"
        with self.assertRaisesRegex(ValueError,"locked"):
            self.repo.edit("p","main","second",doc)

    def test_law_override(self):
        record(self.doc,"rule","type.law","Flat","outer",
               dict(predicate="topology",description="flat",overridable=True))
        def run():
            return self.pattern("topology.impossible_interior",dict(realm="a",shape="infinite inside"))
        self.assertEqual(run()["outcome"],"unresolved")
        record(self.doc,"except","type.exception","Local","home",
               dict(predicate="topology",description="infinite inside"))
        link(self.doc,"except","overrides","rule")
        self.assertEqual(run()["outcome"],"ready")

    def test_opposite(self):
        doc = self.pattern("topology.impossible_interior",dict(realm="a",shape="infinite inside"))["snapshot"]
        r = doc["record_snapshot"][-1]
        doc["record_snapshot"].append(dict(r,record_id="negative",polarity="negative"))
        doc["fact_role"].extend([dict(role,fact_id="negative") for role in doc["fact_role"]])
        with self.assertRaisesRegex(ValueError,"opposite"):
            validate(doc)

    def test_reroll_every_slot(self):
        for mode in MODES:
            doc,trace = self.world(mode)
            pid = mode
            doc.update(project=pid,revision=self.repo.create(pid,pid,"init"))
            self.repo.edit(pid,"main","first",doc,trace=trace)
            for key in trace["brief"]["turns"]:
                base = self.repo.load(pid)
                trace = self.repo.trace(pid,base["revision"])
                changed, new = reroll(base,trace,key)
                a,b = project(base),project(changed)
                self.assertEqual([k for k in a if a[k]!=b[k]],[key])
                self.repo.edit(pid,"main","change"+key,changed,trace=new)
                self.assertEqual(self.repo.export(pid,base["revision"]),base)

    def test_browser(self):
        def request(path="/", **form):
            body = urlencode(form).encode()
            method = "POST" if form else "GET"
            header = f"{method} {path} HTTP/1.0\r\nHost: local\r\nContent-Length: {len(body)}\r\n\r\n"
            sent = BytesIO()
            sock = SimpleNamespace(makefile=lambda *args:BytesIO(header.encode()+body),sendall=sent.write)
            Handler(sock,("local",0),SimpleNamespace(host="local",app=self.app))
            return sent.getvalue().decode()
        self.assertIn("Unsaved preview",request())
        self.assertIn("409",request(token="bad",action="save"))
        token = self.app.token
        html = request(action="new",mode="mythic",people="The people",seed="test",title="<Harbor>",token=token)
        self.assertIn("&lt;Harbor&gt;",html)
        key = next(reversed(self.app.drafts))
        self.assertIn("Saved ·",request(action="save",draft=key,token=token))
        key = next(reversed(self.app.drafts))
        export = json.loads(request("/export/"+key).split("\r\n\r\n")[1])
        pid = export["snapshot"]["project"]
        self.assertIn("Unsaved preview",request(action="maker",draft=key,token=token))
        self.assertIn("Saved ·",request(action="open",project=pid,token=token))

    def test_initial_save_atomic(self):
        doc,trace = self.app.preview(create_brief("a","quiet","A","The people"))
        doc["record_snapshot"].pop()
        before = self.repo.projects()
        with self.assertRaises(sqlite3.IntegrityError):
            self.repo.create_from_preview("A","initial",doc,trace)
        self.assertEqual(self.repo.projects(),before)

    def test_missing_claim_source(self):
        doc,trace = self.world()
        claim = next(r for r in doc["record_snapshot"] if r["kind"] == "claim")
        claim["body_json"] = "{}"
        with self.assertRaisesRegex(ValueError,"attribution"):
            validate(doc)

    def test_relative_cycle(self):
        record(self.doc,"d","type.time_domain","Clock","home",{"mode":"relative"})
        for name in ["first","last"]:
            record(self.doc,name,"type.event",name,"home",time_domain_id="d",temporal_kind="relative")
        link(self.doc,"first","precedes","last")
        validate(self.doc)
        link(self.doc,"last","precedes","first")
        with self.assertRaisesRegex(ValueError,"cyclic"):
            validate(self.doc)
