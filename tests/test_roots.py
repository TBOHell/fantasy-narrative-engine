import re
import sys
import unittest
from collections import Counter
from html import unescape
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
sys.path.insert(0,str(Path(__file__).parent))
import atlas
import compendium
import environments
import events
import livelihoods
import roots
import stories
import ties
from test_sidestories import build

FACETS=[*roots.ALWAYS,*roots.SOMETIMES]


class Roots(unittest.TestCase):
    def test_the_sheets_are_complete(self):
        lands=Counter(s["land"] for s in roots.SHEETS.values())
        self.assertEqual(set(lands),set(environments.BIOMES))
        for land,n in lands.items():
            self.assertGreaterEqual(n,3,land)
        self.assertEqual(set(livelihoods.WAYS)-set(roots.SHEETS),set())   # every way of living has its reasons
        for key,way in livelihoods.WAYS.items():
            self.assertEqual(roots.SHEETS[key]["land"],way["land"])
        titles=[s["quarrel"]["title"] for s in roots.SHEETS.values()]
        self.assertEqual(len(titles),len(set(titles)))
        for facet in FACETS:
            texts=[s[facet] for s in roots.SHEETS.values()]
            self.assertEqual(len(texts),len(set(texts)),facet)
        for key,s in roots.SHEETS.items():
            q=s["quarrel"]
            for text in [*(s[f] for f in FACETS),q["start"],q["now"],q["one"][1],q["two"][1]]:
                self.assertRegex(text,r"[.!?]”?$",key)
                self.assertNotRegex(re.sub(r"\{(road|who|two)\}","",text),r"[{}\"']|--",key)
            self.assertIn("{road}",s["staple"],key)
            for choice,_ in (q["one"],q["two"]):
                self.assertLess(len(choice),75)
                self.assertGreaterEqual(len(choice.split()),4)
                self.assertNotRegex(choice,r"\.$")

    def test_every_place_says_why_life_is_like_this(self):
        for n,fantasy in enumerate(("classic","grounded","low")):
            doc,trace,meta,rows=build(f"root{n}",fantasy=fantasy)
            ways={p:w["way"] for w in meta.get("ways",[]) for p in w["places"]}
            living=roots.shared(meta)
            self.assertEqual(living,roots.shared(meta))
            seen=Counter()
            for s in meta["sites"]:
                key=s["id"]
                self.assertEqual(roots.SHEETS[living[key]]["land"],s["biome"])
                if key in ways:
                    self.assertEqual(living[key],ways[key])
                told=roots.at(meta,rows,key)
                self.assertEqual([t for t,_ in told[:4]],list(roots.ALWAYS.values()))
                self.assertGreater(len(told),4)
                for title,text in told:
                    self.assertNotRegex(text,r"[{}]")
                    if title in roots.SOMETIMES.values():
                        seen[text]+=1
                q=roots.quarrel(meta,rows,key)
                self.assertEqual(q is None,roots.turn(meta,key)[0]>0)
                if q:
                    self.assertNotRegex(q["text"]+"".join(t for _,t in q["kept"]),r"[{}]")
            self.assertEqual(max(seen.values()),1)   # nothing small is said twice in one world

    def test_books_and_stories_show_it(self):
        doc,trace,meta,rows=build("root-shown")
        sites,_=atlas.resolve(doc,meta)
        web=ties.Web(doc,meta)
        book=events.Book(rows,meta,web)
        for key,e in book.events.items():
            kept=book.tell(key)["kept"]
            self.assertEqual([t for t,_ in kept[1:3]],list(roots.WAYS))
            risk=roots.stake(meta,rows,e["places"][0])
            self.assertEqual(risk is None,e["places"][0] not in sites)   # only where people live
            self.assertEqual([t for title,t in kept if title==events.STAKE],[risk] if risk else [])
            self.assertEqual(kept[-1][0],"what stays afterward")
        for t in stories.overview(doc,meta,web):
            near=[roots.stake(meta,rows,p) for p in (t["lair"],*t["places"]) if p in sites]
            self.assertTrue(near,t["title"])
            self.assertIn(t["life"][-1][1],near)

    def test_the_book_tells_each_thing_once(self):
        doc,trace,meta,rows=build("root-book")
        page=unescape(compendium.build(doc,trace)[1])
        web=ties.Web(doc,meta)
        book=events.Book(rows,meta,web)
        for key in book.events:
            for _,text in book.tell(key)["steps"]:
                self.assertEqual(page.count(text),1,text)
        for t in stories.overview(doc,meta,web):
            self.assertEqual(page.count(t["text"]),1,t["title"])


if __name__=="__main__":
    unittest.main()
