import os
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import direction
import genre_fits
import genres
import happenings
import journal
import meetings
import patterns
import regions
import sagas
import themes
import traveler
import world
from studio import Studio

ENTRIES={e["title"]:e for pool in (sagas.SAGAS,happenings.EVENTS,regions.TALES,meetings.SCENES) for e in pool}
GROUPS=("sagas","events","meetings")


def told(genre,seed,**more):
    """The titles of everything a world tells, and its main stories."""
    app=Studio(":memory:")
    brief=world.create_brief(seed,"woven","T","The folk",controls=dict(genre=genre),**more)
    doc,trace=app.preview(brief)
    app.db.close()
    labels={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
    atlas=trace["graph"]["atlas"]
    return [[labels[e["id"]] for e in atlas[name]] for name in GROUPS],trace


def opening(told_,trace):
    """The first two events at every place, which are what a traveler meets."""
    seen={}
    for e,title in zip(trace["graph"]["atlas"]["events"],told_[1]):
        for place in e["places"]:
            seen.setdefault(place,[]).append(title)
    return [t for titles in seen.values() for t in titles[:2]]


def part(genre,titles):
    return sum(genre in genre_fits.HOME.get(t,()) for t in titles)/len(titles)


class Genres(unittest.TestCase):
    def test_the_definitions_fit_the_rest(self):
        slugs={patterns.slug(t["name"]) for t in patterns.THEMES}
        for key,g in genres.GENRES.items():
            self.assertIn(g["tone"],themes.CONTROLS["tone"][1],key)
            self.assertLessEqual(set(g["themes"]),slugs,key)
            self.assertLessEqual(set(g["magic"]),{k for k,_,_ in traveler.words.WORLDS},key)
            self.assertGreaterEqual(len(g["magic"]),2,key)
            for axis,choice in g["society"].items():
                self.assertIn(choice,direction.AXES[axis][1],key)
        for table in (genre_fits.HOME,genre_fits.CLASH):
            for title,keys in table.items():
                self.assertIn(title,ENTRIES)
                self.assertLessEqual(set(keys),set(genres.GENRES),title)
        for title in genre_fits.HOME:
            self.assertFalse(set(genre_fits.HOME[title])&set(genre_fits.CLASH.get(title,())),title)

    def test_a_genre_leans_and_does_not_fence_in(self):
        usual,trace=told("open","lean")
        usual=opening(usual,trace)
        for key in genres.GENRES:
            titles,trace=told(key,"lean",fantasy=genres.GENRES[key]["magic"][0])
            first=opening(titles,trace)
            self.assertGreater(part(key,first),1.2*part(key,usual),key)
            self.assertGreater(part(key,first),.08,key)
            self.assertLess(part(key,first),.7,key)
            # Stories with magic in them stay out of worlds that have none.
            own=[e for e in journal.permitted(trace["brief"]) if key in genre_fits.HOME.get(e["title"],())]
            self.assertGreaterEqual(sum(key in genre_fits.HOME.get(t,()) for t in titles[0]),min(2,len(own)),key)
            self.assertTrue(own,key)
            self.assertFalse([t for some in titles for t in some if key in genre_fits.CLASH.get(t,())],key)

    def test_every_genre_has_scenes_of_its_own(self):
        for key in genres.GENRES:
            self.assertGreaterEqual(sum(key in genre_fits.HOME.get(e["title"],()) for e in meetings.SCENES),8,key)

    def test_two_worlds_of_a_genre_differ(self):
        a,b=[told("mystery",s)[0] for s in ("one","two")]
        self.assertLess(len(set(a[0])&set(b[0])),len(a[0])*.8)

    def test_what_a_genre_fills_in_can_be_shown(self):
        for genre in genres.GENRES:
            app=Studio(":memory:")
            brief=world.create_brief("shown","woven","T","The folk",controls=dict(genre=genre))
            doc,_=app.preview(brief)
            app.db.close()
            shown=[label for label,_ in direction.display(doc,brief)]
            for key,value in genres.GENRES[genre]["society"].items():
                if key!="era" and not (key=="belief" and brief["godless"]):
                    self.assertIn(direction.AXES[key][1][value][0],shown,genre)

    def test_the_authors_own_outlook_comes_first(self):
        brief=world.create_brief("x","woven","T","The folk",controls=dict(genre="cozy"),tone="bleak")
        self.assertEqual(genres.tone(brief),"bleak")
        self.assertEqual(genres.tone({"themes":{}}),"open")

    def test_a_journey_can_begin_with_a_genre(self):
        game=traveler.Game()
        self.assertIn("What kind of story",game.page["text"][0])
        found=[]
        for _ in range(2):
            acts=[c[2] for c in game.page["choices"]]
            self.assertLessEqual(len(acts),9)
            found+=[a[1] for a in acts if a[0]=="genre" and a[1] not in ("","open")]
            game.choose(next(n for n,a in enumerate(acts) if a[0]=="genres"))
        self.assertEqual(found,list(genres.GENRES))
        game.choose([c[2] for c in game.page["choices"]].index(["genre","epic"]))
        self.assertEqual([c[2][1] for c in game.page["choices"]],["classic","high",""])
        while not game.started:
            game.choose(0)
        self.assertEqual(game.trace["brief"]["direction"]["genre"],"epic")
        self.assertTrue(game.code.startswith("epic-classic-"))
        again=traveler.Game(game.code)
        self.assertEqual((again.code,again.s["genre"],again.s["seed"]),(game.code,"epic",game.s["seed"]))

    def test_words_from_before_there_were_genres(self):
        self.assertEqual(traveler.Game("classic-river").s["genre"],"open")
        self.assertEqual(traveler.Game("classic-river").code,"classic-river")
        self.assertEqual(traveler.Game("epic-river").s["seed"],"epic-river")


if __name__=="__main__":
    unittest.main()
