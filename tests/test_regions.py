import json,sys,unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
sys.path.insert(0,str(Path(__file__).parent))
import environments
import habitats
import happenings
import livelihoods
import lore
import motifs
import regions
import stories
import ties
import wilds
from atlas import resolve
from cartography import standalone
from semantics import payload
from studio import Studio
from test_stories import build
from world import create_brief


class Regions(unittest.TestCase):
    def test_every_environment_has_many_stories_and_half_need_no_magic(self):
        self.assertEqual(len(environments.BIOMES),20)
        for biome in environments.BIOMES:
            kinds=Counter(bool(t["odd"]) for t in regions.TALES if t["biome"]==biome)
            self.assertGreaterEqual(kinds[False],3,biome)
            self.assertGreaterEqual(kinds[True],2,biome)
        titles=[t["title"] for t in regions.TALES]
        self.assertEqual(len(titles),len(set(titles)))

    def test_every_lair_tells_its_own_story_and_has_two_places_beside_it(self):
        lairs=[t["lair"][0] for t in regions.TALES]
        self.assertEqual(len(lairs),len(set(lairs)))
        self.assertFalse(set(lairs)&{t["title"] for t in regions.TALES})
        for name in lairs+[m[0] for l in habitats.LAND.values() for m in l["more"]]:
            self.assertEqual(set(wilds.body(name)),set(wilds.FIELDS),name)
            self.assertEqual(len(wilds.TALES[name]["nooks"]),2,name)

    def test_the_kind_of_fantasy_decides_which_stories_are_told(self):
        odd={t["title"]:t["odd"] for t in regions.TALES}
        biomes=list(environments.BIOMES)
        found={}
        for fantasy in stories.ODDS:
            told=[[odd[t["title"]] for t in stories.chosen(create_brief(f"s{n}","woven","T","The folk",fantasy=fantasy),biomes).values()] for n in range(30)]
            found[fantasy]=sum(map(sum,told))
            if fantasy=="low":
                self.assertTrue(all(sum(t)<=1 and not t[0] for t in told))
        self.assertEqual(found["grounded"],0)
        self.assertLess(found["low"],found["everyday"])
        self.assertLess(found["everyday"],found["classic"])
        self.assertLess(found["classic"],found["high"])

    def test_one_environment_tells_different_stories_in_different_worlds(self):
        for biome in environments.BIOMES:
            told={stories.chosen(create_brief(f"s{n}","woven","T","The folk"),[biome])[biome]["title"] for n in range(40)}
            self.assertGreaterEqual(len(told),4,biome)

    def test_swapping_a_story_changes_its_lair_and_lasts(self):
        app=Studio(":memory:")
        self.addCleanup(app.db.close)
        for fantasy in ("classic","grounded"):
            doc,trace=app.preview(create_brief("reed","woven","T","The folk",fantasy=fantasy))
            t=trace["graph"]["atlas"]["stories"][1]
            seen=[]
            for _ in range(6):
                doc,trace=app.action(dict(token=app.token,action="swap."+t["id"],draft=app.stage(doc,trace)))
                rows={r["record_id"]:r for r in doc["record_snapshot"]}
                entry=next(e for e in regions.TALES if e["title"]==rows[t["id"]]["label"])
                self.assertEqual((entry["biome"],entry["lair"][0]),(t["tale"],rows[t["lair"]]["label"]))
                nooks=[rows[p["id"]]["label"] for p in trace["graph"]["atlas"]["nooks"] if p["parent"]==t["lair"]]
                self.assertEqual(nooks,[n["name"] for n in wilds.TALES[entry["lair"][0]]["nooks"]])
                self.assertFalse(fantasy=="grounded" and entry["odd"])
                seen.append(entry["title"])
            self.assertEqual(len(set(seen)),5 if fantasy=="classic" else 3)
            after,_=app.action(dict(token=app.token,action="terrain",draft=app.stage(doc,trace)))
            labels={r["record_id"]:r["label"] for r in after["record_snapshot"]}
            self.assertEqual((labels[t["id"]],labels[t["lair"]]),(rows[t["id"]]["label"],rows[t["lair"]]["label"]))

    def test_worlds_from_before_keep_one_story_and_the_first_twelve_environments(self):
        app=Studio(":memory:")
        self.addCleanup(app.db.close)
        brief=create_brief("reed","woven","T","The folk",controls=dict(diversity="mosaic",density="packed"))
        del brief["regions"],brief["lore"]
        doc,trace=app.preview(brief)
        meta=trace["graph"]["atlas"]
        self.assertLessEqual({p["biome"] for p in meta["sites"]},set(environments.FIRST))
        rows={r["record_id"]:r for r in doc["record_snapshot"]}
        for t in meta["stories"]:
            self.assertEqual(rows[t["id"]]["label"],habitats.LAND[t["tale"]]["title"])
        self.assertNotIn("lore",meta)


class Lore(unittest.TestCase):
    def test_every_settlement_has_a_daily_life_of_its_own(self):
        for fantasy in ("classic","grounded"):
            doc,trace,meta=build("ember",fantasy=fantasy,density="packed",scale="frontier")
            rows={r["record_id"]:r for r in doc["record_snapshot"]}
            seen=[]
            for p in meta["sites"]:
                life=lore.at(meta,rows,p["id"])
                self.assertEqual([t for t,_,_ in life if t!=livelihoods.TITLES[0]][:5],[lore.TITLES[k] for k in ("work","day","custom","past","worry")])
                seen+=[text for title,text,_ in life if title in (lore.TITLES["past"],lore.TITLES["worry"])]
                for _,text,to in life:
                    self.assertNotRegex(text,r"[{}~]|[a-z,] The ")
                    self.assertTrue(to is None or to in rows)
            self.assertEqual(len(seen),len(set(seen)))
            page=standalone(doc,trace,"")
            self.assertIn("Daily life",page)

    def test_magic_stays_out_of_plain_worlds(self):
        odd=[r[1:].split("{")[0] for pile in (lore.CUSTOMS,lore.PAST,lore.WORRIES) for r in pile if r[0]==lore.ODD]
        odd=[r for r in odd if len(r)>10]
        for fantasy in ("low","grounded"):
            for seed in "abc":
                doc,_,meta=build(seed,fantasy=fantasy,density="packed",scale="frontier")
                text=" ".join(" ".join(payload(r).values()) for r in doc["record_snapshot"] if r["record_id"].startswith("life."))
                self.assertFalse([r for r in odd if r in text])

    def test_opening_scenes_vary_and_name_real_people(self):
        doc,_,meta=build("ember")
        for p in resolve(doc,meta)[0].values():
            self.assertNotIn("{",p["opening"])
            self.assertIn(p["scene"],lore.SCENES[p["kind"]])

    def test_patterns_that_only_sound_ordinary_stay_out_of_plain_worlds(self):
        known={e["title"] for group in (*motifs.TURNS.values(),motifs.PLACES,motifs.LANDS,happenings.EVENTS) for e in group}
        self.assertLessEqual(motifs.STRANGE,known)
        for fantasy in ("grounded","low"):
            doc,_=Studio(":memory:").preview(create_brief("harbor","woven","plain","The cheesemakers",fantasy=fantasy))
            text=json.dumps(doc,ensure_ascii=False)
            self.assertEqual([t for t in motifs.STRANGE if t in text],[])


if __name__=="__main__":
    unittest.main()
