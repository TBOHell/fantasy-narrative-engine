import os
import sys
import unittest
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import happenings
import hard_stories
import kinds
import meetings
import meetings_hard
import moods
import sagas
from studio import Studio
from themes import CONTROLS
from world import create_brief

TITLES={e["title"] for e in hard_stories.SAGAS+hard_stories.EVENTS+meetings_hard.SCENES}


KINDS=("sagas","events","meetings")
SEEDS="abcd"


def mix(tone,seed="a",flag=True):
    """How many stories of each kind a world tells: one count for each of KINDS."""
    app=Studio(":memory:")
    brief=create_brief("moods "+seed,"woven","T","The folk",tone=tone)
    if not flag:
        del brief["moods"]
    doc,trace=app.preview(brief)
    app.db.close()
    labels={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
    pools=dict(sagas=sagas.SAGAS,events=happenings.EVENTS,meetings=meetings.SCENES)
    out=[]
    for name in KINDS:
        sort={e["title"]:moods.kind(e) or "hard" for e in pools[name]}
        out.append(Counter(sort.get(labels[e["id"]]) for e in trace["graph"]["atlas"][name]))
    return out


def told(tone,**more):
    return [c["hard"] for c in mix(tone,**more)]


class Moods(unittest.TestCase):
    def test_every_story_is_sorted(self):
        self.assertEqual(set(moods.WEIGHT),set(CONTROLS["tone"][1]))
        found={e["title"] for pool in (sagas.SAGAS,happenings.EVENTS,meetings.SCENES) for e in pool if moods.hard(e)}
        self.assertEqual(found,TITLES)
        for pool in (sagas.SAGAS,happenings.EVENTS,meetings.SCENES):
            for e in pool:
                self.assertTrue(moods.hard(e) or moods.kind(e) in moods.KINDS,e["title"])
        for table,pool in ((kinds.SAGAS,sagas.SAGAS),(kinds.EVENTS,happenings.EVENTS)):
            sorted_=[t for titles in table.values() for t in titles]
            self.assertEqual(sorted(sorted_),sorted(e["title"] for e in pool if not moods.hard(e)))

    def test_the_outlook_tilts_how_often_things_go_wrong(self):
        for seed in SEEDS:
            self.assertEqual(told("warm",seed=seed),[0,0,0])
        few,some,many=[sum(sum(told(tone,seed=s)) for s in SEEDS) for tone in ("hope","open","bleak")]
        self.assertTrue(0<few<some<many,(few,some,many))

    def test_every_world_has_its_own_mix(self):
        worlds=[mix("open",s) for s in SEEDS]
        for n,name in enumerate(KINDS):
            self.assertEqual(len({tuple(sorted(w[n].items(),key=str)) for w in worlds}),len(worlds),name)
        # What a world likes is told far more often in one world than in another.
        spread=lambda n,kind:sorted(w[n][kind] for w in worlds)
        self.assertTrue(any((s:=spread(2,k))[-1]>=2*max(1,s[0]) for k in ("love","family","road")))
        self.assertTrue(any((s:=spread(1,k))[-1]>=2*max(1,s[0]) for k in ("quarrel","work","land","family")))

    def test_worlds_from_before_stay_as_they_were(self):
        self.assertEqual(told("bleak",flag=False),[0,0,0])


if __name__=="__main__":
    unittest.main()
