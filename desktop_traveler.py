"""The text story in a window of its own: a page of text, and under it what you can do."""
import argparse
import shutil
import sys
from pathlib import Path

from PyQt6.QtCore import QSettings,Qt,QTimer
from PyQt6.QtGui import QIcon,QKeySequence,QShortcut
from PyQt6.QtWidgets import (QApplication,QFileDialog,QHBoxLayout,QLabel,QLineEdit,QMainWindow,QPushButton,QScrollArea,
                             QSizePolicy,QVBoxLayout,QWidget)

import traveler
from traveler import Game

STYLE="""
QWidget {background:#ffffff;color:#23262b;font-size:15px}
QToolTip {background:#23262b;color:#ffffff;border:none;padding:5px}
QWidget#bar {background:#f3f4f6;border-bottom:1px solid #dcdfe4}
QPushButton {border:1px solid #cfd3da;background:#ffffff;border-radius:7px;padding:7px 12px}
QPushButton:hover {background:#eef3fc;border-color:#8fb0e6}
QPushButton:focus {border-color:#2f66c4}
QPushButton:disabled {color:#a4a9b2;background:#f7f8f9}
QPushButton#option {background:#eef3fc;border-color:#b9cdf0;padding:0}
QPushButton#option:hover {background:#dce8fb}
QPushButton#option:focus {border:2px solid #2f66c4}
QPushButton#option QLabel {background:transparent}
QLabel#quiet {color:#5d6470}
QLineEdit {background:#ffffff;border:1px solid #cfd3da;padding:8px;border-radius:6px}
QScrollArea {border:none}
QScrollBar:vertical {width:12px;background:transparent;margin:0}
QScrollBar::handle:vertical {background:#c9cdd4;border-radius:4px;min-height:40px;margin:2px}
QScrollBar::add-line,QScrollBar::sub-line {height:0;width:0}
"""
SIZES=(14,16,18,20,23,26)
FILES=("journey.json","world.json.gz","world.txt")


class Option(QPushButton):
    """One thing to do: a number, a label, and a quieter line below it."""
    def __init__(self,number,text,more,size,fn):
        super().__init__()
        self.setObjectName("option")
        self.setAccessibleName(text+(". "+more if more else ""))
        row=QHBoxLayout(self)
        row.setContentsMargins(14,10,14,10)
        row.setSpacing(12)
        self.lines=[words(str(number),size,"quiet") if number else None,words(text,size),words(more,max(13,size-3),"quiet") if more else None]
        if number:
            self.lines[0].setWordWrap(False)
            row.addWidget(self.lines[0],0,Qt.AlignmentFlag.AlignTop)
        box=QVBoxLayout()
        box.setSpacing(3)
        for w in self.lines[1:]:
            if w:
                box.addWidget(w)
        row.addLayout(box,1)
        for w in self.lines:
            if w:
                w.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
                w.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        policy=QSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Minimum)
        policy.setHeightForWidth(True)
        self.setSizePolicy(policy)
        self.clicked.connect(lambda _:fn())

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self,width):
        return self.layout().totalHeightForWidth(width)

    def sizeHint(self):
        return self.layout().totalSizeHint()

    def minimumSizeHint(self):
        return self.layout().totalMinimumSize()


def words(text,size,style=""):
    w=QLabel()
    w.setTextFormat(Qt.TextFormat.PlainText)
    w.setText(text)
    w.setObjectName(style)
    w.setStyleSheet(f"font-size:{size}px")
    w.setWordWrap(True)
    w.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
    return w


class Window(QMainWindow):
    def __init__(self,folder=None,seed=None,settings=None):
        super().__init__()
        self.folder=Path(folder or traveler.folder())
        self.settings=settings or QSettings("worldbook","traveler")
        self.size_at=min(max(int(self.settings.value("size",2)),0),len(SIZES)-1)
        self.setWindowTitle("Traveler")
        whole=QWidget()
        self.setCentralWidget(whole)
        outer=QVBoxLayout(whole)
        outer.setContentsMargins(0,0,0,0)
        outer.setSpacing(0)
        bar=QWidget()
        bar.setObjectName("bar")
        bar.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        row=QHBoxLayout(bar)
        row.setContentsMargins(12,8,12,8)
        def tool(text,tip,fn,keys=""):
            b=QPushButton(text)
            b.setToolTip(tip+(f"  ({keys})" if keys else ""))
            b.setFocusPolicy(Qt.FocusPolicy.TabFocus)
            b.clicked.connect(lambda _:fn())
            if keys:
                QShortcut(QKeySequence(keys),self,fn)
            row.addWidget(b)
            return b
        self.known=tool("What you know","What you have begun, and what you have heard",self.notes,"N")
        tool("New journey","Another world, or the same one again",self.beginning,"Ctrl+N")
        self.keep=tool("Save as text","Everything that has happened so far, to read or to keep",self.save_account,"Ctrl+S")
        row.addStretch()
        tool("A−","Smaller text",lambda:self.resize_text(-1),"Ctrl+-")
        tool("A+","Larger text",lambda:self.resize_text(1),"Ctrl++")
        QShortcut(QKeySequence("Ctrl+="),self,lambda:self.resize_text(1))
        QShortcut(QKeySequence("Escape"),self,self.escape)
        for n in range(1,10):
            QShortcut(QKeySequence(str(n)),self,lambda n=n:self.press(n-1))
        outer.addWidget(bar)
        self.scroll=QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        outer.addWidget(self.scroll,1)
        self.starting=False
        self.options=[]
        self.field=None
        self.game=(None if seed else Game.load(self.folder)) or Game(seed)
        self.draw()

    # The page

    def sheet(self):
        """An empty column for a page."""
        self.options=[]
        self.field=None
        paper=QWidget()
        row=QHBoxLayout(paper)
        row.setContentsMargins(24,30,24,40)
        column=QWidget()
        column.setMaximumWidth(SIZES[self.size_at]*40)
        row.addStretch(1)
        row.addWidget(column,100)
        row.addStretch(1)
        self.box=QVBoxLayout(column)
        self.box.setContentsMargins(0,0,0,0)
        self.box.setSpacing(SIZES[self.size_at]*3//4)
        return paper

    def option(self,text,more,fn,number=True):
        o=Option(len(self.options)+1 if number else 0,text,more,SIZES[self.size_at],fn)
        self.options.append(o)
        self.box.addWidget(o)
        return o

    def finish(self,paper):
        self.box.addStretch(1)
        self.scroll.setWidget(paper)
        self.scroll.verticalScrollBar().setValue(0)
        self.scroll.setFocus()
        self.known.setEnabled(self.game.started)
        self.keep.setEnabled(self.game.started)

    def draw(self):
        self.starting=False
        page=self.game.page
        size=SIZES[self.size_at]
        paper=self.sheet()
        if page["where"]:
            self.box.addWidget(words(page["where"],max(13,size-3),"quiet"))
        title=words(page["title"],size+8)
        title.setStyleSheet(f"font-size:{size+8}px;font-weight:bold")
        self.box.addWidget(title)
        for t in page["text"]:
            self.box.addWidget(words(t,size))
        self.box.addSpacing(size//2)
        for n,(label,more,_) in enumerate(page["choices"]):
            self.option(label,more,lambda n=n:self.choose(n))
        self.finish(paper)

    def press(self,n):
        if n<len(self.options):
            self.options[n].click()

    def choose(self,n):
        if self.game.page["choices"][n][2][0]=="new":
            return self.beginning()
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        try:
            self.game.choose(n)
            self.game.save(self.folder)
        finally:
            QApplication.restoreOverrideCursor()
        # The button that was clicked must not go before its click has ended.
        QTimer.singleShot(0,self.draw)

    def notes(self):
        if self.starting or not self.game.started:
            return
        if self.game.s["under"]:
            return self.choose(0)
        self.game.notes()
        self.draw()

    def escape(self):
        if self.starting or self.game.s["under"]:
            if not self.starting:
                self.game.choose(0)
            self.draw()

    def resize_text(self,step):
        self.size_at=min(max(self.size_at+step,0),len(SIZES)-1)
        self.settings.setValue("size",self.size_at)
        self.beginning() if self.starting else self.draw()

    # Another journey

    @property
    def before(self):
        return self.folder/"before"

    def beginning(self):
        self.starting=True
        size=SIZES[self.size_at]
        paper=self.sheet()
        title=words("Another journey",size+8)
        title.setStyleSheet(f"font-size:{size+8}px;font-weight:bold")
        self.box.addWidget(title)
        self.box.addWidget(words("Every journey is set in a new world. If somebody has given you the word for theirs, you can write it here and walk the same roads.",size))
        self.field=QLineEdit()
        self.field.setPlaceholderText("Leave this empty for a world nobody has seen")
        self.field.setStyleSheet(f"font-size:{size}px")
        self.field.returnPressed.connect(lambda:self.begin(self.field.text()))
        self.box.addWidget(self.field)
        self.option("Set out","",lambda:self.begin(self.field.text()),False)
        if self.game.started:
            self.option("Go on with this journey","The word for this world is "+self.game.code,self.draw,False)
        if (self.before/"journey.json").exists():
            self.option("Go back to the journey before this one","The two change places, so nothing is lost.",self.swap,False)
        self.finish(paper)
        self.field.setFocus()

    def begin(self,seed=""):
        """The journey that is left is kept until the next one is left."""
        if self.game.started:
            self.game.save(self.folder)
            self.before.mkdir(exist_ok=True)
            for f in FILES:
                shutil.copy2(self.folder/f,self.before/f)
        self.game=Game(seed)
        QTimer.singleShot(0,self.draw)

    def swap(self):
        game=Game.load(self.before)
        if game:
            old=self.game
            game.save(self.folder)
            self.game=game
            if old.started:
                old.save(self.before)
        QTimer.singleShot(0,self.draw)

    def save_account(self):
        if not self.game.started:
            return
        path,_=QFileDialog.getSaveFileName(self,"Save as text",str(Path.home()/"A journey.txt"),"Text (*.txt)")
        if path:
            Path(path).write_text(self.game.account(),encoding="utf8")

    def closeEvent(self,event):
        if self.game.started:
            self.game.save(self.folder)
        event.accept()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--seed",help="a word that always gives the same world")
    args=parser.parse_args()
    app=QApplication([sys.argv[0]])
    app.setApplicationName("Traveler")
    app.setDesktopFileName("worldbook-traveler")
    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)
    icon=Path(__file__).with_name("traveler.svg")
    if icon.exists():
        app.setWindowIcon(QIcon(str(icon)))
    window=Window(seed=args.seed)
    window.resize(900,860)
    window.show()
    return app.exec()


if __name__=="__main__":
    raise SystemExit(main())
