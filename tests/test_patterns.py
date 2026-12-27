import json
import re
import unittest
from copy import deepcopy
from test_sidestories import build
import compendium
import motifs
import patterns
import stories
import ties
from cartography import standalone,pictures
from studio import Studio
from world import create_brief,reroll

ALL=[*motifs.THEMES,*(t for v in motifs.TURNS.values() for t in v),*motifs.LANDS,*motifs.PLACES]


def told(doc,meta,rows):
    """Every line a reader could see."""
    tales=stories.overview(doc,meta,ties.Web(doc,meta))
    reader=patterns.Reader(rows,meta)
    return stories.outline(tales)+[line for p in meta["sites"] for _,line,*_ in reader.at(p["id"])]


class Patterns(unittest.TestCase):
    def test_two_hundred(self):
        names=[patterns.title(e) for e in ALL]
        self.assertEqual((len(names),len(set(names))),(216,216))
        self.assertEqual(len(patterns.CHOICES),51)
        for e in ALL:
            self.assertLessEqual(set(re.findall(r"\{(\w*)\}",patterns.words(e))),{"place","who","other","lair"})
        for e in motifs.LANDS:
            self.assertNotIn("{",patterns.words(e))

    def test_worlds(self):
        for n,(fantasy,density,scale,godless) in enumerate([("classic","normal","region",False),("grounded","many","frontier",True),
                ("low","few","local",False),("high","many","frontier",True),("everyday","many","local",False)]):
            with self.subTest(fantasy):
                doc,_,meta,rows=build(f"p{n}",godless,fantasy,motifs=density,scale=scale)
                items=meta["motifs"]
                labels=[rows[m["id"]]["label"] for m in items]
                known={patterns.title(e):e for e in ALL}
                if fantasy in ("grounded","low"):
                    self.assertFalse([x for x in labels if known[x].get("odd")])
                if godless:
                    self.assertNotIn("The Shrine of a Small God",labels)
                lines=told(doc,meta,rows)
                self.assertFalse([x for x in lines if re.search(r"[{}]|\bNone\b.{0,3}$|  ",x)])
                for m in items:
                    if m["group"]=="turn" and m["stage"]!="ending":
                        self.assertNotEqual(m["places"][0],m["lair"])
                if density!="few":
                    self.assertEqual({m["places"][0] for m in items if m["group"]=="place"},{p["id"] for p in meta["sites"]})

    def test_every_pattern_turns_up(self):
        """Any pattern can be placed: each fits at least one ground, and a swap reaches all that fit."""
        brief=create_brief("x","woven","T","F")
        sites=[dict(id=b,biome=b) for b in patterns.LANDS and {g for e in motifs.PLACES+motifs.LANDS for g in e["ground"].split()}-{"any"}]
        found=set()
        for s in sites:
            for m in [dict(group="land",biome=s["id"]),dict(group="place",places=[s["id"]]),dict(group="theme"),
                      *(dict(group="turn",stage=k) for k in motifs.STAGES)]:
                found|={patterns.title(e) for e in patterns.alternatives(brief,m,sites)}
        self.assertEqual(len(found),216)

    def test_pinned_theme(self):
        doc,_,meta,rows=build("pin",True,"grounded",theme="the-weight-of-a-promise",motifs="few")
        self.assertEqual([t["title"] for t in patterns.Reader(rows,meta).themes()],["The Weight of a Promise"])
        with self.assertRaises(ValueError):
            build("pin",theme="nonsense")

    def test_older_world(self):
        brief=create_brief("old","woven","T","The folk")
        del brief["motifs"]
        doc,trace,meta,rows=build(brief=brief)
        self.assertEqual(meta["motifs"],[])
        self.assertFalse([k for k in rows if k.startswith("motif.")])
        self.assertNotIn("Main theme:",standalone(doc,trace,""))
        self.assertNotIn("What this world is about",compendium.page(doc,trace,pictures(doc,trace)))

    def test_swap(self):
        doc,trace,meta,rows=build("swap",motifs="many")
        before=deepcopy(doc)
        for key in ("motif.theme.0","motif.turn.0","motif.turn.4","motif.land.0","motif.place.0"):
            for _ in range(3):
                was={r["record_id"]:dict(r) for r in doc["record_snapshot"]}
                doc,trace=patterns.swap(doc,trace,key)
                now={r["record_id"]:r for r in doc["record_snapshot"]}
                self.assertEqual({k for k in now if now[k]!=was[k]},{key})
        meta=trace["graph"]["atlas"]
        rows={r["record_id"]:r for r in doc["record_snapshot"]}
        self.assertFalse([x for x in told(doc,meta,rows) if "{" in x])
        labels=[rows[m["id"]]["label"] for m in meta["motifs"]]
        self.assertEqual(len(labels),len(set(labels)))
        # New terrain and other rerolls keep the exchange.
        for slot in ("terrain","practice","market"):
            doc,trace=reroll(doc,trace,slot)
            again={r["record_id"]:r for r in doc["record_snapshot"]}
            self.assertEqual({k:r["label"] for k,r in again.items() if k.startswith("motif.")},{k:r["label"] for k,r in rows.items() if k.startswith("motif.")})
            self.assertEqual(trace["graph"]["atlas"]["motifs"],meta["motifs"])
        self.assertEqual(len(before["record_snapshot"]),len(doc["record_snapshot"]))

    def test_swap_saves(self):
        app=Studio(":memory:")
        doc,trace=app.preview(create_brief("sv","woven","T","The folk"))
        for _ in range(2):
            doc,trace=app.action(dict(token=app.token,action="swap.motif.turn.0",draft=app.stage(doc,trace)))
            doc,trace=app.action(dict(token=app.token,action="save",draft=app.stage(doc,trace)))
        doc,_=app.action(dict(token=app.token,action="open",project=doc["project"]))
        self.assertIn(trace["brief"]["swaps"]["motif.turn.0"],[r["label"] for r in doc["record_snapshot"]])
        app.db.close()

    def test_shown(self):
        from html import unescape
        doc,trace,meta,rows=build("show")
        web=unescape(standalone(doc,trace,""))
        self.assertNotIn("⇄",web)
        book=compendium.page(doc,trace,pictures(doc,trace))
        self.assertEqual(book.count("<svg"),2+len(meta["sites"]))
        self.assertEqual(book.count('id="worldmap"'),1)
        reader=patterns.Reader(rows,meta)
        lines=[line for t in reader.themes() for line in (t["idea"],t["question"],*(x for _,x in t["signs"]))]
        for t in meta["stories"]:
            lines+=[x for turn in reader.turns(t["id"]) for x in turn[1:4]]+list(reader.land(t["tale"])[:3])
        lines+=[line for p in meta["sites"] for _,line,*_ in reader.at(p["id"])]
        for line in lines:
            self.assertIn(line,web)
            self.assertIn(line,unescape(book))


if __name__=="__main__":
    unittest.main()
