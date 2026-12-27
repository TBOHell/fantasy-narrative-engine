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
