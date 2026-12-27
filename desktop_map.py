"""Native shaded relief and map interaction. No web view or HTTP service."""
import re
from struct import pack
from PyQt6.QtCore import Qt, QPointF, QRectF, pyqtSignal
from PyQt6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen, QPixmap
from PyQt6.QtWidgets import QGraphicsScene,QGraphicsView
from PIL import Image,ImageDraw,ImageChops,ImageFilter,ImageOps
from PIL.ImageQt import ImageQt
from environments import BIOMES,cell
from districts import SHAPES
import terrain,ties


LABEL_ZOOM=1.9


def relief(meta,colors,contour):
    data=meta["topography"]
    args=data["seed"],data["form"],data["sea"]
    _,z=terrain.grid(*args)
    w,h=terrain.W,terrain.H
    size=(1720,1108)
    source=Image.frombytes("I",(w,h),pack(f"<{len(z)}i",*z),"raw","I;32S")
    height=source.resize(size,Image.Resampling.BICUBIC)
    water=height.point(lambda v: -v*0.14).convert("L")
    land=height.point(lambda v: v*0.071).convert("L")
    mask=land.point(lambda v:255 if v>0 else 0)
    sea=ImageOps.colorize(water,"#81c0be","#163d59",mid="#337991",midpoint=65)
    fitted=colors and meta.get("stories")
    if colors and not fitted:
        surface=Image.new("RGB",size,"#e1cda4")
        draw=ImageDraw.Draw(surface)
        for s in meta["sites"]:
            points=[(2*float(x),2*float(y)) for x,y in re.findall(r"([-\d.]+),([-\d.]+)",cell(s,meta["sites"]))]
            draw.polygon(points,fill=BIOMES[s["biome"]][1])
    else:
        low=ImageOps.colorize(land,"#e6dfa3","#bfaa77",mid="#669069",midpoint=42,whitepoint=112)
        high=ImageOps.colorize(land,"#bfaa77","#fff9ed",mid="#96765e",blackpoint=112,midpoint=158)
        surface=Image.composite(high,low,land.point(lambda v:255 if v>112 else 0))
    if fitted:
        # Keep some of the height tint, so valleys and summits still read.
        area=ground(terrain.regions(data,meta["sites"])).resize(size,Image.Resampling.BICUBIC)
        surface=Image.blend(area,surface,.3)
    shade=ImageChops.subtract(ImageChops.offset(land,1,1),ImageChops.offset(land,-1,-1),scale=.17,offset=128)
    shade=shade.point(lambda v:min(216,max(40,v)))
    surface=ImageChops.overlay(surface,Image.merge("RGB",(shade,shade,shade)))
    if contour:
        bands=land.point(lambda v:int(v/(250*.071))*14)
        edge=ImageChops.difference(bands,ImageChops.offset(bands,1,0))
        edge=ImageChops.lighter(edge,ImageChops.difference(bands,ImageChops.offset(bands,0,1)))
        surface.paste("#4f3527",mask=edge.point(lambda v:min(55 if fitted else 100,v*6)))
    image=Image.composite(surface,sea,mask)
    draw=ImageDraw.Draw(image)
    for width,path in enumerate(terrain.drainage(*args),2):
        for x,y,u,v in re.findall(r"M(\d+) (\d+)L(\d+) (\d+)",path):
            draw.line(tuple(int(t)*2 for t in (x,y,u,v)),fill="#267991",width=width)
    return image


def ground(region):
    """Environment colors per cell, spread a little past the shore to keep it clean."""
    palette=[tuple(bytes.fromhex(b[1][1:])) for b in BIOMES.values()]
    region=bytearray(region)
    for _ in range(3):
        before=bytes(region)
        for i in range(terrain.W,len(region)-terrain.W):
            if before[i]==255:
                region[i]=min(before[i-1],before[i+1],before[i-terrain.W],before[i+terrain.W])
    image=Image.new("RGB",(terrain.W,terrain.H))
    image.putdata([palette[c] if c<len(palette) else (225,205,164) for c in region])
    return image


def bend(a,b,k=.16):
    """A shallow curve, so that ties between the same places stay apart."""
    path=QPainterPath(QPointF(*a))
    dx,dy=b[0]-a[0],b[1]-a[1]
    path.quadTo(QPointF((a[0]+b[0])/2-dy*k,(a[1]+b[1])/2+dx*k),QPointF(*b))
    return path


def lettering(scene,text,font,halo,color,y=0,width=3):
    path=QPainterPath()
    path.addText(0,0,font,text)
    path.translate(-path.boundingRect().center().x(),y)
    return [scene.addPath(path,QPen(QColor(halo),width)),scene.addPath(path,QPen(Qt.PenStyle.NoPen),QColor(color))]


def symbol(d):
    """Convert one of the shared M/L/Z marker outlines."""
    points=[QPointF(float(x),float(y)) for x,y in re.findall(r"(-?\d+) (-?\d+)",d)]
    path=QPainterPath(points[0])
    for p in points[1:]:
        path.lineTo(p)
    path.closeSubpath()
    return path


class Map(QGraphicsView):
    selected=pyqtSignal(str)
    reading=pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setScene(QGraphicsScene(self))
        self.setSceneRect(0,0,860,554)
        self.setRenderHints(QPainter.RenderHint.Antialiasing|QPainter.RenderHint.SmoothPixmapTransform)
        self.setTransformationAnchor(self.ViewportAnchor.AnchorUnderMouse)
        self.setDragMode(self.DragMode.ScrollHandDrag)
        self.setBackgroundBrush(QColor("#e4e7eb"))
        self.setMouseTracking(True)
        self.meta={}
        self.contours=True
        self.biomes=True
        self.web=None
        self.tales=[]
        self.threads=[]
        self.layers={"sites":True,"wild":True,"stops":True,"roads":True,"districts":True,"stories":True,"ties":False}
        self.active=""
        self.current_image=None
        self.items_by_key={}
        self.small_labels=[]
        self.spokes=None
        self.whole=True

    def resizeEvent(self,event):
        super().resizeEvent(event)
        if self.whole:
            self.fit()

    def fit(self):
        self.whole=True
        self.fitInView(self.sceneRect(),Qt.AspectRatioMode.KeepAspectRatio)
        self.detail()

    def detail(self):
        """Name the small sites only once there is room to read them."""
        close=self.transform().m11()>=LABEL_ZOOM
        for item in self.small_labels:
            item.setVisible(close)

    def zoom(self,k):
        if .18<self.transform().m11()*k<14:
            self.whole=False
            self.scale(k,k)
            self.detail()

    def wheelEvent(self,event):
        self.zoom(1.2 if event.angleDelta().y()>0 else 1/1.2)

    def mousePressEvent(self,event):
        self.down=event.position()
        super().mousePressEvent(event)

    def mouseReleaseEvent(self,event):
        super().mouseReleaseEvent(event)
        if (event.position()-self.down).manhattanLength()<6:
            for item in self.items(event.position().toPoint()):
                if item.data(0):
                    self.selected.emit(item.data(0))
                    break

    def mouseMoveEvent(self,event):
        super().mouseMoveEvent(event)
        if self.meta.get("topography"):
            p=self.mapToScene(event.position().toPoint())
            if self.sceneRect().contains(p):
                i=round(p.x()/4)+terrain.W*round(p.y()/554*(terrain.H-1))
                self.reading.emit(f"{self.z[i]:,} m")

    def mark(self,key):
        self.active=key
        self.ring.setVisible(key in self.items_by_key and not key.startswith("story."))
        if key in self.items_by_key:
            self.ring.setPos(*self.items_by_key[key])
        # Tie a major place to its own sites, whichever of them is selected.
        path=QPainterPath()
        local=[p for layer,k in (("districts","districts"),("wild","nooks")) if self.layers[layer] for p in self.meta.get(k,[])]
        if local:
            parent=next((p["parent"] for p in local if p["id"]==key),key)
            home=next((p for p in self.meta.get("sites",[])+self.meta.get("wild",[]) if p["id"]==parent),None)
            for p in local if home else []:
                if p["parent"]==parent:
                    path.moveTo(home["x"],home["y"])
                    path.lineTo(p["x"],p["y"])
        self.spokes.setPath(path)
        for item in self.threads:
            self.scene().removeItem(item)
        self.threads=[]
        spots=self.spots
        if self.web:
            everything=[(a,k,b) for a,k,b in self.web.pairs() if k!="clue"] if self.layers["ties"] else []
            chosen=[(key,k,b) for k,b in self.web.lines(key)]
            chosen+=[(key,"echo",e["there"] if e["here"]==key else e["here"]) for e in self.meta.get("echoes",[]) if key in (e["here"],e["there"])]
            for strong,edges in ((False,everything),(True,chosen)):
                count={}
                for a,kind,b in edges:
                    if a==b or a not in spots or b not in spots:
                        continue
                    n=count[frozenset((a,b))]=count.get(frozenset((a,b)),0)+1
                    pen=QPen(QColor(ties.COLORS[kind]),2.4 if strong else 1.3)
                    if kind in ("clue","echo"):
                        pen=QPen(QColor(ties.COLORS[kind]),1.6,Qt.PenStyle.DotLine)
                    line=self.scene().addPath(bend(spots[a],spots[b],.1+.07*n),pen)
                    line.setOpacity(.95 if strong else .6)
                    line.setZValue(-1)
                    self.threads.append(line)

    def follow(self,places):
        """Show one event as a numbered line through its places."""
        self.mark("")
        spots=[self.spots[k] for k in places]
        scene=self.scene()
        for a,b in zip(spots,spots[1:]):
            for color,width in (("#fff4d8",5),("#e2572b",2.6)):
                self.threads.append(scene.addPath(bend(a,b,.12),QPen(QColor(color),width)))
        for n,(x,y) in enumerate(spots,1):
            badge=[scene.addEllipse(-8,-8,16,16,QPen(QColor("#fff4d8"),1.4),QColor("#e2572b")),
                   *lettering(scene,str(n),QFont("Sans Serif",7,QFont.Weight.Bold),"#e2572b","#ffffff",3.5,.5)]
            for item in badge:
                item.moveBy(x+13,y-13)
            self.threads.extend(badge)
        for item in self.threads:
            item.setZValue(5)
        xs,ys=zip(*spots)
        self.ensureVisible(min(xs)-20,min(ys)-20,max(xs)-min(xs)+40,max(ys)-min(ys)+40)

    def tell(self,scene):
        """Name each region's story and join the steps of the main one."""
        beats=[self.spots[p] for p,_,_ in self.tales[0]["beats"] if p in self.spots]
        for a,b in zip(beats,beats[1:]):
            if a!=b:
                scene.addPath(bend(a,b,.12),QPen(QColor(60,25,10,150),6.5)).setZValue(-1.5)
                scene.addPath(bend(a,b,.12),QPen(QColor("#ffcf4d"),3.4)).setZValue(-1.4)
        for (x,y),numeral in zip(beats,("I","II","III","IV")):
            for item in [scene.addEllipse(-8,-8,16,16,QPen(QColor("#5a2a0c"),1.4),QColor("#ffcf4d")),
                         *lettering(scene,numeral,QFont("Serif",7,QFont.Weight.Bold),"#ffcf4d","#4a1f06",3.5,.5)]:
                item.moveBy(x+15,y-15)
                item.setZValue(3)
        for t in self.tales:
            font=QFont("Serif",12 if t["main"] else 10,QFont.Weight.Bold)
            font.setItalic(True)
            halo,color=("#4a1606","#ffd970") if t["main"] else ("#2b1c33","#f6e6ff")
            for item in lettering(scene,("★ " if t["main"] else "")+t["title"],font,halo,color,0,4):
                item.moveBy(t["x"],t["y"])
                item.setData(0,t["id"])
                item.setToolTip(t["short"])
                item.setCursor(Qt.CursorShape.PointingHandCursor)
                item.setZValue(4)
            self.items_by_key[t["id"]]=(t["x"],t["y"])

    def draw(self,meta,rows,allowed=None,web=None,tales=()):
        self.meta=meta or {}
        self.web,self.tales,self.threads=web,tales,[]
        self.spots={p["id"]:(p["x"],p["y"]) for k in ("sites","wild","stops","districts","nooks") for p in self.meta.get(k,[])}
        self.items_by_key={}
        scene=self.scene()
        scene.clear()
        self.small_labels=[]
        self.spokes=scene.addPath(QPainterPath(),QPen(QColor("#fff3cf"),1.4,Qt.PenStyle.DotLine))
        self.spokes.setZValue(-1)
        self.ring=scene.addEllipse(-21,-21,42,42,QPen(QColor("#ffb24b"),3))
        self.ring.setZValue(6)
        self.ring.hide()
        data=self.meta.get("topography")
        if not data:
            text=scene.addText("Generate a new world to create terrain.")
            text.setDefaultTextColor(QColor("#23262b"))
            return
        args=data["seed"],data["form"],data["sea"]
        self.z=terrain.grid(*args)[1]
        key=(args,self.biomes,self.contours,tuple((p["x"],p["y"],p["biome"]) for p in meta["sites"]))
        if key!=self.current_image:
            image=relief(meta,self.biomes,self.contours)
            self.background=QPixmap.fromImage(ImageQt(image).copy())
            self.current_image=key
        backdrop=scene.addPixmap(self.background)
        backdrop.setScale(.5)
        backdrop.setZValue(-3)
        if self.layers["roads"]:
            for stop in meta["stops"]+meta.get("beyond",[]):
                path=QPainterPath(QPointF(*stop["path"][0]))
                for x,y in stop["path"][1:]:
                    path.lineTo(x,y)
                scene.addPath(path,QPen(QColor("#f9e8c5"),3)).setZValue(-2)
                scene.addPath(path,QPen(QColor("#874928"),1.6,Qt.PenStyle.DashLine)).setZValue(-2)
        for layer,color in [("districts",""),("nooks",""),("wild","#6f3c79"),("stops","#ae4d1e"),("sites","#173f39")]:
            if not self.layers["wild" if layer=="nooks" else layer]:
                continue
            for i,p in enumerate(meta.get(layer,[]),1):
                name=rows[p["id"]]["label"]
                x,y=p["x"],p["y"]
                opacity=.34 if layer in ("sites","districts") and allowed is not None and p["id"] not in allowed else 1
                items=[]
                pen=QPen(QColor("#fff5db"),2)
                if layer=="sites":
                    items.append(scene.addEllipse(-15,-15,30,30,pen,QColor(color)))
                    number=scene.addSimpleText(str(i),QFont("Sans Serif",10,QFont.Weight.Bold))
                    number.setBrush(QColor("white"))
                    number.setPos(-number.boundingRect().width()/2,-number.boundingRect().height()/2)
                    items.append(number)
                    title=QPainterPath()
                    title.addText(0,0,QFont("Serif",10,QFont.Weight.Bold),name)
                    title.translate(-title.boundingRect().width()/2,32 if y<420 else -21)
                    items.append(scene.addPath(title,QPen(QColor("#fdf2cf"),3)))
                    items.append(scene.addPath(title,QPen(Qt.PenStyle.NoPen),QColor("#203d32")))
                elif layer in ("districts","nooks"):
                    tint,d=SHAPES[p["kind"]]
                    # An invisible disc keeps small symbols easy to click.
                    items.append(scene.addEllipse(-8,-8,16,16,QPen(Qt.PenStyle.NoPen),QColor(0,0,0,1)))
                    if p.get("aside"):
                        items.append(scene.addEllipse(-8.5,-8.5,17,17,QPen(QColor("#fff5db"),1),QColor("#f3c34f")))
                    items.append(scene.addPath(symbol(d),QPen(QColor("#fff5db"),2.4)))
                    items.append(scene.addPath(symbol(d),QPen(Qt.PenStyle.NoPen),QColor(tint)))
                    title=QPainterPath()
                    title.addText(0,0,QFont("Serif",5),name)
                    # The two places near a discovery sit side by side, so one name goes above.
                    title.translate(-title.boundingRect().width()/2,-11 if p["id"].startswith("nook.") and p["id"].endswith(".0") else 14)
                    names=[scene.addPath(title,QPen(QColor("#fdf2cf"),1.8)),
                           scene.addPath(title,QPen(Qt.PenStyle.NoPen),QColor("#3b3226"))]
                    self.small_labels.extend(names)
                    items.extend(names)
                elif layer=="stops":
                    item=scene.addRect(-6,-6,12,12,pen,QColor(color))
                    item.setRotation(45)
                    items.append(item)
                else:
                    shape=QPainterPath(QPointF(0,-11))
                    for xy in [(3,-3),(11,0),(3,3),(0,11),(-3,3),(-11,0),(-3,-3)]:
                        shape.lineTo(*xy)
                    shape.closeSubpath()
                    items.append(scene.addPath(shape,pen,QColor(color)))
                    names=lettering(scene,name,QFont("Serif",8 if p.get("tale") else 6),"#fdf2cf","#4d1f5a",23,2.6)
                    items.extend(names)
                    if not p.get("tale"):
                        self.small_labels.extend(names)
                for item in items:
                    item.moveBy(x,y)
                    item.setData(0,p["id"])
                    item.setToolTip(name)
                    item.setOpacity(opacity)
                    item.setCursor(Qt.CursorShape.PointingHandCursor)
                self.items_by_key[p["id"]]=(x,y)
        if self.tales and self.layers["stories"]:
            self.tell(scene)
        self.detail()
        self.mark(self.active)
