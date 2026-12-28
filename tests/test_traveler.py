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
from traveler import Game


def pull(choice):
    """How strongly somebody who wants to know how it ends is drawn to a choice."""
    _,more,act=choice
    goal=act[2] if act[0]=="go" and len(act)>2 else act
    return 0 if goal[0]=="main" else 1 if act[0]=="arrive" else 2 if goal[0]=="stage" else 3 if "goes on" in more else 4


def walk(game,limit,seed=0,check=lambda page:None):
    """Click through a journey, mostly along the main story."""
    rng=Random(seed)
    for _ in range(limit):
        if game.s["over"]:
            break
        choices=game.page["choices"]
        k=rng.randrange(len(choices))
        if rng.random()<.95:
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
            game=walk(Game(f"{kind}-ends-{n}"),900,n,self.sound)
            self.assertTrue(game.s["over"],(kind,game.s["main"]))
            self.assertGreater(len(game.account()),5000)

    def test_each_narrator_can_tell_a_whole_journey(self):
        for n,(short,name) in enumerate(narrators.KEYS.items()):
            game=walk(Game(f"grounded-{short}-voice-{n}"),900,n,self.sound)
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


class Window(unittest.TestCase):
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
