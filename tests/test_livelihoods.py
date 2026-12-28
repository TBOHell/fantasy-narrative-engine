import re
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
sys.path.insert(0,str(Path(__file__).parent))
import atlas
import compendium
import environments
import events
import livelihoods
import lore
import meetings
import ties
from test_sidestories import build
from traveler import Game
from world import create_brief


class Livelihoods(unittest.TestCase):
    def test_the_texts_are_complete(self):
        ways=livelihoods.WAYS.values()
        self.assertEqual(len(ways),45)
        for land in livelihoods.HARSH:
            self.assertIn(land,environments.BIOMES)
            own=[w for w in ways if w["land"]==land]
            self.assertEqual((sum(w["odd"] for w in own),len(own)),(2,3),land)
        titles=[t for w in ways for t in (w["event"]["title"],w["scene"]["title"])]
        self.assertEqual(len(titles),len(set(titles)))
        self.assertFalse(set(titles) & {s["title"] for s in meetings.SCENES})
        for w in ways:
            e,s=w["event"],w["scene"]
            for text in (w["how"],w["cost"],w["work"],w["custom"],w["mistake"],w["trade"],*(e[k] for k in ("a","b","c","behind","either","other","after")),
                         s["scene"],s["behind"],s["one"][1],s["two"][1],s["after"]):
                self.assertRegex(text,r"[.!?]”?$",w["key"])
                self.assertNotRegex(re.sub(r"\{(a|b|c|p|who)\}","",text),r"[{}\"']|--|\.\.")
            for k in ("either","other"):   # a button first, then what comes of it
                self.assertRegex(e[k],r"[.!?]”? \S",w["key"])

    def test_every_harsh_land_has_one_way_and_its_stories(self):
        for n,fantasy in enumerate(("classic","grounded","low","classic")):
            doc,trace,meta,rows=build(f"way{n}",fantasy=fantasy,**(dict(layout="islands",sea="high") if n==3 else {}))
            harsh={p["biome"] for p in meta["sites"]} & set(livelihoods.HARSH)
            self.assertEqual({w["land"] for w in meta.get("ways",[])},harsh)
            sites,_=atlas.resolve(doc,meta)
            book=events.Book(rows,meta,ties.Web(doc,meta))
            told={book.tell(e["id"])["title"] for e in meta["events"]}
            scenes={rows[m["id"]]["label"] for m in meta["meetings"]}
            for e in meta["events"]:
                self.assertEqual(len(set(e["places"])),3)
            for w in meta.get("ways",[]):
                way=livelihoods.WAYS[w["way"]]
                if fantasy!="classic":
                    self.assertFalse(way["odd"],way["title"])
                self.assertIn(way["event"]["title"],told)
                self.assertIn(way["scene"]["title"],scenes)
                for key in w["places"]:
                    self.assertIn(way["how"],sites[key]["description"])
                    life=lore.at(meta,rows,key)
                    self.assertEqual(life[0][0],livelihoods.TITLES[0])
                    self.assertIn(way["work"],[t for _,t,_ in life])
                    self.assertIn(way["custom"],[t for _,t,_ in life])
                for key,home in w["sells"].items():
                    self.assertIn(home,[to for title,_,to in lore.at(meta,rows,key) if title==livelihoods.FROM])
                for _,text,_ in (x for k in (*w["places"],*w["sells"]) for x in lore.at(meta,rows,k)):
                    self.assertNotRegex(text,r"[{}]")

    def test_the_choices(self):
        ways=lambda **c:[livelihoods.WAYS[w["way"]] for w in build("way-c",**c)[2].get("ways",[])]
        self.assertFalse(ways(ways="plain"))
        self.assertFalse(ways(ways="plain",way="slow-bread"))
        odd,real=ways(fantasy="grounded",ways="magic"),ways(ways="possible")
        self.assertTrue(odd and all(w["odd"] for w in odd))
        self.assertTrue(real and not any(w["odd"] for w in real))
        for controls in (dict(),dict(diversity="single"),dict(landscape="forest"),dict(biomes=["coast","forest"])):
            self.assertIn("slow-bread",[w["key"] for w in ways(way="slow-bread",**controls)],controls)

    def test_the_rest_of_the_world_stays_the_same(self):
        brief=create_brief("way-old","woven","T","The folk")
        new,_,meta,_=build(brief=dict(brief))
        del brief["ways"]
        old,_,before,_=build(brief=brief)
        self.assertNotIn("ways",before)
        own={w["id"] for w in meta["ways"]}
        for k in ("events","meetings"):
            extra=meta[k][len(before[k]):]
            self.assertEqual(len(extra),len(meta["ways"]))
            self.assertEqual(meta[k][:len(before[k])],before[k])
            own|={e["id"] for e in extra}
        rest=lambda m:{k:v for k,v in m.items() if k not in ("ways","events","meetings")}
        self.assertEqual(rest(meta),rest(before))
        plain=lambda doc:[(r["record_id"],r["label"],r["body_json"]) for r in doc["record_snapshot"]
                          if r["record_id"] not in own and r["label"]!="connections-v1" and not any(f'"{k}"' in r["body_json"] for k in own)]
        self.assertEqual(plain(new),plain(old))

    def test_the_collected_document_has_them(self):
        doc,trace,meta,_=build("way-doc")
        text=str(compendium.build(doc,trace))
        for w in meta["ways"]:
            self.assertIn(livelihoods.WAYS[w["way"]]["title"],text)

    def test_a_traveler_can_ask_once_in_each_land(self):
        for seed in ("classic-w1","classic-w2","classic-w3"):
            game=Game(seed)
            while not hasattr(game,"meta"):
                game.choose(0)
            for w in game.meta["ways"][:2]:
                game.s["at"]=game.s["town"]=w["places"][0]
                self.assertEqual(len(game.living(w["places"][0])),1)
                page=game.do_living()
                self.assertIn(livelihoods.WAYS[w["way"]]["how"],page["text"])
                self.assertFalse(game.living(w["places"][0]))


if __name__=="__main__":
    unittest.main()
