import re
import unittest
from collections import Counter
from random import Random
from test_sidestories import build
import aftermaths
import echoes
import happenings
import journal
import sagas
import sidestories
import voices
from journal import Journal

POOLS=dict(SAGAS=sagas.SAGAS,EVENTS=happenings.EVENTS,TALES=sidestories.TALES,MENTIONS=echoes.MENTIONS,ITEMS=echoes.ITEMS,ENCOUNTERS=echoes.ENCOUNTERS)


class Voices(unittest.TestCase):
    def test_every_writer_is_in_every_pool(self):
        for name,file in voices.VOICES.items():
            for pool,entries in POOLS.items():
                with self.subTest(name,pool=pool):
                    own=getattr(file,pool)
                    self.assertGreater(len(own),4)
                    self.assertTrue(all(e in entries for e in own))
            for rule,texts in file.RULES.items():
                self.assertTrue(all(t in aftermaths.RULES[rule] for t in texts),(name,rule))

    def test_titles_are_used_once(self):
        titles=[e["title"] for e in sagas.SAGAS+happenings.EVENTS]+[t["name"] for t in sidestories.TALES]+[g["title"] for v in aftermaths.RULES.values() for g in v]
        self.assertEqual([t for t,n in Counter(titles).items() if n>1],[])

    def test_threads_name_only_what_they_have(self):
        for pool,extra in ((echoes.MENTIONS,()),(echoes.ITEMS,()),(echoes.ENCOUNTERS,("who","home"))):
            for near,far in pool:
                self.assertLessEqual(set(re.findall(r"\{(\w+)\}",near+far)),{"here","there",*extra})

    def test_all_voices_are_heard_in_one_world(self):
        doc,_,meta,rows=build("reed")
        labels={r["label"] for r in rows.values()}
        for name,file in voices.VOICES.items():
            self.assertTrue({e["title"] for e in file.EVENTS}&labels,name)


class Heard(unittest.TestCase):
    def test_some_small_things_are_talked_about_elsewhere(self):
        doc,trace,meta,_=build("reed")
        rng=Random(1)
        for n in range(12):
            j=Journal(doc,meta)
            key=rng.choice([k for k in j.scenes.all if j.choices(k)])
            journal.play(doc,trace,key,rng.choice(j.choices(key))[0])
        j=Journal(doc,meta)
        heard=[k for k,g in j.grown.items() if g["rule"]=="heard"]
        self.assertEqual(len(heard),12//journal.HEARD)
        for k in heard:
            g=j.grown[k]
            self.assertNotEqual(g["a"],g["b"])
            self.assertIn(g["b"],j.towns)
            self.assertIn(j.deeds[g["new"]]["title"],str(j.tell(k)))
            self.assertNotRegex(str(j.tell(k)),r"\{\w+\}")
            journal.play(doc,trace,k,"one")
        # Taking the small thing back takes the talk about it back too.
        first=Journal(doc,meta).grown[heard[0]]["new"]
        journal.play(doc,trace,first,"back")
        self.assertNotIn(heard[0],Journal(doc,meta).grown)


if __name__=="__main__":
    unittest.main()
