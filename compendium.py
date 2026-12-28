"""Everything in one world as a single document: maps, stories, places, people, events and data."""
from html import escape
import atlas
import connections
import customs
import direction
import discoveries
import districts
import echoes
import environments
import events
import journal
import meetings
import lore
import outcomes
import patterns
import roots
import stories
import themes
import ties
import world
from graph_view import graph_text
from naming import tidy
from semantics import payload

STYLE="""
body{margin:0;background:#e9e3d2;color:#2b2a24;font:17px/1.55 Georgia,serif}
main{max-width:820px;margin:auto;padding:40px 6vw;background:#fffdf6}
h1{font-size:34px;margin:70px 0 12px;border-bottom:3px solid #97613b;color:#163e39}h2{font-size:26px;margin:46px 0 6px;color:#163e39}h3{font-size:20px;margin:30px 0 4px;color:#6f3c1c}
h4{font:bold 13px system-ui;text-transform:uppercase;letter-spacing:.05em;color:#6b6250;margin:20px 0 4px}
p{margin:7px 0}.note{color:#6b6250;font-size:15px}img,svg{max-width:100%;height:auto;display:block}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #d8ceb4;padding:5px 7px;text-align:left;vertical-align:top}
nav a{display:block;color:#163e39;text-decoration:none}nav .in{padding-left:24px;font-size:15px}a{color:#8a4320}
@media print{body,main{background:none;padding:0}h1{break-before:page}h2,h3,h4{break-after:avoid}}
"""


class Book:
    """Collects headings as it goes, so that a contents list can be made from them."""
    def __init__(self):
        self.html=[]
        self.headings=[]

    def head(self,level,title,key=""):
        anchor=key or f"part-{len(self.headings)}"
        self.headings.append((level,title,anchor))
        self.html.append(f'<h{level} id="{anchor}"><a name="{anchor}"></a>{escape(title)}</h{level}>')

    def label(self,title):
        self.html.append(f"<h4>{escape(title)}</h4>")

    def say(self,*lines,note=False):
        for text in lines:
            if text:
                self.html.append(f'<p{" class=note" if note else ""}>{escape(str(text))}</p>')

    def titled(self,title,text):
        title=title.capitalize() if title.isupper() else title[:1].upper()+title[1:]
        self.html.append(f"<p><b>{escape(title)}.</b> {escape(text)}</p>")

    def list(self,items,ordered=False):
        tag="ol" if ordered else "ul"
        self.html.append(f"<{tag}>"+"".join(f"<li>{escape(t)}</li>" for t in items)+f"</{tag}>")

    def table(self,heads,rows):
        self.html.append('<table width="100%" cellpadding="4"><tr>'+"".join(f'<th align="left">{escape(h)}</th>' for h in heads)+"</tr>"
            +"".join("<tr>"+"".join(f"<td>{escape(str(c))}</td>" for c in row)+"</tr>" for row in rows)+"</table>")

    def picture(self,html):
        if html:
            self.html.append(html)


PART=("where it begins","where it goes on","where it ends")


def height(p):
    return f'{p["elevation"]:,} m' if p["elevation"]>0 else "at sea"


def build(doc,trace,picture=lambda name:""):
    """Return (headings, html). `picture` gives the markup for "world", "ties" or "near:<place>"."""
    out=Book()
    brief=trace["brief"]
    meta=(trace.get("graph") or {}).get("atlas") or {}
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    sites,groups=atlas.resolve(doc,meta) if meta else ({},{})
    web=ties.Web(doc,meta) if meta.get("web") else None
    tales=stories.overview(doc,meta,web) if web else []
    book=events.Book(rows,meta,web) if web else None
    scenes=meetings.Book(rows,meta)
    motifs=patterns.Reader(rows,meta)
    numbers={k:n for n,k in enumerate(book.events,1)} if book else {}
    name=lambda k:rows[k]["label"]

    def at(text,place):
        """Add the place when the text does not already name it."""
        return text if name(place).removeprefix("The ") in text else f"{text} ({name(place)})"

    def writing(p):
        """The author's own words."""
        page=payload(rows[p["page"]]) if p.get("page") in rows else {}
        for field,title in (("cast","Your characters"),("prose","Your story and lore")):
            if page.get(field,"").strip():
                out.label(title)
                out.html.append("<p>"+escape(page[field].strip()).replace("\n","<br>")+"</p>")

    def around(key):
        """Ties, clues, connections and events at one place."""
        if not web:
            return
        lines=[t for t,_ in web.around(key)]+web.loyal(key)
        if lines:
            out.label("Ties and secrets")
            out.list(lines)
        leads=web.leads(key)
        if leads:
            out.label("Clues")
            out.list([at(t,other) for t,other in leads])
        found=echoes.found(meta,rows,web,key)
        if found:
            out.label("Connections")
            out.list([f"{echoes.TITLES[kind]}: {at(t,other)}" for kind,t,other in found])
        for k in scenes.at(key):
            m=scenes.tell(k)
            out.titled(m["title"],m["scene"])
            out.say(m["behind"],*(f"{label}: {text}" for label,text in m["ways"].values()),m["after"],note=True)
        series=book.at(key)
        if series:
            out.label("What can happen here")
            # The Events section tells them in full, so a place only says which ones pass through it, and when.
            out.list([f"{title} (Event {numbers[k]}, {PART[book.events[k]['places'].index(key)]})" for k,title,_ in series])

    def features(key):
        """What sets one place apart."""
        for title,text,story,_ in motifs.at(key):
            out.titled(title,text+(f" ({name(story)})" if story else ""))

    def small(p,level):
        key=p["id"]
        out.head(level,name(key),key)
        if "path" in p:
            line=f'{"Sea crossing" if p["elevation"]<=0 else "Wayside stop"} between {tidy("at "+name(p["source"]))[3:]} and {tidy("at "+name(p["target"]))[3:]}'
        elif "parent" in p:
            line=("Small story, " if p.get("aside") else "")+p["kind"]+tidy(" near "+name(p["parent"]))
            line=line[0].upper()+line[1:]
        else:
            line="Independent discovery"
        out.say(line+", "+height(p),note=True)
        body=payload(rows[key])
        out.say(body["story"],"" if "owner" in p else outcomes.task(body.get("task") or "")[0])
        shown,kept=discoveries.parts(p,rows)
        out.say(*(t for _,t in shown))
        if "owner" in p:
            out.say(*districts.context(p,rows),note=True)
        features(key)
        for title,text in kept:
            out.titled(title,text)
        around(key)
        writing(p)

    if tales:
        if motifs:
            out.head(1,"What this world is about")
        for n,t in enumerate(tales[0]["themes"]):
            out.head(2,t["title"],t["id"])
            out.say("Another theme" if n else "The main theme",note=True)
            out.say(t["idea"]+" "+t["question"])
            out.list([at(text,place) for place,text in t["signs"]])
        out.head(1,"The stories")
        for t in tales:
            out.head(2,t["title"],t["id"])
            out.say("The main story" if t["main"] else "Regional story, "+environments.BIOMES[t["tale"]][0],note=True)
            out.say(t.get("premise") if t["main"] else "",t["text"],t.get("bridge"))
            for title,text in t["life"]:
                out.titled(title,text)
            for place,title,text in t["beats"]:
                out.titled(title,at(text,place))
            out.titled("Witness",t["witness_text"])
            if t["land"]:
                out.titled(t["land"][0],t["land"][1]+" "+t["land"][2])
            if t["turns"]:
                out.label("Turns this story could take")
            for stage,title,text,choice,place,_ in t["turns"]:
                out.titled(f"{stage}: {title}",at(text+" "+choice,place))
            for p in t.get("plots",[]):
                out.titled(p["title"],p["text"])
            writing(t)
    if meta.get("sagas"):
        saga=journal.Journal(doc,meta,web,book,tales)
        if saga.deeds:
            out.head(1,"What has happened")
            out.list(saga.told(),ordered=True)
            if saga.news:
                out.label("Meanwhile")
                out.list([n["text"] for n in saga.news])
        waiting=[k for k in saga.grown if saga.status(k)=="open"]
        if waiting:
            out.head(2,"What has grown out of it")
        for k in waiting:
            out.titled(saga.title(k),saga.tell(k)["text"])
        out.head(1,"Long stories")
        out.say("Each has several steps and several endings. Some are closed at first, and some follow another.",note=True)
        for k in saga.sagas:
            t=saga.everything(k)
            out.head(2,t["title"],k)
            out.say(t["cause"],note=True)
            out.say(t["hook"])
            for n,place,text,choices,lock in t["steps"]:
                out.titled(f"{n}. {name(place)}",text)
                out.say("Closed at first. "+lock if lock else "",note=True)
                out.list(choices)
            out.label("Endings")
            for title,text in t["ends"]:
                out.titled(title,text)
    if meta:
        out.head(1,"The maps")
        out.head(2,"The whole world")
        out.picture(picture("world"))
        out.say("Numbers are major places. Diamonds are stops on the road, stars are independent discoveries, and small symbols are local sites; gold ones hold a small story.",note=True)
        ties_map=picture("ties") if web else ""
        if ties_map:
            out.head(2,"Who is tied to whom","map-ties")
            out.picture(ties_map)
            out.html.append('<p class="note">'+" · ".join(f'<span style="color:{ties.COLORS[k]}">━</span> {t}' for k,t in
                (("kin","family"),("owes","debt"),("rival","rivals"),("trusts","trust"),("suspects","suspicion"),("teaches","teaching")))+"</p>")
    out.head(1,"The world")
    for source in (themes.render(doc),world.project(doc),connections.connections(doc)):
        out.say(*source.values())
    if meta.get("sites"):
        s=customs.sky(meta)
        out.titled(customs.SKY,f"{s['what']} {s['why']} {s['living']}")
    told,stakes={},set()   # what the book has said already
    if sites:
        out.head(1,"The places")
    for n,(key,p) in enumerate(sites.items(),1):
        out.head(2,f'{n}. {p["name"]}',key)
        out.say(", ".join(x for x in (p["kind"],environments.BIOMES[p["biome"]][0] if "biome" in p else "",height(p) if "elevation" in p else "",p.get("way")) if x),note=True)
        out.picture(picture("near:"+key))
        about,life=lore.page(meta,rows,key,p["description"],told)
        out.say(about,p.get("opening"))
        if life:
            out.label("Daily life")
        for title,text,_ in life:
            out.titled(title,text)
        deeper=roots.book(meta,rows,key)
        if deeper:
            out.label(roots.HEAD)
        for title,text in deeper:
            out.titled(title,text)
        q=roots.quarrel(meta,rows,key)
        if q:
            out.titled(roots.QUARREL+": "+q["title"],q["text"])
            for title,text in q["kept"][1:]:
                out.titled(title.capitalize(),text)
        features(key)
        here=[t["title"]+"".join(f" ({title[0].lower()+title[1:]})" for place,title,_ in t["beats"] if place==key) for t in tales if key in t["places"]]
        if here:
            out.titled("Stories that pass through here","; ".join(here)+".")   # told in full under The stories
        if p.get("characters"):
            out.label("Local people")
            out.list(p["characters"])
        if p["goals"]:
            out.label("Objectives")
        for g in p["goals"]:
            links="; ".join(f'{e["relation"].lower()} {e["title"]} ({e["owner"]})' for e in g["related"])
            out.titled(f'{groups[g["owner"]]}: {g["title"]}'+(" (done)" if g["status"]=="done" else ""),
                       " ".join(x for x in (g["reason"],g["context"],links[:1].upper()+links[1:]+"." if links else "") if x))
        out.label("Roads")
        out.list([name(k)+(": "+p["crossings"][k] if k in p.get("crossings",{}) else "") for k in p["exits"]])
        around(key)
        writing(p)
        for d in meta.get("districts",[]):
            if d["parent"]==key:
                small(d,3)
    if meta.get("wild"):
        out.head(1,"Independent discoveries")
    for p in meta.get("wild",[]):
        small(p,2)
        for nook in meta.get("nooks",[]):
            if nook["parent"]==p["id"]:
                small(nook,3)
    if meta.get("stops"):
        out.head(1,"On the road")
    for p in meta.get("stops",[]):
        small(p,2)
    if book:
        out.head(1,"Events")
        out.say("Each event moves through three places. Use them in any order, or not at all.",note=True)
        for key in book.events:
            t=book.tell(key)
            out.head(3,f'{numbers[key]}. {t["title"]}',key)
            out.say(book.where(key),note=True)
            out.list([text for _,text in t["steps"]],ordered=True)
            who=[text for text,home in t["people"] if home]
            if who:
                out.titled("Who","; ".join(who)+".")
            out.say(*(text for text,home in t["people"] if not home))
            for title,text in t["kept"]:
                if text not in stakes:
                    out.titled(title,text)
                if title==events.STAKE:
                    stakes.add(text)
            for after,text in t["follows"]:
                out.say(f"{text} (Event {numbers[after]})",note=True)
    if web:
        out.head(1,"People, ties and clues")
        out.table(("Person","Home","Sides with"),[(name(k),name(home),name(web.side[k]) if k in web.side else "") for k,home in web.home.items()])
        out.label("Ties")
        out.list([web.sentence(e) for e in web.edges])
        out.label("Clues")
        out.list([c[2] for c in web.clues])
    out.head(1,"Data")
    out.head(2,"How this world was made")
    out.table(("Setting","Value"),[("Seed",brief["seed"]),("Community",brief["people"]),("Revision",doc["revision"]),*direction.display(doc,brief)])
    if meta:
        out.head(2,"Every place")
        table=[]
        for title,layer in (("Major place","sites"),("Local site","districts"),("Discovery","wild"),("Near a discovery","nooks"),("Stop","stops")):
            for p in meta.get(layer,[]):
                table.append((name(p["id"]),title,p.get("kind","").title(),name(p["parent"]) if "parent" in p else "",
                              height(p) if "elevation" in p else "",f'{p["x"]}, {p["y"]}',len(book.series[p["id"]]) if book else ""))
        out.table(("Name","Type","Kind","Belongs to","Elevation","Map position","Events"),table)
    lines=list(graph_text(doc))
    if lines:
        out.head(2,"What follows from what")
        out.list(lines)
    return out.headings,"".join(out.html)


def page(doc,trace,picture,style=""):
    """The whole document as one self-contained web page."""
    headings,body=build(doc,trace,picture)
    title=escape(trace["brief"]["title"])
    contents="".join(f'<a href="#{escape(k)}"{" class=in" if level>1 else ""}>{escape(t)}</a>' for level,t,k in headings if level<3)
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{style}{STYLE}</style><main><h1>{title}</h1><nav>{contents}</nav>{body}</main></html>"""
