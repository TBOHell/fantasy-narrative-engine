import os
import unittest
import tempfile
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
try:
    from desktop import QApplication,Editor,STYLE
except ImportError as error:
    if not (error.name or "").startswith(("PyQt6","PIL")):
        raise
    raise unittest.SkipTest("Optional PyQt6 and Pillow desktop dependencies unavailable")


class DesktopTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=QApplication.instance() or QApplication([])
        cls.app.setStyleSheet(STYLE)

    def setUp(self):
        self.editor=Editor(":memory:")
        self.editor.show()
        self.app.processEvents()

    def tearDown(self):
        self.editor.dirty=False
        self.editor.close()

    def test_one_long_story_from_start_to_end(self):
        """Play it with the buttons on the screen, save, and open it again."""
        from desktop import QPushButton
        e=self.editor
        key=next(k for k in e.journal.sagas if e.journal.status(k)=="open")
        e.show_saga(key)
        for _ in range(200):
            if e.journal.status(key)=="done":
                break
            j=e.journal
            target,at=key,e.saga_info
            if j.blocked(key):
                item=j.blocked(key)[-1][1]
                e.open_item(item)
                target,at=item,(e.event_info if item in e.book.events else e.info)
            if not j.choices(target):
                self.fail(f"{target} cannot be settled")
            said="".join(j.choices(target)[0][1].split())
            box=[at.itemAt(n).widget() for n in range(at.count()) if at.itemAt(n).widget()]
            buttons=[w for w in box if isinstance(w,QPushButton) and "".join(w.text().split()).removeprefix("Markasdone:")==said]
            self.assertEqual(len(buttons),1,said)
            buttons[0].click()
            self.app.processEvents()
            if target!=key:
                e.show_saga(key)
        self.assertEqual(e.journal.status(key),"done")
        self.assertEqual(e.right.currentIndex(),4)
        end=e.journal.deeds[key]["text"]
        self.assertTrue(e.journal.grew(key))
        self.assertIn(end,e.overview.toPlainText())
        e.save()
        self.assertEqual(e.right.currentIndex(),4)
        project=e.doc["project"]
        e.set_world(*e.engine.action(dict(token=e.engine.token,action="open",project=project)),saved=True)
        self.assertEqual(e.journal.deeds[key]["text"],end)
        e.settle(key,"back")
        self.assertNotIn(key,e.journal.deeds)

    def test_writing_terrain_progress(self):
        e=self.editor
        self.assertEqual(len(e.meta["wild"]),7)
        e.select("wild.0")
        e.right.setCurrentIndex(1)
        e.writing.setPlainText("The last bottle")
        e.reroll("terrain")
        self.assertEqual(e.writing.toPlainText(),"The last bottle")
        self.assertEqual(e.right.currentIndex(),1)
        e.save()
        e.select("waypoint.0")
        e.cast.setPlainText("A messenger")
        e.reroll("toggle."+e.meta["goals"][0])
        e.save()
        stored=e.engine.db.load(e.doc["project"])
        self.assertIn("The last bottle",str(stored))
        self.assertIn("A messenger",str(stored))
        self.assertTrue(e.meta["complete"])

    def test_repaint(self):
        e=self.editor
        e.layer("biomes",True)
        e.layer("contours",False)
        e.layer("roads",False)
        e.canvas.fit()
        e.canvas.zoom(1.5)
        self.app.processEvents()
        self.assertFalse(e.grab().isNull())
        self.assertEqual(len(e.pages),len(e.canvas.items_by_key))
        e.layer("wild",False)
        self.assertNotIn("wild.0",e.canvas.items_by_key)

    def test_local_sites(self):
        e=self.editor
        self.assertEqual(e.meta["topography"]["form"],"mainland")
        self.assertEqual(len(e.meta["districts"]),40)
        p=e.meta["districts"][0]
        e.select(p["id"])
        self.assertFalse(e.canvas.spokes.path().isEmpty())
        e.writing.setPlainText("A buried street")
        e.reroll("terrain")
        self.assertEqual(e.writing.toPlainText(),"A buried street")
        e.canvas.fit()
        e.canvas.zoom(4)
        self.assertTrue(all(i.isVisible() for i in e.canvas.small_labels))
        e.layer("districts",False)
        self.assertNotIn(p["id"],e.canvas.items_by_key)

    def test_older_world(self):
        e=self.editor
        brief=e.settings.read()
        del brief["districts"]
        doc,trace=e.engine.preview(brief)
        for key in ("districts","beyond"):
            del trace["graph"]["atlas"][key]
        e.set_world(doc,trace,saved=False)
        e.canvas.fit()
        self.assertEqual(len(e.pages),len(e.canvas.items_by_key))

    def test_contents_lists_everything_and_can_be_searched(self):
        from PyQt6.QtCore import Qt
        e=self.editor
        def entries(item):
            for i in range(item.childCount()):
                yield item.child(i)
                yield from entries(item.child(i))
        root=e.tree.invisibleRootItem()
        found={x.data(0,Qt.ItemDataRole.UserRole):x for x in entries(root)}
        self.assertLessEqual({*e.pages,*e.book.events,*e.journal.sagas},set(found))
        name=e.rows["wild.0"]["label"]
        e.search.setText(name)
        self.assertFalse(found["wild.0"].isHidden())
        self.assertFalse(found["wild.0"].parent().isHidden())
        self.assertTrue(found["event.0"].isHidden())
        e.search.setText("")
        self.assertFalse(found["event.0"].isHidden())
        e.pick(found["wild.0"])
        self.assertEqual((e.current,e.right.currentIndex()),("wild.0",0))

    def test_back_returns_through_every_kind_of_page(self):
        e=self.editor
        first=e.current
        saga=next(iter(e.journal.sagas))
        for key in ("wild.0","event.0",saga):
            e.open_item(key)
        seen=[]
        while e.trail:
            e.go_back()
            seen.append(e.here())
        self.assertEqual(seen,["event.0","wild.0",first])
        self.assertFalse(e.back.isEnabled())

    def test_sections_stay_as_the_reader_left_them(self):
        from desktop import QPushButton
        e=self.editor
        def heads():
            return {w.text()[3:].split("  (")[0]:w for n in range(e.info.count()) if isinstance(w:=e.info.itemAt(n).widget(),QPushButton) and w.objectName()=="fold"}
        a,b=list(e.sites)[:2]
        e.open_item(a)
        self.assertTrue(heads()["Daily life"].text().startswith("▾"))
        self.assertTrue(heads()["What can happen here"].text().startswith("▸"))
        heads()["Daily life"].click()
        heads()["What can happen here"].click()
        e.open_item(b)
        self.assertTrue(heads()["Daily life"].text().startswith("▸"))
        self.assertTrue(heads()["What can happen here"].text().startswith("▾"))

    def test_a_random_world_in_one_click(self):
        e=self.editor
        old=e.trace["brief"]["seed"]
        e.dirty=False
        e.surprise()
        self.assertNotEqual(e.trace["brief"]["seed"],old)
        self.assertEqual(e.settings.read()["seed"],e.trace["brief"]["seed"])
        self.assertEqual(e.trail,[])

    def test_an_untouched_world_is_replaced_without_a_question(self):
        from unittest.mock import patch
        from desktop import QMessageBox
        e=self.editor
        with patch.object(QMessageBox,"question",return_value=QMessageBox.StandardButton.Cancel) as asked:
            seeds=[e.trace["brief"]["seed"]]
            for _ in range(2):
                e.surprise()
                seeds.append(e.trace["brief"]["seed"])
            self.assertTrue(e.dirty)
            asked.assert_not_called()
            e.world_before()
            self.assertEqual(e.trace["brief"]["seed"],seeds[1])
            e.world_before()
            self.assertEqual(e.trace["brief"]["seed"],seeds[0])
            self.assertEqual(e.before,[])
            asked.assert_not_called()
            # Writing of one's own is never thrown away without asking.
            e.writing.setPlainText("The mill has a second door.")
            e.surprise()
            asked.assert_called_once()
            self.assertEqual(e.trace["brief"]["seed"],seeds[0])
            asked.return_value=QMessageBox.StandardButton.Discard
            e.surprise()
            e.world_before()
            self.assertTrue(e.edited)
            self.assertIn("second door",e.writing.toPlainText())
            # So is a choice made in a story.
            e.surprise()
            e.settle("event.0",e.journal.choices("event.0")[0][0])
            self.assertTrue(e.edited)
