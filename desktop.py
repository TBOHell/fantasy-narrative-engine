"""Worldbook desktop editor. Direct SQLite access through the shared engine."""
import argparse
import json
import secrets
import sys
import textwrap
from pathlib import Path
from random import SystemRandom

from PyQt6.QtCore import Qt, QTimer, QSize, QStandardPaths, QRectF
from PyQt6.QtGui import QKeySequence, QColor, QImage, QPainter, QIcon, QAction
from PyQt6.QtNetwork import QLocalSocket, QLocalServer
from PyQt6.QtWidgets import (
    QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,
    QSplitter,QTabWidget,QScrollArea,QLineEdit,QPlainTextEdit,QComboBox,QCheckBox,QToolBar,
    QFileDialog,QMessageBox,QInputDialog,QTreeWidget,QTreeWidgetItem,QToolButton,QMenu,QDialog,QButtonGroup
)

import atlas,chronicle,connections,direction,discoveries,districts,echoes,environments,events,gazetteer,genres,geography,journal,livelihoods,lore,meetings,patterns,roots,stories,terrain,themes,ties,voices,world
import outcomes
import desktop_book
from desktop_map import Map
from graph_view import NAMES,graph_text
from semantics import payload
from studio import Studio

STYLE="""
QWidget {background:#ffffff;color:#23262b;font-size:15px}
QToolTip {background:#23262b;color:#ffffff;border:none;padding:5px}
QMainWindow,QToolBar,QStatusBar,QStatusBar QLabel {background:#f3f4f6}
QStatusBar {color:#5d6470}
QToolBar {padding:8px 10px;spacing:6px;border:none;border-bottom:1px solid #dcdfe4}
QToolBar QLabel,QToolBar QWidget#gap {background:transparent}
QPushButton,QToolButton {border:1px solid #cfd3da;background:#ffffff;border-radius:7px;padding:8px 13px}
QPushButton:hover,QToolButton:hover {background:#eef3fc;border-color:#8fb0e6}
QPushButton:focus,QToolButton:focus {border-color:#2f66c4}
QPushButton:disabled,QToolButton:disabled {color:#a4a9b2;background:#f7f8f9}
QPushButton#primary,QToolButton#primary {background:#2f66c4;border-color:#2f66c4;color:#ffffff;font-weight:bold}
QPushButton#primary:hover,QToolButton#primary:hover {background:#2556a9}
QToolButton::menu-indicator {image:none}
QPushButton#tab {border:none;border-radius:0;border-bottom:3px solid transparent;padding:10px 12px;color:#5d6470}
QPushButton#tab:hover {background:#f3f4f6}
QPushButton#tab:checked {border-bottom:3px solid #2f66c4;color:#2556a9}
QPushButton#tab:disabled {background:transparent;color:#b9bdc5}
QPushButton#fold {text-align:left;border:none;border-top:1px solid #e4e6ea;border-radius:0;padding:12px 2px;font-weight:bold}
QPushButton#fold:hover {background:#f3f4f6}
QPushButton#go {text-align:left;border:none;color:#2556a9;padding:5px 2px}
QPushButton#go:hover {text-decoration:underline;background:#eef3fc}
QPushButton#choice {text-align:left;background:#eef3fc;border-color:#b9cdf0;padding:10px 13px}
QPushButton#choice:hover {background:#dce8fb}
QLineEdit,QPlainTextEdit,QComboBox {background:#ffffff;border:1px solid #cfd3da;padding:7px;border-radius:6px}
QLineEdit:focus,QPlainTextEdit:focus,QComboBox:focus {border-color:#2f66c4}
QComboBox::drop-down {border:none;width:26px}
QComboBox QAbstractItemView {border:1px solid #cfd3da;selection-background-color:#dce8fb;selection-color:#23262b;outline:none}
QTreeWidget {border:none;outline:none}
QTreeWidget::item {padding:6px 2px}
QTreeWidget::item:hover {background:#f3f4f6}
QTreeWidget::item:selected {background:#dce8fb;color:#23262b}
QScrollArea,QTabWidget::pane,QGraphicsView {border:none}
QScrollBar:vertical {width:12px;background:transparent;margin:0}
QScrollBar::handle:vertical {background:#c9cdd4;border-radius:4px;min-height:40px;margin:2px}
QScrollBar::add-line,QScrollBar::sub-line {height:0;width:0}
QLabel#heading {font-size:23px;font-weight:bold}
QLabel#caption {font-weight:bold;color:#5d6470;font-size:13px}
QLabel#quiet {color:#5d6470}
QSplitter::handle {background:#dcdfe4}
QMenu {border:1px solid #cfd3da;padding:5px}
QMenu::item {padding:8px 26px 8px 14px;border-radius:5px}
QMenu::item:selected {background:#eef3fc}
QCheckBox {spacing:8px}
"""

# What someone usually wants to decide about a new world. The rest is folded away.
BASICS=("title","people","genre","fantasy","voice","scale","landscape","ways","way")
GROUPS=[("Land and travel",("formation","sea","layout","diversity","boundary")),
        ("How much there is",("population","density","discoveries","events","sagas","ties","echoes","motifs")),
        ("Mood and themes",("theme","era","fall","tone","mode","pace"))]


def column():
    w=QWidget()
    box=QVBoxLayout(w)
    box.setContentsMargins(12,10,12,10)
    box.setSpacing(9)
    return w,box


def scroll(w):
    area=QScrollArea()
    area.setWidgetResizable(True)
    area.setWidget(w)
    return area


class Choice(QComboBox):
    """A drop-down list with a plain arrow."""
    def paintEvent(self,event):
        super().paintEvent(event)
        p=QPainter(self)
        p.setPen(QColor("#5d6470"))
        p.drawText(self.rect().adjusted(0,0,-10,0),Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter,"▾")
        p.end()


def button(name,fn,style=""):
    b=QPushButton(name)
    b.setObjectName(style)
    b.clicked.connect(lambda _:fn())
    return b


def label(text,style=""):
    w=QLabel()
    w.setTextFormat(Qt.TextFormat.PlainText)
    w.setText(text)
    w.setObjectName(style)
    w.setWordWrap(True)
    w.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
    return w


def folding(box,title,shown=False,changed=lambda state:None):
    """A heading that opens and closes what is under it. Returns the layout to fill."""
    inside=QWidget()
    layout=QVBoxLayout(inside)
    layout.setContentsMargins(2,0,0,10)
    layout.setSpacing(9)
    head=QPushButton(("▾  " if shown else "▸  ")+title)
    head.setObjectName("fold")
    def turn():
        state=inside.isHidden()
        inside.setVisible(state)
        head.setText(("▾  " if state else "▸  ")+title)
        changed(state)
    head.clicked.connect(turn)
    box.addWidget(head)
    box.addWidget(inside)
    inside.setVisible(shown)
    return layout


class Settings(QWidget):
    def __init__(self,generate,close):
        super().__init__()
        self.fields={}
        self.checks={}
        layout=QVBoxLayout(self)
        layout.setContentsMargins(6,10,6,10)
        row=QHBoxLayout()
        row.setContentsMargins(12,0,6,0)
        row.addWidget(label("New world","heading"),1)
        row.addWidget(button("✕",close))
        layout.addLayout(row)
        content,page=column()
        layout.addWidget(scroll(content))
        known={"title":("Name",None),"people":("Who lives there",None),"seed":("Seed",None),
               "mode":("Style",{x:x.title() for x in world.MODES})}
        for key,title,values in [
            ("formation","Shape of the land",{"auto":"Match layout",**terrain.FORMS}),
            ("sea","Sea level",terrain.SEA),("layout","Roads",geography.LAYOUTS),
            ("scale","Size",atlas.SCALES),("population","People in each place",gazetteer.COUNT),
            ("density","Small places around each town",districts.DENSITY),
            ("discoveries","Places in the wild",discoveries.DENSITY),
            ("ties","Ties between people",ties.DENSITY),
            ("echoes","Links between small places",echoes.DENSITY),
            ("events","Events",events.DENSITY),
            ("sagas","Long stories",journal.DENSITY),
            ("pace","How long stories affect each other",journal.PACE),
            ("motifs","Themes and story turns",patterns.DENSITY),
            ("genre","Kind of story",genres.CHOICES),
            ("theme","Main theme",patterns.CHOICES),
            ("voice","Who tells the stories",voices.CHOICES),
            ("diversity","How much the land varies",environments.MODES),
            ("landscape","Main environment",{"open":"Surprise me",**{k:v[0] for k,v in environments.BIOMES.items()}}),
            ("ways","How people survive in harsh lands",livelihoods.MODES),
            ("way","One way that has to be there",livelihoods.named(environments.BIOMES)),
            ("boundary","What divides the regions",environments.CAUSES)]:
            known[key]=(title,values)
        known.update(themes.CONTROLS)
        known["fantasy"]=("How much magic",known["fantasy"][1])
        self.box=page
        for key in BASICS:
            self.add(key,*known[key])
        for title,keys in GROUPS:
            self.box=folding(page,title)
            for key in keys:
                self.add(key,*known[key])
            if "tone" in keys:
                self.tick("godless","No gods in this world")
                for k,(name,_) in direction.THREADS.items():
                    self.tick("thread_"+k,name)
        self.box=folding(page,"Only these environments")
        self.box.addWidget(label("Leave all empty to allow every one.","quiet"))
        for key,value in environments.BIOMES.items():
            self.tick("biome_"+key,value[0])
        self.box=folding(page,"Society")
        for k,(title,opts) in direction.AXES.items():
            if k not in ("era","landscape"):
                self.add(k,title,{"open":"Leave open",**{v:o[0] for v,o in opts.items()}})
        self.box=folding(page,"Fix a detail")
        self.add("seed",*known["seed"])
        for k,values in world.OPTIONS.items():
            self.add("pick_"+k,NAMES[k],{"":"Surprise me",**{s:s for s in values}})
        self.box=folding(page,"Your own notes")
        self.notes=QPlainTextEdit()
        self.notes.setMinimumHeight(110)
        self.box.addWidget(self.notes)
        page.addStretch()
        layout.addWidget(button("⚄  Shuffle these settings",self.shuffle))
        layout.addWidget(button("Make this world",generate,"primary"))

    def add(self,key,title,choices=None):
        self.box.addWidget(label(title))
        row=QHBoxLayout()
        if choices:
            widget=Choice()
            widget.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
            widget.setMinimumContentsLength(8)
            for value,name in choices.items():
                widget.addItem(name,value)
        else:
            widget=QLineEdit()
            widget.setMaxLength(80)
        widget.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.fields[key]=widget
        row.addWidget(widget,1)
        b=button("⚄",lambda:self.roll(key))
        b.setToolTip("Pick another at random")
        b.setFixedWidth(42)
        row.addWidget(b)
        self.box.addLayout(row)

    def tick(self,key,title):
        c=QCheckBox(title)
        self.checks[key]=c
        self.box.addWidget(c)

    def roll(self,key):
        rng=SystemRandom()
        w=self.fields[key]
        if isinstance(w,QComboBox):
            w.setCurrentIndex(rng.choice([i for i in range(w.count()) if i!=w.currentIndex() and w.itemData(i)]))
        elif key=="seed":
            w.setText(secrets.token_hex(4))
        elif key=="title":
            w.setText("The "+rng.choice(["Amber","Far","Sunken","Wandering","Silver","Velvet"])+" "+rng.choice(["Coast","Gates","Vales","Spires","Sea","Marches"]))
        else:
            w.setText("The "+rng.choice(["bell","tide","reed","glass","mist","stone"])+" "+rng.choice(["keepers","weavers","hunters","pilots","singers"]))

    def shuffle(self):
        rng=SystemRandom()
        for k in self.fields:
            if not k.startswith("pick_"):
                self.roll(k)
        for k,w in self.checks.items():
            w.setChecked(rng.random()<(.18 if k.startswith("thread_") else .4))

    def read(self):
        d={k:w.currentData() if isinstance(w,QComboBox) else w.text().strip() for k,w in self.fields.items()}
        d.update({k:True for k,w in self.checks.items() if w.isChecked()})
        d["notes"]=self.notes.toPlainText()
        return world.create_brief(d["seed"],d["mode"],d["title"],d["people"],d.get("godless",False),
            controls=direction.preferences(d,world.OPTIONS),**{k:d[k] for k in themes.CONTROLS})

    def load(self,b):
        data=b.get("direction",{})
        d=dict(formation="random",density="dense",layout="auto",scale="region",diversity="regional",discoveries="normal",ties="normal",echoes="each",events="five",sagas="normal",pace="still",motifs="normal",theme="open")
        d.update({**b,**data,**b.get("themes",{}),**{"pick_"+k:v for k,v in data.get("picks",{}).items()}})
        for k,w in self.fields.items():
            if isinstance(w,QComboBox):
                w.setCurrentIndex(max(0,w.findData(d.get(k,"open"))))
            else:
                w.setText(d[k])
        for k,c in self.checks.items():
            c.setChecked(k=="godless" and b["godless"] or
                k.startswith("biome_") and k[6:] in data.get("biomes",[]) or
                k.startswith("thread_") and k[7:] in data.get("threads",[]))
        self.notes.setPlainText(data.get("notes",""))


class Editor(QMainWindow):
    def __init__(self,path):
        super().__init__()
        self.engine=Studio(path)
        self.dirty=False
        # True once there is writing or a story choice of one's own that is not saved.
        self.edited=False
        self.before=[]
        self.current=None
        self.meta={}
        self.doc=None
        self.book=self.journal=None
        self.shown_event=self.shown_saga=None
        self.trail=[]
        self.opened={"Opening scene and people","Daily life","The world around it","How the story runs"}
        self.resize(1550,940)
        self.setMinimumSize(940,640)
        self.build_top()
        split=QSplitter()
        self.setCentralWidget(split)
        self.settings=Settings(lambda:self.run(self.generate),lambda:self.settings.hide())
        self.settings.setMinimumWidth(310)
        self.settings.hide()
        split.addWidget(self.settings)
        split.addWidget(self.build_map())
        split.addWidget(self.build_reader())
        split.setSizes([330,1010,540])
        split.setStretchFactor(1,1)
        self.statusBar().showMessage("Preparing the atlas…")
        self.settings.load(world.create_brief("reed","woven","The Hollow Sea","The coast dwellers",controls={"formation":"mainland","density":"dense","scale":"region","population":"three"}))
        self.generate()
        self.dirty=False
        self.setWindowModified(False)
        QTimer.singleShot(150,self.canvas.fit)

    def build_top(self):
        top=QToolBar()
        top.setMovable(False)
        top.setContextMenuPolicy(Qt.ContextMenuPolicy.PreventContextMenu)
        self.addToolBar(top)
        self.actions={}
        def tool(title,tip,fn,shortcut="",style=""):
            b=QToolButton()
            b.setText(title)
            b.setToolTip(tip+(f"  ({shortcut})" if shortcut else ""))
            b.setObjectName(style)
            b.clicked.connect(lambda _:self.run(fn))
            if shortcut:
                b.setShortcut(QKeySequence(shortcut))
            top.addWidget(b)
            return b
        tool("New world…","Choose what the next world is like",lambda:self.settings.setVisible(self.settings.isHidden()),"Ctrl+N","primary")
        tool("⚄  Surprise me","Make a completely random world",self.surprise,"Ctrl+Shift+N")
        tool("Open…","Open a saved world",self.open_world,"Ctrl+O")
        tool("Save","Save this world and your writing",self.save,"Ctrl+S")
        gap=QWidget()
        gap.setObjectName("gap")
        gap.setSizePolicy(gap.sizePolicy().Policy.Expanding,gap.sizePolicy().Policy.Preferred)
        top.addWidget(gap)
        tool("Compile all","Put every story, place and map into one document",self.compile_all,"Ctrl+Shift+E")
        more=tool("More  ▾","Other things to do",lambda:None)
        more.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        menu=QMenu(more)
        for title,shortcut,fn in [("Back to the world before","Ctrl+B",self.world_before),("New terrain, same stories","Ctrl+R",lambda:self.reroll("terrain")),
            ("Change one detail…","",self.pick_reroll),("Read everything as text","Ctrl+T",self.read_all),
            ("Export map, text or data…","Ctrl+E",self.export),
            ("Full screen","F11",lambda:self.showNormal() if self.isFullScreen() else self.showFullScreen())]:
            a=menu.addAction(title)
            self.actions[title]=a
            if shortcut:
                a.setShortcut(QKeySequence(shortcut))
                self.addAction(a)
            a.triggered.connect(lambda checked=False,f=fn:self.run(f))
        more.setMenu(menu)

    def build_map(self):
        center,box=column()
        self.canvas=Map()
        self.heading=label("","heading")
        box.addWidget(self.heading)
        row=QHBoxLayout()
        self.options=QWidget()
        self.options.hide()
        shown=button("Map options",lambda:self.options.setVisible(self.options.isHidden()))
        row.addWidget(shown)
        row.addStretch()
        for title,tip,fn in [("−","Zoom out",lambda:self.canvas.zoom(.8)),("＋","Zoom in",lambda:self.canvas.zoom(1.25)),("Whole map","Show all of it",self.canvas.fit)]:
            b=button(title,fn)
            b.setToolTip(tip)
            row.addWidget(b)
        self.premise=label("","quiet")
        box.addWidget(self.premise)
        inside=QVBoxLayout(self.options)
        inside.setContentsMargins(0,0,0,0)
        rows=[QHBoxLayout(),QHBoxLayout()]
        for n,(k,name) in enumerate([("stories","Stories"),("sites","Towns"),("districts","Small places"),("wild","Wild places"),("stops","Road stops"),
                      ("roads","Roads"),("biomes","Environment colors"),("contours","Height lines"),("ties","All ties between people")]):
            c=QCheckBox(name)
            c.setChecked(k!="ties")
            c.toggled.connect(lambda state,key=k:self.layer(key,state))
            rows[n>4].addWidget(c)
        self.filter=Choice()
        self.filter.currentIndexChanged.connect(self.redraw)
        for r in rows:
            r.setSpacing(18)
            r.addStretch()
            inside.addLayout(r)
        inside.addWidget(self.filter)
        self.key=label("")
        self.key.setTextFormat(Qt.TextFormat.RichText)
        inside.addWidget(self.key)
        self.canvas.selected.connect(self.visit)
        self.canvas.reading.connect(lambda s:self.altitude.setText(s))
        box.addWidget(self.canvas,1)
        box.addWidget(self.options)
        box.addLayout(row)
        row=QHBoxLayout()
        self.legend=label("","quiet")
        self.altitude=QLabel("")
        self.altitude.setObjectName("quiet")
        row.addWidget(self.legend,1)
        row.addWidget(self.altitude)
        box.addLayout(row)
        return center

    def build_reader(self):
        """The right side: a list of everything, the page being read, long stories, and writing."""
        side=QWidget()
        side.setMinimumWidth(400)
        outer=QVBoxLayout(side)
        outer.setContentsMargins(0,4,0,0)
        outer.setSpacing(0)
        row=QHBoxLayout()
        row.setContentsMargins(8,0,8,0)
        row.setSpacing(2)
        self.back=button("←",self.go_back)
        self.back.setToolTip("Back to the page before  (Alt+Left)")
        self.back.setShortcut(QKeySequence("Alt+Left"))
        row.addWidget(self.back)
        row.addSpacing(6)
        self.tabs={}
        group=QButtonGroup(self)
        for name,index in (("Contents",2),("Read",0),("Long stories",4),("Write",1)):
            b=button(name,lambda i=index:self.turn_to(i),"tab")
            b.setCheckable(True)
            group.addButton(b)
            self.tabs[index]=b
            row.addWidget(b)
        row.addStretch()
        outer.addLayout(row)
        self.right=QTabWidget()
        self.right.tabBar().hide()
        self.right.currentChanged.connect(lambda i:self.tabs[0 if i==3 else i].setChecked(True))
        outer.addWidget(self.right,1)
        def reading():
            page=QWidget()
            box=QVBoxLayout(page)
            box.setContentsMargins(20,14,20,20)
            box.setSpacing(10)
            return page,box,scroll(page)
        self.page,self.info,self.page_scroll=reading()
        self.right.addTab(self.page_scroll,"Read")
        notes,n=column()
        n.setContentsMargins(20,14,20,14)
        self.note_title=label("","heading")
        n.addWidget(self.note_title)
        n.addWidget(label("Your characters","caption"))
        self.cast=QPlainTextEdit()
        self.cast.setMaximumHeight(138)
        n.addWidget(self.cast)
        n.addWidget(label("Your story and notes","caption"))
        self.writing=QPlainTextEdit()
        n.addWidget(self.writing,1)
        self.cast.textChanged.connect(self.modified)
        self.writing.textChanged.connect(self.modified)
        n.addWidget(button("Save",lambda:self.run(self.save),"primary"))
        self.right.addTab(notes,"Write")
        panel,p=column()
        self.search=QLineEdit()
        self.search.setPlaceholderText("Find a place, person, story or event…")
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.find)
        p.addWidget(self.search)
        self.tree=QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setIndentation(16)
        self.tree.itemClicked.connect(self.pick)
        self.tree.itemActivated.connect(self.pick)
        p.addWidget(self.tree,1)
        p.addWidget(button("⚄  Show me any event",lambda:self.open_item(SystemRandom().choice(list(self.book.events))) if self.book else None))
        self.right.addTab(panel,"Contents")
        find=QAction(self)
        find.setShortcut(QKeySequence("Ctrl+F"))
        find.triggered.connect(lambda:(self.turn_to(2),self.search.setFocus(),self.search.selectAll()))
        self.addAction(find)
        self.event_page,self.event_info,self.event_scroll=reading()
        self.right.addTab(self.event_scroll,"Event")
        self.saga_page,self.saga_info,self.saga_scroll=reading()
        self.right.addTab(self.saga_scroll,"Long stories")
        # Everything as one text, for reading in one go, search and export.
        self.overview=QPlainTextEdit()
        self.overview.setReadOnly(True)
        self.reader=QDialog(self)
        self.reader.setWindowTitle("The whole world as text")
        self.reader.resize(860,760)
        QVBoxLayout(self.reader).addWidget(self.overview)
        return side

    def read_all(self):
        self.reader.show()
        self.reader.raise_()

    def surprise(self):
        if self.confirm():
            before=self.settings.read()
            self.settings.shuffle()
            try:
                self.set_world(*self.engine.preview(self.settings.read()),saved=False)
            except Exception:
                self.settings.load(before)
                raise

    def turn_to(self,index):
        self.right.setCurrentIndex(index)

    # Going from page to page

    def here(self):
        """What is being read: a place or story, an event, or a long story."""
        return {3:self.shown_event,4:self.shown_saga}.get(self.right.currentIndex(),self.current)

    def remember(self,key):
        now=self.here()
        if now is not None and now!=key and (not self.trail or self.trail[-1]!=now):
            self.trail.append(now)
        self.back.setEnabled(bool(self.trail))

    def visit(self,key):
        """Open a page because somebody asked for it, so that Back can return."""
        self.remember(key)
        self.select(key)
        self.right.setCurrentIndex(0)

    def go_back(self):
        while self.trail:
            key=self.trail.pop()
            if key=="" or key in self.pages or self.book and key in self.book.events or self.journal and (key in self.journal.sagas or key in self.journal.grown):
                self.show_item(key)
                break
        self.back.setEnabled(bool(self.trail))

    def list_contents(self):
        """Everything in the world, in the order in which it is worth reading."""
        self.tree.clear()
        numbers={k:f"{i}.  " for i,k in enumerate(self.sites,1)}
        def group(title,shown=False):
            g=QTreeWidgetItem(self.tree,[title])
            font=g.font(0)
            font.setBold(True)
            g.setFont(0,font)
            g.setExpanded(shown)
            return g
        def entry(parent,key,name,also=""):
            item=QTreeWidgetItem(parent,[name])
            item.setData(0,Qt.ItemDataRole.UserRole,key)
            item.setData(0,Qt.ItemDataRole.UserRole+1,(name+" "+also).lower())
            return item
        def place(parent,k,name):
            item=entry(parent,k,name," ".join(self.pages[k].get("characters",[])))
            for p in self.local.get(k,[]):
                entry(item,p["id"],self.rows[p["id"]]["label"]+("   · small story" if p.get("aside") else ""))
        if self.tales:
            g=group("Stories of the land",True)
            for tale in self.tales:
                entry(g,tale["id"],("★  " if tale["main"] else "")+self.rows[tale["id"]]["label"],tale["text"])
        if self.sites:
            g=group("Towns and other main places",True)
            for k in self.sites:
                place(g,k,numbers[k]+self.rows[k]["label"])
        for title,rows in (("Wild places",self.meta.get("wild",[])),("Road stops",self.meta.get("stops",[]))):
            if rows:
                g=group(title)
                for p in rows:
                    place(g,p["id"],self.rows[p["id"]]["label"])
        if self.journal:
            g=group("Long stories")
            for k in [*self.journal.sagas,*self.journal.grown]:
                entry(g,k,self.journal.title(k))
        if self.book:
            g=group("Events")
            for k in self.book.events:
                entry(g,k,self.book.title(k)," ".join(text for _,text in self.book.tell(k)["steps"]))
        self.find(self.search.text())

    def find(self,text):
        words=text.lower().split()
        def sift(item):
            said=item.data(0,Qt.ItemDataRole.UserRole+1) or ""
            fits=bool(said) and all(w in said for w in words)
            below=[sift(item.child(i)) for i in range(item.childCount())]
            item.setHidden(bool(words) and not fits and not any(below))
            if words and any(below):
                item.setExpanded(True)
            return fits or any(below)
        for i in range(self.tree.topLevelItemCount()):
            top=self.tree.topLevelItem(i)
            sift(top)
            if not words:
                top.setExpanded(i<2)
                for n in range(top.childCount()):
                    top.child(n).setExpanded(False)

    def pick(self,item,column=0):
        key=item.data(0,Qt.ItemDataRole.UserRole)
        if key:
            self.open_item(key)
        else:
            item.setExpanded(not item.isExpanded())

    def run(self,fn):
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        try:
            return fn()
        except Exception as exc:
            QMessageBox.warning(self,"Worldbook",str(exc))
            return False
        finally:
            QApplication.restoreOverrideCursor()

    def modified(self):
        self.dirty=self.edited=True
        self.setWindowModified(True)

    def confirm(self,closing=False):
        """Ask before work is lost. A world nobody has touched can be replaced without a question."""
        if not (self.dirty if closing else self.edited):
            return True
        ask=QMessageBox.StandardButton
        answer=QMessageBox.question(self,"Worldbook","Save this world and your writing first?",ask.Save|ask.Discard|ask.Cancel)
        return answer==ask.Discard or (answer==ask.Save and self.run(self.save))

    def generate(self):
        if self.confirm():
            self.set_world(*self.engine.preview(self.settings.read()),saved=False)

    def open_world(self):
        projects=self.engine.db.projects()
        if not projects:
            QMessageBox.information(self,"Worldbook","No saved worlds yet.")
            return
        names=[label+" · "+pid[:8] for pid,label in projects]
        choice,ok=QInputDialog.getItem(self,"Saved worlds","World",names,0,False)
        if ok and self.confirm():
            self.set_world(*self.engine.action(dict(token=self.engine.token,action="open",
                           project=projects[names.index(choice)][0])),saved=True)

    def flush(self):
        if not self.current:
            return
        page=self.pages[self.current].get("page")
        if page:
            gazetteer.edit(self.doc,self.trace,{page+".cast":self.cast.toPlainText(),page+".prose":self.writing.toPlainText()})

    def act(self,action):
        self.flush()
        return self.engine.action(dict(token=self.engine.token,action=action,draft=self.engine.stage(self.doc,self.trace)))

    def save(self):
        self.flush()
        if self.doc["revision"]!="preview" and self.doc==self.engine.db.export(self.doc["project"],self.doc["revision"]):
            self.setWindowModified(False)
            self.dirty=self.edited=False
            return True
        self.set_world(*self.act("save"),saved=True,keep=True)
        return True

    def pick_reroll(self):
        b=self.trace["brief"]
        slots=[k for k in b["turns"] if k not in b.get("locked",[])]
        if b.get("connections"):
            slots.append("market")
        if b.get("chronicle"):
            slots.extend(["history","charter"])
        names=[NAMES[k] for k in slots]
        choice,ok=QInputDialog.getItem(self,"Reroll","Choose a detail",names,0,False)
        if ok:
            self.reroll(slots[names.index(choice)])

    def reroll(self,action):
        self.set_world(*self.act(action),saved=False,keep=True)
        self.edited|=action.startswith("play:")
        if action=="terrain":
            self.canvas.fit()

    def world_before(self):
        """Back to the world that was on the screen before this one."""
        if self.before:
            earlier=self.before[:-1]
            doc,trace,dirty,edited=self.before[-1]
            if self.confirm():
                self.set_world(doc,trace,saved=not dirty)
                self.edited=edited
                self.before=earlier
                self.actions["Back to the world before"].setEnabled(bool(earlier))

    def set_world(self,doc,trace,saved,keep=False):
        old=self.current if keep else None
        if self.doc and not keep:
            self.flush()
            self.before=[*self.before,(self.doc,self.trace,self.dirty,self.edited)][-20:]
        self.actions["Back to the world before"].setEnabled(bool(self.before))
        if not keep:
            self.trail=[]
            self.shown_event=None
        self.shown_saga=self.shown_saga if keep else None
        self.back.setEnabled(bool(self.trail))
        self.current=None
        self.doc,self.trace=doc,trace
        self.rows={r["record_id"]:r for r in doc["record_snapshot"]}
        self.meta=(trace.get("graph") or {}).get("atlas") or {}
        self.actions["New terrain, same stories"].setEnabled(bool(self.meta.get("topography")))
        b=trace["brief"]
        if not keep:
            self.settings.load(b)
        self.heading.setText(b["title"])
        self.setWindowTitle(b["title"]+"[*] — Worldbook")
        self.dirty=not saved
        if saved or not keep:
            self.edited=False
        self.setWindowModified(not saved)
        self.sites,self.groups=atlas.resolve(doc,self.meta) if self.meta else ({},{})
        self.local={k:[] for k in [*self.sites,*(p["id"] for p in self.meta.get("wild",[]))]}
        for p in self.meta.get("districts",[])+self.meta.get("nooks",[]):
            self.local[p["parent"]].append(p)
        # Each major place is followed by its own sites, in lists and exports.
        self.web=ties.Web(doc,self.meta) if self.meta.get("web") else None
        self.book=events.Book(self.rows,self.meta,self.web) if self.meta.get("events") else None
        self.scenes=meetings.Book(self.rows,self.meta)
        self.tales=stories.overview(doc,self.meta,self.web) if self.web else []
        self.journal=journal.Journal(doc,self.meta,self.web,self.book,self.tales) if self.meta.get("sagas") else None
        if self.journal and self.web:   # people as they stand now, after what has happened
            self.web=self.journal.web
            self.book=self.journal.book if self.book else None
        self.premise.setVisible(bool(self.tales))
        self.key.setVisible(bool(self.web))
        self.key.setText("Lines:  "+"  ".join(f'<span style="color:{color}">━</span> {name}' for color,name in self.web.legend())+"  ┄ clue or link" if self.web else "")
        self.premise.setText(self.tales[0]["title"]+": "+self.tales[0]["short"]+"." if self.tales else "")
        # The stories come first: they explain why the rest of the map matters.
        self.pages={t["id"]:t for t in self.tales}
        for k,site in self.sites.items():
            self.pages[k]=site
            self.pages.update({p["id"]:p for p in self.local[k]})
        for p in self.meta.get("stops",[])+self.meta.get("wild",[]):
            self.pages[p["id"]]=p
            self.pages.update({n["id"]:n for n in self.local.get(p["id"],[])})
        actor=self.filter.currentData() if keep else None
        self.filter.blockSignals(True)
        self.filter.clear()
        self.filter.addItem("Show the places of every group",None)
        for k,name in self.groups.items():
            self.filter.addItem(name,k)
        self.filter.setCurrentIndex(max(0,self.filter.findData(actor)))
        self.filter.blockSignals(False)
        self.right.setTabEnabled(3,bool(self.book))
        self.clear(self.event_info)
        self.right.setTabEnabled(4,bool(self.journal))
        self.tabs[4].setEnabled(bool(self.journal))
        if self.journal:
            self.list_sagas()
        self.list_contents()
        self.redraw()
        previous_tab=self.right.currentIndex()
        self.right.setTabEnabled(0,bool(self.pages))
        self.right.setTabEnabled(1,False)
        self.tabs[1].setEnabled(False)
        if self.pages:
            self.select(old if old in self.pages else next(iter(self.pages)))
            if keep and previous_tab!=3 and self.right.isTabEnabled(previous_tab):
                self.right.setCurrentIndex(previous_tab)
        else:
            self.right.setCurrentIndex(2)
        lines=[b["title"],"Seed  "+b["seed"],*stories.outline(self.tales)]
        if self.web:
            lines.append("WHO IS TIED TO WHOM")
            lines.extend(self.web.sentence(e) for e in self.web.edges)
            lines.append("CLUES")
            lines.extend(c[2] for c in self.web.clues)
        if self.journal and self.journal.deeds:
            lines.extend(["WHAT HAS HAPPENED",*self.journal.told()])
        small=districts.small_stories(self.rows,self.meta)
        if small:
            lines.extend(["SMALL STORIES",*small])
        lines.extend(themes.render(doc).values())
        lines.extend(name+"  ·  "+text for name,text in direction.display(doc,b))
        lines.extend(world.project(doc).values())
        lines.extend(connections.connections(doc).values())
        lines.extend(graph_text(doc))
        self.overview.setPlainText("\n\n".join(lines))
        self.legend.setText("  ·  ".join(dict.fromkeys(environments.BIOMES[p["biome"]][0] for p in self.meta.get("sites",[]) if "biome" in p)))
        top=self.meta.get("topography")
        self.altitude.setText(f'Highest point {top["peak"]:,} m' if top else "")
        label_state="Saved" if saved else "Not saved yet"
        self.statusBar().showMessage(f'  {label_state}   ·   Click a place to read about it. Scroll to zoom, drag to move the map.')
        if not keep:
            self.canvas.fit()

    def layer(self,key,state):
        if key in self.canvas.layers:
            self.canvas.layers[key]=state
        else:
            setattr(self.canvas,key,state)
        self.redraw()

    def redraw(self,*args):
        k=self.filter.currentData()
        allowed={s for s,p in self.sites.items() if any(g["owner"]==k for g in p["goals"])} if k else None
        if k:
            allowed|={p["id"] for p in self.meta.get("districts",[]) if p["owner"]==k}
        self.canvas.draw(self.meta,self.rows,allowed,self.web,self.tales)

    def clear(self,box):
        while box.count():
            widget=box.takeAt(0).widget()
            if widget:
                widget.hide()
                widget.deleteLater()

    def folded(self,kept):
        """What the author knows and the travelers do not, behind a button."""
        secret=QWidget()
        box=QVBoxLayout(secret)
        box.setContentsMargins(0,0,0,0)
        for n,(title,text) in enumerate(kept):
            if n:
                box.addWidget(label(title,"caption"))
            box.addWidget(label(text))
        secret.hide()
        return [button("Look closer",lambda:secret.setVisible(secret.isHidden())),secret]

    def show_event(self,key):
        self.shown_event=key
        self.clear(self.event_info)
        put=self.event_info.addWidget
        t=self.book.tell(key)
        def visit(place):
            put(self.go(self.rows[place]["label"],place))
        put(label(t["title"],"heading"))
        put(label("An event in three places","caption"))
        for n,(place,text) in enumerate(t["steps"],1):
            put(label(f"{n}.  {text}"))
            visit(place)
        for text,home in t["people"]:
            put(label(text))
            if home:
                visit(home)
        for widget in self.folded(t["kept"]):
            put(widget)
        self.outcome(put,key)
        if t["follows"]:
            put(label("What could follow","caption"))
        for after,text in t["follows"]:
            put(label(text))
            put(self.go(self.book.title(after),after))
        self.event_info.addStretch()
        self.event_scroll.verticalScrollBar().setValue(0)
        self.right.setCurrentIndex(3)
        self.canvas.follow(self.book.events[key]["places"])

    def list_sagas(self):
        """The front page of the long stories."""
        self.shown_saga=""
        j=self.journal
        marks=dict(open="○",begun="◐",closed="🔒",unseen="…",done="●")
        self.clear(self.saga_info)
        put=self.saga_info.addWidget
        put(label("Stories in several steps","heading"))
        put(label("Your choices are remembered. They open other stories, and new stories grow out of them."))
        self.meanwhile(put,j.meanwhile())
        for title,keys in j.listing():
            put(label(title,"caption"))
            for k in keys:
                name=marks[j.status(k)]+"  "+j.title(k)
                put(self.go(name,k))
        self.saga_info.addStretch()

    def meanwhile(self,put,news):
        """What the world did by itself."""
        if news:
            put(label("Meanwhile","caption"))
        for n in news:
            put(label(n["text"]))
            put(self.go(self.journal.title(n["id"]),n["id"]))

    def option(self,text,fn,style="choice"):
        """A button that can hold a whole sentence."""
        return button("\n".join(textwrap.wrap(text,54)),fn,style)

    def go(self,text,key):
        """A link to another page."""
        return self.option(text+"  →",lambda:self.open_item(key),"go")

    def open_item(self,key):
        """Go to whatever this is, and remember the way back."""
        self.remember(key)
        self.show_item(key)

    def show_item(self,key):
        """Show a long story, an event or a place."""
        if key in self.scenes.all:
            key=self.scenes.all[key]["place"]
        if self.journal and (key=="" or key in self.journal.sagas or key in self.journal.grown):
            self.show_saga(key)
        elif self.book and key in self.book.events:
            self.show_event(key)
        else:
            self.select(key)
            self.right.setCurrentIndex(0)

    def settle(self,key,choice):
        self.reroll(f"play:{key}:{choice}")
        gone=key.startswith("grown.") and key not in self.journal.grown
        self.show_item(next(iter(self.pages)) if gone else key)

    def outcome(self,put,key):
        """What can be chosen here, what came of it, and where that leads."""
        j=self.journal
        if not j:
            return
        choices=j.choices(key)
        deeds=[d for k,d in j.deeds.items() if k.split(":")[0]==key]
        long=key in j.sagas or key in j.grown
        main=key.startswith("story.")
        if choices:
            put(label("Where the story stands" if main else "What do you do?" if long else "How does it go?","caption"))
        for choice,text in choices:
            put(self.option("Mark as done: "+text if main else text,lambda c=choice:self.run(lambda:self.settle(key,c))))
        if not long:
            for d in deeds:
                put(label("What happened"+("  ·  "+d["title"] if main else ""),"caption"))
                put(label(d["text"]+(" "+d["after"] if d["after"] else "")))
        if deeds or key in j.sagas and j.past[key]:
            lost=j.loses(key)
            follow=f" (and {lost} later choice{'s' if lost>1 else ''} that depend{'' if lost>1 else 's'} on it)" if lost else ""
            put(self.option("↶  Take back the last choice"+follow,lambda:self.run(lambda:self.settle(key,"back"))))
        if deeds:
            self.meanwhile(put,j.meanwhile(key))
        for title,keys in (("What grew out of this",j.grew(key)),("This has a part in",j.opens(key))):
            if keys:
                put(label(title,"caption"))
            for k in keys:
                put(self.go(j.title(k),k))

    def show_saga(self,key):
        if not key:
            self.list_sagas()
            self.right.setCurrentIndex(4)
            return
        self.shown_saga=key
        self.clear(self.saga_info)
        put=self.saga_info.addWidget
        t=self.journal.tell(key)
        def visit(place):
            put(self.go(self.rows[place]["label"],place))
        put(self.option("←  All long stories",lambda:self.open_item(""),"go"))
        put(label(t["title"],"heading"))
        if t["hook"]:
            put(label(t["hook"]))
        if t["why"]:
            put(label("This grew out of","caption"))
        for title,item in t["why"]:
            put(self.go(title,item))
        for n,(place,text,said) in enumerate(t["past"],1):
            put(label(f'{n}  ·  {self.rows[place]["label"]}',"caption"))
            put(label(text))
            put(label("▸ "+said))
        if t["text"] and (t["status"]!="done" or not t["past"]):
            put(label(self.rows[t["place"]]["label"],"caption"))
            put(label(t["text"]))
            visit(t["place"])
        if t["end"]:
            put(label("The end" if t["past"] or not key.startswith("saga.") else "It never happened","caption"))
            put(label(t["end"]))
        for heading,ways in (("Closed for now",t["blocked"]),("There is another way this could go",t["hint"])):
            for n,(text,item) in enumerate(ways):
                put(label("OR" if n else heading,"caption"))
                put(label(text))
                if item:
                    put(self.go(self.journal.title(item) if item in self.rows else item,item))
        self.outcome(put,key)
        self.saga_info.addStretch()
        self.saga_scroll.verticalScrollBar().setValue(0)
        self.right.setCurrentIndex(4)
        places=[*(p for p,_,_ in t["past"]),*([t["place"]] if t["place"] and not t["past"] or t["status"]=="begun" and t["place"] else [])]
        if places:
            self.canvas.follow([p for n,p in enumerate(places) if not n or places[n-1]!=p])

    def select(self,key):
        if not key or key not in self.pages:
            return
        self.flush()
        self.current=key
        self.canvas.mark(key)
        if key in self.canvas.items_by_key:
            x,y=self.canvas.items_by_key[key]
            self.canvas.ensureVisible(QRectF(x-15,y-15,30,30))
        self.clear(self.info)
        p=self.pages[key]
        tale=key.startswith("story.")
        name=self.rows[key]["label"]
        self.note_title.setText(name)
        self.right.setTabEnabled(1,"page" in p)
        self.tabs[1].setEnabled("page" in p)
        body=payload(self.rows[p["page"]]) if "page" in p else {}
        for widget,field in ((self.cast,"cast"),(self.writing,"prose")):
            widget.blockSignals(True)
            widget.setPlainText(body.get(field,""))
            widget.blockSignals(False)
        top=put=self.info.addWidget
        def section(title,count=0):
            """What follows goes under this heading, open or closed as the reader last left it."""
            nonlocal put
            put=folding(self.info,title+(f"  ({count})" if count else ""),title in self.opened,
                        lambda state:(self.opened.add if state else self.opened.discard)(title)).addWidget
        put(label(name,"heading"))
        kind=p.get("kind","Discovery" if "path" not in p else "Wayside stop")
        if tale:
            kind="The main story" if p["main"] else "Regional story · "+environments.BIOMES[p["tale"]][0]
        if "parent" in p:
            kind=("Small story · " if p.get("aside") else "")+kind.title()+" · "+self.rows[p["parent"]]["label"]
        if "biome" in p:
            kind+=" · "+environments.BIOMES[p["biome"]][0]
        if "elevation" in p:
            kind+=" · "+(f'{p["elevation"]:,} m' if p["elevation"]>0 else "At sea")
        put(label(kind,"quiet"))
        def visit(place):
            put(self.go(self.rows[place]["label"],place))
        def swap(item):
            put(self.option("⇄  Try another",lambda:self.run(lambda:self.reroll("swap."+item)),"go"))
        if tale:
            put(label(p["premise"] if p["main"] else p["text"]))
            put(label(p["text"] if p["main"] else p["bridge"]))
            if p["swap"]:
                swap(key)
            if p["main"]:
                self.outcome(put,key)
            if p["life"]:
                section("The world around it")
            for title,text in p["life"]:
                put(label(title,"caption"))
                put(label(text))
            section("How the story runs")
            for n,(place,title,text) in enumerate(p["beats"]):
                put(label((("I","II","III","IV")[n]+" · " if p["main"] else "")+title,"caption"))
                put(label(text))
                visit(place)
            if p["land"]:
                section("The land here")
                put(label(p["land"][0],"caption"))
                put(label(p["land"][1]+" "+p["land"][2]))
                swap(p["land"][3])
            if p["turns"]:
                section("Turns it could take",len(p["turns"]))
            for stage,title,text,choice,place,item in p["turns"]:
                put(label(stage+"  ·  "+title,"caption"))
                put(label(text+" "+choice))
                visit(place)
                swap(item)
            if p.get("themes"):
                section("Themes",len(p["themes"]))
            for n,theme in enumerate(p.get("themes",[])):
                put(label(("Another theme: " if n else "The main theme: ")+theme["title"],"caption"))
                put(label(theme["idea"]+" "+theme["question"]))
                for place,text in theme["signs"]:
                    put(label(text))
                    visit(place)
                swap(theme["id"])
            section("Who has seen it")
            put(label(p["witness_text"]))
            visit(self.web.home[p["witness"]])
            if p.get("plots"):
                section("What could happen between people",len(p["plots"]))
            for plot in p.get("plots",[]):
                put(label(plot["title"],"caption"))
                put(label(plot["text"]))
                for place in plot["places"]:
                    visit(place)
            others=[t for t in self.tales if t is not p]
            if others:
                section("Other stories in this world",len(others))
            for t in others:
                visit(t["id"])
            exits=[]
        elif key in self.sites:
            about,life=lore.page(self.meta,self.rows,key,p["description"])
            put(label(about))
            for t in self.tales:
                if key in t["places"]:
                    put(label("The story here","caption"))
                    put(label(t["text"]))
                    visit(t["id"])
            if "opening" in p:
                section("Opening scene and people")
                put(label(p["opening"]))
                for person in p["characters"]:
                    put(label(person))
            if life:
                section("Daily life")
            for title,text,to in life:
                put(label(title,"caption"))
                put(label(text))
                if to:
                    visit(to)
            deeper=roots.at(self.meta,self.rows,key)
            if deeper:
                section(roots.HEAD)
            for title,text in deeper:
                put(label(title,"caption"))
                put(label(text))
            q=roots.quarrel(self.meta,self.rows,key)
            if q:
                put(label(roots.QUARREL+": "+q["title"],"caption"))
                put(label(q["text"]))
                for w in self.folded(q["kept"]):
                    put(w)
            if self.local[key]:
                section("Small places to explore",len(self.local[key]))
                for site in sorted(self.local[key],key=lambda s:not s.get("aside")):
                    put(self.go(self.rows[site["id"]]["label"]+("  · small story" if site.get("aside") else ""),site["id"]))
            if p["goals"]:
                section("What people are working on",len(p["goals"]))
            for g in p["goals"]:
                put(label(self.groups[g["owner"]]+"  ·  "+g["title"],"caption"))
                put(label(g["reason"]+" "+g["context"]))
                for edge in g["related"]:
                    put(label(edge["relation"]+" · "+edge["owner"]+" · "+edge["title"]))
                put(button("Reopen" if g["status"]=="done" else "Mark complete",
                           lambda key=g["id"]:self.run(lambda:self.reroll("toggle."+key))))
            exits=p["exits"]
        else:
            content=payload(self.rows[key])
            put(label(content["story"]))
            shown,kept=discoveries.parts(p,self.rows)
            for line in [text for _,text in shown]+(districts.context(p,self.rows) if "owner" in p else []):
                put(label(line))
            for widget in self.folded(kept) if kept else ():
                put(widget)
            self.outcome(put,key)
            if self.local.get(key):
                section("Smaller places nearby",len(self.local[key]))
                for site in self.local[key]:
                    visit(site["id"])
            put=top
            exits=[]
            if "parent" in p:
                exits=[p["parent"]]
            elif "task" in content:
                dest=self.sites[p["target"]]
                g=dest["goals"][0]
                put(label(outcomes.task(content["task"])[0]))
                put(label(self.groups[g["owner"]]+" · "+g["title"],"caption"))
                put(label(g["context"] or g["reason"]))
                exits=[p["source"],p["target"]]
        signs=patterns.Reader(self.rows,self.meta).at(key) if not tale else []
        if signs:
            section("Themes and turns here",len(signs))
        for title,text,story,item in signs:
            put(label(title,"caption"))
            put(label(text))
            if story:
                visit(story)
            swap(item)
        if self.web and not tale:
            put=top
            if p.get("tale"):
                visit("story."+p["tale"])
            around=self.web.around(key)
            if around:
                section("Ties and secrets",len(around))
            for text,other in around:
                put(label(text))
                if other!=key:
                    visit(other)
            for text in self.web.loyal(key):
                put(label(text))
            leads=self.web.leads(key)
            if leads:
                section("Clues",len(leads))
            for text,other in leads:
                put(label(text))
                visit(other)
        links=echoes.found(self.meta,self.rows,self.web,key) if self.web else []
        if links:
            section("Connected with",len(links))
        for kind,text,other in links:
            put(label(echoes.TITLES[kind]+". "+text))
            visit(other)
        if self.journal and not tale:
            waiting=self.journal.waiting(key)
            if waiting:
                section("Long stories waiting here",len(waiting))
            for k in waiting:
                put(self.go(self.journal.title(k),k))
            past=[x for x in self.journal.here(key) if x[0]!=key]
            if past:
                section("What has happened here",len(past))
            for item,title,text in past:
                put(label(title+". "+text))
                put(self.go(title,item))
        scenes=self.scenes.at(key)
        if scenes:
            section("Somebody you could meet",len(scenes))
        for k in scenes:
            m=self.scenes.tell(k)
            put(label(m["title"],"caption"))
            put(label(m["scene"]))
            kept=[("What is behind it",m["behind"]),*(m["ways"].values()),("What stays afterward",m["after"])]
            for widget in self.folded(kept):
                put(widget)
            self.outcome(put,k)
        series=self.book.at(key) if self.book else []
        if series:
            section("What can happen here",len(series))
        for n,(event,title,text) in enumerate(series,1):
            put(label(f"{n}.  {text}"))
            put(self.go(title,event))
        if exits:
            section("Ways out",len(exits))
            for target in exits:
                put(self.go(self.rows[target]["label"],target))
                if target in p.get("crossings",{}):
                    put(label(p["crossings"][target]))
        self.info.addStretch()
        self.page_scroll.verticalScrollBar().setValue(0)
        if self.right.currentIndex() in (2,3) or self.right.currentIndex()==4 and not self.right.isTabEnabled(4):
            self.right.setCurrentIndex(0)

    def export(self):
        self.flush()
        path,kind=QFileDialog.getSaveFileName(self,"Export world","Worldbook","Map image (*.png);;World data (*.json);;World text (*.md)")
        if not path:
            return
        suffix=kind.split("*.")[1][:-1]
        if not path.lower().endswith("."+suffix):
            path+="."+suffix
            if Path(path).exists() and QMessageBox.question(self,"Replace file?",path)!=QMessageBox.StandardButton.Yes:
                return
        if suffix=="png":
            image=QImage(2580,1662,QImage.Format.Format_RGB32)
            image.fill(QColor("#163e39"))
            painter=QPainter(image)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            self.canvas.scene().render(painter,QRectF(0,0,2580,1662),self.canvas.sceneRect())
            painter.end()
            if not image.save(path):
                raise ValueError("Could not write map image")
        elif suffix=="json":
            Path(path).write_text(json.dumps(dict(snapshot=self.doc,trace=self.trace),indent=2,ensure_ascii=False),encoding="utf8")
        else:
            text=["# "+self.overview.toPlainText()]
            for key,p in self.pages.items():
                text.extend(["## "+self.rows[key]["label"],p.get("opening",payload(self.rows[key]).get("story",""))])
                text.extend(p.get("characters",[]))
                for part in discoveries.parts(p,self.rows) if "tale" not in p or "beats" not in p else ():
                    text.extend(f"**{title.capitalize()}.** {line}" for title,line in part)
                text.extend(f"**{title}.** {line}" for title,line,*_ in patterns.Reader(self.rows,self.meta).at(key))
                if "page" in p:
                    text.extend(payload(self.rows[p["page"]]).values())
            for key in self.scenes.all:
                m=self.scenes.tell(key)
                text.extend(["## "+m["title"],m["scene"],m["behind"],*(f"**{a}.** {b}" for a,b in m["ways"].values()),m["after"]])
            for key in self.book.events if self.book else ():
                t=self.book.tell(key)
                text.extend(["## Event: "+t["title"],*(f"{n}. {line}" for n,(_,line) in enumerate(t["steps"],1))])
                text.extend(f"**{title.capitalize()}.** {line}" for title,line in t["kept"])
            Path(path).write_text("\n\n".join(text),encoding="utf8")
        self.statusBar().showMessage("Exported "+path)

    def compile_all(self):
        """Everything in this world in one document."""
        self.flush()
        name="".join(c if c.isalnum() or c in " -" else "" for c in self.trace["brief"]["title"]).strip() or "Worldbook"
        folder=QStandardPaths.writableLocation(QStandardPaths.StandardLocation.DocumentsLocation)
        path,kind=QFileDialog.getSaveFileName(self,"Compile everything into one document",str(Path(folder)/(name+".pdf")),
                                              "Document (*.pdf);;Web page (*.html)")
        if not path:
            return
        suffix=".html" if path.lower().endswith((".html",".htm")) or "html" in kind and not path.lower().endswith(".pdf") else ".pdf"
        if not path.lower().endswith((".pdf",".html",".htm")):
            path+=suffix
            if Path(path).exists() and QMessageBox.question(self,"Replace file?",path)!=QMessageBox.StandardButton.Yes:
                return
        pages=desktop_book.write(self.doc,self.trace,path)
        self.statusBar().showMessage("Compiled everything into "+path+(f"  ·  {pages} pages" if pages else ""))

    def closeEvent(self,event):
        if self.confirm(closing=True):
            self.engine.db.close()
            event.accept()
        else:
            event.ignore()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--db",default=str(Path.home()/"worldbook.sqlite3"))
    args=parser.parse_args()
    app=QApplication([sys.argv[0]])
    app.setApplicationName("Worldbook")
    app.setDesktopFileName("worldbook")
    app.setStyle("Fusion")
    app.setStyleSheet(STYLE)
    icon=Path(__file__).with_name("worldbook.svg")
    if icon.exists():
        app.setWindowIcon(QIcon(str(icon)))
    socket=str(Path(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.RuntimeLocation))/"worldbook-native")
    client=QLocalSocket()
    client.connectToServer(socket)
    if client.waitForConnected(500):
        client.disconnectFromServer()
        return 0
    QLocalServer.removeServer(socket)
    server=QLocalServer()
    if not server.listen(socket):
        raise RuntimeError(server.errorString())
    window=Editor(args.db)
    def activate():
        peer=server.nextPendingConnection()
        peer.deleteLater()
        if window.isMinimized():
            window.showNormal()
        window.raise_()
        window.activateWindow()
    server.newConnection.connect(activate)
    window.showMaximized()
    return app.exec()


if __name__=="__main__":
    raise SystemExit(main())
