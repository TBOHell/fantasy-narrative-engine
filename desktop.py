"""Worldbook desktop editor. Direct SQLite access through the shared engine."""
import argparse
import json
import secrets
import sys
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

import atlas,chronicle,connections,direction,discoveries,districts,environments,gazetteer,geography,stories,terrain,themes,ties,world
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
        d=dict(formation="random",density="dense",layout="auto",scale="region",diversity="regional",discoveries="normal",ties="normal")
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
            [("kin","family"),("owes","debt"),("rival","rivals"),("trusts","trust"),("suspects","suspicion"),("teaches","teaching")])+"  ┄ clue")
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
        self.local={k:[] for k in self.sites}
        for p in self.meta.get("districts",[]):
            self.local[p["parent"]].append(p)
        # Each major place is followed by its own sites, in lists and exports.
        self.web=ties.Web(doc,self.meta) if self.meta.get("web") else None
        self.tales=stories.overview(doc,self.meta,self.web) if self.web else []
        self.premise.setVisible(bool(self.tales))
        self.key.setVisible(bool(self.web))
        self.premise.setText(self.tales[0]["title"]+" — "+self.tales[0]["premise"] if self.tales else "")
        # The stories come first: they explain why the rest of the map matters.
        self.pages={t["id"]:t for t in self.tales}
        for k,site in self.sites.items():
            self.pages[k]=site
            self.pages.update({p["id"]:p for p in self.local[k]})
        self.pages.update({p["id"]:p for layer in ("stops","wild") for p in self.meta.get(layer,[])})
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
        self.redraw()
        previous_tab=self.right.currentIndex()
        self.right.setTabEnabled(0,bool(self.pages))
        self.right.setTabEnabled(1,False)
        if self.pages:
            self.select(old if old in self.pages else next(iter(self.pages)))
            if keep and self.right.isTabEnabled(previous_tab):
                self.right.setCurrentIndex(previous_tab)
        else:
            self.right.setCurrentIndex(2)
        lines=[b["title"],"Seed  "+b["seed"],*stories.outline(self.tales)]
        if self.web:
            lines.append("WHO IS TIED TO WHOM")
            lines.extend(self.web.sentence(e) for e in self.web.edges)
            lines.append("CLUES")
            lines.extend(c[2] for c in self.web.clues)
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
        label_state="Saved "+doc["revision"][:8] if saved else "Unsaved preview"
        self.statusBar().showMessage(f'  {label_state}    •    {len(self.sites)} major places    •    {len(self.meta.get("districts",[]))} local sites    •    {len(self.meta.get("stops",[]))} stops    •    {len(self.meta.get("wild",[]))} discoveries{people}    •    Scroll to zoom, drag to pan')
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
        while self.info.count():
            widget=self.info.takeAt(0).widget()
            if widget:
                widget.hide()
                widget.deleteLater()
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
        if tale:
            put(label(p["premise"] if p["main"] else p["text"]))
            put(label(p["text"] if p["main"] else p["bridge"]))
            for n,(place,title,text) in enumerate(p["beats"]):
                put(label((("I","II","III","IV")[n]+" · " if p["main"] else "")+title.upper(),"caption"))
                put(label(text))
                visit(place)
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
            if content.get("detail"):
                hint=label(content["detail"])
                hint.hide()
                put(button("Look closer",lambda:hint.setVisible(hint.isHidden())))
                put(hint)
            exits=[]
            if "parent" in p:
                shown,kept=districts.aside(p,self.rows)
                for line in [text for _,text in shown]+districts.context(p,self.rows):
                    put(label(line))
                if kept:
                    secret=QWidget()
                    column=QVBoxLayout(secret)
                    column.setContentsMargins(0,0,0,0)
                    column.addWidget(label(kept[0][1]))
                    for title,text in kept[1:]:
                        column.addWidget(label(title,"caption"))
                        column.addWidget(label(text))
                    secret.hide()
                    put(button("Look closer",lambda:secret.setVisible(secret.isHidden())))
                    put(secret)
                exits=[p["parent"]]
            elif "task" in content:
                dest=self.sites[p["target"]]
                g=dest["goals"][0]
                put(label(content["task"]))
                put(label(self.groups[g["owner"]]+" · "+g["title"],"caption"))
                put(label(g["context"] or g["reason"]))
                exits=[p["source"],p["target"]]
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
        if exits:
            put(label("CONNECTED PLACES","caption"))
            for target in exits:
                put(button(self.rows[target]["label"]+"  →",lambda k=target:self.select(k)))
                if target in p.get("crossings",{}):
                    put(label(p["crossings"][target]))
        self.info.addStretch()
        self.page_scroll.verticalScrollBar().setValue(0)
        if self.right.currentIndex()==2:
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
                for part in districts.aside(p,self.rows) if "parent" in p else ():
                    text.extend(f"**{title.capitalize()}.** {line}" for title,line in part)
                if "page" in p:
                    text.extend(payload(self.rows[p["page"]]).values())
            Path(path).write_text("\n\n".join(text),encoding="utf8")
        self.statusBar().showMessage("Exported "+path)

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
