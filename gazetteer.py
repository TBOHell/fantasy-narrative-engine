"""Seeded character and scene prompts with separate, revisioned author pages."""
from random import Random
from html import escape
from composer import record,link
from repository import encode
from semantics import payload,check
import lore
import naming

COUNT={"one":"One contact per place","three":"Three locals per place","five":"Five locals per place"}
FIRST="Ari Brin Cali Daro Esme Fenn Grey Hal Ilya Jo Kiri Linn Moss Nell Olen Pip Quin Ren Sela Tavi Una Vale Wren Yara Zev".split()
LAST="Finch Shore Bracken Vale Reed Pike Glass Wold Thorne Harrow Rook Marsh March Kestrel Fox Bell Lark Ash Alder Salt".split()
TRADES=["copyist","apprentice","storyteller","surveyor","cook","healer","courier","weaver","guide","scribe","carpenter","potter"]
WANTS=["wants to buy back a family heirloom","is looking for a missing sibling","needs a witness to an old agreement",
       "wants to keep the last public well open","hopes to apprentice far from home","is collecting songs nobody sings anymore",
       "owes a traveler a favor","wants to return a stolen instrument","is trying to find a home for three orphaned foxes",
       "wants to speak at the next council","is hiding the price of a recent bargain","needs a partner for a risky journey"]
SCENES={
 "Home":("innkeeper","At breakfast {a} sets a bowl at the one empty seat. The place has been paid for, a year in advance, by {b} of {place}. Today someone asks for the key."),
 "Market":("weighmaster","The last delivery is light by exactly the weight of a child. {a} checks the scale twice. In the straw lies a tiny pair of shoes bearing the mark of {b} from {place}."),
 "Mill":("millwright","At first light {a} stops the wheel. The grain is full of little paper boats, each folded from a letter addressed to {b} at {place}. One is still dry enough to read."),
 "Storehouse":("storekeeper","A second lock has appeared on the granary door. {a} has one key. The other is on the way to {place} in the pocket of {b}."),
 "Ruin":("stone reader","A fresh rubbing lies beneath a stone where {a} left a blank sheet last night. It shows the route to {place}, right down to the doorstep of {b}."),
 "Lookout":("weather watcher","From the tower {a} sees three columns of smoke above {place}. The last time that signal appeared, {b} arrived alone, carrying a cradle."),
 "Crossing":("route keeper","The register lists {b} of {place} twice this morning, once in each direction. {a} remembers letting only one traveler through. The signatures belong to different hands."),
 "Observatory":("signal keeper","The lamp goes dark just as {a} receives an answer from {place}. It is the private signal of {b}, who swore never to use it again."),
 "Resource":("gatherer","Under the first basket of the morning, {a} finds a ledger of everything taken from this place. The last entry is tomorrow’s, signed by {b} of {place}."),
 "Outpost":("relay captain","{a} unties the packet from {place}. Instead of orders it holds a hand-drawn portrait of {b} and a request for safe conduct in a stranger’s name."),
 "Camp":("tracker","{a} counts the bedrolls again. There is one more than there are people. Inside it is a coat last seen on {b} at {place}."),
 "Anchorage":("dockmaster","An empty boat bumps against the pilings. {a} recognizes the knots that {b} taught the children of {place}. Someone has cut a new name into the bow."),
 "Sanctuary":("keeper of guests","The visitor book lies open to a page torn nearly in half. {a} smooths it flat. Beneath a message from {b} at {place} is a list of people due to arrive before dark.")}
OPENINGS={"pass":"By noon, snow has closed the high path.","islands":"The tide is turning, and the warning bells on the reef have gone quiet.",
          "neck":"Both border gates open at once, for the first time in years.","plain":"A line of empty carts blocks the road."}


def populate(doc,brief,pins,anchor):
    rng=Random("residents:"+brief["seed"])
    names=[a+" "+b for a in FIRST for b in LAST if a!=b]
    rng.shuffle(names)
    plain=naming.people(rng) if brief.get("plain") else None
    density=brief.get("direction",{}).get("population","one")
    check(density in COUNT,"invalid population")
    origin={"origin":"connections-v1"}
    motives=[]
    for i,pin in enumerate(pins):
        pin["cast"]=[]
        jobs=[SCENES[pin["kind"]][0]]+rng.sample(TRADES,4)
        if plain and "biome" in pin:
            local=[t for t in naming.LANDS[pin["biome"]][1] if t!=jobs[0]]
            jobs[1:]=rng.sample(local,3)+jobs[1:2]
        if brief.get("lore"):
            # Every motive is used once before any comes back.
            if len(motives)<5:
                motives+=rng.sample(WANTS+lore.WANTS,len(WANTS+lore.WANTS))
            wants=[motives.pop(0) for _ in range(5)]
        else:
            wants=rng.sample(WANTS,5)
        for j in range({"one":1,"three":3,"five":5}[density]):
            key=f"resident.{i}.{j}"
            record(doc,key,"type.being",plain(jobs[j]) if plain else names.pop(),"home",dict(trade=jobs[j],desire=wants[j]),origin)
            anchor(key,pin["id"])
            pin["cast"].append(key)
        page=f"page.{i}"
        pin["page"]=page
        record(doc,page,"type.thread","Author page","home",{"prose":"","cast":""},{"origin":"author"})
        link(doc,page,"targets",pin["id"])


def describe(rows,sites,layout,fitted=False):
    for key,s in sites.items():
        if "cast" not in s:
            continue
        chars=[rows[k] for k in s["cast"]]
        s["characters"]=[r["label"]+("" if payload(r)["trade"] in r["label"] else ", "+payload(r)["trade"]+",")+" "+payload(r)["desire"]+"." for r in chars]
        dest=sites[s["exits"][0]]
        first=chars[0]["label"]
        other=rows[dest["cast"][0]]["label"]
        scene=s.get("scene",SCENES[s["kind"]][1]).format(a=first,b=other,place=dest["name"])
        if s["kind"]=="Crossing":
            opening="By noon, the crossing is blocked at both ends." if fitted and layout=="pass" else OPENINGS[layout]
            scene=opening+" "+scene
        s["opening"]=naming.tidy(scene)
        s["author"]=payload(rows[s["page"]])


def edit(doc,trace,form):
    atlas=(trace.get("graph") or {}).get("atlas",{})
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    for pin in atlas.get("sites",[])+atlas.get("wild",[])+atlas.get("stops",[])+atlas.get("districts",[])+atlas.get("nooks",[])+atlas.get("stories",[]):
        if "page" not in pin:
            continue
        key=pin["page"]
        page=rows[key]
        body=payload(page)
        for field,limit in (("prose",30000),("cast",3000)):
            value=form.get(key+"."+field,body[field]).replace("\r\n","\n")
            check(len(value)<=limit,"author page too long")
            body[field]=value
        page["body_json"]=encode(body)


def panel(site,live):
    if "page" not in site:
        return ""
    text='<div class="scene"><small>Opening scene · writing prompt</small><p>'+escape(site["opening"])+'</p></div>'
    text+='<small>People here</small>'+''.join('<p>'+escape(line)+'</p>' for line in site["characters"])
    for k,title,limit in (("cast","Your characters",3000),("prose","Your story & lore",30000)):
        value=escape(site["author"][k])
        if live:
            text+=f'<label>{title}<textarea rows="{2 if k=="cast" else 5}" maxlength="{limit}" name="{site["page"]}.{k}" placeholder="Write here…">{value}</textarea></label>'
        elif value:
            text+=f'<small>{title}</small><p style="white-space:pre-wrap">{value}</p>'
    if live:
        text+='<button class="small page-save" name="action" value="save" formaction="/#atlas">Save world &amp; writing</button>'
    return text
