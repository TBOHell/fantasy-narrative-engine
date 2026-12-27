"""Worldbook desktop editor. Direct SQLite access through the shared engine."""
import argparse
import json
import secrets
import sys
import textwrap
from pathlib import Path
from random import SystemRandom

from PyQt6.QtCore import Qt, QTimer, QStandardPaths, QRectF
from PyQt6.QtGui import QKeySequence, QColor, QImage, QPainter, QIcon
from PyQt6.QtNetwork import QLocalSocket, QLocalServer
from PyQt6.QtWidgets import (
    QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,
    QSplitter,QTabWidget,QScrollArea,QLineEdit,QPlainTextEdit,QComboBox,QCheckBox,QToolBar,
    QFileDialog,QMessageBox,QInputDialog
)

import atlas,chronicle,connections,direction,discoveries,districts,echoes,environments,events,gazetteer,geography,journal,lore,patterns,stories,terrain,themes,ties,world
import desktop_book
from desktop_map import Map
from graph_view import NAMES,graph_text
from semantics import payload
from studio import Studio

STYLE="""
QWidget {background:#f6f3e9;color:#203e37;font-size:14px}
QMainWindow,QToolBar,QStatusBar,QToolBar QLabel {background:#163e39;color:white}
QToolBar {padding:7px;spacing:6px;border:none}
QToolButton {background:#214f47;color:#fff9e7;border-radius:4px;padding:8px}
QToolButton:hover {background:#97613b}
QPushButton {border:1px solid #b6ae96;background:#fffdf7;border-radius:4px;padding:7px}
QPushButton:hover {border-color:#296f62;background:#e4eee5}
QPushButton:checked,QPushButton#primary {background:#205748;color:#fffdf2}
QLineEdit,QPlainTextEdit,QComboBox {background:#fffdf9;border:1px solid #c8c3b4;padding:6px;border-radius:3px}
QTabBar::tab {padding:9px 11px;border-bottom:2px solid transparent}
QTabBar::tab:selected {border-bottom:3px solid #b8763e;font-weight:bold}
QTabWidget::pane,QScrollArea {border:none}
QLabel#heading {font: bold 21px Georgia,serif;color:#1d4940}
QLabel#premise {font: 16px Georgia,serif;color:#3d2412;background:#fbe9bd;border-left:4px solid #c98a1b;padding:8px 10px}
QLabel#caption {font-weight:bold;color:#8b4e2c}
QSplitter::handle {background:#d1cab6}
QGraphicsView {border:none}
QCheckBox {spacing:6px}
"""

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


def button(name,fn,primary=False):
    b=QPushButton(name)
    if primary:
        b.setObjectName("primary")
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


class Settings(QWidget):
    def __init__(self,generate):
        super().__init__()
        self.fields={}
        self.checks={}
        layout=QVBoxLayout(self)
        layout.setContentsMargins(4,6,4,8)
        layout.addWidget(button("⚄   Randomize all",self.shuffle))
        content,self.box=column()
        layout.addWidget(scroll(content))
        self.add("title","Realm")
        self.add("people","Community (plural)")
        self.add("seed","Seed")
        self.add("mode","Brief",{x:x.title() for x in world.MODES})
        self.box.addWidget(label("LAND & SETTLEMENTS","caption"))
        for key,title,values in [
            ("formation","Land formation",{"auto":"Match layout",**terrain.FORMS}),
            ("sea","Sea level",terrain.SEA),("layout","Travel network",geography.LAYOUTS),
            ("scale","Map size",atlas.SCALES),("population","Local cast",gazetteer.COUNT),
            ("density","Sites per major place",districts.DENSITY),
            ("discoveries","Independent discoveries",discoveries.DENSITY),
            ("ties","Relationships",ties.DENSITY),
            ("echoes","Links between small places",echoes.DENSITY),
            ("events","Events",events.DENSITY),
            ("sagas","Long stories",journal.DENSITY),
            ("pace","How long stories affect each other",journal.PACE),
            ("motifs","Themes and story turns",patterns.DENSITY),
            ("theme","Main theme",patterns.CHOICES),
            ("diversity","Environment variety",environments.MODES),
            ("landscape","Home environment",{"open":"Choose from seed",**{k:v[0] for k,v in environments.BIOMES.items()}}),
            ("boundary","Region borders",environments.CAUSES)]:
            self.add(key,title,values)
        self.box.addWidget(label("ENVIRONMENT PALETTE","caption"))
        self.box.addWidget(label("Leave empty to allow all environments."))
        for key,value in environments.BIOMES.items():
            self.tick("biome_"+key,value[0])
        self.box.addWidget(label("WORLD THEMES","caption"))
        for key,(title,values) in themes.CONTROLS.items():
            self.add(key,title,values)
        self.tick("godless","No gods in this realm")
        for k,(title,_) in direction.THREADS.items():
            self.tick("thread_"+k,title)
        self.box.addWidget(label("SOCIETY","caption"))
        for k,(title,opts) in direction.AXES.items():
            if k not in ("era","landscape"):
                self.add(k,title,{"open":"Leave open",**{v:o[0] for v,o in opts.items()}})
        self.box.addWidget(label("PIN DETAILS","caption"))
        for k,values in world.OPTIONS.items():
            self.add("pick_"+k,NAMES[k],{"":"Choose from seed",**{s:s for s in values}})
        self.box.addWidget(label("Written premise"))
        self.notes=QPlainTextEdit()
        self.notes.setMaximumHeight(120)
        self.box.addWidget(self.notes)
        self.box.addStretch()
        layout.addWidget(button("Generate new world",generate,True))

    def add(self,key,title,choices=None):
        self.box.addWidget(label(title))
        row=QHBoxLayout()
        if choices:
            widget=QComboBox()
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
        b.setToolTip("Randomize "+title)
        b.setFixedWidth(34)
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
        self.current=None
        self.meta={}
        self.doc=None
        self.resize(1550,940)
        self.setMinimumSize(940,640)
        top=QToolBar()
        top.setMovable(False)
        self.addToolBar(top)
        top.addWidget(QLabel("  WORLDBOOK    "))
        self.actions={}
        for title,shortcut,fn in [
            ("Controls","Ctrl+1",lambda:self.settings.setVisible(self.settings.isHidden())),
            ("Open","Ctrl+O",self.open_world),("Save revision","Ctrl+S",self.save),
            ("New terrain","Ctrl+R",lambda:self.reroll("terrain")),
            ("Reroll detail","",self.pick_reroll),("Export","Ctrl+E",self.export),
            ("Compile all","Ctrl+Shift+E",self.compile_all),
            ("Inspector","Ctrl+2",lambda:self.right.setVisible(self.right.isHidden())),
            ("Full screen","F11",lambda:self.showNormal() if self.isFullScreen() else self.showFullScreen())]:
            a=top.addAction(title)
            self.actions[title]=a
            if shortcut:
                a.setShortcut(QKeySequence(shortcut))
            a.triggered.connect(lambda checked=False,f=fn:self.run(f))
        split=QSplitter()
        self.setCentralWidget(split)
        self.settings=Settings(lambda:self.run(self.generate))
        self.settings.setMinimumWidth(240)
        split.addWidget(self.settings)
        center,box=column()
        split.addWidget(center)
        self.canvas=Map()
        row=QHBoxLayout()
        self.heading=label("","heading")
        row.addWidget(self.heading,1)
        for title,fn in [("−",lambda:self.canvas.zoom(.8)),("＋",lambda:self.canvas.zoom(1.25)),("Fit",self.canvas.fit)]:
            row.addWidget(button(title,fn))
        box.addLayout(row)
        self.premise=label("","premise")
        box.addWidget(self.premise)
        self.filter=QComboBox()
        self.filter.currentIndexChanged.connect(self.redraw)
        box.addWidget(self.filter)
        self.canvas.selected.connect(self.select)
        self.canvas.reading.connect(lambda s:self.altitude.setText(s))
        box.addWidget(self.canvas,1)
        self.altitude=label("Elevation")
        row=QHBoxLayout()
        for k,name in [("stories","★ Stories"),("ties","All ties"),("contours","Contours"),("biomes","Environments"),("roads","Routes"),("sites","Places"),("stops","◆ Stops"),("wild","✦ Wild"),("districts","▪ Local sites (gold = small story)")]:
            c=QCheckBox(name)
            c.setChecked(k!="ties")
            c.toggled.connect(lambda state,key=k:self.layer(key,state))
            row.addWidget(c)
        row.addStretch()
        box.addLayout(row)
        self.legend=label("")
        box.addWidget(self.legend)
        self.key=QLabel("  ".join(f'<span style="color:{ties.COLORS[k]}">━</span> {name}' for k,name in
            [("kin","family"),("owes","debt"),("rival","rivals"),("trusts","trust"),("suspects","suspicion"),("teaches","teaching")])+"  ┄ clue, or a link between small places")
        box.addWidget(self.key)
        box.addWidget(self.altitude)
        self.right=QTabWidget()
        self.right.setMinimumWidth(290)
        split.addWidget(self.right)
        split.setSizes([275,880,375])
        split.setStretchFactor(1,1)
        panel,p=column()
        self.combo=QComboBox()
        self.combo.currentIndexChanged.connect(lambda i:self.select(self.combo.itemData(i)) if i>=0 else None)
        self.combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        p.addWidget(self.combo)
        self.page=QWidget()
        self.info=QVBoxLayout(self.page)
        self.info.setContentsMargins(1,4,4,8)
        self.info.setSpacing(11)
        self.page_scroll=scroll(self.page)
        p.addWidget(self.page_scroll)
        self.right.addTab(panel,"Place")
        notes,n=column()
        self.note_title=label("","heading")
        n.addWidget(self.note_title)
        n.addWidget(label("YOUR CHARACTERS","caption"))
        self.cast=QPlainTextEdit()
        self.cast.setMaximumHeight(138)
        n.addWidget(self.cast)
        n.addWidget(label("YOUR STORY & LORE","caption"))
        self.writing=QPlainTextEdit()
        n.addWidget(self.writing,1)
        self.cast.textChanged.connect(self.modified)
        self.writing.textChanged.connect(self.modified)
        n.addWidget(button("Save world & writing",lambda:self.run(self.save),True))
        self.right.addTab(notes,"Write")
        self.overview=QPlainTextEdit()
        self.overview.setReadOnly(True)
        self.right.addTab(self.overview,"World")
        panel,p=column()
        row=QHBoxLayout()
        self.event_combo=QComboBox()
        self.event_combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.event_combo.currentIndexChanged.connect(lambda i:self.show_event(self.event_combo.itemData(i)) if i>=0 else None)
        row.addWidget(self.event_combo,1)
        row.addWidget(button("⚄ Any",lambda:self.show_event(SystemRandom().choice(list(self.book.events)))))
        p.addLayout(row)
        self.event_page=QWidget()
        self.event_info=QVBoxLayout(self.event_page)
        self.event_info.setContentsMargins(1,4,4,8)
        self.event_info.setSpacing(11)
        self.event_scroll=scroll(self.event_page)
        p.addWidget(self.event_scroll)
        self.right.addTab(panel,"Events")
        panel,p=column()
        self.saga_combo=QComboBox()
        self.saga_combo.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        self.saga_combo.currentIndexChanged.connect(lambda i:self.show_saga(self.saga_combo.itemData(i)) if i>=0 else None)
        p.addWidget(self.saga_combo)
        self.saga_page=QWidget()
        self.saga_info=QVBoxLayout(self.saga_page)
        self.saga_info.setContentsMargins(1,4,4,8)
        self.saga_info.setSpacing(11)
        self.saga_scroll=scroll(self.saga_page)
        p.addWidget(self.saga_scroll)
        self.right.addTab(panel,"Stories")
        self.statusBar().showMessage("Preparing the atlas…")
        self.settings.load(world.create_brief("reed","woven","The Hollow Sea","The coast dwellers",controls={"formation":"mainland","density":"dense","scale":"region","population":"three"}))
        self.generate()
        self.dirty=False
        self.setWindowModified(False)
        QTimer.singleShot(150,self.canvas.fit)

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
        self.dirty=True
        self.setWindowModified(True)

    def confirm(self):
        if not self.dirty:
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
            self.dirty=False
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
        if action=="terrain":
            self.canvas.fit()

    def set_world(self,doc,trace,saved,keep=False):
        old=self.current if keep else None
        self.current=None
        self.doc,self.trace=doc,trace
        self.rows={r["record_id"]:r for r in doc["record_snapshot"]}
        self.meta=(trace.get("graph") or {}).get("atlas") or {}
        self.actions["New terrain"].setEnabled(bool(self.meta.get("topography")))
        b=trace["brief"]
        if not keep:
            self.settings.load(b)
        self.heading.setText(b["title"])
        self.setWindowTitle(b["title"]+"[*] — Worldbook")
        self.dirty=not saved
        self.setWindowModified(not saved)
        self.sites,self.groups=atlas.resolve(doc,self.meta) if self.meta else ({},{})
        self.local={k:[] for k in [*self.sites,*(p["id"] for p in self.meta.get("wild",[]))]}
        for p in self.meta.get("districts",[])+self.meta.get("nooks",[]):
            self.local[p["parent"]].append(p)
        # Each major place is followed by its own sites, in lists and exports.
        self.web=ties.Web(doc,self.meta) if self.meta.get("web") else None
        self.book=events.Book(self.rows,self.meta,self.web) if self.meta.get("events") else None
        self.tales=stories.overview(doc,self.meta,self.web) if self.web else []
        self.journal=journal.Journal(doc,self.meta,self.web,self.book,self.tales) if self.meta.get("sagas") else None
        self.premise.setVisible(bool(self.tales))
        self.key.setVisible(bool(self.web))
        self.premise.setText(self.tales[0]["title"]+" — "+self.tales[0]["premise"]+"".join("  Theme: "+t["title"]+"." for t in self.tales[0]["themes"][:1]) if self.tales else "")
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
        self.filter.addItem("All factions & entities",None)
        for k,name in self.groups.items():
            self.filter.addItem(name,k)
        self.filter.setCurrentIndex(max(0,self.filter.findData(actor)))
        self.filter.blockSignals(False)
        self.combo.blockSignals(True)
        self.combo.clear()
        numbers={k:f"{i}." for i,k in enumerate(self.sites,1)}
        for k,p in self.pages.items():
            marker=numbers.get(k) or ("★" if p.get("main") else "☆" if "tale" in p and "beats" in p else "      ❧" if p.get("aside") else "      ▪" if "parent" in p else "✦" if k.startswith("wild.") else "◆")
            self.combo.addItem(marker+" "+self.rows[k]["label"],k)
        self.combo.blockSignals(False)
        self.event_combo.blockSignals(True)
        self.event_combo.clear()
        for k in self.book.events if self.book else ():
            self.event_combo.addItem("⚑ "+self.book.title(k),k)
        self.event_combo.setCurrentIndex(-1)
        self.event_combo.blockSignals(False)
        self.right.setTabEnabled(3,bool(self.book))
        self.clear(self.event_info)
        self.event_info.addWidget(label("Choose an event to see its three places on the map."))
        self.event_info.addStretch()
        self.right.setTabEnabled(4,bool(self.journal))
        if self.journal:
            self.list_sagas()
        self.redraw()
        previous_tab=self.right.currentIndex()
        self.right.setTabEnabled(0,bool(self.pages))
        self.right.setTabEnabled(1,False)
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
        self.altitude.setText(f'Peak {top["peak"]:,} m' if top else "")
        people=f"    •    {len(self.web.home)} people, {len(self.web.edges)} ties, {len(self.web.clues)} clues" if self.web else ""
        happen=f'    •    {len(self.book.events)} events' if self.book else ""
        label_state="Saved "+doc["revision"][:8] if saved else "Unsaved preview"
        self.statusBar().showMessage(f'  {label_state}    •    {len(self.sites)} major places    •    {len(self.meta.get("districts",[]))} local sites    •    {len(self.meta.get("stops",[]))} stops    •    {len(self.meta.get("wild",[]))} discoveries{people}{happen}    •    Scroll to zoom, drag to pan')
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
                box.addWidget(label(title.upper(),"caption"))
            box.addWidget(label(text))
        secret.hide()
        return [button("Look closer",lambda:secret.setVisible(secret.isHidden())),secret]

    def show_event(self,key):
        self.event_combo.blockSignals(True)
        self.event_combo.setCurrentIndex(self.event_combo.findData(key))
        self.event_combo.blockSignals(False)
        self.clear(self.event_info)
        put=self.event_info.addWidget
        t=self.book.tell(key)
        def visit(place):
            put(button(self.rows[place]["label"]+"  →",lambda:self.select(place)))
        put(label(t["title"],"heading"))
        put(label("AN EVENT IN THREE PLACES","caption"))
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
            put(label("WHAT COULD FOLLOW","caption"))
        for after,text in t["follows"]:
            put(label(text))
            put(button("⚑ "+self.book.title(after)+"  →",lambda k=after:self.show_event(k)))
        self.event_info.addStretch()
        self.event_scroll.verticalScrollBar().setValue(0)
        self.right.setCurrentIndex(3)
        self.canvas.follow(self.book.events[key]["places"])

    def list_sagas(self):
        """The front page of the Stories tab, and the list above it."""
        j=self.journal
        marks=dict(open="○",begun="◐",closed="🔒",unseen="…",done="●")
        self.saga_combo.blockSignals(True)
        self.saga_combo.clear()
        self.saga_combo.addItem("All long stories","")
        self.clear(self.saga_info)
        put=self.saga_info.addWidget
        put(label("Stories in several steps","heading"))
        put(label("Your choices are remembered. They open other stories, and new stories grow out of them."))
        self.meanwhile(put,j.meanwhile())
        for title,keys in j.listing():
            put(label(title.upper(),"caption"))
            for k in keys:
                name=marks[j.status(k)]+"  "+j.title(k)
                self.saga_combo.addItem(name,k)
                put(self.option(name+"  →",lambda k=k:self.show_saga(k)))
        self.saga_combo.setCurrentIndex(0)
        self.saga_combo.blockSignals(False)
        self.saga_info.addStretch()

    def meanwhile(self,put,news):
        """What the world did by itself."""
        if news:
            put(label("MEANWHILE","caption"))
        for n in news:
            put(label(n["text"]))
            put(self.option(self.journal.title(n["id"])+"  →",lambda k=n["id"]:self.open_item(k)))

    def option(self,text,fn):
        """A button that can hold a whole sentence."""
        b=button("\n".join(textwrap.wrap(text,42)),fn)
        b.setStyleSheet("text-align:left")
        return b

    def open_item(self,key):
        """Go to whatever this is: a long story, an event or a place."""
        if key in self.journal.sagas or key in self.journal.grown:
            self.show_saga(key)
        elif self.book and key in self.book.events:
            self.show_event(key)
        else:
            self.right.setCurrentIndex(0)
            self.select(key)

    def settle(self,key,choice):
        self.reroll(f"play:{key}:{choice}")
        gone=key.startswith("grown.") and key not in self.journal.grown
        self.open_item(next(iter(self.pages)) if gone else key)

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
            put(label("WHERE THE STORY STANDS" if main else "WHAT DO YOU DO?" if long else "HOW DOES IT GO?","caption"))
        for choice,text in choices:
            put(self.option("Done: "+text if main else text,lambda c=choice:self.run(lambda:self.settle(key,c))))
        if not long:
            for d in deeds:
                put(label("WHAT HAPPENED"+("  ·  "+d["title"].upper() if main else ""),"caption"))
                put(label(d["text"]+(" "+d["after"] if d["after"] else "")))
        if deeds or key in j.sagas and j.past[key]:
            lost=j.loses(key)
            follow=f" (and {lost} later choice{'s' if lost>1 else ''} that depend{'' if lost>1 else 's'} on it)" if lost else ""
            put(self.option("↶  Take back the last choice"+follow,lambda:self.run(lambda:self.settle(key,"back"))))
        if deeds:
            self.meanwhile(put,j.meanwhile(key))
        for title,keys in (("WHAT GREW OUT OF THIS",j.grew(key)),("THIS HAS A PART IN",j.opens(key))):
            if keys:
                put(label(title,"caption"))
            for k in keys:
                put(self.option(j.title(k)+"  →",lambda k=k:self.show_saga(k)))

    def show_saga(self,key):
        if not key:
            self.list_sagas()
            self.right.setCurrentIndex(4)
            return
        self.saga_combo.blockSignals(True)
        self.saga_combo.setCurrentIndex(self.saga_combo.findData(key))
        self.saga_combo.blockSignals(False)
        self.clear(self.saga_info)
        put=self.saga_info.addWidget
        t=self.journal.tell(key)
        def visit(place):
            put(self.option(self.rows[place]["label"]+"  →",lambda:self.open_item(place)))
        put(button("←  All long stories",lambda:self.show_saga("")))
        put(label(t["title"],"heading"))
        if t["hook"]:
            put(label(t["hook"]))
        if t["why"]:
            put(label("THIS GREW OUT OF","caption"))
        for title,item in t["why"]:
            put(self.option(title+"  →",lambda k=item:self.open_item(k)))
        for n,(place,text,said) in enumerate(t["past"],1):
            put(label(f'{n}  ·  {self.rows[place]["label"].upper()}',"caption"))
            put(label(text))
            put(label("▸ "+said))
        if t["text"] and (t["status"]!="done" or not t["past"]):
            put(label(self.rows[t["place"]]["label"].upper(),"caption"))
            put(label(t["text"]))
            visit(t["place"])
        if t["end"]:
            put(label("THE END" if t["past"] or not key.startswith("saga.") else "IT NEVER HAPPENED","caption"))
            put(label(t["end"]))
        for heading,ways in (("CLOSED FOR NOW",t["blocked"]),("THERE IS ANOTHER WAY THIS COULD GO",t["hint"])):
            for n,(text,item) in enumerate(ways):
                put(label("OR" if n else heading,"caption"))
                put(label(text))
                if item:
                    put(self.option((self.journal.title(item) if item in self.rows else item)+"  →",lambda k=item:self.open_item(k)))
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
        self.combo.blockSignals(True)
        self.combo.setCurrentIndex(self.combo.findData(key))
        self.combo.blockSignals(False)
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
        body=payload(self.rows[p["page"]]) if "page" in p else {}
        for widget,field in ((self.cast,"cast"),(self.writing,"prose")):
            widget.blockSignals(True)
            widget.setPlainText(body.get(field,""))
            widget.blockSignals(False)
        put=self.info.addWidget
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
        put(label(kind,"caption"))
        if "page" in p:
            put(button("Write this story" if tale else "Write at this place",lambda:self.right.setCurrentIndex(1)))
        def visit(place):
            put(button(self.rows[place]["label"]+"  →",lambda:self.select(place)))
        def swap(item):
            put(button("⇄  Swap for another",lambda:self.run(lambda:self.reroll("swap."+item))))
        if tale:
            put(label(p["premise"] if p["main"] else p["text"]))
            put(label(p["text"] if p["main"] else p["bridge"]))
            if p["swap"]:
                swap(key)
            for title,text in p["life"]:
                put(label(title.upper(),"caption"))
                put(label(text))
            for n,(place,title,text) in enumerate(p["beats"]):
                put(label((("I","II","III","IV")[n]+" · " if p["main"] else "")+title.upper(),"caption"))
                put(label(text))
                visit(place)
            if p["land"]:
                put(label(p["land"][0].upper(),"caption"))
                put(label(p["land"][1]+" "+p["land"][2]))
                swap(p["land"][3])
            if p["turns"]:
                put(label("TURNS THIS STORY COULD TAKE","caption"))
            for stage,title,text,choice,place,item in p["turns"]:
                put(label(stage+"  ·  "+title,"caption"))
                put(label(text+" "+choice))
                visit(place)
                swap(item)
            for n,theme in enumerate(p.get("themes",[])):
                put(label(("ANOTHER THEME  ·  " if n else "THE MAIN THEME  ·  ")+theme["title"].upper(),"caption"))
                put(label(theme["idea"]+" "+theme["question"]))
                for place,text in theme["signs"]:
                    put(label(text))
                    visit(place)
                swap(theme["id"])
            if p["main"]:
                self.outcome(put,key)
            put(label("WITNESS","caption"))
            put(label(p["witness_text"]))
            visit(self.web.home[p["witness"]])
            if p.get("plots"):
                put(label("WHAT COULD HAPPEN BETWEEN PEOPLE","caption"))
            for plot in p.get("plots",[]):
                put(label(plot["title"],"caption"))
                put(label(plot["text"]))
                for place in plot["places"]:
                    visit(place)
            others=[t for t in self.tales if t is not p]
            if others:
                put(label("OTHER STORIES IN THIS WORLD","caption"))
            for t in others:
                visit(t["id"])
            exits=[]
        elif key in self.sites:
            put(label(p["description"]))
            for t in self.tales:
                if key in t["places"]:
                    put(label("THE STORY HERE","caption"))
                    put(label(t["text"]))
                    visit(t["id"])
            if "opening" in p:
                put(label("OPENING SCENE","caption"))
                put(label(p["opening"]))
                put(label("LOCAL PEOPLE","caption"))
                for person in p["characters"]:
                    put(label(person))
            for title,text,to in lore.at(self.meta,self.rows,key):
                put(label(title.upper(),"caption"))
                put(label(text))
                if to:
                    visit(to)
            if self.local[key]:
                put(label("SITES TO EXPLORE   ❧ = small story","caption"))
                for site in sorted(self.local[key],key=lambda s:not s.get("aside")):
                    put(button(("❧ " if site.get("aside") else "")+self.rows[site["id"]]["label"]+"  →",lambda k=site["id"]:self.select(k)))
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
                put(label("SMALLER PLACES NEARBY","caption"))
                for site in self.local[key]:
                    visit(site["id"])
            exits=[]
            if "parent" in p:
                exits=[p["parent"]]
            elif "task" in content:
                dest=self.sites[p["target"]]
                g=dest["goals"][0]
                put(label(content["task"]))
                put(label(self.groups[g["owner"]]+" · "+g["title"],"caption"))
                put(label(g["context"] or g["reason"]))
                exits=[p["source"],p["target"]]
        for title,text,story,item in patterns.Reader(self.rows,self.meta).at(key) if not tale else ():
            put(label(title,"caption"))
            put(label(text))
            if story:
                visit(story)
            swap(item)
        if self.web and not tale:
            if p.get("tale"):
                visit("story."+p["tale"])
            around=self.web.around(key)
            if around:
                put(label("TIES & SECRETS","caption"))
            for text,other in around:
                put(label(text))
                if other!=key:
                    visit(other)
            for text in self.web.loyal(key):
                put(label(text))
            leads=self.web.leads(key)
            if leads:
                put(label("CLUES","caption"))
            for text,other in leads:
                put(label(text))
                visit(other)
        links=echoes.found(self.meta,self.rows,self.web,key) if self.web else []
        if links:
            put(label("CONNECTIONS","caption"))
        for kind,text,other in links:
            put(label(echoes.TITLES[kind]+". "+text))
            visit(other)
        if self.journal and not tale:
            for title,keys in (("A LONG STORY IS WAITING HERE",self.journal.waiting(key)),):
                if keys:
                    put(label(title,"caption"))
                for k in keys:
                    put(self.option(self.journal.title(k)+"  →",lambda k=k:self.show_saga(k)))
            past=[x for x in self.journal.here(key) if x[0]!=key]
            if past:
                put(label("WHAT HAS HAPPENED HERE","caption"))
            for item,title,text in past:
                put(label(title+". "+text))
                put(self.option(title+"  →",lambda k=item:self.open_item(k)))
        series=self.book.at(key) if self.book else []
        if series:
            put(label(f"WHAT CAN HAPPEN HERE   {len(series)} events","caption"))
        for n,(event,title,text) in enumerate(series,1):
            put(label(f"{n}.  {text}"))
            put(button("⚑ "+title+"  →",lambda k=event:self.show_event(k)))
        if exits:
            put(label("CONNECTED PLACES","caption"))
            for target in exits:
                put(button(self.rows[target]["label"]+"  →",lambda k=target:self.select(k)))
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
        if self.confirm():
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
