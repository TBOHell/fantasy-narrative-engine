"""Write a whole world to one PDF or web page, with maps drawn by the desktop map."""
from base64 import b64encode
from html import escape
from pathlib import Path

from PyQt6.QtCore import QBuffer,QByteArray,QIODevice,QMarginsF,QRectF,QSizeF,Qt,QUrl
from PyQt6.QtGui import (QAbstractTextDocumentLayout,QColor,QFont,QImage,QPageLayout,QPageSize,QPainter,QPalette,QPdfWriter,
                         QTextBlockFormat,QTextCursor,QTextDocument,QTextFormat,QTextTable)

import compendium,stories,ties
from desktop_map import Map

SHEET="""
h1{font-size:25pt;color:#163e39}h2{font-size:17pt;color:#163e39;margin-top:18px;margin-bottom:3px}
h3{font-size:13pt;color:#6f3c1c;margin-top:15px;margin-bottom:2px}h4{font-size:8.5pt;color:#6b6250;margin-top:9px;margin-bottom:1px}
p{margin-top:3px;margin-bottom:4px}.note{color:#6b6250;font-size:9pt}td,th{font-size:8.5pt}li{margin-bottom:2px}
"""
WIDTH,HEIGHT=640,944  # one page of text, in points of the layout


class Pictures:
    """Draws each map once, on request."""
    def __init__(self,doc,trace):
        self.meta=(trace.get("graph") or {}).get("atlas") or {}
        self.rows={r["record_id"]:r for r in doc["record_snapshot"]}
        self.web=ties.Web(doc,self.meta) if self.meta.get("web") else None
        self.tales=stories.overview(doc,self.meta,self.web) if self.web else []
        self.map=Map()
        self.map.draw(self.meta,self.rows,None,self.web,self.tales)
        self.images={}

    def draw(self,name):
        if not self.meta.get("topography"):
            return None
        area=QRectF(0,0,860,554)
        close=name.startswith("near:")
        if close:
            p=next(p for p in self.meta["sites"] if p["id"]==name[5:])
            w,h=250,161
            area=QRectF(min(max(p["x"]-w/2,0),860-w),min(max(p["y"]-h/2,0),554-h),w,h)
        self.map.layers["ties"]=name=="ties"
        self.map.mark(name[5:] if close else "")
        if close:
            for item in self.map.threads:
                item.hide()
        for item in self.map.small_labels:
            item.setVisible(close)
        image=QImage(1720 if not close else 1250,1108 if not close else 805,QImage.Format.Format_RGB32)
        image.fill(QColor("#163e39"))
        painter=QPainter(image)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        self.map.scene().render(painter,QRectF(image.rect()),area)
        painter.end()
        self.images[name]=image
        return image


def web_page(doc,trace):
    pictures=Pictures(doc,trace)
    def show(name):
        image=pictures.draw(name)
        if image is None:
            return ""
        data=QByteArray()
        buffer=QBuffer(data)
        buffer.open(QIODevice.OpenModeFlag.WriteOnly)
        image.save(buffer,"JPG",88)
        return f'<img alt="Map" src="data:image/jpeg;base64,{b64encode(bytes(data)).decode()}">'
    return compendium.page(doc,trace,show)


def pdf(doc,trace,path):
    pictures=Pictures(doc,trace)
    def show(name):
        image=pictures.draw(name)
        width=WIDTH if not name.startswith("near:") else 520
        return f'<p><img src="map:{escape(name)}" width="{width}" height="{round(width*image.height()/image.width())}"></p>' if image else ""
    headings,body=compendium.build(doc,trace,show)
    title=trace["brief"]["title"]
    text=QTextDocument()
    text.setDocumentMargin(0)
    text.setDefaultFont(QFont("Serif",10))
    text.setDefaultStyleSheet(SHEET)
    text.setPageSize(QSizeF(WIDTH,HEIGHT))
    for name,image in pictures.images.items():
        text.addResource(QTextDocument.ResourceType.ImageResource,QUrl("map:"+name),image)
    body=body.replace("<h1 ",'<h1 style="page-break-before:always" ')
    body=body.replace('<h2 id="map-ties"','<h2 style="page-break-before:always" id="map-ties"')
    listed=[h for h in headings if h[0]<3]

    rows="".join(f'<tr><td>{"&nbsp;"*6 if level>1 else ""}{"<b>" if level==1 else ""}{escape(t)}{"</b>" if level==1 else ""}</td>'
                     f'<td align="right">000</td></tr>' for level,t,k in listed)
    text.setHtml(f'<h1>{escape(title)}</h1><p class="note">Everything in this world: its stories, maps, places, people and events.</p>'
                 f'<table width="100%" cellpadding="1">{rows}</table>{body}')

    layout=text.documentLayout()

    def on_page(block):
        return int(layout.blockBoundingRect(block).top()//HEIGHT)+1

    def keep_together():
        """Move a heading at the foot of a page to the page of the text it belongs to."""
        block=text.begin()
        while block.isValid():
            first=block
            while block.isValid() and block.blockFormat().headingLevel():
                block=block.next()
            if block.isValid() and block!=first and on_page(first)<int((layout.blockBoundingRect(block).top()+18)//HEIGHT)+1:
                form=QTextBlockFormat()
                form.setPageBreakPolicy(QTextFormat.PageBreakFlag.PageBreak_AlwaysBefore)
                QTextCursor(first).mergeBlockFormat(form)
            block=block.next()

    def locate():
        """The page each heading landed on."""
        found={}
        block=text.begin()
        while block.isValid():
            names=[]
            part=block.begin()
            while not part.atEnd():
                names.extend(part.fragment().charFormat().anchorNames())
                part+=1
            for n in names:
                found.setdefault(n,on_page(block))
            block=block.next()
        return found
    keep_together()
    # Qt loses track of the length after such edits, so lay everything out afresh.
    text.setPageSize(QSizeF(WIDTH,HEIGHT+1))
    text.pageCount()
    text.setPageSize(QSizeF(WIDTH,HEIGHT))
    text.pageCount()
    numbers=locate()
    contents=next(f for f in text.rootFrame().childFrames() if isinstance(f,QTextTable))
    for n,(_,_,key) in enumerate(listed):
        cell=contents.cellAt(n,1)
        cursor=cell.firstCursorPosition()
        cursor.movePosition(QTextCursor.MoveOperation.EndOfBlock,QTextCursor.MoveMode.KeepAnchor)
        cursor.insertText(str(numbers[key]))
    writer=QPdfWriter(str(path))
    writer.setTitle(title)
    writer.setCreator("Worldbook")
    writer.setResolution(200)
    writer.setPageLayout(QPageLayout(QPageSize(QPageSize.PageSizeId.A4),QPageLayout.Orientation.Portrait,QMarginsF(17,15,17,15),QPageLayout.Unit.Millimeter))
    painter=QPainter()
    if not painter.begin(writer):
        raise ValueError("Could not write to "+str(path))
    scale=min(writer.width()/WIDTH,writer.height()/(HEIGHT+24))
    painter.scale(scale,scale)
    context=QAbstractTextDocumentLayout.PaintContext()
    context.palette.setColor(QPalette.ColorRole.Text,QColor("#26251f"))
    footer=QFont("Serif")
    footer.setPixelSize(11)
    count=text.pageCount()
    for n in range(count):
        if n:
            writer.newPage()
        painter.save()
        painter.translate(0,-n*HEIGHT)
        context.clip=QRectF(0,n*HEIGHT,WIDTH,HEIGHT)
        painter.setClipRect(context.clip)
        text.documentLayout().draw(painter,context)
        painter.restore()
        painter.setFont(footer)
        painter.setPen(QColor("#6b6250"))
        painter.drawText(QRectF(0,HEIGHT+6,WIDTH,16),Qt.AlignmentFlag.AlignHCenter,f"{title}   ·   {n+1}")
    if not painter.end():
        raise ValueError("Could not finish "+str(path))
    return count


def write(doc,trace,path):
    """Returns the number of pages, or None for a web page."""
    if str(path).lower().endswith(".pdf"):
        return pdf(doc,trace,path)
    Path(path).write_text(web_page(doc,trace),encoding="utf8")
