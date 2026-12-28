"""Puts the two hundred patterns of `motifs` into one world.

Themes belong to the whole world, turns to its stories, lands to its environments and features to
its major places. Which ones appear depends on the seed only, so new terrain never rewrites them.
"""
from collections import defaultdict
from random import Random
import re
from composer import record,link
import genres
from events import fill
from motifs import plausible,THEMES,STAGES,TURNS,LANDS,PLACES
from repository import encode
from semantics import check,payload
from ties import Web

DENSITY={"few":"A light touch","normal":"Some at every place","many":"As many as fit"}
# themes, features at each major place, turns in the main story, turns in each regional story
AMOUNT={"few":(1,.5,3,1),"normal":(3,1,5,2),"many":(5,2,5,3)}
MIDDLE=("early","trial","reversal","low")
GODS=re.compile(r"\b(god|gods|goddess|shrine|temple|priest|priests|holy|prayer|prayers)\b",re.I)


def slug(name):
    return re.sub(r"[^a-z]+","-",name.lower().replace("’","")).strip("-")


CHOICES={"open":"Choose from seed",**{slug(t["name"]):t["name"] for t in THEMES}}


def words(entry):
    return " ".join(v if isinstance(v,str) else " ".join(v) for v in entry.values() if not isinstance(v,int))


def permitted(brief,entries):
    """Magic and gods only appear in worlds that have them."""
    return [e for e in entries if plausible(brief,e) and not (brief["godless"] and GODS.search(words(e)))]


def suits(entry,biome):
    return entry["ground"]=="any" or biome in entry["ground"].split()


def title(entry):
    return entry.get("title") or entry["name"]


def body(entry):
    return {k:entry[k] for k in ("idea","question","signs","text","stir","choice") if k in entry}


def alternatives(brief,m,sites):
    """Every pattern that could stand in for one that is already in the world."""
    pool=dict(theme=THEMES,land=LANDS,place=PLACES).get(m["group"]) or TURNS[m["stage"]]
    if m["group"] in ("land","place"):
        ground=m["biome"] if m["group"]=="land" else next(p["biome"] for p in sites if p["id"]==m["places"][0])
        pool=[e for e in pool if suits(e,ground)]
    return permitted(brief,pool)


def replace(doc,brief,m,entry,sites,web):
    """Put another pattern where one was. Places stay the same, and so do people where they can."""
    key=m["id"]
    rng=Random(f'{brief["seed"]}:{key}:{title(entry)}')
    def cast(text,place,before):
        if not re.search(r"\{(who|other)\}",text):
            return []
        who=before or rng.choice(next((p["cast"] for p in sites if p["id"]==place),None) or sorted(web.home))
        if "{other}" not in text:
            return [who]
        tied=sorted({b if a==who else a for a,_,b,_ in web.edges if who in (a,b)}-{who})
        return [who,rng.choice(tied or [p for p in sorted(web.home) if p!=who])]
    if m["group"]=="theme":
        m["signs"]=[(cast(text,k,None) or [None])[0] for text,k in zip(entry["signs"],m["places"])]
        m["people"]=[p for p in m["signs"] if p]
    elif m["group"]!="land":
        m["people"]=cast(words(body(entry)),m["places"][0],m["first"])
    row=next(r for r in doc["record_snapshot"] if r["record_id"]==key)
    row.update(label=title(entry),body_json=encode(body(entry)))
    doc["record_link"]=[e for e in doc["record_link"] if (e["from_record_id"],e["link_kind"])!=(key,"participant")]
    for p in dict.fromkeys(m["people"]):
        link(doc,key,"participant",p)


def swap(doc,trace,key):
    """Exchange one pattern for the next that fits, and leave the rest of the world alone."""
    meta=(trace.get("graph") or {}).get("atlas") or {}
    m=next((m for m in meta.get("motifs",[]) if m["id"]==key),None)
    check(m,"nothing to swap here")
    brief=trace["brief"]
    labels={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
    used={labels[o["id"]] for o in meta["motifs"] if o is not m}
    pool=alternatives(brief,m,meta["sites"])
    Random(brief["seed"]+key).shuffle(pool)
    names=[title(e) for e in pool]
    at=names.index(labels[key])
    entry=next((e for e in pool[at+1:]+pool[:at] if title(e) not in used),None)
    check(entry,"nothing else fits here")
    replace(doc,brief,m,entry,meta["sites"],Web(doc,meta))
    brief["swaps"]={**brief.get("swaps",{}),key:title(entry)}
    return doc,trace


def generate(doc,brief,sites,tales,web):
    data=brief["direction"]
    density,pinned=data.get("motifs","normal"),data.get("theme","open")
    check(density in DENSITY,"unknown number of patterns")
    check(pinned in CHOICES,"unknown theme")
    count,features,main_turns,side_turns=AMOUNT[density]
    rng=Random("patterns:"+brief["seed"])
    allowed=lambda entries:permitted(brief,entries)
    biome={p["id"]:p["biome"] for p in sites}
    cast={p["id"]:p["cast"] for p in sites}
    tied=defaultdict(list)
    for a,_,b,_ in web.edges:
        tied[a].append(b)
        tied[b].append(a)
    busy=dict.fromkeys(web.home,0)
    visits=dict.fromkeys(biome,0)
    out=[]

    def people(text,choices):
        """Whoever has had the least to do so far, and somebody tied to them."""
        found=[]
        if "{who}" in text or "{other}" in text:
            who=min(choices,key=lambda p:busy[p]+rng.random())
            found.append(who)
            if "{other}" in text:
                others=[p for p in tied[who] if p!=who] or [p for p in busy if p!=who]
                found.append(min(others,key=lambda p:busy[p]+rng.random()))
        for p in found:
            busy[p]+=1
        return found

    def quiet(choices):
        place=min(choices,key=lambda k:visits[k]+rng.random())
        visits[place]+=1
        return place

    def add(group,entry,places=(),who=(),affects=None,first=None,**more):
        key=f"motif.{group}.{sum(m['group']==group for m in out)}"
        record(doc,key,"type.thread",title(entry),"home",body(entry),{"origin":"connections-v1"})
        for k in dict.fromkeys(places):
            link(doc,key,"targets",k)
        for p in dict.fromkeys(who):
            link(doc,key,"participant",p)
        if affects:
            link(doc,key,"affects",affects)
        out.append(dict(id=key,group=group,places=list(places),people=list(who),first=who[0] if who else first,**more))

    main=tales[0]
    chosen=rng.sample(allowed(THEMES),count)
    if pinned!="open":
        first=next(t for t in THEMES if slug(t["name"])==pinned)
        chosen=[first]+[t for t in chosen if t is not first][:count-1]
    else:
        fitting=[t for t in allowed(THEMES) if slug(t["name"]) in genres.chosen(brief)["themes"]]
        if fitting:
            first=Random("genre theme:"+brief["seed"]).choice(fitting)
            chosen=[first]+[t for t in chosen if t is not first][:count-1]
    for n,theme in enumerate(chosen):
        # The leading theme shows itself where the main story happens.
        first=quiet(main["places"] if not n else list(biome))
        places=[first,quiet([k for k in biome if k!=first])]
        who=[(people(text,cast[k]) or [None])[0] for text,k in zip(theme["signs"],places)]
        add("theme",theme,places,[p for p in who if p],main["id"] if not n else None,signs=who)

    pool=allowed(LANDS)
    used=set()
    for t in tales:
        fits=[e for e in pool if e["title"] not in used and (suits(e,t["tale"]))]
        land=max(fits,key=lambda e:rng.random()+.3*("any" not in e["ground"]))
        used.add(land["title"])
        add("land",land,affects=t["id"],story=t["id"],biome=t["tale"])

    pool=allowed(PLACES)
    used=set()
    keys=[p["id"] for p in sites]
    rounds=[keys]*features if features>=1 else [keys[::2]]
    for n,places in enumerate(rounds):
        # The places with the fewest choices go first.
        fits={k:[e for e in pool if suits(e,biome[k])] for k in places}
        for k in sorted(places,key=lambda k:len(fits[k])):
            free=[e for e in fits[k] if e["title"] not in used]
            check(free or n,"no feature fits "+k)
            if not free:
                continue
            e=max(free,key=lambda e:rng.random()+.3*("any" not in e["ground"]))
            used.add(e["title"])
            add("place",e,[k],people(e["text"]+e["stir"],cast[k]))

    used=set()
    for t in tales:
        end=(t["lair"] or t["places"][-1]) if t["main"] else (t["lair"] or t["places"][0])
        amount=main_turns if t["main"] else side_turns
        stages=[*sorted(rng.sample(MIDDLE,amount-1),key=MIDDLE.index),"ending"] if amount>1 else [rng.choice(list(STAGES))]
        # The main story also passes through its first, second and third steps.
        road=t["places"]+([keys[0],keys[1],keys[4]] if t["main"] else [])
        spots=[k for k in dict.fromkeys(road) if k!=end] or [k for k in biome if k!=end]
        for stage in stages:
            fits=allowed(TURNS[stage])
            turn=rng.choice([e for e in fits if e["title"] not in used] or fits)
            used.add(turn["title"])
            place=end if stage=="ending" else quiet(spots)
            who=people(turn["text"]+turn["choice"],[t["witness"]] if stage=="ending" else cast[place])
            add("turn",turn,[place],who,t["id"],story=t["id"],stage=stage,lair=end,first=t["witness"] if stage=="ending" else None)
    # The author's own exchanges come last, so that they never move anything else.
    for m in out:
        chosen=brief.get("swaps",{}).get(m["id"])
        if chosen:
            replace(doc,brief,m,next(e for e in alternatives(brief,m,sites) if title(e)==chosen),sites,web)
    return out


class Reader:
    """The patterns of one world, read back with live names."""
    def __init__(self,rows,meta):
        self.rows=rows
        self.items=meta.get("motifs",[])

    def __bool__(self):
        return bool(self.items)

    def of(self,group,**match):
        return [m for m in self.items if m["group"]==group and all(m.get(k)==v for k,v in match.items())]

    def name(self,key):
        return self.rows[key]["label"] if key else ""

    def read(self,m,field,place=None,who=None):
        people=m["people"] if who is None else [who]
        names=dict(place=self.name(place or (m["places"] or [None])[0]),lair=self.name(m.get("lair")),
                   who=self.name(people[0]) if people else "",other=self.name(people[-1]) if people else "")
        return fill(field,names)

    def themes(self):
        """Each theme as its name, idea, question and signs; a sign is (place, text)."""
        found=[]
        for m in self.of("theme"):
            body=payload(self.rows[m["id"]])
            signs=[(k,self.read(m,text,k,who or "")) for text,k,who in zip(body["signs"],m["places"],m["signs"])]
            found.append(dict(id=m["id"],title=self.name(m["id"]),idea=body["idea"],question=body["question"],signs=signs))
        return found

    def land(self,biome):
        """What sets a whole environment apart, as (title, text, what is happening now, id)."""
        for m in self.of("land",biome=biome):
            body=payload(self.rows[m["id"]])
            return self.name(m["id"]),body["text"],body["stir"],m["id"]

    def turns(self,story):
        """The turns of one story in order, as (stage, title, text, choice, place, id)."""
        found=[]
        for m in self.of("turn",story=story):
            body=payload(self.rows[m["id"]])
            found.append((STAGES[m["stage"]],self.name(m["id"]),self.read(m,body["text"]),self.read(m,body["choice"]),m["places"][0],m["id"]))
        return found

    def at(self,place):
        """Everything shown at one place, as (heading, text, related page or None, id)."""
        found=[]
        for m in self.of("place"):
            if place in m["places"]:
                body=payload(self.rows[m["id"]])
                found.append((self.name(m["id"]),self.read(m,body["text"])+" "+self.read(m,body["stir"]),None,m["id"]))
        for t in self.themes():
            found+=[("A sign of the theme “"+t["title"]+"”",text,None,t["id"]) for k,text in t["signs"] if k==place]
        for m in self.of("turn"):
            if place in m["places"]:
                body=payload(self.rows[m["id"]])
                found.append((STAGES[m["stage"]]+": "+self.name(m["id"]),
                              self.read(m,body["text"])+" "+self.read(m,body["choice"]),m["story"],m["id"]))
        return found
