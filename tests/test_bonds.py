"""How outcomes change what people are to each other."""
import json
import unittest
import aftermaths
import bonds
import journal
import ties
from happenings import EVENTS
from journal import Journal
from sagas import SAGAS
from test_journeys import build


class Bonds(unittest.TestCase):
    def test_the_table_names_real_outcomes(self):
        known={e["title"]:{*e["ends"]} for e in SAGAS}
        known.update({e["title"]:{"either","other"} for e in EVENTS})
        known.update({t["title"]:{"one","two"} for v in aftermaths.RULES.values() for t in v})
        for title,ways in bonds.CHANGES.items():
            self.assertIn(title,known)
            self.assertLessEqual(set(ways),known[title],title)
            self.assertLessEqual(set(ways.values())-{bonds.OVER},set(ties.SINCE),title)
        self.assertLessEqual(bonds.HARSH,set(known))

    def test_family_stays_family(self):
        edges=[("a","kin","b","x"),("b","owes","a","y"),("a","trusts","c","z")]
        new=bonds.apply(edges,"Said Aloud","two",["a","b"])
        self.assertEqual(new,[edges[0],edges[2],("a","parted","b","since “Said Aloud”")])
        self.assertEqual(bonds.apply(edges,"Said Aloud","two",["a"]),edges)
        self.assertEqual(bonds.apply(edges,"A Pattern of Behavior","two",["a","c"]),edges[:2])

    def test_an_outcome_changes_two_people_and_can_be_taken_back(self):
        changed=0
        for seed in range(4):
            doc,trace,meta,rows=build(f"bond{seed}")
            before=Journal(doc,meta).web.edges
            for key in list(Journal(doc,meta).book.events):
                j=Journal(doc,meta)
                kind=bonds.CHANGES.get(j.name(key),{}).get("either")
                people=j.book.events[key]["people"]
                if not kind or len(people)<2 or not j.choices(key):
                    continue
                journal.play(doc,trace,key,"either",pace="none")
                j=Journal(doc,meta)
                now=[e for e in j.web.edges if {e[0],e[2]}==set(people) and bonds.news(e)]
                self.assertEqual([e[1] for e in now],[kind])
                self.assertIn("since “"+j.name(key)+"”",j.web.sentence(now[0]))
                self.assertEqual(j.base.edges,before)
                journal.play(doc,trace,key,"back")
                self.assertEqual(Journal(doc,meta).web.edges,before)
                changed+=1
        self.assertGreater(changed,0)

    def test_cozy_worlds_have_no_breaks(self):
        doc,trace,meta,rows=build("bond0")
        j=Journal(doc,meta)
        a,kind,b,_=next(e for e in j.web.edges if e[1]!="kin")
        told=lambda cozy:{g["title"] for n in range(60) for g in self.grown(doc,meta,a,b,n,cozy)}
        self.assertTrue(told(False)&bonds.HARSH)
        self.assertFalse(told(True)&bonds.HARSH)

    def grown(self,doc,meta,a,b,n,cozy):
        j=Journal(doc,meta)
        place=j.towns[0]
        for k,who in (("one",a),("two",b)):
            j.deeds[k]=dict(id=k,choice="either",title=k,text="",after="",kind="event",people=[who],places=[place])
        j.web.edges=[(a,kind,b,"x") for kind in ("rival","owes","trusts","suspects")]
        return j.grow(j.deeds["two"],set(),str(n),cozy=cozy)


if __name__=="__main__":
    unittest.main()
