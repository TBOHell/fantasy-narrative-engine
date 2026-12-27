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
