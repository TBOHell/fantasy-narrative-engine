"""How people survive where nobody should be able to live.

Every harsh land in a world gets one way of living, shared by all its settlements: what they gather there,
how, and what it costs them. The way then runs through the rest of the world. It replaces the ordinary
line about the place and its work, neighbors sell what comes from it, and it brings an event and a small
scene of its own. The texts are in `ways_hot`, `ways_cold` and `ways_wet`.

Everything here has its own random numbers and comes last, so the rest of a world stays the same.
"""
from random import Random
import patterns
from composer import link,record
from events import fill
from semantics import check,payload
from ways_cold import WAYS as COLD
from ways_hot import WAYS as HOT
from ways_wet import WAYS as WET

WAYS={w["key"]:w for w in HOT+COLD+WET}
HARSH=list(dict.fromkeys(w["land"] for w in WAYS.values()))
MODES={"auto":"Match the kind of fantasy","magic":"Fantastical ways","possible":"Strange, but without magic","plain":"Ordinary ways only"}
TITLES=("How people survive here","What strangers get wrong")   # what `at` adds to a page of daily life
FROM="What comes from the harsh lands"


def named(lands):
    """Every way as a choice, by the land it belongs to."""
    return {"":"Surprise me",**{k:f'{lands[w["land"]][0]}: {w["title"]}' for k,w in WAYS.items()}}


def land(data):
    """The land that a chosen way needs, if there is one."""
    way=data.get("way","")
    return WAYS[way]["land"] if way and data.get("ways","auto")!="plain" else None


def allowed(brief):
    mode=brief["direction"].get("ways","auto")
    check(mode in MODES,"unknown way of living")
    magic=brief["themes"]["fantasy"] not in ("grounded","low")
    fits={"auto":lambda w:magic or not w["odd"],"magic":lambda w:w["odd"],"possible":lambda w:not w["odd"],"plain":lambda w:False}[mode]
    return [w for w in WAYS.values() if fits(w) and not (brief["godless"] and patterns.GODS.search(str(w)))]


def generate(doc,brief,sites,roads,stops,wild,local,happenings,scenes):
    """Give each harsh land its way, and add the way's event and scene to those of the world."""
    pool=allowed(brief)
    picked=brief["direction"].get("way","") if land(brief["direction"]) else ""
    lives={p["id"]:p["biome"] for p in sites}
    out=[]
    for biome in dict.fromkeys(lives.values()):
        # A land has numbers of its own, so that nothing chosen for one land changes another.
        rng=Random(f'livelihoods:{brief["seed"]}:{biome}')
        options=[w for w in pool if w["land"]==biome]
        way=rng.choice(options) if options else None
        if picked and WAYS[picked]["land"]==biome:
            way=WAYS[picked]
        if not way:
            continue
        towns=[k for k,b in lives.items() if b==biome]
        near=[(a,b) for ends in roads for a,b in (ends,ends[::-1]) if lives[a]==biome!=lives[b]]
        key=f"way.{len(out)}"
        record(doc,key,"type.thread",way["title"],"home",{k:way[k] for k in ("odd","how","cost","work","custom","mistake","trade")},{"origin":"connections-v1"})
        for k in towns:
            link(doc,key,"targets",k)
        sells={}
        for a,b in near:
            sells.setdefault(b,a)
        out.append(dict(id=key,way=way["key"],land=biome,places=towns,sells=sells))
        if brief.get("events"):
            home,other=rng.choice(near) if near else (rng.choice(towns),None)
            other=other or rng.choice([k for k in lives if k!=home])
            # The third place is out in the same land if the world has one there.
            out_there=([p["id"] for p in wild if p["biome"]==biome] or [p["id"] for p in local if p["parent"]==home]
                       or [p["id"] for p in stops if home in (p["source"],p["target"])] or [p["id"] for p in wild+stops]
                       or [k for k in lives if k not in (home,other)])
            e,places=way["event"],[home,other,rng.choice(out_there)]
            event=f"event.{len(happenings)}"
            record(doc,event,"type.thread",e["title"],"home",dict(steps=[e[k] for k in "abc"],
                **{k:e[k] for k in ("behind","either","other","after")}),{"origin":"connections-v1"})
            for k in places:
                link(doc,event,"targets",k)
            link(doc,key,"affects",event)
            happenings.append(dict(id=event,places=places,people=[]))
        if brief.get("meetings"):
            scene,place=f"meeting.{len(scenes)}",rng.choice(towns)
            record(doc,scene,"type.thread",way["scene"]["title"],"home",{k:way["scene"][k] for k in ("scene","behind","one","two","after")},{"origin":"connections-v1"})
            link(doc,scene,"targets",place)
            link(doc,key,"affects",scene)
            scenes.append(dict(id=scene,place=place))
    return out


def of(meta,rows,place):
    """How people live at one place, as a dict of texts, or None where the ordinary ways will do."""
    w=next((w for w in meta.get("ways",[]) if place in w["places"]),None)
    if w:
        return dict(payload(rows[w["id"]]),title=rows[w["id"]]["label"],land=w["land"],id=w["id"])


def daily(meta,rows,place,life):
    """A page of daily life, rewritten for the way people live there: (title, text, where it points to)."""
    way=of(meta,rows,place)
    if way:
        own={"Making a living":way["work"],"A local custom":way["custom"]}
        life=[(title,own.pop(title,text),to) for title,text,to in life]
        life=[(TITLES[0],way["how"]+" "+way["cost"],None),*life,*((t,x,None) for t,x in own.items()),(TITLES[1],way["mistake"],None)]
    for w in meta.get("ways",[]):
        if place in w["sells"]:
            home=w["sells"][place]
            life=life+[(FROM,fill(payload(rows[w["id"]])["trade"],dict(p=rows[home]["label"])),home)]
    return life


def describe(sites,meta,rows,habits):
    """Put the way of living into the description, in place of the ordinary habit of that land."""
    for key,site in sites.items():
        way=of(meta,rows,key)
        if way:
            site["way"]=way["title"]
            site["description"]=site["description"].replace(" People here "+habits[site["biome"]][2]+".","")+" "+way["how"]
