import html
import re
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
sys.path.insert(0,str(Path(__file__).parent))
import compendium
import journal
import livelihoods
import meetings
from test_events import places
from test_sidestories import build
from world import create_brief


class Meetings(unittest.TestCase):
    def test_the_texts_are_complete_and_their_own(self):
        seen=set()
        for s in meetings.SCENES:
            self.assertNotIn(s["title"].lower(),seen)
            seen.add(s["title"].lower())
            for text in (s["title"],s["scene"],s["behind"],s["after"],*s["one"],*s["two"]):
                self.assertTrue(text.strip(),s["title"])
                self.assertNotRegex(text.replace("{who}","").replace("{p}",""),r"[{}\"']|--|\.\.")
            for text in (s["scene"],s["behind"],s["after"],s["one"][1],s["two"][1]):
                self.assertRegex(text,r"[.!?]”?$",s["title"])
            self.assertNotEqual(s["one"][0],s["two"][0])
            if "{who}" in " ".join((s["behind"],s["after"],s["one"][1],s["two"][1])):
                self.assertIn("{who}",s["scene"],s["title"])
        self.assertGreaterEqual(len(meetings.SCENES),200)

    def test_every_place_has_a_scene_in_any_world(self):
        for n,controls in enumerate((dict(),dict(layout="islands",sea="high"),dict(scale="local",discoveries="none",density="light"),
                                     dict(scale="frontier",density="packed",discoveries="many"))):
            for fantasy in ("classic","grounded"):
                doc,_,meta,rows=build(f"mt{n}",fantasy=fantasy,**controls)
                book=meetings.Book(rows,meta)
                towns={p["id"] for p in meta["sites"]}
                titles={w["scene"]["title"] for w in livelihoods.WAYS.values()}
                of_ways={k for k in book.all if book.tell(k)["title"] in titles}
                for key in places(meta):
                    # The way people live in a harsh land adds one scene to one of its towns.
                    extra=len(set(book.at(key)) & of_ways)
                    self.assertEqual(len(book.at(key))-extra,meetings.TOWN if key in towns else 1,(controls,key))
                    titles=[book.tell(k)["title"] for k in book.at(key)]
                    self.assertEqual(len(titles),len(set(titles)))
                for key in book.all:
                    scene=book.tell(key)
                    blob=" ".join((scene["scene"],scene["behind"],scene["after"],*scene["ways"]["one"],*scene["ways"]["two"]))
                    self.assertIsNone(re.search(r"[{}]",blob),blob)

    def test_scenes_are_spread_out(self):
        _,_,meta,rows=build("mt-spread")
        book=meetings.Book(rows,meta)
        titles=[book.tell(k)["title"] for k in book.all]
        self.assertGreater(len(set(titles)),len(titles)*.8)

    def test_a_world_without_them_is_otherwise_the_same(self):
        brief=create_brief("mt-old","woven","T","The folk")
        new,_,meta,_=build(brief=dict(brief))
        del brief["meetings"]
        old,_,before,_=build(brief=brief)
        self.assertNotIn("meetings",before)
        self.assertEqual({k:v for k,v in meta.items() if k!="meetings"},before)
        plain=lambda doc:[(r["record_id"],r["label"],r["body_json"]) for r in doc["record_snapshot"]
                          if not r["record_id"].startswith("meeting.") and r["label"]!="connections-v1" and "meetings" not in r["body_json"]]
        self.assertEqual(plain(new),plain(old))

    def test_a_scene_can_be_settled_and_taken_back(self):
        doc,trace,meta,rows=build("mt-play")
        key=next(iter(meetings.Book(rows,meta).all))
        journal.play(doc,trace,key,"two")
        j=journal.Journal(doc,meta)
        self.assertEqual([(d["kind"],d["id"]) for d in j.deeds.values()],[("meeting",key)])
        self.assertEqual(next(iter(j.deeds.values()))["text"],j.scenes.tell(key)["ways"]["two"][1])
        journal.play(doc,trace,key,"back")
        self.assertFalse(journal.Journal(doc,meta).deeds)

    def test_the_compendium_has_them(self):
        doc,trace,meta,rows=build("mt-book")
        text=html.unescape(compendium.page(doc,trace,lambda name:""))
        book=meetings.Book(rows,meta)
        for key in list(book.all)[::9]:
            self.assertIn(book.tell(key)["scene"],text)


if __name__=="__main__":
    unittest.main()
