import os
import re
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import nook_ends
import wilds
from traveler import Game


class SmallPlaces(unittest.TestCase):
    def test_every_small_place_says_what_to_do_and_what_comes_of_it(self):
        names={n["name"] for tale in wilds.TALES.values() for n in tale["nooks"]}
        self.assertEqual(names,set(nook_ends.ENDS))
        for name,texts in nook_ends.ENDS.items():
            self.assertEqual(len(texts),5,name)
            self.assertNotEqual(texts[1],texts[3],name)
            for text in texts:
                self.assertIsNone(re.search(r'[{}"\']|\b(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day\b',text),(name,text))
            for choice in (texts[1],texts[3]):
                self.assertNotIn(choice[-1],".!?",name)

    def test_a_choice_gives_its_own_result(self):
        game=Game("classic-nooks-1")
        while not game.j:
            game.choose(0)
        keys=[k for k,p in game.j.places.items() if p.get("nook")]
        self.assertTrue(keys)
        for key in keys[:12]:
            truth,one,first,two,second=nook_ends.ENDS[game.rows[key]["label"]]
            page=game.do_nook(key,0)
            self.assertEqual(page["text"],[truth])
            self.assertEqual([c[0] for c in page["choices"][:2]],[one,two])
            for n,result in ((1,first),(2,second)):
                page=game.do_nook(key,n)
                self.assertEqual(page["text"],[result])


if __name__=="__main__":
    unittest.main()
