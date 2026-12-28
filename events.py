"""Events that can happen all over the world, in three steps at three places.

Every place gets a series of at least five. There is no upper limit, and settlements get more.
Which event happens where depends on the seed only, so new terrain never rewrites them.
"""
from collections import defaultdict
from random import Random
import moods
import naming
import voices
import re
import roots
from composer import record,link
from happenings import EVENTS
from motifs import plausible
from semantics import check,payload

DENSITY={"five":"At least 5 at every place","seven":"At least 7 at every place","ten":"At least 10 at every place"}
LEAST={"five":5,"seven":7,"ten":10}
EXTRA=3  # further events at every major place
STAKE="what the people there stand to lose"
DRY=re.compile(r"\b(dig|digging|dug|holes?|mud|muddy|landslip|carts?|carters?|goats?|horse|footprints?|road|axle|tree|ground|barrier|mule|riders|spade|frost|bees|stream|fire)\b")


def fill(text,names):
    """Put live names into a text. A name with an article loses its capital inside a sentence."""
    def name(m):
        value=names[m[1]]
        start=m.start()==0 or re.search(r"[.!?:]\s$|“$",text[:m.start()])
        return "the "+value[4:] if value.startswith("The ") and not start else value
    return re.sub(r"\{(\w+)\}",name,text)


def fit(need,group,text,dry):
    """How closely a place suits a step: 0 when it does not."""
    words=need.split()
    if dry and DRY.search(text):
        return 0
    if group in words:
        return 4
    if group not in ("town","road","wild") and "sub" in words:
        return 3
    if group!="town" and "out" in words:
        return 2
    return 1 if "any" in words else 0


def generate(doc,brief,sites,stops,wild,local,nooks,web,layout):
    density=brief["direction"].get("events","five")
    check(density in DENSITY,"unknown number of events")
    rng=Random("events:"+brief["seed"])
    voice=voices.chosen(brief)
    size=LEAST[density]*(len(sites)+len(stops)+len(wild)+len(local)+len(nooks))+EXTRA*len(sites)
    pool=moods.pick(brief,[e for e in voices.allowed(voice,EVENTS) if plausible(brief,e)],size//3,"events")
    wait=moods.later(brief,pool,len(pool)*3//5,"events")
    # A narrator starts with their own.
    first=[2 if voices.own(voice,e) else 0 for e in pool]
    group={p["id"]:"town" for p in sites}
    group.update({p["id"]:"road" for p in stops})
    group.update({p["id"]:"wild" for p in wild})
    group.update({p["id"]:p["kind"] for p in local+nooks})
    root={p["id"]:p.get("parent",p["id"]) for p in sites+stops+wild+local+nooks}
    # A stop between islands is on the water.
    wet={p["id"] for p in stops} if layout=="islands" else set()
    need={k:LEAST[density]+(EXTRA if g=="town" else 0) for k,g in group.items()}
    order=sorted(group)
    fits=[[{k:s for k in order if (s:=fit(kinds,group[k],text,k in wet))} for kinds,text in e["steps"]] for e in pool]
    used=[0]*len(pool)
    here=defaultdict(list)
    told=defaultdict(set)
    lives=defaultdict(list)
    for k,home in web.home.items():
        lives[home].append(k)
    tied=defaultdict(list)
    for a,_,b,_ in web.edges:
        tied[a].append(b)
        tied[b].append(a)
    busy=dict.fromkeys(web.home,0)
    out=[]
    while True:
        most=max(need.values())
        if most<=0:
            break
        place=rng.choice([k for k in order if need[k]==most])
        choices=[((moods.worn(pool[n],used[n])+wait[n])*3-first[n]-fits[n][s][place]+rng.random()*1.5,n,s) for n in range(len(pool)) if n not in told[place]
                 for s in range(3) if place in fits[n][s]]
        chosen=None
        for _,n,s in sorted(choices):
            spots=[None]*3
            spots[s]=place
            # Fill the most particular steps first, so that "any" takes what is left.
            for t in sorted((t for t in range(3) if t!=s),key=lambda t:len(fits[n][t])):
                roots={root[k] for k in spots if k}
                options=[(need[k]*2+fits[n][t][k]*.5+(3 if root[k] not in roots else 0)+rng.random()*2,k)
                         for k in fits[n][t] if k not in spots and n not in told[k]]
                if not options:
                    break
                spots[t]=max(options)[1]
            if all(spots):
                chosen=n,spots
                break
        check(chosen,"no event fits "+place)
        n,spots=chosen
        event=pool[n]
        text=" ".join(t for _,t in event["steps"])+event["behind"]+event["either"]+event["other"]+event["after"]
        # Someone from the last event at this place is likely to turn up in the next one.
        people=[]
        if "{who}" in text or "{other}" in text:
            known=[p for k in spots if here[k] for p in out[here[k][-1]]["people"]]
            near=[p for k in spots for p in lives[root[k]]]
            who=min(dict.fromkeys(known+near) or busy,key=lambda p:busy[p]-(2 if p in known else 0)+rng.random())
            people.append(who)
            if "{other}" in text:
                friends=[p for p in tied[who] if p!=who] or [p for p in busy if p!=who]
                people.append(min(friends,key=lambda p:busy[p]+rng.random()))
            for p in people:
                busy[p]+=1
        key=f"event.{len(out)}"
        record(doc,key,"type.thread",event["title"],"home",dict(steps=[t for _,t in event["steps"]],
            **{k:event[k] for k in ("behind","either","other","after")}),{"origin":"connections-v1"})
        for k in spots:
            link(doc,key,"targets",k)
        for p in people:
            link(doc,key,"participant",p)
        for before in dict.fromkeys(here[k][-1] for k in spots if here[k]):
            link(doc,f"event.{before}","affects",key)
        for k in spots:
            here[k].append(len(out))
            told[k].add(n)
            need[k]-=1
        used[n]+=1
        out.append(dict(id=key,places=spots,people=people))
    return out


class Book:
    """The events of one world, read back with live names."""
    def __init__(self,rows,meta,web):
        self.rows,self.meta,self.web=rows,meta,web
        self.events={e["id"]:e for e in meta.get("events",[])}
        self.series=defaultdict(list)
        for e in self.events.values():
            for k in e["places"]:
                self.series[k].append(e["id"])

    def __bool__(self):
        return bool(self.events)

    def title(self,key):
        return self.rows[key]["label"]

    def where(self,key):
        return " → ".join(self.rows[k]["label"] for k in self.events[key]["places"])

    def names(self,e):
        names={slot:self.rows[k]["label"] for slot,k in zip("abc",e["places"])}
        people=[self.rows[k]["label"] for k in e["people"]]
        names.update(who=people[0] if people else "",other=people[-1] if people else "")
        return names

    def at(self,place):
        """The series at one place, as (event, title, what happens here)."""
        found=[]
        for key in self.series.get(place,()):
            e=self.events[key]
            step=payload(self.rows[key])["steps"][e["places"].index(place)]
            found.append((key,self.title(key),fill(step,self.names(e))))
        return found

    def tell(self,key):
        """One event in full. `behind` onward is for the author, not the travelers."""
        e=self.events[key]
        body=payload(self.rows[key])
        names=self.names(e)
        steps=[(k,fill(t,names)) for k,t in zip(e["places"],body["steps"])]
        kept=[(title,fill(body[k],names)) for k,title in
              (("behind","what is behind it"),("either","one way it could go"),("other","another way"),("after","what stays afterward"))]
        risk=roots.stake(self.meta,self.rows,e["places"][0])
        if risk:   # before the last line, which other code reads as what stays afterward
            kept.insert(3,(STAKE,risk))
        people=[(f"{self.web.of(k)}",self.web.home[k]) for k in e["people"]]
        if len(e["people"])==2:
            people+=[(self.web.sentence(t),None) for t in self.web.edges if {t[0],t[2]}==set(e["people"])]
        return dict(title=self.title(key),steps=steps,kept=kept,people=people,follows=self.follows(key))

    def follows(self,key):
        """What could happen next at its places, as (event, text)."""
        then={}
        for place in self.events[key]["places"]:
            series=self.series[place]
            n=series.index(key)+1
            if n<len(series):
                then.setdefault(series[n],[]).append(place)
        found=[]
        for after,places in then.items():
            names=[self.rows[p]["label"] for p in places]
            slots=" and ".join("{x%d}"%n for n in range(len(names)))
            text=fill("Next at "+slots+": ",{f"x{n}":name for n,name in enumerate(names)})+self.title(after)+"."
            shared=[self.rows[p]["label"] for p in self.events[key]["people"] if p in self.events[after]["people"]]
            if shared:
                text+=" "+naming.tidy(" and ".join(shared))+(" are" if len(shared)>1 else " is")+" part of that too."
            found.append((after,text))
        return found
