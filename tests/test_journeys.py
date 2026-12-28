import json
import re
import unittest
from collections import Counter
from random import Random
from test_sidestories import build
import aftermaths
import journal
import patterns
import sagas
from journal import Journal
from studio import Studio
from world import create_brief,reroll

BRACE=re.compile(r"[{}]")


def state(j,key):
    return (key,j.status(key),str(j.tell(key)))


def finish(doc,trace,want=None,seed=0,limit=2000,pace=None):
    """A player who does everything that can be done, choosing `want` where a story asks for it."""
    rng=Random(seed)
    meta=trace["graph"]["atlas"]
    for _ in range(limit):
        j=Journal(doc,meta)
        keys=[k for k in [j.tales[0]["id"],*j.sagas,*j.grown,*j.book.events,*j.places] if j.choices(k)]
        if not keys:
            return j
        key=rng.choice(keys)
        choice=rng.choice(j.choices(key))[0]
        if want and key in want:
            choice=want[key]
        elif key in j.sagas and any(c=="secret" for c,_ in j.choices(key)):
            choice="secret"
        journal.play(doc,trace,key,choice,pace)
    raise AssertionError("never finished")


class Catalogue(unittest.TestCase):
    def test_every_story_holds_together(self):
        self.assertEqual(len(sagas.SAGAS),46)
        self.assertEqual(len({e["title"] for e in sagas.SAGAS}),47)
        for e in sagas.SAGAS:
            steps,ends=e["steps"],e["ends"]
            step,_,hidden=e["secret"]
            self.assertIn(e["gate"],steps)
            self.assertNotEqual(e["gate"],"start")
            self.assertIn(step,steps)
            seen,todo=set(),["start"]
            while todo:
                k=todo.pop()
                if k in seen:
                    continue
                seen.add(k)
                if k in steps:
                    self.assertEqual(len(steps[k]["choices"]),2,(e["title"],k))
                    self.assertIn(steps[k]["at"],e["needs"])
                    todo+=[c[1] for c in steps[k]["choices"]]
            self.assertEqual(seen,{*steps,*ends}-{hidden},e["title"])
            slots=set(re.findall(r"\{(\w+)\}"," ".join(journal.wording(e))))
            self.assertLessEqual(slots,{*e["needs"],"who","other"},e["title"])

    def test_aftermaths_have_two_ways_on(self):
        texts=[t for v in aftermaths.RULES.values() for t in v]
        self.assertEqual(len({t["title"] for t in texts}),len(texts))
        for t in texts:
            self.assertEqual((len(t["one"]),len(t["two"])),(2,2))
            self.assertLessEqual(set(re.findall(r"\{(\w+)\}",str(t))),{"who","other","a","b","new","old","side","said"})


class Worlds(unittest.TestCase):
    def test_amounts_and_words(self):
        for seed,options in (("reed",{}),("salt",dict(sagas="many")),("ash",dict(sagas="few",scale="local")),
                             ("fen",dict(sagas="many",layout="islands")),("god",dict(sagas="many",godless=True)),
                             ("plain",dict(sagas="many",fantasy="grounded"))):
            with self.subTest(seed):
                doc,trace,meta,rows=build(seed,**options)
                j=Journal(doc,meta)
                want=journal.AMOUNT[options.get("sagas","normal")]
                seen=[k for k in j.sagas if not j.unseen(k)]
                self.assertLessEqual(len(seen),want)
                self.assertGreaterEqual(len(seen),min(want,7))
                self.assertGreater(len(j.sagas),len(seen))
                text=[]
                for k,s in j.sagas.items():
                    self.assertIn(j.town(s["places"]["a"]),j.towns)
                    self.assertEqual(len(set(s["places"].values())),len(s["places"]))
                    self.assertEqual(len(set(s["people"])),2)
                    self.assertIn("secret",s["locks"])
                    self.assertGreaterEqual(len(s["locks"]),2)
                    text.append(str(j.everything(k))+j.fill(json.loads(rows[k]["body_json"])["hook"],k))
                self.assertIsNone(re.search(r"\{\w+\}|\bNone\b(?! of|”|')"," ".join(text).replace("There Is None","")))
                if options.get("godless"):
                    self.assertIsNone(patterns.GODS.search(" ".join(journal.wording(dict(e,secret=e["secret"])) .__str__() for e in journal.permitted(trace["brief"]))))
                if options.get("fantasy"):
                    odd={e["title"] for e in sagas.SAGAS if e["odd"]}
                    self.assertFalse(odd&{rows[k]["label"] for k in j.sagas})

    def test_some_are_open_and_some_must_be_found(self):
        doc,_,meta,_=build("reed")
        j=Journal(doc,meta)
        states=Counter(j.status(k) for k in j.sagas)
        self.assertGreater(states["open"],1)
        self.assertGreater(states["closed"],1)
        for k in j.sagas:
            if j.status(k)=="closed":
                self.assertTrue(all(text and (item is None or item in j.rows) for text,item in j.blocked(k)))
                self.assertEqual(j.choices(k),[])

    def test_deterministic_and_optional(self):
        self.assertEqual(build("reed")[2]["sagas"],build("reed")[2]["sagas"])
        brief=create_brief("reed","woven","T","The folk")
        del brief["sagas"]
        doc,trace,meta,rows=build(brief=brief)
        self.assertNotIn("progress",rows)
        self.assertFalse(Journal(doc,meta))
        with self.assertRaises(ValueError):
            journal.play(doc,trace,"event.0","either")


class Playing(unittest.TestCase):
    def test_everything_can_be_finished(self):
        for seed in ("reed","ash"):
            doc,trace,meta,_=build(seed,scale="local" if seed=="ash" else "region")
            j=finish(doc,trace)
            self.assertTrue(all(j.status(k) in ("done","unseen") for k in [*j.sagas,*j.grown]))
            self.assertGreater(len(j.grown),20)
            self.assertGreater(len({g["rule"] for g in j.grown.values()}),9)
            self.assertEqual(len({g["title"] for g in j.grown.values()}),len(j.grown))
            words=" ".join(str(j.tell(k)) for k in [*j.sagas,*j.grown] if j.status(k)!="unseen")+" ".join(n["text"] for n in j.news)+" ".join(j.told())
            self.assertIsNone(re.search(r"\{\w+\}|\bNone\b(?! of|”|')",words.replace("'place': None","").replace("There Is None","")))

    def test_every_hidden_ending_can_be_reached(self):
        """Walk to it on purpose: settle what it asks for, then take the way that leads there."""
        play=lambda *a:journal.play(*a,pace="none")
        for seed in ("reed","fen"):
            for target in build(seed)[2]["sagas"]:
                doc,trace,meta,rows=build(seed)
                body=lambda k:json.loads(rows[k]["body_json"])
                def towards(key,goal):
                    b=body(key)
                    back,todo={},["start"]
                    while todo:
                        k=todo.pop(0)
                        if k in b["steps"]:
                            for n,(_,then) in enumerate(b["steps"][k]["choices"]):
                                if then not in back and then!="start":
                                    back[then]=(k,str(n))
                                    todo.append(then)
                    path=[]
                    while goal!="start":
                        goal,n=back[goal]
                        path.insert(0,n)
                    return path
                def open_up(lock,depth=0):
                    self.assertLess(depth,20)
                    j=Journal(doc,meta)
                    if any(done for done,*_ in j.ways(lock)):
                        return
                    w=next((w for w in lock if w["kind"] in ("event","place")),lock[0])
                    if w["kind"] in ("event","place"):
                        play(doc,trace,w["item"],w.get("choice","either"))
                    elif w["kind"]=="saga":
                        ends=body(w["item"])["ends"]
                        walk(w["item"],w.get("end") or next(k for k in ends if k!=body(w["item"])["secret"][2]),depth+1)
                    elif w["kind"]=="main":
                        for n in range(Journal(doc,meta).reached(),int(w["step"])):
                            play(doc,trace,w["item"],str(n+1))
                    elif w["kind"]=="near":
                        for k in j.book.events:
                            if any(done for done,*_ in Journal(doc,meta).ways(lock)):
                                return
                            if w["item"] in {j.town(p) for p in j.book.events[k]["places"]} and Journal(doc,meta).choices(k):
                                play(doc,trace,k,"either")
                    self.assertTrue(any(done for done,*_ in Journal(doc,meta).ways(lock)),w)
                def walk(key,goal,depth=0):
                    locks=next(s for s in meta["sagas"] if s["id"]==key)["locks"]
                    for n in towards(key,goal):
                        step=Journal(doc,meta).step[key]
                        if step in locks:
                            open_up(locks[step],depth)
                        play(doc,trace,key,n)
                    step=Journal(doc,meta).step[key]
                    if step in locks and step in body(key)["steps"]:
                        open_up(locks[step],depth)
                key=target["id"]
                step,_,hidden=body(key)["secret"]
                chain=[target]
                while chain[0]["after"]:
                    chain.insert(0,next(s for s in meta["sagas"] if s["id"]==chain[0]["after"]["item"]))
                for before,after in zip(chain,chain[1:]):
                    if before["id"] in Journal(doc,meta).deeds:
                        continue
                    asked=[w["end"] for s in chain[chain.index(after):] for w in s["locks"]["secret"] if w["item"]==before["id"] and w.get("end")]
                    if "fades" in after["after"]["how"] and not asked:
                        used={w.get("item") for s in chain for ways in s["locks"].values() for w in ways}
                        spare=next(k for k in Journal(doc,meta).book.events if k not in used and Journal(doc,meta).choices(k))
                        play(doc,trace,spare,"either")
                        log=json.loads(next(r["body_json"] for r in doc["record_snapshot"] if r["record_id"]=="progress"))["log"]
                        log[-1]["world"]=[dict(id=before["id"],how="fades",step="start",pick=0)]
                        journal.write(doc,log)
                    else:
                        ends=[k for k in after["after"]["how"] if k!=body(before["id"])["secret"][2]]
                        walk(before["id"],(asked or ends)[0])
                    self.assertFalse(Journal(doc,meta).unseen(after["id"]))
                open_up(target["locks"]["secret"])
                walk(key,step)
                play(doc,trace,key,"secret")
                self.assertEqual(Journal(doc,meta).deeds[key]["choice"],hidden)

    def test_the_world_moves_without_you(self):
        kinds,unseen,ends=Counter(),0,set()
        for seed in range(3):
            doc,trace,meta,_=build("reed",pace="quick")
            j=finish(doc,trace,seed=seed)
            kinds.update(n["how"] for n in j.news)
            unseen+=sum(j.unseen(k) for k in j.sagas)
            ends.add(str([(k,d["choice"]) for k,d in j.deeds.items() if k in j.sagas]))
        self.assertEqual(set(kinds),set(aftermaths.NEWS))
        self.assertGreater(unseen,0)
        self.assertEqual(len(ends),3)

    def test_the_world_can_be_told_to_wait(self):
        doc,trace,meta,_=build("reed",pace="none")
        self.assertEqual({n["how"] for n in finish(doc,trace).news}-{"rises"},set())

    def test_every_story_is_kept_by_default(self):
        """Nothing is lost or runs by itself, and one ending can open another story."""
        self.assertEqual(list(journal.PACE),["none","still"])
        doc,trace,meta,_=build("reed")
        listed=[k for _,keys in Journal(doc,meta).listing() for k in keys]
        self.assertEqual(set(listed),{s["id"] for s in meta["sagas"]})
        j=finish(doc,trace)
        self.assertTrue(all(j.status(k)=="done" and j.past[k] for k in j.sagas))
        self.assertLessEqual({n["how"] for n in j.news},{"opens","rises"})
        self.assertIn("opens",{n["how"] for n in j.news})
        self.assertNotIn("without you",str(j.past))

    def test_there_is_always_a_story_to_finish(self):
        """However it goes, some long story can be ended by the player's own choices."""
        for seed in range(4):
            doc,trace,meta,_=build("fen",pace="quick",sagas="few")
            rng=Random(seed)
            mine=None
            for _ in range(60):
                j=Journal(doc,meta)
                if mine and j.status(mine)=="done":
                    break
                mine=mine or next(k for k in j.sagas if j.choices(k))
                key=mine
                if j.blocked(mine):
                    # Any one of the ways in will do. Take the first that can be settled now.
                    key=next(k for _,k in j.blocked(mine) if k and j.choices(k))
                journal.play(doc,trace,key,rng.choice(j.choices(key))[0])
            self.assertEqual(j.status(mine),"done")
            self.assertFalse(j.past[mine][-1][1].endswith("without you."))

    def test_a_story_you_have_begun_is_never_lost(self):
        doc,trace,meta,_=build("reed",pace="quick")
        j=Journal(doc,meta)
        key=next(k for k in j.sagas if j.status(k)=="open")
        journal.play(doc,trace,key,"0")
        for k in list(j.book.events)[:40]:
            if Journal(doc,meta).choices(k):
                journal.play(doc,trace,k,"either")
        j=Journal(doc,meta)
        self.assertTrue(j.past[key])
        self.assertNotIn(j.deeds.get(key,{}).get("choice"),journal.GONE)

    def test_taking_back(self):
        doc,trace,meta,_=build("reed")
        empty=json.dumps(doc,sort_keys=True)
        finish(doc,trace,seed=3)
        j=Journal(doc,meta)
        first=j.log[0]["id"]
        lost=j.loses(first)
        total=len(j.log)
        journal.play(doc,trace,first,"back")
        j=Journal(doc,meta)
        self.assertEqual(len(j.log),total-1-lost)
        self.assertTrue(all(k in j.deeds for g in j.grown.values() for k in g["from"]))
        while j.log:
            journal.play(doc,trace,j.log[0]["id"],"back")
            j=Journal(doc,meta)
        self.assertEqual(json.dumps(doc,sort_keys=True),empty)
        with self.assertRaises(ValueError):
            journal.play(doc,trace,first,"back")

    def test_compiled_document_has_every_story(self):
        import compendium
        doc,trace,meta,rows=build("reed")
        journal.play(doc,trace,"event.0","either")
        headings,html=compendium.build(doc,trace)
        names=[t for _,t,_ in headings]
        for k in [s["id"] for s in meta["sagas"]]:
            self.assertIn(rows[k]["label"],names)
        self.assertIn("What has happened",names)
        self.assertIsNone(re.search(r"\{(who|other|a|b|c|d)\}",html))

    def test_refuses_what_is_closed(self):
        doc,trace,meta,_=build("reed")
        j=Journal(doc,meta)
        closed=next(k for k in j.sagas if j.status(k)=="closed")
        for key,choice in ((closed,"0"),("event.0","maybe"),(j.tales[0]["id"],"2"),(next(iter(j.sagas)),"secret"),("nothing","either")):
            with self.assertRaises(ValueError):
                journal.play(doc,trace,key,choice)

    def test_growth_follows_from_shared_people(self):
        doc,trace,meta,_=build("reed")
        finish(doc,trace,seed=5)
        j=Journal(doc,meta)
        for g in j.grown.values():
            if g["rule"]=="again":
                self.assertIn(g["who"],j.deeds[g["new"]]["people"])
                self.assertIn(g["who"],j.deeds[g["old"]]["people"])

    def test_choices_survive_other_changes_and_saving(self):
        app=Studio(":memory:")
        doc,trace=app.preview(create_brief("reed","woven","T","The folk"))
        meta=trace["graph"]["atlas"]
        journal.play(doc,trace,"event.0","either")
        log=next(r["body_json"] for r in doc["record_snapshot"] if r["record_id"]=="progress")
        again,other=reroll(doc,trace,"terrain")
        self.assertEqual(log,next(r["body_json"] for r in again["record_snapshot"] if r["record_id"]=="progress"))
        self.assertIn("event.0",Journal(again,other["graph"]["atlas"]).deeds)
        app.db.close()


if __name__=="__main__":
    unittest.main()
