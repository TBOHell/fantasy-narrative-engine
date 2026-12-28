import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from random import Random
sys.path.insert(0,str(Path(__file__).parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import narrators
import traveler
import traveler_words
from traveler import Game


# Looking around, talking and turning back never bring the end nearer.
LOOKS=("look","topic","hear","dusk","living","talk","person","place")


def pull(choice):
    """How strongly somebody who wants to know how it ends is drawn to a choice."""
    _,more,act=choice
    goal=act[2] if act[0]=="go" and len(act)>2 else act
    return 0 if goal[0]=="main" else 1 if act[0]=="arrive" else 2 if goal[0]=="stage" else 3 if "goes on" in more else 4 if goal[-1]=="decide" or goal[0] not in LOOKS else 5


def walk(game,limit,seed=0,check=lambda page:None,role="help",genre="open"):
    """Click through a journey, mostly along the main story."""
    rng=Random(seed)
    if game.page["choices"][0][2][0]=="genre":
        game.choose(next(n for n,c in enumerate(game.page["choices"]) if c[2]==["genre",genre]))
    for _ in range(limit):
        if game.s["over"]:
            break
        choices=game.page["choices"]
        k=rng.randrange(len(choices))
        if choices[0][2][0]=="role":
            k=next(n for n,c in enumerate(choices) if c[2][1]==role)
        elif rng.random()<.95:
            k=min(range(len(choices)),key=lambda n:(pull(choices[n]),n!=k))
        game.choose(k)
        check(game.page)
    return game


class Journeys(unittest.TestCase):
    def sound(self,page):
        text=" ".join([page["title"],*page["text"],*(a+" "+b for a,b,_ in page["choices"])])
        self.assertIsNone(re.search(r"[{}]|(district|wild|atlas|nook)\.\d|\.\.",text),text)
        self.assertTrue(page["text"] and 1<=len(page["choices"])<=9)
        self.assertEqual(len({str(c) for c in page["choices"]}),len(page["choices"]))

    def test_every_kind_of_world_can_be_played_to_an_end(self):
        for n,(kind,_,_) in enumerate(traveler.words.WORLDS):
            game=walk(Game(f"{kind}-ends-{n}"),2000,n,self.sound)
            self.assertTrue(game.s["over"],(kind,game.s["main"]))
            self.assertGreater(len(game.account()),5000)

    def test_each_narrator_can_tell_a_whole_journey(self):
        for n,(short,name) in enumerate(narrators.KEYS.items()):
            game=walk(Game(f"grounded-{short}-voice-{n}"),2000,n,self.sound)
            self.assertEqual(game.s["voice"],name)
            self.assertTrue(game.s["over"],name)
            self.assertTrue(game.code.startswith(f"grounded-{short}-"))

    def test_the_word_brings_the_narrator_along(self):
        a=Game("classic-asked-1")
        a.choose(1)
        walk(a,12)
        b=walk(Game(a.code),12)
        self.assertEqual((a.code,a.s["voice"]),(b.code,b.s["voice"]))
        self.assertEqual(a.meta["sagas"],b.meta["sagas"])

    def test_a_journey_from_before_the_narrators_can_go_on(self):
        with tempfile.TemporaryDirectory() as d:
            game=Game("classic-older-1")
            game.s["voice"]=""
            game.do_past("clerk")
            game.do_errand("letter" if "letter" in traveler.words.ERRANDS else "")
            game.s.pop("voice")
            game.save(d)
            other=Game.load(d)
            self.assertEqual(other.code,"classic-older-1")
            walk(other,60,1,self.sound)

    def test_choices_are_told_as_deeds(self):
        self.assertEqual(traveler.did("Fill the lamp. It burns."),"You fill the lamp.")
        self.assertEqual(traveler.did("Do not say a word."),"You do not say a word.")

    def test_a_word_gives_the_same_journey_and_no_word_a_new_one(self):
        a,b=(walk(Game("classic-same-1"),40) for _ in range(2))
        self.assertEqual(a.s,b.s)
        self.assertNotEqual(Game().code,Game().code)

    def test_a_journey_goes_on_after_a_break(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(Game.load(d))
            game=walk(Game("grounded-break-1"),60)
            game.save(d)
            other=Game.load(d)
            self.assertEqual(json.loads(json.dumps(game.s)),other.s)
            self.assertEqual(json.loads(json.dumps(walk(game,30,5).s)),json.loads(json.dumps(walk(other,30,5).s)))
            (Path(d)/"journey.json").write_text("{")
            self.assertIsNone(Game.load(d))

    def test_what_you_know_leaves_the_page_alone(self):
        game=walk(Game("classic-notes-1"),20)
        page=game.page
        game.notes()
        game.choose(0)
        self.assertEqual(page,game.page)


def own(errand,past,code="grounded-own-1"):
    """A journey that is the traveler's own story, with the first questions answered."""
    game=Game(code)
    game.s["voice"]=""
    game.do_role("lead")
    game.do_past(past)
    game.s["page"]=game.do_errand(errand)
    return game


class Own(unittest.TestCase):
    sound=Journeys.sound

    def test_every_errand_and_past_can_be_the_story(self):
        pasts=list(traveler_words.PASTS)
        for n,errand in enumerate([*traveler_words.ERRANDS,"letter"]):
            game=walk(own(errand,pasts[n],f"grounded-own-{n}"),3000,n,self.sound)
            self.assertTrue(game.s["over"],errand)
            self.assertEqual(sorted(game.s["own"]["press"]),list(range(6)))
            self.assertGreater(game.s["own"]["known"],1)
            self.assertIn(traveler_words.ERRANDS[errand]["title"]," ".join(game.page["text"]))

    def test_every_scene_can_be_told(self):
        for errand,scenes in traveler.lead.PRESS.items():
            self.assertEqual(len(scenes),2*len(traveler_words.ERRANDS[errand]["stages"]))
            game=own(errand,"clerk")
            for kind,n,who in [("press",n,None) for n in range(6)]+[("known",n,game.s["errand"]["slots"]["who"]) for n in range(4)]:
                for past in traveler_words.PASTS if kind=="known" else ["clerk"]:
                    game.s["past"]=past
                    m=(traveler.lead.KNOWN[past] if kind=="known" else scenes)[n]
                    self.assertEqual(set(m["later"]),{c[2] for c in m["choices"]})
                    for k in range(-1 if "ignored" in m else 0,len(m["choices"])):
                        game.s["own"].update(scene=[kind,n,who],held=None)
                        self.sound(game.do_own())
                        self.sound(game.do_own(k))
                        self.assertIsNone(re.search("[{}]",game.s["own"]["late"][-1][1]))

    def test_walking_away_is_paid_for_and_the_page_that_was_due_comes_back(self):
        game=own("letter","healer")
        game.s["own"]["met"].append(game.s["town"])
        game.s["page"]=game.run(["go",game.errand_next(),["stage"]])
        day=game.s["day"]
        self.assertEqual(game.page["choices"][-1][2],["own",-1])
        with tempfile.TemporaryDirectory() as d:
            game.save(d)
            game=Game.load(d)
        game.choose(len(game.page["choices"])-1)
        self.assertEqual(game.page["choices"][0][2],["arrive"])
        due,told=game.s["own"]["late"][0]
        self.assertGreater(due,day+1)
        self.assertEqual(game.late(),[])
        game.s["day"]=due
        self.assertEqual(game.late(),[told])
        self.assertEqual(game.late(),[])

    def test_nothing_comes_to_somebody_who_is_only_passing_through(self):
        game=walk(Game("grounded-passing-1"),60)
        self.assertNotIn("own",game.s)
        self.assertTrue(any(t[2][0]=="main" or "People do not trust" in t[3] for t in game.threads()) or game.s["over"])


class Window(unittest.TestCase):
    def test_looking_and_listening_never_move_the_story(self):
        """Time, place and deeds stay as they were, and everything can be looked at again."""
        kept=lambda g:(g.s["day"],g.part(),g.s["at"],g.s["town"],len(g.s["log"]))
        for code in ("looking-one","looking-two"):
            game=walk(Game(code),12)
            game.run(["place"])
            before=kept(game)
            place=game.s["at"]
            game.s["page"]=game.run(["look",place,0])
            for _ in range(80):
                looks=[c for c in game.page["choices"] if c[2][0]=="look"]
                self.assertTrue(looks)
                self.assertEqual(len(looks),len({json.dumps(c[2]) for c in looks}))
                game.choose(game.page["choices"].index(looks[0]))
                self.assertEqual(kept(game),before)
            self.assertEqual(len(game.s["looked"][place]),2*len(game.sights(place)))
            for key,e in game.j.book.events.items():
                if e["people"] and key not in game.j.deeds:
                    game.run(["hear",key,e["people"][0]])
                    self.assertEqual(kept(game),before)

    def test_what_grows_out_of_a_deed_takes_days(self):
        def check(page):
            for k,day in game.s.get("due",{}).items():
                if day>game.s["day"]:
                    self.assertNotIn(["story",k],[t[2] for t in game.threads()])
        game=Game("slow-growth")
        walk(game,150,3,check)
        self.assertTrue(game.s.get("due"))

    def test_the_night_ends_when_you_get_up(self):
        game=walk(Game("a-night"),12)
        day=game.s["day"]
        game.s["page"]=game.run(["evening"])
        self.assertEqual((game.s["day"],game.part()),(day,2))
        game.choose(0)
        self.assertEqual((game.s["day"],game.part()),(day+1,0))

    def test_the_errand_comes_to_mind_in_the_evening(self):
        for key,data in traveler.words.ERRANDS.items():
            self.assertEqual([len(x) for x in traveler.words.TRACES[key]],[4]*len(data["stages"]))
        game=walk(Game("an-errand"),6)
        told=[game.reminded() for _ in range(5)]
        self.assertEqual(len({str(t) for t in told[:4]}),4)
        self.assertEqual(told[4],[])

    def test_a_land_has_its_own_quarrel(self):
        tried=0
        for n in range(4):
            game=walk(Game(f"varied-quarrel-{n}"),6)
            for place in game.sites:
                q=game.quarrel(place)
                if not q:
                    continue
                tried+=1
                game.s.update(town=place,at=place)
                self.assertIn(["quarrel",place],[t[2] for t in game.things(place)])
                before=game.s["day"],game.part()
                page=game.run(["quarrel",place]); Journeys.sound(self,page)
                page=game.run(["quarrel",place,"why"]); Journeys.sound(self,page)
                self.assertEqual((game.s["day"],game.part()),before)
                page=game.run(["quarrel",place,1]); Journeys.sound(self,page)
                self.assertIn(q["ways"][1][1],page["text"])
                self.assertNotIn(["quarrel",place],[t[2] for t in game.things(place)])
        self.assertTrue(tried)

    def test_people_can_say_why_life_is_like_this(self):
        import roots
        self.assertLessEqual({*roots.ALWAYS.values(),*roots.SOMETIMES.values()},set(traveler.TOPICS))
        game=walk(Game("why-like-this"),6)
        place=next(p for p in game.sites if roots.at(game.meta,game.rows,p))
        game.s.update(town=place,at=place)
        who=game.sites[place]["cast"][0]
        for title,text in roots.at(game.meta,game.rows,place):
            self.assertIn(text,game.run(["topic",who,title])["text"])

    def test_work_through_the_night_ends_in_the_morning(self):
        import outcomes
        tasks={new for new,_ in outcomes.TASKS.values()}
        for start,n,line in outcomes.LONG:
            self.assertEqual([outcomes.nights(t) for t in tasks if t.startswith(start)],[(n,line)])

    def test_the_clock_follows_the_page(self):
        g=walk(Game("clock-1"),6)
        for before,line,day,part in [(0,"It takes the two of you all afternoon.",0,2),(2,"It takes the two of you all afternoon.",1,2),
                (0,"They come back that evening.",0,2),(2,"They come back that evening.",0,2),(0,"They shake hands.",0,1)]:
            g.s["day"]=9
            g.passes(before)
            def run(action):
                g.passes()
                return g.show("A test",[line],[["Go on","",["place"]]])
            g.run=run
            g.s["page"]=dict(g.page,choices=[["Help them carry it home","",["small","x","do",0]]])
            page=g.choose(0)
            self.assertEqual((g.s["day"]-9,g.part()),(day,part),line)
            self.assertTrue(page["where"].startswith(f"Day {9+day}, "))
            self.assertEqual(len(page["text"]),1+day)

    def test_an_errand_can_be_talked_about_once_in_a_town(self):
        g=walk(Game("an-errand"),6)
        cast=[p for p in g.sites[g.s["town"]]["cast"] if p not in g.s["errand"]["slots"].values()]
        who=cast[0]
        self.assertEqual(g.topics(who)[0][2],["inquire",who])
        for key,(label,lines) in traveler_words.ASKED.items():
            self.assertIn(key,traveler_words.ERRANDS)
            self.assertEqual(len(set(lines)),5)
        self.assertNotIn("{",g.do_inquire(who)["text"][0])
        self.assertTrue(all(t[2][0]!="inquire" for t in g.topics(who)))

    def test_a_long_story_stays_in_one_part_of_the_land(self):
        g=walk(Game("near-by"),6)
        away=[]
        for s in g.j.sagas.values():
            towns=[g.j.town(p) for p in s["places"].values()]
            away+=[g.distances(a).get(b,4)>1 for a,b in zip(towns,towns[1:])]
        self.assertLess(sum(away),len(away)/5)

    def test_what_was_noticed_can_be_explained_elsewhere(self):
        import echoes
        solved=0
        for n in range(4):
            game=walk(Game(f"varied-noticed-{n}"),6)
            for key in [*game.j.places][:60]:
                for _,line,there in echoes.found(game.meta,game.rows,game.j.web,key):
                    if not game.answer(line):
                        continue
                    town=game.j.town(there)
                    game.s.update(leads=[[line,there]],answered=[],town=town,at=there)
                    before=game.s["day"],game.part()
                    choice=game.mystery(there)
                    self.assertEqual(choice[0][2][-2:] if choice[0][2][0]=="answer" else choice[0][2][-1],["answer",line])
                    page=game.run(["answer",line]); Journeys.sound(self,page)
                    self.assertIn(line,page["text"][0])
                    self.assertIn(game.answer(line)[0],page["text"])
                    self.assertEqual((game.s["day"],game.part()),before)
                    self.assertEqual((game.s["leads"],game.mystery(there),game.fresh(line)),([],[],False))
                    solved+=1
        self.assertGreater(solved,5)

    def test_an_old_question_no_longer_travels(self):
        game=walk(Game("old-question"),12)
        who=game.sites[game.s["town"]]["cast"][0]
        key=next(iter(game.j.book.events))
        game.s["page"]=dict(title=game.j.name(who),text=[],where="",choices=[["Ask about it","Two days away.",["go",game.s["town"],["event",key]]]])
        game.mend()
        self.assertEqual(game.s["page"]["choices"][0][2],["hear",key,who])

    def test_every_land_has_houses_weather_and_water(self):
        import scenery
        self.assertEqual(set(scenery.GROUND),set(scenery.LAND))
        for land in scenery.GROUND.values():
            self.assertEqual([len(x) for x in land[1:]],[3,3,3])

    def test_clicking_starting_again_and_going_back(self):
        from PyQt6.QtCore import QSettings
        from PyQt6.QtWidgets import QApplication
        import desktop_traveler
        app=QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as d:
            settings=QSettings(str(Path(d)/"settings.ini"),QSettings.Format.IniFormat)
            window=desktop_traveler.Window(Path(d)/"journey","classic-window-1",settings)
            window.show()
            for _ in range(12):
                window.press(0)
                app.processEvents()
            self.assertTrue(window.game.started)
            self.assertEqual(len(window.options),len(window.game.page["choices"]))
            first=window.game.code
            window.beginning()
            window.begin("grounded-window-2")
            app.processEvents()
            self.assertNotEqual(first,window.game.code)
            window.beginning()
            window.swap()
            app.processEvents()
            self.assertEqual(first,window.game.code)
            window.close()
            self.assertEqual(first,desktop_traveler.Window(Path(d)/"journey",None,settings).game.code)


if __name__=="__main__":
    unittest.main()
