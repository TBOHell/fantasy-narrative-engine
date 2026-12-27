import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]))
sys.path.insert(0,str(Path(__file__).parent))
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
import compendium
import discoveries
import echoes
import events
import habitats
import happenings
import ties
import wilds
from cartography import standalone
from semantics import payload
from studio import Studio
from test_sidestories import build
from world import create_brief

LAYERS=("sites","wild","stops","districts","nooks")


def places(meta):
    return [p["id"] for k in LAYERS for p in meta[k]]


class Events(unittest.TestCase):
    def test_every_place_has_a_series_whatever_the_settings(self):
        for n,controls in enumerate((dict(),dict(layout="islands",sea="high"),dict(scale="local",discoveries="none",density="light"),
                         dict(scale="frontier",density="packed",discoveries="many",events="ten"),dict(events="seven",ties="few"))):
            for fantasy in ("classic","grounded"):
                doc,_,meta,rows=build(f"ev{n}",fantasy=fantasy,**controls)
                book=events.Book(rows,meta,ties.Web(doc,meta))
                least=events.LEAST[controls.get("events","five")]
                for key in places(meta):
                    series=book.series[key]
                    self.assertGreaterEqual(len(series),least,(controls,key))
                    titles=[book.title(k) for k in series]
                    self.assertEqual(len(titles),len(set(titles)),key)
                odd={e["title"] for e in happenings.EVENTS if e["odd"]}
                if fantasy=="grounded":
                    self.assertFalse(odd&{book.title(k) for k in book.events})
                for key in book.events:
                    self.assertEqual(len(set(book.events[key]["places"])),3)
                    self.assertNotRegex(str(book.tell(key)),r"\{\w+\}")

    def test_terrain_does_not_change_events_or_connections(self):
        app=Studio(":memory:")
        doc,trace=app.preview(create_brief("reroll","woven","T","The folk"))
        other,after=app.action(dict(token=app.token,action="terrain",draft=app.stage(doc,trace)))
        app.db.close()
        a,b=trace["graph"]["atlas"],after["graph"]["atlas"]
        self.assertNotEqual(a["topography"],b["topography"])
        self.assertEqual(a["events"],b["events"])
        self.assertEqual(a["echoes"],b["echoes"])
        self.assertEqual([p["id"] for p in a["nooks"]],[p["id"] for p in b["nooks"]])

    def test_every_discovery_has_a_story_and_two_places(self):
        names={w[0] for w in discoveries.WILD}
        for name in names&set(wilds.TALES):
            self.assertEqual(len(wilds.TALES[name]["nooks"]),2)
        for seed in "abcd":
            doc,_,meta,rows=build(seed,discoveries="many")
            self.assertEqual(len(meta["nooks"]),2*len(meta["wild"]))
            for p in meta["wild"]+meta["nooks"]:
                shown,kept=discoveries.parts(p,rows)
                self.assertGreaterEqual(len(kept),2,rows[p["id"]]["label"])

    def test_connections_show_at_both_ends(self):
        doc,_,meta,rows=build("both")
        web=ties.Web(doc,meta)
        self.assertGreater(len(meta["echoes"]),30)
        for e in meta["echoes"]:
            self.assertIn(e["there"],[p for *_,p in echoes.found(meta,rows,web,e["here"])])
            self.assertIn(e["here"],[p for *_,p in echoes.found(meta,rows,web,e["there"])])

    def test_older_briefs_stay_as_they_were(self):
        brief=create_brief("old","woven","T","The folk")
        for k in ("wilds","echoes","events"):
            del brief[k]
        doc,trace,meta,rows=build(brief=brief)
        self.assertEqual((meta["nooks"],meta["echoes"],meta["events"]),([],[],[]))
        self.assertIn("T",standalone(doc,trace,""))
        compendium.build(doc,trace)

    def test_browser_page_shows_events(self):
        doc,trace,meta,rows=build("page")
        page=standalone(doc,trace,"")
        self.assertEqual(page.count('class="course"'),len(meta["events"]))
        for key in places(meta)+[e["id"] for e in meta["events"]]:
            self.assertIn(f'<option value="{key}"',page)


class Compile(unittest.TestCase):
    def test_everything_is_in_the_document(self):
        import gazetteer
        doc,trace,meta,rows=build("whole")
        gazetteer.edit(doc,trace,{meta["nooks"][0]["page"]+".prose":"My own words <here>\nand more"})
        web=ties.Web(doc,meta)
        rows=web.rows
        headings,html=compendium.build(doc,trace)
        found={k for *_,k in headings}
        for key in places(meta)+[e["id"] for e in meta["events"]]+[t["id"] for t in meta["stories"]]:
            self.assertIn(key,found)
        self.assertEqual(len(found),len(headings))
        self.assertIn("My own words &lt;here&gt;<br>and more",html)
        self.assertNotRegex(html,r"\{\w+\}|>\s*None\s*<")
        from html import escape
        for p in meta["wild"]+meta["nooks"]+meta["districts"]:
            self.assertIn(escape(payload(rows[p["id"]])["story"]),html)
        for e in web.edges:
            self.assertIn(escape(web.sentence(e)),html)

    def test_desktop_writes_a_pdf_and_a_web_page(self):
        from PyQt6.QtWidgets import QApplication
        app=QApplication.instance() or QApplication([])
        import desktop_book
        doc,trace,meta,rows=build("file",scale="local",discoveries="sparse",density="light")
        with tempfile.TemporaryDirectory() as folder:
            pages=desktop_book.write(doc,trace,folder+"/a.pdf")
            self.assertGreater(pages,30)
            self.assertTrue(Path(folder,"a.pdf").read_bytes().startswith(b"%PDF"))
            desktop_book.write(doc,trace,folder+"/a.html")
            page=Path(folder,"a.html").read_text()
            self.assertEqual(page.count("<img"),2+len(meta["sites"]))
            self.assertNotIn("http",page)


if __name__=="__main__":
    unittest.main()
