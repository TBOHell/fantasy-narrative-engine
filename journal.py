"""Long stories, what opens them, and a memory of everything that has been settled.

The only thing stored about a playthrough is the list of outcomes in the record `progress`. What is
open, what is closed and why is worked out from that list, so an outcome can be taken back. Stories
that grow out of others are kept with the outcome they came from, and go when it goes.

By default every story is kept and none runs by itself: an ending can only open others. With the pace
set to "normal" or "quick", which is not offered yet, the world does not wait. After each outcome a story that nobody has taken up may move on by itself or
come to nothing, and an ending may push another story forward or stop it. Some stories are only
seen when an earlier one has ended in a certain way, so no playthrough shows all of them. What the
world did is kept with the outcome that set it off.

Nothing can lock itself out: a story is only ever opened by events, small stories, discoveries, the
main story, or a long story with a lower number, and all but the hidden endings have a way in that
does not depend on how the other story went.
"""
from collections import defaultdict
from copy import copy
from random import Random
import re
import aftermaths
import atlas
import bonds
import discoveries
import events
import genres
import meetings
import moods
import patterns
import stories
import ties
import voices
from composer import record,link
from repository import encode
from sagas import SAGAS
from semantics import check,payload

DENSITY={"few":"A few · 4","normal":"Several · 8","many":"As many as fit"}
AMOUNT={"few":4,"normal":8,"many":14}
LATER={"few":4,"normal":7,"many":7}
PACE={"none":"Only through their conditions","still":"One ending can open another story"}
# Not offered yet: "normal" and "quick" let stories move on, fade and be stopped without the player.
# How often something happens by itself after an outcome, and after how many outcomes a story counts as left alone.
DRIFT={"none":(0,0),"still":(0,0),"normal":(.4,5),"quick":(.8,3)}
GONE=("fades","stops")
HEARD=3  # one in so many small things is talked about somewhere else


def wording(entry):
    """Everything in a long story that a reader can see."""
    out=[entry["title"],entry["hook"],entry["secret"][1]]
    for s in entry["steps"].values():
        out+=[s["text"],*(c[0] for c in s["choices"])]
    return out+[t for e in entry["ends"].values() for t in e]


def permitted(brief):
    magic=brief["themes"]["fantasy"] not in ("grounded","low")
    return [e for e in moods.allowed(brief,voices.allowed(voices.chosen(brief),SAGAS)) if (magic or not e["odd"]) and not (brief["godless"] and patterns.GODS.search(" ".join(wording(e))))]


def generate(doc,brief,sites,stops,wild,local,nooks,web,happenings,tales,layout):
    density=brief["direction"].get("sagas","normal")
    check(density in DENSITY,"unknown number of long stories")
    check(brief["direction"].get("pace","still") in DRIFT,"unknown pace")
    rng=Random("sagas:"+brief["seed"])
    record(doc,"progress","type.thread","What has happened","home",dict(log=[]),{"origin":"author"})
    every=sites+stops+wild+local+nooks
    group={p["id"]:"town" for p in sites}
    group.update({p["id"]:"road" for p in stops})
    group.update({p["id"]:"wild" for p in wild})
    group.update({p["id"]:p["kind"] for p in local+nooks})
    root={p["id"]:p.get("parent",p["id"]) for p in every}
    wet={p["id"] for p in stops} if layout=="islands" else set()
    cast={p["id"]:p["cast"] for p in sites}
    tied=defaultdict(list)
    for a,_,b,_ in web.edges:
        tied[a].append(b)
        tied[b].append(a)
    busy=dict.fromkeys(sorted(web.home),0)
    visits=dict.fromkeys(sorted(root),0)
    used=set()
    steps=[f"{n}" for n in range(1,len(stories.STEPS)+1)]
    asides=[p["id"] for p in local if p.get("aside")]
    roads={frozenset((p["source"],p["target"])) for p in stops}
    labels={r["record_id"]:r["label"] for r in doc["record_snapshot"]}
    out=[]

    def fresh(options):
        """Something no other lock uses yet, where there is a choice."""
        options=sorted(options)
        pick=rng.choice([k for k in options if k not in used] or options)
        used.add(pick)
        return pick

    def met(people):
        found=[e["id"] for e in happenings if set(e["people"])&set(people)]
        return dict(kind="event",item=fresh(found or [e["id"] for e in happenings]),people=people)

    def lock(n,want,place,people):
        """One way in, or several. The first is what the story is about; any one of them is enough."""
        if want=="ending" and n:
            before=out[rng.randrange(min(n,first))]
            ends=payload(rows[before["id"]])
            end=rng.choice(sorted(set(ends["ends"])-{ends["secret"][2]}))
            return [dict(kind="saga",item=before["id"],end=end),met(people)]
        if want=="saga" and n:
            return [dict(kind="saga",item=out[rng.randrange(min(n,first))]["id"])]
        if want=="small" and asides:
            near=[k for k in asides if root[k]==root[place]]
            return [dict(kind="place",item=fresh(near or asides))]
        if want=="wild" and wild:
            return [dict(kind="place",item=fresh([p["id"] for p in wild]))]
        if want=="near":
            return [dict(kind="near",item=root[place] if root[place] in cast else min(cast,key=lambda k:visits[k]),count=2)]
        if want=="main":
            return [dict(kind="main",item=tales[0]["id"],step=rng.choice(steps[:3]))]
        if want=="grown":
            return [dict(kind="grown",count=2),met(people)]
        return [met(people)]

    pool=permitted(brief)
    rng.shuffle(pool)
    pool=moods.weave(brief,moods.order(brief,pool,"sagas"),rng)
    pool=moods.front(brief,pool)
    pool.sort(key=lambda e:not voices.own(voices.chosen(brief),e))
    # The first stories can be found by anybody. The later ones each come out of an earlier one.
    first=min(AMOUNT[density],len(pool)*2//3)
    rows={}
    gates=["trust","small","ending","near","wild","grown","main"]
    starts=["saga","main","ending","small","near"]
    rng.shuffle(gates)
    rng.shuffle(starts)
    for entry in pool:
        n=len(out)
        if n>=first+LATER[density]:
            break
        before=None
        if n>=first:
            heirs=[s["after"]["item"] for s in out if s["after"]]
            before=min(out,key=lambda s:heirs.count(s["id"])+rng.random()/2)
        text=lambda slot:" ".join(s["text"] for s in entry["steps"].values() if s["at"]==slot)
        fits={slot:{k:s for k in visits if (s:=events.fit(need,group[k],text(slot),k in wet))} for slot,need in entry["needs"].items()}
        spots={}
        for slot in sorted(fits,key=lambda s:len(fits[s])):
            taken={root[k] for k in spots.values()}
            # A story stays around the place where it began, or goes to the next one. Nobody is sent across the land for it.
            close=lambda k:0 if not taken else 3 if root[k] in taken else 2 if any(frozenset((root[k],t)) in roads for t in taken) else -4
            options=[(fits[slot][k]-visits[k]*2+close(k)+(3 if before and k in before["places"].values() else 0)+rng.random()*2,k)
                     for k in fits[slot] if k not in spots.values()]
            if options:
                spots[slot]=max(options)[1]
        if len(spots)<len(fits):
            continue
        near=cast.get(root[spots["a"]]) or list(busy)
        who=rng.choice(before["people"]) if before else min(near,key=lambda p:busy[p]+rng.random())
        known=[p for p in tied[who] if p!=who]
        if brief.get("moods"):
            # Another two people every time, where there are any.
            met_before={frozenset(s["people"]) for s in out}
            known=[p for p in known if frozenset((who,p)) not in met_before] or known
        other=min(known or [p for p in busy if p!=who],key=lambda p:busy[p]+rng.random())
        for k in spots.values():
            visits[k]+=1
        for p in (who,other):
            busy[p]+=1
        key=f"saga.{n}"
        at=lambda step:spots[entry["steps"][step]["at"]]
        locks={entry["gate"]:lock(n,gates[n%len(gates)],at(entry["gate"]),[other,who])}
        # The first stories are open from the beginning. Every second one after that has to be found.
        if n>1 and n%2 and not before:
            locks["start"]=lock(n,starts[n//2%len(starts)],spots["a"],[who])
        if n%3 or not n:
            event=fresh(e["id"] for e in happenings)
            locks["secret"]=[dict(kind="event",item=event,choice=rng.choice(("either","other")),people=[])]
        else:
            locks["secret"]=lock(n,"ending",spots["a"],[who])[:1]
        after=None
        if before:
            ends=payload(rows[before["id"]])["ends"]
            # Without a world that moves by itself, every ending leads on, so that nothing is missed.
            how=[*ends,*GONE] if not DRIFT[brief["direction"].get("pace","still")][0] else GONE if n%2 else rng.sample(sorted(ends),2)
            # A hidden way that asks how the earlier story ended must be able to happen.
            asked=[w["end"] for w in locks["secret"] if w["item"]==before["id"] and w.get("end")]
            after=dict(item=before["id"],how=[*how,*(k for k in asked if k not in how)])
        rows[key]=record(doc,key,"type.thread",entry["title"],"home",
            {k:entry[k] for k in ("hook","steps","ends","gate","secret")},{"origin":"connections-v1"})
        for k in dict.fromkeys(spots.values()):
            link(doc,key,"targets",k)
        for p in (who,other):
            link(doc,key,"participant",p)
        if before:
            link(doc,before["id"],"affects",key)
        for opener in dict.fromkeys(w["item"] for ways in locks.values() for w in ways if w["kind"] not in ("near","grown") and not (before and w["item"]==before["id"])):
            link(doc,opener,"affects",key)
        out.append(dict(id=key,places=spots,people=[who,other],locks=locks,after=after))
    return out


class Journal:
    """One world as it stands: what is open, what is closed, what has ended and what has grown."""
    def __init__(self,doc,meta,web=None,book=None,tales=None,log=None,cache=None):
        self.meta=meta
        self.base=web or ties.Web(doc,meta)
        self.web=copy(self.base)  # what happens may change the ties between people, here and not in the world itself
        self.rows=self.web.rows
        self.book=copy(book) if book else events.Book(self.rows,meta,self.web)
        self.book.web=self.web
        self.tales=tales if tales is not None else stories.overview(doc,meta,self.web)
        self.sagas={s["id"]:s for s in meta.get("sagas",[])}
        self.places={p["id"]:p for k in ("sites","stops","wild","districts","nooks") for p in meta.get(k,[])}
        self.towns=[p["id"] for p in meta.get("sites",[])]
        self.scenes=meetings.Book(self.rows,meta)
        self.near,self.both=cache or ({},{})
        self.step=dict.fromkeys(self.sagas,"start")
        self.past=defaultdict(list)
        self.deeds={}
        self.grown={}
        self.log=[]
        self.news=[]
        self.opened=set()
        self.mine=set()
        self.touched={}
        self.look()
        if "progress" in self.rows:
            for entry in payload(self.rows["progress"])["log"] if log is None else log:
                self.follow(entry)

    def __bool__(self):
        return bool(self.sagas)

    def name(self,key):
        return self.rows[key]["label"]

    def town(self,place):
        """The settlement a place belongs to, or the nearest one."""
        if place not in self.near:
            self.near[place]=self.nearest(place)
        return self.near[place]

    def nearest(self,place):
        place=self.places[place].get("parent",place)
        if place in self.towns:
            return place
        p=self.places[place]
        return min(self.towns,key=lambda k:(self.places[k]["x"]-p["x"])**2+(self.places[k]["y"]-p["y"])**2)

    # What can be settled, and how

    def names(self,key):
        if key in self.sagas:
            s=self.sagas[key]
            return {**{slot:self.name(k) for slot,k in s["places"].items()},"who":self.name(s["people"][0]),"other":self.name(s["people"][1])}
        g=self.grown[key]
        found={slot:self.name(g[slot]) for slot in ("who","other","a","b","side") if g.get(slot)}
        found.update({slot:self.deeds[g[slot]]["title"] for slot in ("new","old") if g.get(slot) in self.deeds})
        if "said" in g:
            kind,item=g["said"]
            found["said"]=self.book.tell(item)["kept"][-1][1] if kind=="event" else self.web.clues[item][2]
        return found

    def look(self):
        """Note when each story could first be taken up."""
        for k in self.sagas:
            if k not in self.touched and k not in self.deeds and not self.unseen(k) and not self.blocked(k):
                self.touched[k]=len(self.log)

    def unseen(self,key):
        """Whether the story that this one comes out of has yet to go the right way."""
        after=self.sagas[key]["after"] if key in self.sagas else None
        return bool(after) and self.deeds.get(after["item"],{}).get("choice") not in after["how"]

    def promised(self,key):
        """Whether a later story is sure to come up, so that it can be announced."""
        after=self.sagas[key]["after"]
        return set(payload(self.rows[after["item"]])["ends"])<=set(after["how"])

    def cause(self,key):
        """What has to happen before a later story comes up."""
        after=self.sagas[key]["after"]
        if not after:
            return ""
        if self.promised(key):
            return f"This comes up when “{self.name(after['item'])}” has ended, however it ends."
        ends=payload(self.rows[after["item"]])["ends"]
        ways=["comes to nothing or is stopped"] if GONE[0] in after["how"] else [f"ends with “{ends[k][0]}”" for k in after["how"]]
        return f"This comes up only if “{self.name(after['item'])}” "+" or ".join(ways)+"."

    def fill(self,text,key):
        return events.fill(text,self.names(key))

    def title(self,key):
        if key in self.grown:
            return self.fill(self.grown[key]["title"],key)
        return self.name(key)

    def ways(self,lock):
        """Each way in, as (is it open, what it takes, where to go for it)."""
        found=[]
        for w in lock:
            item,kind=w.get("item"),w["kind"]
            deed=self.deeds.get(item)
            if kind=="event":
                title=self.book.title(item)
                if "choice" in w:
                    text=f"This needs “{title}” to have gone one way in particular: "+self.endings(item)[w["choice"]]
                else:
                    who=next((p for p in w["people"] if p in self.book.events[item]["people"]),None)
                    text=(events.fill("{who}",{"who":self.name(who)})+" will not say more to a stranger. " if who else "Somebody has to vouch for you first. ")+f"See “{title}” through to the end."
                done=deed and w.get("choice") in (None,deed["choice"])
            elif kind=="place":
                text=events.fill("What you need for this is at {p}. The people there will not part with it until their own trouble is over.",{"p":self.name(item)})
                done=deed
            elif kind=="saga":
                if "end" in w:
                    text=f"This needs “{self.name(item)}” to have ended with “{payload(self.rows[item])['ends'][w['end']][0]}”."
                else:
                    text=f"Somebody from “{self.name(item)}” knows the way in. That story has to end first, however it ends."
                done=deed and w.get("end") in (None,deed["choice"])
            elif kind=="near":
                count=self.settled(item)
                text=events.fill("People at {p} are careful with strangers. ",{"p":self.name(item)})+f"They first want to see you help with {w['count']} things, there or close by ({min(count,w['count'])} so far)."
                done=count>=w["count"]
            elif kind=="main":
                text=f"This waits for the main story to reach “{stories.STEPS[int(w['step'])-1]}”."
                done=item+":"+w["step"] in self.deeds
            else:
                count=sum(d["kind"]=="grown" for d in self.deeds.values())
                text=f"Settle any {w['count']} stories that have grown out of your own choices ({min(count,w['count'])} so far)."
                done=count>=w["count"]
            if deed and not done:
                text+=" It has already gone another way."
            found.append((bool(done),text,item))
        return found

    def settled(self,town):
        return sum(town in {self.town(p) for p in d["places"]} for d in self.deeds.values() if d["kind"]!="main")

    def blocked(self,key):
        """The ways in when a long story is closed where it now stands."""
        step=self.step.get(key)
        if (key,step) in self.opened:
            return []
        lock=self.sagas[key]["locks"].get(step) if key in self.sagas else None
        ways=self.ways(lock) if lock else []
        return [] if any(done for done,_,_ in ways) else [(text,item) for _,text,item in ways]

    def endings(self,key):
        """Both ways that an event, a small story or a discovery can go."""
        if key not in self.both:
            self.both[key]=self.parted(key)
        return self.both[key]

    def parted(self,key):
        if key in self.scenes.all:
            return {k:label for k,(label,_) in self.scenes.tell(key)["ways"].items()}
        if key in self.book.events:
            kept=self.book.tell(key)["kept"][1:3]
        else:
            p=self.places.get(key)
            if not p or p.get("nook") or not ("owner" in p and p.get("aside") or key.startswith("wild.")):
                return {}
            if "either" not in payload(self.rows[key]):
                return {}
            kept=discoveries.parts(p,self.rows)[1][-3:-1]
        return dict(zip(("either","other"),(t for _,t in kept)))

    def choices(self,key):
        """What can be chosen now, as (choice, what it says)."""
        if key in self.deeds:
            return []
        if key in self.sagas:
            if self.unseen(key) or self.blocked(key):
                return []
            body=payload(self.rows[key])
            step=self.step[key]
            found=[(str(n),self.fill(c[0],key)) for n,c in enumerate(body["steps"][step]["choices"])]
            if step==body["secret"][0] and any(done for done,_,_ in self.ways(self.sagas[key]["locks"]["secret"])):
                found.append(("secret",self.fill(body["secret"][1],key)))
            return found
        if key in self.grown:
            return [(k,self.fill(self.grown[key][k][0],key)) for k in ("one","two")]
        if self.tales and key==self.tales[0]["id"]:
            n=self.reached()
            return [(str(n+1),stories.STEPS[n])] if n<len(stories.STEPS) else []
        return list(self.endings(key).items())

    def reached(self):
        return sum(d["kind"]=="main" for d in self.deeds.values())

    def follow(self,entry):
        """Take one outcome into account, if it is still possible. Returns what it settled."""
        key,choice=entry["id"],entry["choice"]
        if entry.get("step") not in (None,self.step.get(key)):
            return None
        said=dict(self.choices(key)).get(choice)
        if said is None:
            return None
        kept=dict(id=key,choice=choice,**({"step":self.step[key]} if key in self.sagas else {}))
        hidden=[k for k in self.sagas if self.unseen(k)]
        deed=self.settle(key,choice,said)
        self.log.append(kept)
        self.mine.add(key)
        if key in self.touched:
            self.touched[key]=len(self.log)
        kept["world"]=[c for c in entry.get("world",[]) if self.happen(c,deed)]
        kept["grown"]=[g for g in entry.get("grown",[]) if all(k in self.deeds for k in g["from"])]
        self.grown.update({g["id"]:g for g in kept["grown"]})
        self.rise(hidden)
        return deed

    def rise(self,hidden):
        for k in hidden:
            if not self.unseen(k):
                self.tell_news("rises",k,self.sagas[k]["after"]["item"],len(self.log))
        self.look()

    def tell_news(self,how,key,by,pick):
        lines=aftermaths.NEWS[how]
        s=self.sagas.get(key)
        names=dict(it=self.name(key),by=self.deeds[by]["title"] if by in self.deeds else self.name(by),
                   who=self.name(s["people"][0]) if s else "Somebody",a=self.name(s["places"]["a"]) if s else "the road")
        text=events.fill(lines[pick%len(lines)],names)
        self.news.append(dict(by=self.log[-1]["id"],id=key,how=how,text=text,at=len(self.log)))
        return text

    def happen(self,change,deed):
        """Something that the world does by itself, if it is still possible."""
        key,how=change["id"],change["how"]
        if key not in self.sagas:
            n=self.reached()
            if str(n)!=change["step"] or n>=len(stories.STEPS)-1:
                return False
            self.settle(key,str(n+1),stories.STEPS[n],True)
            self.tell_news("pushes",key,deed["id"],change["pick"])
            return True
        if key in self.deeds or self.unseen(key) or self.step[key]!=change["step"]:
            return False
        if how=="opens":
            self.opened.add((key,change["step"]))
            self.tell_news(how,key,deed["id"],change["pick"])
        elif how in GONE:
            if self.past[key]:
                return False
            s=self.sagas[key]
            text=self.tell_news(how,key,deed["id"],change["pick"])
            self.deeds[key]=dict(id=key,choice=how,title=self.name(key),text=text,after="",kind="gone",people=s["people"],places=[s["places"]["a"]])
        else:
            if self.blocked(key):
                return False
            text=self.fill(payload(self.rows[key])["steps"][change["step"]]["choices"][int(change["choice"])][0],key)
            self.touched[key]=len(self.log)
            ended=self.settle(key,change["choice"],text,True)
            self.tell_news("ends" if ended else how,key,deed["id"],change["pick"])
        return True

    def settle(self,key,choice,said,alone=False):
        """Write one outcome down. Returns nothing while a long story is still under way."""
        deed=dict(id=key,choice=choice,title=self.title(key),text=said,after="",people=[],places=[])
        if key in self.sagas:
            s,body=self.sagas[key],payload(self.rows[key])
            step=self.step[key]
            then=body["secret"][2] if choice=="secret" else body["steps"][step]["choices"][int(choice)][1]
            self.past[key].append((step,said+(" This happened without you." if alone else "")))
            self.step[key]=then
            if then in body["ends"]:
                title,text=body["ends"][then]
                deed.update(kind="saga",choice=then,text=title+". "+self.fill(text,key),people=s["people"],places=list(s["places"].values()))
            else:
                deed=None
        elif key in self.grown:
            g=self.grown[key]
            deed.update(kind="grown",text=self.fill(g[choice][1],key),people=[g[k] for k in ("who","other") if g.get(k)],places=[g["a"]])
        elif key in self.book.events:
            e=self.book.events[key]
            deed.update(kind="event",after=self.book.tell(key)["kept"][-1][1],people=e["people"],places=e["places"])
        elif key in self.scenes.all:
            m=self.scenes.tell(key)
            deed.update(kind="meeting",text=m["ways"][choice][1],after=m["after"],people=m["people"],places=[m["place"]])
        elif key in self.places:
            contact=self.places[key].get("contact")
            deed.update(kind="place",people=[contact] if contact in self.web.home else [],places=[key])
        else:
            place,title,text=self.tales[0]["beats"][int(choice)-1]
            who=[p for p in self.web.home if self.name(p).removeprefix("The ") in text]
            deed.update(id=key+":"+choice,kind="main",title=title,text=text,people=who[:1],places=[place])
        if deed:
            self.deeds[deed["id"]]=deed
            raw=self.grown[key]["title"] if key in self.grown else self.name(key)
            self.web.edges=bonds.apply(self.web.edges,raw,deed["choice"],deed["people"])
        return deed

    # What the world does by itself, and what grows

    def stir(self,deed,seed,pace):
        """What the newest outcome sets off, and what happens because nobody was looking."""
        rng=Random(f'{seed}:world:{deed["id"]}:{deed["choice"]}:{len(self.log)}')
        out=[]
        def change(key,how,**more):
            c=dict(id=key,how=how,step=self.step[key] if key in self.sagas else str(self.reached()),pick=rng.randrange(12),**more)
            if self.happen(c,deed):
                out.append(c)
        if pace=="none":
            return out
        near={self.town(p) for p in deed["places"]}
        free=lambda:[k for k in self.sagas if k not in self.deeds and k!=deed["id"] and not self.unseen(k)]
        # There is always something left to take up.
        spare=lambda key:any(k!=key and not self.blocked(k) for k in free())
        def ahead(key,how):
            """One step on. The last word in a story that the player has begun is left to them."""
            body=payload(self.rows[key])
            n=rng.randrange(2)
            if body["steps"][self.step[key]]["choices"][n][1] in body["steps"] or key not in self.mine and spare(key):
                change(key,how,choice=str(n))
        if deed["kind"] in ("saga","main") or deed["kind"]=="grown" and rng.random()<.4:
            touching=[k for k in free() if set(self.sagas[k]["people"])&set(deed["people"]) or near&{self.town(p) for p in self.sagas[k]["places"].values()}] or free()
            if not DRIFT[pace][0]:
                shut=[k for k in touching if self.blocked(k)]
                if shut:
                    change(rng.choice(shut),"opens")
            elif deed["kind"]=="saga" and rng.random()<.25:
                change(self.tales[0]["id"],"pushes")
            elif touching:
                key=rng.choice(touching)
                against=any({a,b}&set(deed["people"]) and {a,b}&set(self.sagas[key]["people"]) and kind in ("rival","suspects","parted") for a,kind,b,_ in self.web.edges)
                # Among rivals one story tends to stop another. Among friends it helps.
                if not self.past[key] and spare(key) and rng.random()<(.8 if against else .4):
                    change(key,"stops")
                elif self.blocked(key):
                    change(key,"opens")
                else:
                    ahead(key,"pushes")
        often,idle=DRIFT[pace]
        if not out and rng.random()<often:
            left=[k for k in free() if not self.blocked(k) and len(self.log)-self.touched.get(k,len(self.log))>=idle]
            if left:
                key=min(left,key=lambda k:self.touched[k]+rng.random())
                alone=len(self.log)-self.touched[key]
                if self.past[key] or alone<idle*2 or not spare(key) or rng.random()<.4:
                    ahead(key,"moves")
                else:
                    change(key,"fades")
        return out

    def seeds(self,deed,done):
        """Every situation that the newest outcome makes true, as (rule, details)."""
        web=self.web
        old=[d for d in self.deeds.values() if d is not deed and d["kind"]!="gone"]
        a=self.town(deed["places"][0])
        base=dict(a=a,new=deed["id"],who=deed["people"][0] if deed["people"] else None)
        found=[]
        def add(rule,before=None,**more):
            g={**base,**more}
            if before:
                g.update(old=before["id"],b=more.get("b") or self.town(before["places"][0]))
            g["from"]=[g[k] for k in ("new","old") if g.get(k)]
            found.append((rule,g))
        # Small things are heard about elsewhere, but not every one of them.
        small=[d["id"] for d in self.deeds.values() if d["kind"] in ("meeting","place")]
        if deed["id"] in small and small.index(deed["id"])%HEARD==0 and len(self.towns)>1:
            here=self.places[a]
            near=sorted((k for k in self.towns if k!=a),key=lambda k:(self.places[k]["x"]-here["x"])**2+(self.places[k]["y"]-here["y"])**2)
            for k in near[:3]:
                add("heard",b=k)
        if deed["kind"]=="meeting":
            return found
        if deed["kind"]=="gone":
            add("faded" if deed["choice"]=="fades" else "stopped")
            return found
        if deed["kind"]=="grown":
            add("sequel",old=deed["id"])
        if len(self.deeds)%5==0:
            add("talk")
        for d in old:
            both=[(p,q) for p in deed["people"] for q in d["people"]]
            for p in deed["people"]:
                if p in d["people"]:
                    add("again",d,who=p)
            for x,kind,y,_ in web.edges:
                if (x,y) in both:
                    add(kind,d,who=x,other=y)
                elif (y,x) in both and kind in ("kin","rival","friends","parted"):
                    add(kind,d,who=y,other=x)
            for p,q in both:
                if p!=q and p in web.side and q in web.side:
                    add("allies" if web.side[p]==web.side[q] else "opposed",d,who=p,other=q,side=web.side[p])
            if d["kind"]=="event" and {self.town(k) for k in d["places"]}&{self.town(k) for k in deed["places"]}:
                add("left",d,a=self.town(d["places"][0]),said=["event",d["id"]])
            if d["kind"]==deed["kind"]=="saga":
                add("endings",d)
            if deed["kind"]=="main" and d["kind"]!="main":
                add("main",d)
            if self.town(d["places"][0])==a and self.settled(a)>2:
                add("gathering",d,b=a)
        if len(self.deeds)>2:
            still=[k for k in self.towns if not self.settled(k)]
            if still:
                here=self.places[a]
                add("overlooked",b=min(still,key=lambda k:(self.places[k]["x"]-here["x"])**2+(self.places[k]["y"]-here["y"])**2))
        for p in deed["people"]:
            if web.side.get(p) in done:
                add("power",who=p,side=web.side[p])
        for n,(here,there,_) in enumerate(web.clues):
            if here in deed["places"] or self.places[here].get("parent") in deed["places"]:
                add("clue",a=self.town(here),b=there,said=["clue",n])
        return found

    def grow(self,deed,done,seed,voice="",cozy=False):
        """Choose what follows. Each text appears once in a world, and kinds take turns."""
        rng=Random(f'{seed}:{deed["id"]}:{deed["choice"]}:{len(self.log)}')
        told={g["title"] for g in self.grown.values()}
        times=defaultdict(int)
        for g in self.grown.values():
            times[g["rule"]]+=1
        # What is still open between two people is settled before anything else comes between them.
        busy={frozenset((g["who"],g["other"])) for k,g in self.grown.items() if k not in self.deeds and g["rule"] in ties.COLORS and g.get("other")}
        found=[(r,g) for r,g in self.seeds(deed,done) if r not in ties.COLORS or frozenset((g.get("who"),g.get("other"))) not in busy]
        special=("endings","power","main","talk")
        serial=max([int(k.split(".")[1]) for k in self.grown],default=-1)
        out=[]
        while found and len(out)<(2 if deed["kind"]=="saga" else 1):
            rules=sorted({r for r,_ in found})
            rule=min(rules,key=lambda r:times[r]-(1.5 if r in special else 0)+rng.random())
            details=[g for r,g in found if r==rule]
            found=[(r,g) for r,g in found if r!=rule]
            texts=[t for t in voices.allowed(voice,aftermaths.RULES[rule]) if t["title"] not in told and not (cozy and t["title"] in bonds.HARSH)]
            rng.shuffle(texts)
            texts.sort(key=lambda t:not voices.own(voice,t))
            rng.shuffle(details)
            pick=next(((t,g) for t in texts for g in details
                       if all(g.get(slot) for slot in re.findall(r"\{(\w+)\}",str(t)))),None)
            if pick:
                serial+=1
                out.append({**{k:v for k,v in pick[1].items() if v},"id":f"grown.{serial}","rule":rule,**pick[0]})
                told.add(pick[0]["title"])
        return out

    # Reading it back

    def status(self,key):
        if self.unseen(key):
            return "unseen"
        if key in self.deeds:
            return "done"
        if key in self.sagas:
            return "closed" if self.blocked(key) else "begun" if self.past[key] else "open"
        return "open"

    def listing(self):
        """Everything there is to show, as (heading, ids)."""
        ids=[*self.grown,*self.sagas]
        by=lambda *states:[k for k in ids if self.status(k) in states]
        return [(title,keys) for title,keys in (("You are in the middle of",[k for k in by("begun")]),
            ("Grown out of what you did",[k for k in by("open") if k in self.grown]),("Open now",[k for k in by("open") if k in self.sagas]),
            ("Closed for now",by("closed")),
            ("Follows another story",[k for k in by("unseen") if self.promised(k)]),("Ended",by("done"))) if keys]

    def tell(self,key):
        """One long or grown story as it stands."""
        state=self.status(key)
        page=dict(id=key,title=self.title(key),status=state,past=[],text="",place=None,choices=self.choices(key),
                  blocked=self.blocked(key),hint=[],end="",people=[],why=[],grew=self.grew(key),opens=self.opens(key),news=[n["text"] for n in self.news if n["id"]==key and n["how"]!="rises"])
        if key in self.sagas:
            s,body=self.sagas[key],payload(self.rows[key])
            page.update(hook=self.fill(body["hook"],key),people=s["people"])
            show=lambda step:(s["places"][body["steps"][step]["at"]],self.fill(body["steps"][step]["text"],key))
            if state=="unseen":
                page.update(blocked=[(self.cause(key),s["after"]["item"])])
            elif s["after"]:
                before=self.deeds[s["after"]["item"]]
                page["why"]=[(before["title"],before["id"])]
            page["past"]=[(*show(step),said) for step,said in self.past[key]]
            if state in ("open","begun"):
                page["place"],page["text"]=show(self.step[key])
                if self.step[key]==body["secret"][0] and len(page["choices"])==2:
                    page["hint"]=[(text,item) for _,text,item in self.ways(s["locks"]["secret"])]
        else:
            g=self.grown[key]
            page.update(hook="",place=g["a"],text=self.fill(g["text"],key),people=[g[k] for k in ("who","other") if g.get(k)],
                        why=[(self.deeds[k]["title"],k.split(":")[0]) for k in g["from"]])
        if state=="done":
            page["end"]=self.deeds[key]["text"]
        return page

    def everything(self,key):
        """Every step, choice, lock and ending of a long story, for the author."""
        s,body=self.sagas[key],payload(self.rows[key])
        order={k:n for n,k in enumerate(body["steps"],1)}
        ends={k:self.fill(v[0],key) for k,v in body["ends"].items()}
        aim=lambda k:f"go to {order[k]}" if k in order else f"it ends with “{ends[k]}”"
        lines=[]
        for step,v in body["steps"].items():
            place=s["places"][v["at"]]
            choices=[self.fill(c[0],key)+": "+aim(c[1])+"." for c in v["choices"]]
            if step==body["secret"][0]:
                choices.append(self.fill(body["secret"][1],key)+": "+aim(body["secret"][2])+". "+" Or: ".join(t for _,t,_ in self.ways(s["locks"]["secret"])))
            lock=" Or: ".join(t for _,t,_ in self.ways(s["locks"].get(step,[])))
            lines.append((order[step],place,self.fill(v["text"],key),choices,lock))
        return dict(title=self.name(key),cause=self.cause(key),hook=self.fill(body["hook"],key),steps=lines,
                    ends=[(ends[k],self.fill(v[1],key)) for k,v in body["ends"].items()])

    def grew(self,key):
        return [g["id"] for g in self.grown.values() if key in {k.split(":")[0] for k in g["from"]}]

    def opens(self,key):
        """The long stories that this one has a part in."""
        heirs=[k for k,s in self.sagas.items() if s["after"] and s["after"]["item"]==key and (self.promised(k) or not self.unseen(k))]
        return list(dict.fromkeys(heirs+[k for k,s in self.sagas.items() for ways in s["locks"].values() for w in ways if w.get("item")==key and (not self.unseen(k) or self.promised(k))]))

    def here(self,place):
        """What has been settled at a place, as (id, title, how it went)."""
        return [(k.split(":")[0],d["title"],d["text"]+(" "+d["after"] if d["after"] else "")) for k,d in self.deeds.items() if place in d["places"]]

    def waiting(self,place):
        """Long and grown stories whose next step is here."""
        found=[]
        for k in [*self.grown,*self.sagas]:
            if self.status(k) in ("open","begun"):
                at=self.grown[k]["a"] if k in self.grown else self.sagas[k]["places"][payload(self.rows[k])["steps"][self.step[k]]["at"]]
                if at==place:
                    found.append(k)
        return found

    def loses(self,key):
        """How many other outcomes go when the latest one of this story is taken back."""
        return len(self.log)-1-len(self.without(key).log)

    def meanwhile(self,key=None):
        """What the world did after the latest outcome, or after everything about one story."""
        return [n for n in self.news if (n["by"]==key if key else n["at"]==len(self.log))]

    def without(self,key):
        at=max((n for n,e in enumerate(self.log) if e["id"]==key),default=None)
        check(at is not None,"nothing to take back")
        return Journal(dict(record_snapshot=[],record_link=[]),self.meta,self.base,self.book,self.tales,self.log[:at]+self.log[at+1:],(self.near,self.both))

    def told(self):
        """The whole playthrough in order."""
        return [d["title"]+": "+d["text"]+(" "+d["after"] if d["after"] else "") for d in self.deeds.values()]


def write(doc,log):
    row=next(r for r in doc["record_snapshot"] if r["record_id"]=="progress")
    row["body_json"]=encode(dict(log=log))


def play(doc,trace,key,choice,pace=None,make=Journal):
    """Settle one thing, or take its latest outcome back when `choice` is "back"."""
    meta=(trace.get("graph") or {}).get("atlas") or {}
    check(meta.get("sagas"),"this world was made before choices were remembered")
    journal=make(doc,meta)
    if choice=="back":
        write(doc,journal.without(key).log)
        return doc,trace
    before=len(journal.log)
    deed=journal.follow(dict(id=key,choice=choice))
    check(len(journal.log)>before,"that cannot be chosen now")
    if deed:
        goals=[g for s in atlas.resolve(doc,meta)[0].values() for g in s["goals"]]
        done={g["owner"] for g in goals if g["status"]=="done"}
        seed=trace["brief"]["seed"]
        entry=journal.log[-1]
        entry["world"]=journal.stir(deed,seed,pace or trace["brief"]["direction"].get("pace","still"))
        for d in [deed,*(journal.deeds[c["id"]] for c in entry["world"] if c["how"] in GONE)]:
            new=journal.grow(d,done,seed,voices.chosen(trace["brief"]),genres.tone(trace["brief"])=="warm")
            entry["grown"]+=new
            journal.grown.update({g["id"]:g for g in new})
    write(doc,journal.log)
    return doc,trace
