"""A text story to click through, set in a world that the engine makes up on the spot.

The player is a traveler. Every page is a title, some paragraphs and a few choices, and each choice is
a short list such as ["go", place], so a journey is nothing but plain data and can be saved after
every click. What the world contains and what follows from an outcome is left to the engine
(`journal`); this file decides what is on the page. Run it for the version in a terminal, or
desktop_traveler.py for the window.
"""
from collections import deque
from itertools import zip_longest
from random import Random,SystemRandom
import gzip
import json
import os
import re
from pathlib import Path
import atlas
import bonds
import customs
import discoveries
import echoes
import events
import genres
import journal
import livelihoods
import lore
import narrators
import nook_ends
import outcomes
import roots
import scenery
import traveler_lead as lead
import traveler_words as words
import world
from semantics import payload
from studio import Studio

FORMATIONS=("mainland","massif","chain","basin","rift","shield","neck","coast","varied")
# The main story in order: the four steps of the engine with its turns in between.
CHAIN=(("beat",1),("turn",0),("beat",2),("turn",1),("turn",2),("beat",3),("turn",3),("beat",4),("turn",4))
# How many other things have to be settled before each of these steps.
NEED={2:2,5:4,7:6}
LAIR=7
LIFE={1:1,2:2,3:0}
PLACES=("sites","stops","wild","districts","nooks")


PARTS=("morning","afternoon","evening")

# What a traveler can ask anybody about life in a settlement, by the heading it has in Worldbook.
TOPICS={
    customs.TABLE:"Ask what people eat here",
    "An ordinary day":"Ask what an ordinary day is like here",
    customs.NIGHT:"Ask what people do when night falls",
    customs.AWAY:"Ask whether anybody here comes from somewhere else",
    "A local custom":"Ask about the customs here",
    customs.OTHERS:"Ask about the other people who live in these lands",
    "What people remember":"Ask what people here remember best",
    customs.SKY:"Ask about the days and nights here",
    "On people’s minds":"Ask what is on people’s minds",
    "What strangers get wrong":"Ask what strangers get wrong here"}
ASK=dict(lack="Ask what there is never enough of here",stake="Ask what people here are afraid of losing",staple="Ask where the food comes from",
    guest="Ask what a traveler can expect here",sleep="Ask who sleeps when in this place",lean="Ask what happens here in a bad year",
    birth="Ask what people do when a child is born",grown="Ask when somebody here counts as grown up",wedding="Ask what a wedding is like here",
    death="Ask what people here do for their dead",law="Ask how quarrels are settled here",insult="Ask what would really offend people here",
    play="Ask what the children play here")
TOPICS.update({title:ASK[k] for k,title in {**roots.ALWAYS,**roots.SOMETIMES}.items()})


# What a result says about the time that has gone by: work that fills the day, and things that happen in the evening.
SPENT=re.compile(r"\bthe whole day\b|\ball afternoon\b|\btakes? [^.]{0,30}\b(all day|the (whole )?afternoon)\b|\b(toward|by) (evening|supper|dusk|sunset|dark|nightfall)\b",re.I)
EVENING=re.compile(r"\b(that|in the|until|before|this) evening\b|\bat (dusk|sunset|nightfall)\b|\b(after|before|until) dark\b|\btonight\b",re.I)
DOING=("small","meeting","event","story","trouble","main","quarrel","task")


def helping(n):
    """What it takes to be trusted, in words."""
    return "Help somebody first, here or on your way." if n==1 else f"Help people with {n} other things first, here or on your way."


class Traveler(journal.Journal):
    """A journal in which some closed steps have been opened by a favor."""
    def __init__(self,doc,meta,favors=()):
        self.favors={tuple(f) for f in favors}
        super().__init__(doc,meta)

    def look(self):
        self.opened|=self.favors
        super().look()


def first(text):
    """The first sentence, and the rest."""
    m=re.match(r"(.+?[.!?]”?)\s+(?=[A-Z“‘])(.*)",text,re.S)
    return (m[1],m[2]) if m else (text,"")


def button(text):
    """An instruction as a label, with whatever follows it as the line below."""
    label,more=first(text)
    return label[:-1] if label.endswith(".") else label,more


def upper(text):
    return text[:1].upper()+text[1:]


def either(text):
    """The two halves of a choice such as "Go back, or stay."."""
    a,b=text.rstrip(".").split(", or ",1)
    return upper(a),upper(b)


def act(text):
    """A choice as (what you do, what else to say under it, what comes of it).

    What follows the first sentence is the outcome, so it is kept for afterward unless the first sentence
    is too short to choose by."""
    label,more=button(text)
    return (label,more,"") if len(label.split())<4 else (label,"",more)


def did(text):
    """The first sentence of a choice, told as something that you have done."""
    done=first(text)[0]
    for a,b in (("Do not ","do not "),("Don’t ","do not "),("Be ","are ")):
        if done.startswith(a):
            return "You "+b+done[len(a):]
    done=re.sub(r", and (do not|don’t) ",", and you do not ",done)
    return "You "+done[:1].lower()+done[1:]+("" if done[-1] in ".!?”" else ".")


def quoted(title):
    return f"“{title}”"


def days(n):
    return "a day" if n==1 else f"{n} days"


def new_seed(rng=None):
    rng=rng or SystemRandom()
    return f"{rng.choice(words.FIRST)}-{rng.choice(words.SECOND)}-{rng.randrange(100,1000)}"


def generate(seed,kind,voice="",genre="open"):
    rng=Random("traveler:"+seed)
    brief=world.create_brief(seed,"woven","A journey",rng.choice(words.PEOPLE),fantasy=kind,
        controls=dict(formation=rng.choice(FORMATIONS),density="dense",scale="region",population="three",voice=voice,genre=genre))
    studio=Studio(":memory:")
    try:
        return studio.preview(brief)
    finally:
        studio.db.close()


class Game:
    """One journey. `page` is what is on the screen, and `choose` goes to the next one."""
    def __init__(self,seed=None):
        self.doc=self.trace=self.j=None
        self.begin(seed)

    # Beginning

    def begin(self,seed=None):
        seed="-".join((seed or "").lower().split())[:60] or new_seed()
        kinds=[k for k,_,_ in words.WORLDS]
        genre=next((g for g in genres.GENRES if any(seed.startswith(f"{g}-{k}-") for k in kinds)),"open")
        if genre!="open":
            seed=seed[len(genre)+1:]
        kind=next((k for k in kinds if seed.startswith(k+"-") and len(seed)>len(k)+1),None)
        if kind:
            seed=seed[len(kind)+1:]
        voice=next((v for k,v in narrators.KEYS.items() if kind and seed.startswith(k+"-") and len(seed)>len(k)+1),"")
        if voice:
            seed=seed.split("-",1)[1]
        self.doc=self.trace=self.j=None
        self.s=dict(seed=seed,genre=genre,kind=kind,voice=voice,clicks=0,past=None,errand=None,at=None,town=None,day=1,trips=0,main=0,over=False,
            log=[],favors=[],spent=0,points=0,seen=[],skipped=[],tasks=[],worked=[],tales={},turns=[],kept=[],told=None,
            leads=[],company=dict(id=None,stage=0,mark=None,gone=False,left=[],since=0),manner=dict(ask=0,look=0,craft=0),
            decks={},bound=None,under=None,transcript=[],page=None)
        self.s["page"]=self.ask_genre() if not kind else self.ask_role() if voice else self.ask_voice()
        return self.page

    @property
    def page(self):
        return self.s["page"]

    @property
    def code(self):
        """What to type in to get this world again."""
        voice=next((k for k,v in narrators.KEYS.items() if v==self.s.get("voice")),None)
        genre=self.s.get("genre","open")
        return "-".join(x for x in ("" if genre=="open" else genre,self.s["kind"],voice,self.s["seed"]) if x)

    @property
    def started(self):
        return self.j is not None

    def ask_genre(self,part=0):
        """Half of the genres at a time, so that the page stays short."""
        some=list(genres.GENRES.items())[part*6:part*6+6]
        return self.show("Before you set out",["What kind of story would you like?","Other things will happen too. This is only what there is most of."],
            [[g["label"],g["line"],["genre",k]] for k,g in some]+[["See the first ones again" if part else "See the other kinds","",["genres",1-part]],
             [genres.CHOICES["open"],"No kind in particular.",["genre","open"]],["Surprise me","You will find out what it is as you go.",["genre",""]]])

    def do_genres(self,part):
        return self.ask_genre(part)

    def do_genre(self,key):
        self.s["genre"]=key or self.pick("genres",list(genres.GENRES))
        return self.ask_world()

    @property
    def worlds(self):
        """The kinds of world that suit the genre."""
        some=genres.GENRES.get(self.s.get("genre"))
        return [w for w in words.WORLDS if not some or w[0] in some["magic"]]

    def ask_world(self):
        return self.show("Before you set out",["What kind of world is it?"],[[a,b,["world",k]] for k,a,b in self.worlds]+
            [["Surprise me","Somebody else decides, as usual.",["world",""]]])

    def do_world(self,kind):
        self.s["kind"]=kind or self.pick("kinds",[k for k,_,_ in self.worlds])
        return self.ask_voice()

    def ask_voice(self):
        return self.show("Before you set out",["Who tells the story? You will hear the same voice all the way through."],
            [[v["label"],v["sub"],["voice",k]] for k,v in narrators.NARRATORS.items()]+[["Surprise me","You will find out when it begins.",["voice",""]]])

    def do_voice(self,name):
        self.s["voice"]=name or self.pick("voices",list(narrators.NARRATORS))
        return self.ask_role()

    def ask_role(self):
        return self.show("Before you set out",["Whose story is it?"],[[a,b,["role",k]] for k,a,b in lead.ROLES]+
            [["Surprise me","You will notice soon enough.",["role",""]]])

    def do_role(self,key):
        self.s["role"]=key or self.pick("roles",[k for k,_,_ in lead.ROLES])
        return self.ask_past()

    @property
    def leads(self):
        """Whether the story is the traveler's own. Journeys from before there was a choice are about other people."""
        return self.s.get("role")=="lead"

    def ask_past(self):
        return self.show("Before you set out",["What did you do, before you took to the road?"],
            [[v[0],v[1],["past",k]] for k,v in words.PASTS.items()]+[["Surprise me","You would rather not say.",["past",""]]])

    def do_past(self,key):
        self.s["past"]=key or self.pick("pasts",list(words.PASTS))
        return self.show("Before you set out",[words.PASTS[self.s["past"]][2],"Why are you on the road now?"],
            [[words.ERRANDS[k]["label"],words.ERRANDS[k]["sub"],["errand",k]] for k in self.why_go()]+[["Surprise me","You will know when you get there.",["errand",""]]])

    def why_go(self,fitting=False):
        """The errands to choose from: first those that suit the kind of story, then a few others."""
        own=[k for k in words.SUITS.get(self.s.get("genre"),()) if k in words.ERRANDS]
        if own and fitting:
            return own
        rest=[k for k in words.ERRANDS if k not in own]
        Random("errands:"+self.s["seed"]).shuffle(rest)
        return own+rest[:6-len(own)]

    def do_errand(self,key):
        s=self.s
        key=key or self.pick("errands",self.why_go(True))
        self.doc,self.trace=generate(s["seed"],s["kind"],s["voice"],s.get("genre","open"))
        self.read_world()
        rng=self.rng("start")
        beat=self.tale["beats"][0][0]
        s["town"]=s["at"]=rng.choice(sorted(self.sites[beat]["exits"]))
        away=self.distances(s["town"])
        others=sorted((k for k in self.sites if k not in (s["town"],beat)),key=lambda k:(away.get(k,99),k))
        far=others[-1]
        mid=rng.choice(others[:3])
        small=[p["id"] for p in self.meta["districts"] if not p.get("aside") and p["parent"]==far] or [p["id"] for p in self.meta["districts"]]
        s["errand"]=dict(id=key,stage=0,marks=[],slots=dict(home=s["town"],mid=mid,far=far,small=rng.choice(small),
            who=rng.choice(self.sites[mid]["cast"]),other=rng.choice(self.sites[far]["cast"])))
        e=words.ERRANDS[key]
        if self.leads:
            s["own"]=dict(press=[],late=[],met=[],known=0,scene=None,held=None,chain=False)
        s["seen"].append(s["town"])
        return self.show(e["title"],[self.frame["intro"],self.say(e["opening"],**s["errand"]["slots"]),
            self.say("You are at {home}. Nobody is expecting you. "+e["aim"],**s["errand"]["slots"]),
            self.sites[s["town"]]["description"],self.sites[s["town"]]["opening"]],[["Look around "+self.name(s["town"]),"",["place"]]])

    def read_world(self):
        self.meta=self.trace["graph"]["atlas"]
        self.meta.setdefault("themes",self.trace["brief"].get("themes") or {})
        self.sites,_=atlas.resolve(self.doc,self.meta)
        self.refresh()
        self.tale=self.j.tales[0]
        self.side={t["id"]:t for t in self.j.tales[1:]}

    def clock(self,page,before):
        """Let the time of day follow what the page says was done."""
        told=page["text"][0] if page["text"] else ""
        spent=SPENT.search(told)
        if not spent and not EVENING.search(told):
            return page
        old=self.stamp()
        if spent and before==2:
            self.s["day"]+=1
            page["text"].insert(0,"It is evening already, so you sleep first and begin in the morning.")
        self.passes(2)
        if page["where"]==old:
            page["where"]=self.stamp()
        return page

    def stamp(self):
        return f'Day {self.s["day"]}, {PARTS[self.part()]} · {self.j.name(self.s["at"])}' if self.j else ""

    def refresh(self):
        self.j=Traveler(self.doc,self.meta,self.s["favors"])
        self.rows=self.j.rows

    # Small tools

    def show(self,title,text,choices,where=None):
        if where is None:
            where=self.stamp()
        return dict(title=title,where=where,text=[t.strip() for t in text if t and t.strip()],choices=choices)

    def rng(self,name):
        return Random(f'{self.s["seed"]}:{name}:{self.s["clicks"]}')

    def pick(self,name,options):
        """One of a list, and none of them twice before all have been used."""
        deck=self.s["decks"].get(name)
        if not deck:
            deck=list(range(len(options)))
            self.rng(name).shuffle(deck)
        n=deck.pop()
        self.s["decks"][name]=deck
        return options[n%len(options)]

    @property
    def frame(self):
        """The narrator's own sentences. Journeys from before there was a choice get the plain ones."""
        return narrators.NARRATORS[self.s.get("voice") or narrators.voices.PLAIN]

    def tell(self,line,**slots):
        """One of the narrator's sentences for this occasion."""
        text=self.frame[line]
        return self.say(text if isinstance(text,str) else self.pick("frame:"+line,text),**slots)

    def say(self,text,**slots):
        """Fill in a text with the names of records."""
        return events.fill(text,{k:self.j.name(v) for k,v in slots.items()})

    def name(self,key):
        """A name for the middle of a sentence."""
        return self.say("at {p}",p=key)[3:]

    def distances(self,start):
        away,line={start:0},deque([start])
        while line:
            here=line.popleft()
            for k in self.sites[here]["exits"]:
                if k not in away:
                    away[k]=away[here]+1
                    line.append(k)
        return away

    def step_toward(self,dest):
        """The first settlement on the way."""
        away=self.distances(dest)
        here=self.s["town"]
        return min((k for k in self.sites[here]["exits"] if k in away),key=lambda k:(away[k],k),default=dest)

    def far(self,place):
        return self.distances(self.s["town"]).get(self.j.town(place),4)

    def lead(self,text,place):
        """Something to look into elsewhere."""
        s=self.s
        near=self.j.town(place)==s["town"] and (place==s["at"] or not self.answer(text))
        new=self.fresh(text)
        if text not in s.setdefault("noticed",[]):
            s["noticed"].append(text)
        if not near and new:
            s["leads"]=[*s["leads"],[text,place]][-8:]

    def answer(self,line):
        """What explains a thing noticed earlier, if anything does."""
        return echoes.answer(self.meta,self.rows,self.j.web,line)

    def fresh(self,text):
        """Whether something is still news: neither being looked into nor explained already."""
        return all(text!=t for t,_ in self.s["leads"]) and all(text not in (a,b) for a,b,_ in self.s.get("answered",[])) and text not in self.s.get("noticed",[])

    def mystery(self,place,near=False):
        """A choice to look into something noticed elsewhere, when its answer is here."""
        for line,there in self.s["leads"]:
            if there==place or near and self.j.town(there)==place:
                known=self.answer(line)
                if known:
                    return [self.toward("Look into what you noticed at "+self.name(known[2]),there,["answer",line])]
        return []

    def explain(self,line):
        """Put a thing noticed earlier together with what explains it."""
        s=self.s
        text,there,noticed=self.answer(line)
        s["leads"]=[l for l in s["leads"] if l[0]!=line]
        s.setdefault("answered",[]).append([line,text,there])
        return [self.say("You think back to {p}, and to what you noticed there.",p=noticed)+" "+line,text]

    def do_answer(self,line):
        """Looking into it takes no time, and decides nothing."""
        if all(line!=t for t,_ in self.s["leads"]) or not self.answer(line):
            return self.do_place()
        return self.show("Something you noticed before",self.explain(line),self.back("Go on"))

    def others(self):
        """How many things have been settled besides the main story."""
        return sum(d["kind"]!="main" for d in self.j.deeds.values())+len(self.s["tales"].get("done",[]))+min(3,len(self.s["tasks"])//2)

    @property
    def owed(self):
        return 1+self.s["points"]//3-self.s["spent"]

    def earn(self,n=1):
        before=self.owed
        self.s["points"]+=n
        return [self.tell("helped")] if self.owed>before else []

    # Going from page to page

    def choose(self,n):
        """Take the choice with this number, counted from 0."""
        label,_,action=self.page["choices"][n]
        s=self.s
        old=self.page
        if action[0]=="close":
            s["page"],s["under"]=s["under"],None
            return self.page
        s["clicks"]+=1
        if action[0]=="new":
            return self.begin()
        before=s["day"],self.part()
        self.moved=False
        page=self.run(action)
        if self.moved and action[0] in DOING and s["day"]==before[0]:
            page=self.clock(page,before[1])
        if "decide" in action:
            page["text"]=[line for line in page["text"] if line not in old["text"]] or page["text"]
        s["transcript"].append([old["where"],old["title"],old["text"],label])
        s["under"]=None
        s["page"]=page
        return page

    def part(self):
        """Which part of the day it is. A new day always starts in the morning."""
        day,n=self.s.get("part",[0,0])
        return n if day==self.s["day"] else 0

    moved=False # whether the last click took any time

    def passes(self,n=None):
        self.moved=True
        self.s["part"]=[self.s["day"],min(2,self.part()+1) if n is None else n]

    def light(self):
        """The light of this part of the day, but not again within a few days."""
        s,part=self.s,str(self.part())
        lit=s.setdefault("lit",{})
        if part in lit and s["day"]-lit[part]<5:
            return ""
        lit[part]=s["day"]
        return customs.sky(self.meta)["light"][self.part()]

    def sights(self,key):
        """What there is to look at in a place."""
        if key in self.sites:
            return scenery.things(self.meta,self.rows,key)
        p=self.j.places[key]
        kind=p.get("kind")
        return scenery.things(self.meta,self.rows,key,kind if kind in scenery.SMALL else None,
            p.get("biome") or self.sites[self.j.town(key)]["biome"])

    def unseen(self,key,n):
        """Things here that have not been looked at yet, as choices."""
        looked=self.s.get("looked",{}).get(key,[])
        names=[name for name,*_ in self.sights(key)]
        # The last three are the houses, the weather and the water: they come between the others.
        early=len(names)-3
        order=[i for pair in zip_longest(range(early),range(early,len(names))) for i in pair if i is not None] if early>0 else range(len(names))
        return ([["Look at "+names[i],"",["look",key,i]] for i in order if 2*i not in looked]
            +[["Look closer at "+names[i],"",["look",key,i,1]] for i in order if 2*i in looked and 2*i+1 not in looked])[:n]

    def waits(self,key):
        """Whether something that grew out of a deed has not come to anything yet."""
        return self.s.get("due",{}).get(key,0)>self.s["day"]

    def aside(self,line,place):
        """Something noticed here that leads elsewhere. Unless it names the other place, say how you learn of it."""
        there=self.j.town(place)
        names=lambda key:re.sub(r"^the ","",self.rows[key]["label"],flags=re.I).lower() in line.lower()
        text=[self.tell("aside_look"),line]
        if not names(there):
            text.append(self.tell("aside_near" if names(place) else "aside_more",p=there))
        return " ".join(text)

    def do_look(self,place,n,close=0):
        """Looking only ever looks: no time passes and nothing is decided."""
        name,glance,closer=self.sights(place)[n]
        looked=self.s.setdefault("looked",{}).setdefault(place,[])
        text=[closer if close else glance]
        if close and not any(k%2 for k in looked):
            found=[f for f in echoes.found(self.meta,self.rows,self.j.web,place) if self.fresh(f[1])]
            held=[t for t,p in self.s["leads"] if p==place and self.answer(t)]
            if held:
                text+=self.explain(held[0])
            elif found:
                _,line,there=self.rng("look").choice(found)
                text.append(self.aside(line,there))
                self.lead(line,there)
        if 2*n+close not in looked:
            looked.append(2*n+close)
        choices=[] if 2*n+1 in looked else [["Look closer at "+name,"",["look",place,n,1]]]
        more=[c for c in self.unseen(place,5) if c not in choices][:4]
        if not choices+more:
            more=[["Look again at "+other,"",["look",place,i]] for i,(other,*_) in enumerate(self.sights(place)) if i!=n][:4]
        return self.show(upper(name),text,choices+more+[["That is enough looking for now","",["place"]]])

    def run(self,action):
        return getattr(self,"do_"+action[0])(*action[1:])

    def back(self,label=None):
        return [[label or upper(self.say("Back to {p}",p=self.s["at"])),"",["place"]]]

    def settle(self,key,choice):
        """Tell the engine how something went. Returns what comes of it, as (paragraphs, choices)."""
        s=self.s
        favors=s["favors"]
        self.doc,self.trace=journal.play(self.doc,self.trace,key,choice,make=lambda doc,meta:Traveler(doc,meta,favors))
        s["log"]=payload(next(r for r in self.doc["record_snapshot"] if r["record_id"]=="progress"))["log"]
        self.refresh()
        self.passes()
        text=list(dict.fromkeys(n["text"] for n in self.j.meanwhile()))
        for g in self.j.log[-1]["grown"]:
            s.setdefault("due",{})[g["id"]]=s["day"]+Random(f'due:{s["seed"]}:{g["id"]}').randint(2,4)
            text.append(self.say("Something may still come of this at {p}, in a few days.",p=g["a"]))
        return list(dict.fromkeys(text)),[]

    def toward(self,label,place,action):
        """A choice that goes to where something happens. The label says so when that takes days."""
        s=self.s
        if place==s["at"]:
            return [label,"",action]
        if self.j.town(place)==s["town"]:
            return [label,f"This takes you to {self.name(place)}, close by.",["go",place,action]]
        near="" if place in self.sites else self.say(", near {p}",p=self.j.town(place))
        return [f"Travel {days(self.far(place))} to {self.name(place)}{near}, and {label[0].lower()+label[1:]}","",["go",place,action]]

    # What there is to follow

    def main_next(self):
        """The next step of the main story, as (place, whether people will talk)."""
        n=self.s["main"]
        if n>=len(CHAIN):
            return None
        kind,i=CHAIN[n]
        place=self.tale["beats"][i-1][0] if kind=="beat" else self.tale["turns"][i][4]
        return place,self.others()>=NEED.get(n,0)

    def errand_next(self):
        e=self.s["errand"]
        stages=words.ERRANDS[e["id"]]["stages"]
        return e["slots"][stages[e["stage"]]["at"]] if e["stage"]<len(stages) else None

    def trouble_next(self,key):
        """Where a trouble that has been taken up goes on."""
        t=self.side[key]
        return t["turns"][0][4] if self.s["tales"][key]==0 else t["lair"]

    def threads(self):
        """Everything that the traveler has begun, as (title, place, action, line)."""
        s,found=self.s,[]
        # In a story of one's own, the great story of the region waits until that is over.
        step=None if self.leads and not s["over"] else self.main_next()
        if step:
            wait=NEED.get(s["main"],0)-self.others()
            line=self.tale["short"]+"." if step[1] else "People do not trust you with this yet. "+helping(wait)
            found.append((self.tale["title"],step[0],["main"],line))
        place=self.errand_next()
        if place:
            e=words.ERRANDS[s["errand"]["id"]]
            found.append((e["title"],place,["stage"],self.say(e["aim"],**s["errand"]["slots"]) if not s["errand"]["stage"] else self.say("It goes on at {p}.",p=place)))
        for k in s["tales"]:
            if k!="done" and k not in s["tales"].get("done",[]):
                found.append((self.side[k]["title"],self.trouble_next(k),["trouble",k],self.side[k]["short"]+"."))
        for k in [*self.j.sagas,*self.j.grown]:
            state=self.j.status(k)
            if self.waits(k):
                continue
            if state=="begun" or k in self.j.grown and state=="open" or state=="closed" and self.j.past[k]:
                line=first(self.j.tell(k)["hook"] or self.j.tell(k)["text"])[0]
                found.append((self.j.title(k),self.saga_place(k),["story",k],line if state!="closed" else "This is closed for now. "+self.j.blocked(k)[0][0]))
        return found

    def saga_place(self,key):
        if key in self.j.grown:
            return self.j.grown[key]["a"]
        g=self.j.sagas[key]
        return g["places"][payload(self.rows[key])["steps"][self.j.step[key]]["at"]]

    def things(self,place):
        """What can be taken up at a place, as choices, the most pressing first."""
        j,s=self.j,self.s
        found,taken=[],set()
        for title,at,action,line in self.threads():
            if at==place:
                taken.add(action[-1])
                found.append([title,line,action])
            elif place in self.sites and j.town(at)==place:
                found.append(self.toward("Go on with "+quoted(title),at,action))
        q=self.quarrel(place)
        if q and place not in s.get("quarrels",{}):
            found.append([q["title"],first(q["start"])[0],["quarrel",place]])
        closed=[]
        for k in j.sagas:
            if k not in taken and j.status(k) in ("open","closed") and self.saga_place(k)==place:
                shut=j.status(k)=="closed"
                (closed if shut else found).append([j.title(k),first(j.tell(k)["hook"])[0]+(" (Closed for now)" if shut else ""),["story",k]])
        scenes=[]
        for k in j.scenes.at(place):
            if k not in j.deeds and k not in s["skipped"]:
                m=j.scenes.tell(k)
                scenes.append([m["title"],first(m["scene"])[0],["meeting",k]])
        new=sorted((k in s["skipped"],n,k,title,step) for n,(k,title,step) in enumerate(j.book.at(place)) if k not in j.deeds)
        happen=[[title,first(step)[0],["event",k]] for _,_,k,title,step in new]
        # What is at home in the chosen kind of story is met first.
        fits=lambda x:s.get("genre","open") not in genres.HOME.get(x[0],())
        scenes.sort(key=fits)
        happen.sort(key=lambda x:(x[2][1] in s["skipped"],fits(x)))
        # What goes on between people and what happens to the place take turns.
        mixed=[x for pair in zip_longest(scenes,happen) for x in pair if x]
        return found+mixed[:2]+closed+mixed[2:]

    # Places

    def arrive(self):
        """The first lines on coming to a place."""
        s=self.s
        at,new=s["at"],s["at"] not in s["seen"]
        text=[]
        if at in self.sites:
            view,air=scenery.view(self.meta,at)
            text+=[self.sites[at]["description"],view+" "+self.light(),air,self.sites[at]["opening"]] if new else [self.tell("back")+" "+self.light()]
            for t,p in s["leads"]:
                if self.j.town(p)==at and not self.answer(t):
                    text.append(self.tell("heard")+" "+t)
            s["leads"]=[l for l in s["leads"] if self.j.town(l[1])!=at or self.answer(l[0])]
        if new:
            s["seen"].append(at)
        else:
            left=[d["after"] for d in self.j.deeds.values() if at in d["places"] and d["after"]]
            if left:
                text.append(self.pick("left:"+at+str(len(left)),left))
        return text

    def do_place(self,*news):
        s=self.s
        return self.town_page(list(news)) if s["at"] in self.sites else self.small_page(list(news))

    def town_page(self,news):
        """Standing in a settlement: what is in sight, and what could be done."""
        at=self.s["at"]
        things=self.things(at)
        begun=[t for t in things[1:] if t[2][0]=="quarrel" or self.subject(t[2]) in self.s.get("known",{})][:1]
        shown=things[:1]+begun
        text=news or [scenery.view(self.meta,at)[0],self.light()+" "+(self.tell("busy") if things else "There is nothing left here that needs your help.")]
        old=self.mystery(at,True)
        looks=self.unseen(at,(4-len(shown) if shown else 3)-len(old))
        choices=(old+looks or [["Look around again","",["look",at,0]]])+shown
        if len(things)>len(shown):
            choices.append(["See what else is going on here","",["more",1]])
        night=["Spend the rest of the evening with the people here","",["evening"]] if self.part()==2 else ["Wait here until evening","",["dusk"]]
        return self.show(self.j.name(at),text,choices+[
            ["Talk to somebody who lives here","",["talk"]],["See the smaller places nearby","In the settlement and just outside it.",["around"]],
            night,["Travel to another settlement",self.pull(),["roads"]]])

    def pull(self):
        """Where the errand would take the traveler, unless that is here."""
        place=self.errand_next()
        return self.say("Your errand would take you to {p}, ",p=place)+days(self.far(place))+" away." if place and self.j.town(place)!=self.s["town"] else ""

    def subject(self,action):
        """Which story a choice is about."""
        goal=action[2] if action[0]=="go" and len(action)>2 else action
        return goal[1] if len(goal)>1 else None

    def do_dusk(self,why=0):
        """Evening in a settlement, and what people here do before the night."""
        s=self.s
        s["at"]=s["town"]
        self.passes(2)
        night=customs.at(self.meta,self.rows,s["at"])["night"]
        text=[night["why"]] if why else [self.light(),night["seen"]]
        return self.show("Evening "+self.say("at {p}",p=s["at"]),text,([] if why else [["Ask why they do that","",["dusk",1]]])+[
            ["Go out and look around in the evening","",["place"]],["Spend the rest of the evening with the people here","",["evening"]]])

    def living(self,at):
        """In a harsh land a traveler can ask how anybody manages to live there, once for each land."""
        way=livelihoods.of(self.meta,self.rows,at)
        return [["Ask how people survive here","Their way of life is called "+quoted(way["title"])+".",["living"]]] if way and way["id"] not in self.s.get("asked",[]) else []

    def do_living(self):
        way=livelihoods.of(self.meta,self.rows,self.s["at"])
        self.s.setdefault("asked",[]).append(way["id"])
        return self.show(way["title"],[way["how"],way["cost"],way["work"],way["custom"],way["mistake"]],self.back("Thank them and go on"))

    def do_more(self,n):
        things=self.things(self.s["at"])
        choices=things[n:n+4]
        if len(things)>n+4:
            choices.append(["And what else?","",["more",n+4]])
        return self.show(self.j.name(self.s["at"]),["You ask what else is going on, and people tell you."],choices+self.back("That is enough for now"))

    def around(self,town):
        """The smaller places that belong to a settlement, those with something in them first."""
        found=[p for kind in ("districts","wild") for p in self.meta[kind] if self.j.town(p["id"])==town]
        return sorted(found,key=lambda p:self.finished(p["id"]))

    def finished(self,key):
        if key in self.j.deeds or key in self.s["tasks"]:
            return True
        # A corner of a larger story is over when that story is: its cooks do not wait for a wedding that was called off.
        place=self.j.places.get(key,{})
        return bool(place.get("nook")) and (self.finished(place["parent"]) or place["parent"]==self.tale["lair"] and self.s["main"]>LAIR)

    def do_around(self):
        s=self.s
        town=s["town"]
        s["at"]=town
        known=lore.at(self.meta,self.rows,town)
        text=[]
        if known:
            title,line,_=self.pick("lore:"+town,known)
            text.append(f"{title}: {line}")
        seen=echoes.found(self.meta,self.rows,self.j.web,town)
        if seen:
            _,line,place=self.pick("echo:"+town,seen)
            text.append(self.aside(line,place))
            self.lead(line,place)
        text.append("Where do you want to go?")
        choices=[]
        for p in self.around(town)[:8]:
            line="You have done what you could here." if self.finished(p["id"]) else first(payload(self.rows[p["id"]])["story"])[0]
            choices.append([self.j.name(p["id"]),line,["go",p["id"]]])
        return self.show("Near "+self.name(town),text,choices+self.back())

    def small_page(self,news):
        s,j=self.s,self.j
        key=s["at"]
        p,body=j.places[key],payload(self.rows[key])
        text,choices=news,[]
        town=s["town"]
        if key==self.tale["lair"] and s["main"]<LAIR:
            text+=[body["story"],body.get("detail",""),self.say("You cannot get any further here on your own. Somebody at {p} may know more.",p=self.main_next()[0])]
        elif self.finished(key):
            if not news:
                text.append(self.tell("still"))
        elif self.ways(key):
            text+=[body["story"],*(t for _,t in discoveries.parts(p,self.rows)[0])]
            if s.get("known",{}).get(key):
                text+=[t for _,t in discoveries.parts(p,self.rows)[1][:-3]]
            choices+=self.approach("small",key)
        elif p.get("nook"):
            text.append(body["story"])
            choices.append(["Take a closer look at it","",["nook",key,0]])
        else:
            text.append(body["story"])
            if body.get("rooms"):
                text.append("Inside, you pass through these one after another: "+", ".join(r.strip()[:1].lower()+r.strip()[1:] for r in body["rooms"].split("→"))+".")
            if body.get("task"):
                choices.append([*button(outcomes.task(body["task"])[0]),["task",key]])
        nooks=[[j.name(n["id"]),first(payload(self.rows[n["id"]])["story"])[0],["go",n["id"]]] for n in self.meta["nooks"] if n["parent"]==key and not self.finished(n["id"])]
        old=self.mystery(key)
        choices+=old+self.unseen(key,2-len(old))+self.things(key)[:2]+nooks[:1]
        return self.show(j.name(key),text,choices+[["Walk on","",["arrive"]] if s["bound"] else [self.say("Go back to {p}",p=town),"",["go",town]]])

    def ways(self,key):
        return self.j.endings(key)

    # Looking into something

    def approach(self,action,key):
        """Ways to find out more that have not been tried yet, and the decision once enough is known."""
        past,known=words.PASTS[self.s["past"]],self.s.get("known",{}).get(key,[])
        found=[["Ask the people here about it","You will hear their side, and perhaps some other news.",[action,key,"ask"]],
            ["Look into it yourself","You may notice something that nobody mentions.",[action,key,"look"]],
            [past[3],"People will think well of you for it, and may owe you a favor.",[action,key,"craft"]]]
        return [c for c in found if c[2][2] not in known]+([["Decide what to do about it","",[action,key,"decide"]]] if known else [])

    def learn(self,how,key,people,place,truth):
        """What asking, looking or helping brings to light. The first way tells what is behind it all."""
        known=self.s.setdefault("known",{}).setdefault(key,[])
        line,more=self.manner(how,people,place)
        known.append(how)
        return [line,*truth,*more] if len(known)==1 else [line,*(more or ["It fits what you already know."])]

    def manner(self,how,people,place):
        """How the traveler goes about it: a line, and what is noticed on the way."""
        s,web=self.s,self.j.web
        s["manner"][how]+=1
        if how=="craft":
            return words.PASTS[s["past"]][4],self.earn()
        line=self.tell(how)
        if how=="ask":
            found=[(web.sentence(e,web.home[p]),next(web.home[k] for k in (e[0],e[2]) if k!=p)) for p in people for e in web.edges if p in (e[0],e[2])]
        else:
            found=[(t,p) for _,t,p in echoes.found(self.meta,self.rows,web,place)]+web.leads(place)
        found=[f for f in found if self.fresh(f[0])]
        if not found:
            return line,[]
        text,there=self.rng("notice").choice(found)
        self.lead(text,there)
        return line,[self.tell("aside_"+how,p=self.j.town(there))+" "+text]

    def decide(self,action,key):
        return [[*act(text)[:2],[action,key,"do",k]] for k,text in self.ways(key).items()]

    def outcome(self,key,choice):
        """What the traveler did, and what came of it at once."""
        text=self.ways(key)[choice]
        return (did(text)+" "+act(text)[2]).strip()

    def do_event(self,key,how=None,choice=None):
        j=self.j
        e=j.book.tell(key)
        title=e["title"]
        if key in j.deeds:
            return self.do_place()
        known=self.s.get("known",{}).get(key,[])
        rest=[["Not yet, keep looking around","",["place"]],["Do not get involved","",["event",key,"leave"]]]
        if how is None or how in known:
            here=next((n for n,(p,_) in enumerate(e["steps"]) if p==self.s["at"]),0)
            text=[e["steps"][here][1]]
            others=[t for n,(_,t) in enumerate(e["steps"]) if n!=here]
            if others:
                text+=[self.tell("sides"),*others]
            if known:
                text.append(e["kept"][0][1])
            return self.show(title,text,self.approach("event",key)+rest)
        if how=="decide":
            return self.show(title,[e["kept"][0][1],"What do you do?"],self.decide("event",key)+[["Think about it a little longer","",["event",key]]])
        if how=="leave":
            if key not in self.s["skipped"]:
                self.s["skipped"].append(key)
            return self.do_place(self.tell("leave"))
        if how!="do":
            return self.show(title,self.learn(how,key,j.book.events[key]["people"],self.s["at"],[e["kept"][0][1]]),self.approach("event",key)+rest)
        done=self.outcome(key,choice)
        news,choices=self.settle(key,choice)
        text=[done,e["kept"][3][1],*news,*self.earn()]
        for k,_ in e["follows"][:1]:
            after=self.j.book.tell(k)
            place,line=after["steps"][0]
            self.lead(line,place)
        return self.show(title,text,choices[:2]+self.back())

    def do_meeting(self,key,how=None):
        """Something between people, which the traveler can walk into."""
        s,j=self.s,self.j
        m=j.scenes.tell(key)
        if key in j.deeds:
            return self.do_place()
        away=["Walk on" if s["bound"] else "Leave them to it","",["meeting",key,"leave"]]
        if how is None:
            return self.show(m["title"],[m["scene"]],[["Stop and find out what is going on","",["meeting",key,"stay"]],away])
        if how=="stay":
            return self.show(m["title"],[m["behind"]],[[label,"",["meeting",key,k]] for k,(label,_) in m["ways"].items()]+[away])
        if how=="leave":
            s["skipped"].append(key)
            return self.do_arrive() if s["bound"] else self.do_place(self.tell("leave"))
        news,choices=self.settle(key,how)
        text=[m["ways"][how][1],*news,*self.earn()]
        return self.show(m["title"],text,[["Walk on","",["arrive"]]] if s["bound"] else choices[:2]+self.back("Go on"))

    def quarrel(self,place):
        """The quarrel that only this land could start, with the names filled in, or None."""
        if place not in self.sites or not roots.quarrel(self.meta,self.rows,place):
            return None
        fill=lambda text: roots.fill(self.meta,self.rows,place,text)
        q=roots.sheet(self.meta,place)["quarrel"]
        return dict(title=q["title"],start=fill(q["start"]),now=fill(q["now"]),ways=[(fill(a),fill(b)) for a,b in (q["one"],q["two"])])

    def do_quarrel(self,place,how=None):
        """A quarrel of this land. Asking why it matters so much takes no time."""
        s=self.s
        q=self.quarrel(place)
        if not q or place in s.get("quarrels",{}):
            return self.do_place()
        if how in (None,"why"):
            text=[roots.stake(self.meta,self.rows,place)] if how else [q["start"],q["now"]]
            return self.show(q["title"],text,([] if how else [["Ask why it matters so much here","",["quarrel",place,"why"]]])
                +[[label,"",["quarrel",place,n]] for n,(label,_) in enumerate(q["ways"])]+self.back("Leave them to it"))
        s.setdefault("quarrels",{})[place]=how
        s["tasks"].append("quarrel:"+place)
        self.passes()
        return self.show(q["title"],[q["ways"][how][1],*self.earn()],self.back("Go on"))

    def do_small(self,key,how,choice=None):
        p=self.j.places[key]
        title=self.j.name(key)
        shown,kept=discoveries.parts(p,self.rows)
        if key in self.j.deeds:
            return self.do_place()
        if how!="do":
            truth=[t for _,t in kept[:-3]]
            known=self.s.get("known",{}).get(key,[])
            if how=="decide":
                return self.show(title,[*truth,"What do you do?"],self.decide("small",key)+[["Think about it a little longer","",["small",key,known[0]] if known else ["place"]]])
            contact=p.get("contact")
            text=truth if how in known else self.learn(how,key,[contact] if contact in self.j.web.home else [],key,truth)
            return self.show(title,text,self.approach("small",key)+([] if key==self.tale["lair"] else self.back("Leave it as it is")))
        done=self.outcome(key,choice)
        news,choices=self.settle(key,choice)
        text=[done,*news,*self.earn()]
        if key==self.tale["lair"]:
            return self.show(title,text,[["Go on","",["main"]]])
        for k in self.s["tales"]:
            if k in self.side and self.side[k]["lair"]==key and self.s["tales"][k]==1:
                return self.show(title,text,[["Go on","",["trouble",k]]])
        who=kept[-1][1].rstrip(".")
        self.s["kept_now"]=choices[:2]
        return self.show(title,text+["On the way back you think about it. It is a story about "+who[:1].lower()+who[1:]+". Does that remind you of anybody?"],
            [["Yes, of yourself","You will remember this story and can tell it at the end.",["keep",key,"me"]],["Yes, of somebody you know","You will remember this story and can tell it at the end.",["keep",key,"other"]],
             ["No, of nobody","",["keep",key,""]]])

    def do_keep(self,key,about):
        lines={"me":"You see yourself in it, and you mean to remember this story.",
               "other":"You think of how you would tell it to them, and you mean to remember this story.",
               "":"You leave it behind you and go on."}
        if about:
            self.s["kept"].append([self.j.name(key),discoveries.parts(self.j.places[key],self.rows)[1][-1][1],about])
        return self.show(self.j.name(key),[lines[about]],self.s.pop("kept_now",[])+self.back("Go on"))

    def do_nook(self,key,done):
        body=payload(self.rows[key])
        end=nook_ends.ENDS.get(self.rows[key]["label"])
        if end:
            truth,one,first_end,two,second_end=end
            if not done:
                return self.show(self.j.name(key),[truth],[[one,"",["nook",key,1]],[two,"",["nook",key,2]]]+self.back("Leave it as it is"))
            self.s["tasks"].append(key)
            return self.show(self.j.name(key),[second_end if done==2 else first_end],[["Go on","",["go",self.s["town"]]]])
        if not done:
            ways=either(body["choice"]) if ", or " in body["choice"] else [button(body["choice"])[0]]
            more="" if len(ways)>1 else button(body["choice"])[1]
            return self.show(self.j.name(key),[body["truth"]],[[label,more,["nook",key,n]] for n,label in enumerate(ways,1)]+self.back("Leave it as it is"))
        ways=either(body["choice"]) if ", or " in body["choice"] else [body["choice"]]
        self.s["tasks"].append(key)
        return self.show(self.j.name(key),[did(ways[min(done,len(ways))-1]),self.tell("small")],[["Go on","",["go",self.s["town"]]]])

    def do_task(self,key):
        self.s["tasks"].append(key)
        found=[f for f in echoes.found(self.meta,self.rows,self.j.web,key) if self.fresh(f[1])]
        task=payload(self.rows[key])["task"]
        text=[outcomes.task(task)[1] or "You do it, and it takes most of the afternoon."]
        nights,line=outcomes.nights(task)
        if nights:
            self.s["day"]+=nights
            text.append(line)
        else:
            self.passes(2 if outcomes.late(task) else None)
        if found:
            _,line,place=self.rng("task").choice(found)
            text.append(self.aside(line,place))
            self.lead(line,place)
        return self.show(self.j.name(key),text+self.earn(),self.back())

    # Stories that go on for longer

    def next_choices(self,key,title):
        """After a step: go on now, or later."""
        found=[t for t in self.threads() if t[2][-1]==key]
        if not found:
            return self.back("Go on")
        _,place,action,_=found[0]
        return [self.toward("Go on with "+quoted(title),place,action),*self.back("Leave it for now")]

    def recall(self,key):
        """What the traveler did in the stories that this one grew out of, unless it was only just now."""
        j=self.j
        g=j.grown.get(key,{})
        lines=[]
        for deed in (j.deeds.get(g.get(slot)) for slot in ("old","new")):
            if deed and deed["id"]!=j.log[-1]["id"] and deed["kind"] in ("event","place","meeting","saga","grown"):
                told=self.outcome(deed["id"],deed["choice"]) if deed["kind"] in ("event","place","meeting") else deed["text"]
                lines.append(f'You remember {quoted(deed["title"])}: {first(told)[0]}')
        return lines

    def do_story(self,key,choice=None):
        """A long story, or one that has grown out of something the traveler did."""
        j=self.j
        t=j.tell(key)
        title=t["title"]
        if choice is None:
            if t["status"]=="closed":
                text=[t["hook"],*(line for line,_ in t["blocked"][:2])]
                for line,item in t["blocked"][:1]:
                    if item in j.places:
                        self.lead(line,item)
                    elif item in j.book.events:
                        self.lead(line,j.book.events[item]["places"][0])
                choices=[["Use a favor to get in",f"You are owed {self.owed}.",["favor",key]]] if self.owed>0 else []
                return self.show(title,text,choices+self.back("Leave it for now"))
            if t["status"]!="open" and t["status"]!="begun":
                return self.do_place()
            text=[*self.recall(key),t["hook"] if not t["past"] else "",t["text"]]
            return self.show(title,text,[[*button(line),["story",key,k]] for k,line in t["choices"]]+self.back("Leave it for now"))
        done=did(next((line for k,line in t["choices"] if k==choice),"go on."))
        news,choices=self.settle(key,choice)
        j=self.j
        if key in j.deeds:
            return self.show(title,[done+" "+j.deeds[key]["text"],*news,*self.earn(2 if key in j.sagas else 1)],choices[:2]+self.back("Go on"))
        place=self.saga_place(key)
        on="The story goes on here." if place==self.s["at"] else self.tell("onward",p=place)
        return self.show(title,[done+" "+on,*news],self.next_choices(key,title))

    def do_favor(self,key):
        s=self.s
        if self.owed<1 or not self.j.blocked(key):
            return self.do_place()
        s["favors"].append([key,self.j.step[key]])
        s["spent"]+=1
        self.refresh()
        return self.show(self.j.title(key),[self.tell("favor")],[self.toward("Go on",self.saga_place(key),["story",key])])

    def do_trouble(self,key,choice=None):
        """A regional trouble: how it begins, the place it comes from, and how it closes."""
        s,t=self.s,self.side[key]
        stage=s["tales"].get(key)
        if stage is None:
            s["tales"][key]=0
            place=t["turns"][0][4]
            return self.show(t["title"],[t["text"],*(x for _,x in t["life"][1:3])],
                [self.toward("Look into it",place,["trouble",key]),*self.back("Leave it for now")])
        turn=t["turns"][min(stage,1)]
        if choice is None:
            if stage==1 and t["lair"] not in self.j.deeds:
                return self.do_place()
            return self.show(turn[1],[turn[2]],[[a,"",["trouble",key,n]] for n,a in enumerate(either(turn[3]))])
        text=[words.TURNS[turn[1]][choice]]
        if stage==0:
            s["tales"][key]=1
            text+=[t["life"][0][1],self.say("The cause of it is at {p}.",p=t["lair"])]
            if t["lair"] in self.j.deeds:
                text.append("You have already been there, and you know how that went.")
            return self.show(t["title"],text,self.next_choices(key,t["title"]))
        s["tales"]["done"]=[*s["tales"].get("done",[]),key]
        return self.show(t["title"],text+self.earn(2),self.back("Go on"))

    def stage_page(self):
        e=self.s["errand"]
        data=words.ERRANDS[e["id"]]
        stage=data["stages"][e["stage"]]
        text=stage["text"][e["marks"][-1]] if isinstance(stage["text"],dict) else stage["text"]
        return self.show(data["title"],[self.say(text,**e["slots"])],[[c[0],"",["stage",n]] for n,c in enumerate(stage["choices"])])

    def do_stage(self,choice=None):
        """The traveler's own errand."""
        s=self.s
        e=s["errand"]
        data=words.ERRANDS[e["id"]]
        if e["stage"]>=len(data["stages"]):
            return self.do_place()
        stage=data["stages"][e["stage"]]
        if choice is None:
            return self.pressed(self.stage_page(),True)
        _,text,mark=stage["choices"][choice]
        e["marks"].append(mark)
        e["stage"]+=1
        more=self.next_choices("stage",data["title"]) if self.errand_next() else [["Go on","",["end"]]] if self.leads and not s["over"] else self.back("Go on")
        return self.show(data["title"],[self.say(text,**e["slots"]),*self.earn(1 if self.errand_next() else 2)],more)

    def do_main(self,choice=None):
        s,t=self.s,self.tale
        n=s["main"]
        if n>=len(CHAIN):
            return self.do_end()
        kind,i=CHAIN[n]
        place,ready=self.main_next()
        if not ready:
            wait=NEED[n]-self.others()
            return self.show(t["title"],[self.tell("wait"),helping(wait)],self.back())
        if kind=="turn":
            turn=t["turns"][i]
            if choice is None:
                return self.show(turn[1],[turn[2]],[[a,"",["main",k]] for k,a in enumerate(either(turn[3]))])
            s["main"]+=1
            s["turns"].append([turn[1],choice])
            text=[words.TURNS[turn[1]][choice]]
            if s["main"]>=len(CHAIN):
                return self.show(t["title"],text,[["Go on","",["end"]]])
            return self.show(t["title"],text+([] if self.main_next()[1] else ["For now nobody will tell you more. That will change when they have heard of you."]),self.next_choices("main",t["title"]))
        _,title,line=t["beats"][i-1]
        news,_=self.settle(t["id"],str(i))
        s["main"]+=1
        text=[t["text"] if i==1 else "",line,t["life"][LIFE[i]][1] if i in LIFE else "",*news]
        if s["main"]==LAIR+1:
            lair=t["lair"]
            body=payload(self.rows[lair])
            if lair in self.j.deeds or not self.ways(lair):
                return self.show(title,text,[["Go on","",["main"]]])
            return self.show(title,[*text,body["story"],*(x for _,x in discoveries.parts(self.j.places[lair],self.rows)[0])],self.approach("small",lair))
        return self.show(t["title"] if i==1 else title,text,self.next_choices("main",t["title"]))

    # People

    def do_talk(self):
        s=self.s
        at=s["at"]=s["town"]
        site=self.sites[at]
        choices=[[self.j.name(p),"",["person",p]] for p in site["cast"]]
        for k,t in self.side.items():
            if at in t["places"] and k not in s["tales"]:
                choices.append(["Ask about the trouble in this region",t["short"]+".",["trouble",k]])
        goals=[g for g in site["goals"] if g["status"]!="done"]
        if goals and at not in s["worked"]:
            choices.append(["Help with some work",goals[0]["title"]+".",["work"]])
        return self.show(self.j.name(at),["Who do you want to talk to?"],choices+self.living(at)+self.back())

    def do_work(self):
        s=self.s
        goal=next(g for g in self.sites[s["town"]]["goals"] if g["status"]!="done")
        s["worked"].append(s["town"])
        late=self.part()==2
        s["day"]+=late
        self.passes(2)
        return self.show(goal["title"],[*["It is evening already, so you sleep first and begin in the morning."][:late],goal["reason"],self.tell("work"),*self.earn()],self.back())

    def do_person(self,who):
        s,j=self.s,self.j
        site=self.sites[s["town"]]
        done=[d for d in j.deeds.values() if who in d["people"] and d["kind"]!="main"]
        text=[events.fill(self.pick("frame:known",self.frame["known"]),dict(who=j.name(who),deed=done[-1]["title"])) if done else self.tell("greet",who=who)]
        text.append(site["characters"][site["cast"].index(who)])
        edges=[e for e in j.web.edges if who in (e[0],e[2])]
        # What has changed is on people's minds.
        ties=[(j.web.sentence(e,s["town"]),next(j.web.home[k] for k in (e[0],e[2]) if k!=who)) for e in [e for e in edges if bonds.news(e)] or edges]
        if ties:
            line,place=self.pick("tie:"+who,ties)
            text.append("You talk for a while, and this comes up. "+line)
            self.lead(line,place)
        choices=[["Ask about "+quoted(j.book.title(k)),"",["hear",k,who]] for k,e in j.book.events.items() if who in e["people"] and k not in j.deeds][:2]
        return self.show(j.name(who),text,choices+self.topics(who)+[["Talk to somebody else","",["talk"]],*self.back("Say goodbye")])

    def told(self):
        """What people here talk about when nothing is happening: how they live, and why, by turns."""
        at=self.s["town"]
        life=[(t,x) for t,x,*_ in lore.at(self.meta,self.rows,at)]
        return [x for pair in zip_longest(roots.at(self.meta,self.rows,at),life) for x in pair if x]

    def topics(self,who):
        """What this person could tell about life here, as questions. Everybody starts with something different."""
        s=self.s
        told=s.get("topics",{})
        told=told.get(s["town"],[])+told.get("*",[])
        titles=[t for t,_ in self.told() if t in TOPICS]
        n=3*self.sites[s["town"]]["cast"].index(who)%max(1,len(titles))
        e=s["errand"]
        own=self.errand_next() and s["town"] not in e.get("asked",[]) and who not in (e["slots"]["who"],e["slots"]["other"])
        return [[words.ASKED[e["id"]][0],"",["inquire",who]]]*bool(own)+[[TOPICS[t],"",["topic",who,t]] for t in titles[n:]+titles[:n] if t not in told][:3]

    def do_inquire(self,who):
        """Talking with somebody about one's own errand. It is done once in every town."""
        s=self.s
        e=s["errand"]
        if not self.errand_next():
            return self.do_place()
        if s["town"] not in e.setdefault("asked",[]):
            e["asked"].append(s["town"])
        text=events.fill(self.pick("asked:"+e["id"],words.ASKED[e["id"]][1]),dict(who=self.name(who)))
        return self.show(self.j.name(who),[upper(text)],self.topics(who)+[["Talk to somebody else","",["talk"]],*self.back("Say goodbye")])

    def do_topic(self,who,title):
        s=self.s
        told=s.setdefault("topics",{}).setdefault("*" if title==customs.SKY else s["town"],[])
        if title not in told:
            told.append(title)
        text=[t for name,t in self.told() if name==title]
        lead=self.pick("topic:"+title,["{who} thinks about it for a moment before answering.","{who} seems glad that somebody asks.","{who} looks around first, and then tells you."])
        return self.show(self.j.name(who),[upper(events.fill(lead,dict(who=self.name(who)))),*text],
            self.topics(who)+[["Talk to somebody else","",["talk"]],*self.back("Say goodbye")])

    def do_hear(self,key,who):
        """Hearing about something from somebody. It never takes the traveler there."""
        s,j=self.s,self.j
        steps=j.book.tell(key)["steps"]
        place,line=next((x for x in steps if j.town(x[0])==s["town"]),steps[0])
        text=[f"You ask {self.name(who)} about it.",line]
        choices=[]
        if j.town(place)==s["town"]:
            choices.append(self.toward("Go and see for yourself",place,["event",key]))
        else:
            self.lead(line,place)
            text.append(f"That is at {self.name(j.town(place))}, {days(self.far(place))} from here.")
        return self.show(j.book.title(key),text,choices+[["Ask about something else","",["person",who]],*self.back("Say goodbye")])

    def reminded(self):
        """The errand comes to mind of an evening, each time in another way, until there is nothing new to think."""
        e=self.s["errand"]
        lines=words.TRACES[e["id"]][min(e["stage"],2)]
        used=e.setdefault("traces",[])
        n=next((n for n in range(len(lines)) if [e["stage"],n] not in used),None)
        if n is None:
            return []
        used.append([e["stage"],n])
        return [self.say(lines[n],**e["slots"])]

    def do_evening(self):
        s,j=self.s,self.j
        at=s["at"]=s["town"]
        heard=s.setdefault("topics",{}).setdefault(at,[])
        before=heard+s["topics"].get("*",[])
        known=[(title,t) for title,t in self.told() if title not in before and title in (*roots.ALWAYS.values(),*roots.SOMETIMES.values(),"On people’s minds","News from elsewhere","What people remember","A local custom",livelihoods.TITLES[1],livelihoods.FROM,customs.SKY,customs.TABLE,customs.AWAY,customs.OTHERS)]
        text=[self.tell("nights")]
        if known:
            title,line=self.pick("talk:"+at,known)
            (s["topics"].setdefault("*",[]) if title==customs.SKY else heard).append(title)
            text.append(line)
        if self.errand_next():
            text+=self.reminded()
        away=[(line,k) for k in self.sites if k!=at for key,_,line in j.book.at(k) if key not in j.deeds and self.fresh(line)]
        if away:
            line,place=self.rng("news").choice(away)
            text.append(self.tell("carter",p=place)+" "+line)
            self.lead(line,place)
        text+=self.company_line()
        self.passes(2)
        return self.show("An evening "+self.say("at {p}",p=at),text,[["Go to bed and sleep until morning","",["wake"]]])

    def do_wake(self):
        """The next morning, with word of anything that has come of earlier deeds."""
        s,j=self.s,self.j
        s["day"]+=1
        text=[self.tell("mornings"),self.light()]
        place=self.errand_next()
        if place and self.j.town(place)!=s["town"]:
            text.append(self.say(self.pick("errand",["You are no nearer to {p} than you were last night.","You pack your things, and count the days to {p}.","While you lace your boots, you think of {p}, and of what you came for.","Somebody asks where you are headed. You say {p}, and hear yourself say it."]),p=place))
        for k,day in s.get("due",{}).items():
            if day<=s["day"] and k not in s.setdefault("heard",[]) and k in j.grown:
                s["heard"].append(k)
                text.append(self.say("Something has come of what you did. The news is from {p}: ",p=j.grown[k]["a"])+first(j.tell(k)["hook"] or j.tell(k)["text"])[0])
        return self.known(self.do_place(*self.late(),*text))

    # The road

    def reasons(self):
        """Why one might go to each settlement."""
        found={}
        for title,place,_,_ in self.threads():
            found.setdefault(self.j.town(place),[]).append(quoted(title)+" goes on there" if place in self.sites else quoted(title)+self.say(" goes on at {p}, near there",p=place))
        for text,place in self.s["leads"]:
            found.setdefault(self.j.town(place),[]).append("You heard something: "+first(text)[0])
        return found

    def do_roads(self):
        s=self.s
        s["at"]=s["town"]
        why=self.reasons()
        away=self.distances(s["town"])
        choices=[]
        for k in sorted((k for k in self.sites if k!=s["town"]),key=lambda k:(k not in why,away.get(k,4),k)):
            line=upper(days(away.get(k,4)))+", "+scenery.land(self.sites[k]["biome"])+". "+(why[k][0].rstrip(".")+"." if k in why else "You have not been there." if k not in s["seen"] else "")
            choices.append([self.j.name(k),line.strip(),["go",k]])
        return self.show("The road from "+self.name(s["town"]),["Where to?"],choices+self.back("Stay a while longer"))

    def do_go(self,dest,then=None):
        s,j=self.s,self.j
        town=j.town(dest)
        if town==s["town"]:
            s["at"],s["bound"]=dest,None
            text=self.arrive() if dest not in self.sites else []
            return self.with_news(self.run(then),text) if then else self.do_place(*text)
        page=self.known(["go",dest,then])
        if page:
            return page
        n=self.far(dest)
        near=self.step_toward(town)
        s["bound"]=[dest,then]
        s["trips"]+=1
        s["day"]+=n
        phrase=self.sites[s["town"]].get("crossings",{}).get(near,"").split(" · ")[-1].replace("they use","you use")
        text=[f"It is {days(n)} to {self.name(dest)}, "+("" if dest==town else f"near {self.name(town)}, ")+f"{scenery.land(self.sites[town]['biome'])}."+(f" You {phrase}." if phrase else ""),self.tell("roads")]
        met=self.company_meets()
        if met:
            return self.show(met[0],text+[met[1]],met[2],where="On the road")
        text+=self.company_line()
        choices=[[self.say("Go on to {p}",p=dest),"",["arrive"]]]
        stop=next((p["id"] for p in self.meta["stops"] if {p["source"],p["target"]}=={s["town"],near} and not self.finished(p["id"])),None)
        if stop:
            choices.append([self.say("Stop at {p}",p=stop),first(payload(self.rows[stop])["story"])[0],["halt",stop]])
        if self.press_due(town) is not None:
            return self.with_news(self.pressed(self.show("On the road",["You are on the road again."],choices,where="On the road"),False),text)
        return self.show("On the road",text,choices,where="On the road")

    def with_news(self,page,text):
        return dict(page,text=[*text,*page["text"]])

    def do_halt(self,stop):
        """A place beside the road. The journey goes on from there."""
        self.s["at"]=stop
        self.passes(1)
        body=payload(self.rows[stop])
        label,more=button(outcomes.task(body["task"])[0])
        return self.show(self.j.name(stop),[body["story"]],[[label,more,["halted",stop]],*self.unseen(stop,2),*[t for t in self.things(stop) if t[2][0] in ("event","meeting")][:3],["Walk on","",["arrive"]]])

    def do_halted(self,stop):
        page=self.do_task(stop)
        return dict(page,choices=[["Walk on","",["arrive"]]])

    def do_arrive(self):
        s=self.s
        dest,then=s["bound"]
        s["bound"]=None
        s["at"]=s["town"]=self.j.town(dest)
        self.passes(1)
        text=self.arrive()
        if dest!=s["at"]:
            s["at"]=dest
            text+=self.arrive()
        text=[*self.late(),*text]
        page=self.with_news(self.stage_page() if then==["stage"] and self.errand_next() else self.run(then),text) if then else self.do_place(*text)
        return page if self.press_due(s["town"]) is None else self.pressed(page,True)

    # A story of one's own: what comes to the traveler, whether or not they go looking for it

    def own(self):
        """What has happened to the traveler so far, while the errand is still going on."""
        return self.s.get("own") if not self.s["over"] and self.errand_next() else None

    def late(self):
        """One trace of something that the traveler did, or walked away from, some days ago."""
        own=self.own()
        found=[x for x in own["late"] if x[0]<=self.s["day"]][:1] if own else []
        for x in found:
            own["late"].remove(x)
        return [x[1] for x in found]

    def press_due(self,town=None):
        """The next trouble with the errand, when the traveler is on the way to the next step of it."""
        own=self.own()
        if not own or town and town!=self.j.town(self.errand_next()):
            return None
        stage=2*self.s["errand"]["stage"]
        return next((n for n in (stage,stage+1) if n not in own["press"]),None)

    def pressed(self,page,chain):
        """Trouble with the errand, and then the page that was due. With chain, everything left before this step comes first."""
        n=self.press_due()
        if n is None:
            return page
        own=self.s["own"]
        own["press"].append(n)
        own.update(scene=["press",n,None],held=page,chain=chain)
        return self.do_own()

    def known(self,due):
        """Somebody who knows the traveler from before, once in a settlement. Then the page or the action that was due."""
        s=self.s
        own=self.own()
        cast=self.sites[s["town"]]["cast"]
        who=next((p for p in cast if p not in (s["errand"]["slots"]["who"],s["errand"]["slots"]["other"])),None)
        if not own or not who or s["town"] in own["met"] or own["known"]>=len(lead.KNOWN[s["past"]]):
            return due if isinstance(due,dict) else None
        own["met"].append(s["town"])
        own.update(scene=["known",own["known"],who],held=due,chain=False)
        own["known"]+=1
        return self.do_own()

    def do_own(self,choice=None):
        """Something that happens to the traveler. Walking away from it is a choice too, and is paid for later."""
        s=self.s
        own=s["own"]
        kind,n,who=own["scene"]
        m=(lead.KNOWN[s["past"]] if kind=="known" else lead.PRESS[s["errand"]["id"]])[n]
        slots=dict(s["errand"]["slots"],**({"who":who} if who else {}))
        if choice is None:
            return self.show(m["title"],[self.say(m["scene"],**slots)],[[self.say(a,**slots),"",["own",k]] for k,(a,_,_) in enumerate(m["choices"])]+
                ([["Walk away from it","",["own",-1]]] if "ignored" in m else []))
        if choice<0:
            own["late"].append([s["day"]+2,self.say(m["ignored"],**slots)])
            return self.do_held()
        _,text,mark=m["choices"][choice]
        own["late"].append([s["day"]+2,self.say(m["later"][mark],**slots)])
        return self.show(m["title"],[self.say(text,**slots)],[["Go on","",["held"]]])

    def do_held(self):
        """What was put off while something else happened."""
        own=self.s["own"]
        due,own["held"]=own["held"],None
        if not due:
            return self.do_place()
        return self.run(due) if isinstance(due,list) else self.pressed(due,True) if own["chain"] else due

    # Company

    def company_line(self):
        c=self.s["company"]
        return [self.pick("company:"+c["id"],words.COMPANY[c["id"]]["lines"])] if c["id"] and not c["gone"] else []

    def company_meets(self):
        """Whether somebody joins, or something happens with whoever is there already."""
        s=self.s
        c=s["company"]
        if s["trips"]-c["since"]<2 or s["trips"]%2:
            return None
        if c["id"] is None:
            free=[k for k in words.COMPANY if k not in c["left"]]
            if not free:
                return None
            k=self.rng("company").choice(free)
            w=words.COMPANY[k]
            return upper(w["name"]),w["meet"],[[w["ask"],"",["join",k,1]],[w["no"],"",["join",k,0]]]
        w=words.COMPANY[c["id"]]
        if c["gone"] or c["stage"]>=len(w["scenes"]):
            return None
        text,choices=w["scenes"][c["stage"]]
        return upper(w["name"]),text,[[a,"",["company",n]] for n,(a,_,_) in enumerate(choices)]

    def on(self):
        return [[self.say("Go on to {p}",p=self.s["bound"][0]),"",["arrive"]]]

    def do_join(self,key,yes):
        c=self.s["company"]
        c["since"]=self.s["trips"]
        w=words.COMPANY[key]
        if yes:
            c["id"]=key
        else:
            c["left"].append(key)
        return self.show(upper(w["name"]),[w["yes" if yes else "sent"]],self.on(),where="On the road")

    def do_company(self,n):
        c=self.s["company"]
        w=words.COMPANY[c["id"]]
        _,text,c["mark"]=w["scenes"][c["stage"]][1][n]
        c["stage"]+=1
        c["since"]=self.s["trips"]
        c["gone"]=c["mark"] in ("stay","cross","go")
        return self.show(upper(w["name"]),[text],self.on(),where="On the road")

    # The end, and what is known so far

    def do_end(self,story=None):
        s,j=self.s,self.j
        if story is None and s["kept"]:
            return self.show("The last evening",[words.LAST[0]],[["Tell them about "+self.lower(t),"It is about "+w[:1].lower()+w[1:],["end",n]] for n,(t,w,_) in enumerate(s["kept"][-7:])]+
                [["Say that you are no good at stories","",["end",-1]]])
        s["over"]=True
        own=self.leads and s["main"]<len(CHAIN)
        text=[f"That is the end of {quoted(words.ERRANDS[s['errand']['id']]['title'] if own else self.tale['title'])}, or as much of an end as such things have. It took you {days(s['day'])}."+
            ("" if own else f" People will argue about what happened at {self.name(self.tale['lair'])}. You were there.")]
        if own:
            text+=[t for _,t in s["own"]["late"][:2]]
        if story is not None and story>=0:
            title,_,about=s["kept"][-7:][story]
            text.append(f"You told them about {self.lower(title)}. "+("You told it as if it had happened to somebody else. An old woman across the table was not taken in, and filled your cup." if about=="me" else "Halfway through you saw that it was really about a person you know. In the morning you wrote to them."))
        left=list(dict.fromkeys(d["after"] for d in j.deeds.values() if d["after"]))
        if left:
            self.rng("end").shuffle(left)
            text.append("Some things stay as you left them. "+" ".join(left[:4]))
        ends=[d["text"] for d in j.deeds.values() if d["kind"]=="saga"]
        text+=ends[-2:]
        e=s["errand"]
        data=words.ERRANDS[e["id"]]
        text.append(self.say(data["undone"] if self.errand_next() else data["ends"][e["marks"][-1]],**e["slots"]))
        c=s["company"]
        if c["id"]:
            w=words.COMPANY[c["id"]]["ends"]
            text.append(w.get(c["mark"],w["walk"]))
        going=[quoted(t) for t,_,action,_ in self.threads() if action[0] in ("story","trouble")]
        if going:
            text.append(("One thing goes" if len(going)==1 else "Other things go")+" on without you: "+", ".join(going[:5])+".")
        text.append(words.MANNER[max(s["manner"],key=s["manner"].get)])
        return self.show("Afterward",text,[["Walk on in this world","There is more here than anybody can see in one journey.",["place"]],["Begin another journey","Another world, and somebody else’s boots.",["new"]]])

    def lower(self,title):
        return "the "+title[4:] if title.startswith("The ") else title

    def notes(self):
        """What the traveler knows. It opens over the page and can be closed again."""
        s,j=self.s,self.j
        if not j or s["under"]:
            return self.page
        text,choices=[],[]
        for title,place,action,line in self.threads():
            text.append(f"{title}. {line} Next: {self.name(place)}"+("" if place in self.sites else self.say(", near {p}",p=j.town(place)))+".")
        for line,place in s["leads"]:
            text.append(f"You heard this about {self.name(j.town(place))}: {line}")
        for line,answer,place in s.get("answered",[])[-4:]:
            text.append(f"You found this out at {self.name(place)}: {answer}")
        if s["kept"]:
            text.append("Stories you carry with you: "+", ".join(self.lower(t) for t,_,_ in s["kept"])+".")
        text.append(f"Settled so far: {self.others()+min(s['main'],len(CHAIN))}. Favors that you are owed: {max(0,self.owed)}.")
        s["under"]=s["page"]
        s["page"]=self.show("What you know",text,[["Go on","",["close"]]])
        return self.page

    def account(self):
        """The whole journey as plain text."""
        out=[]
        for where,title,text,label in self.s["transcript"]:
            out+=[title.upper()+(f"  ({where})" if where else ""),*text,"> "+label]
        page=self.s["under"] or self.page
        out+=[page["title"].upper()+(f'  ({page["where"]})' if page["where"] else ""),*page["text"],"The word for this world: "+self.code]
        return "\n\n".join(out)+"\n"

    # Keeping a journey

    def save(self,folder):
        """The world is written once and the journey after every click."""
        folder=Path(folder)
        folder.mkdir(parents=True,exist_ok=True)
        if self.j:
            path=folder/"world.json.gz"
            made=folder/"world.txt"
            if not path.exists() or not made.exists() or made.read_text()!=self.code:
                replace(path,gzip.compress(json.dumps([self.doc,self.trace]).encode(),5))
                replace(made,self.code.encode())
        replace(folder/"journey.json",json.dumps(self.s,ensure_ascii=False).encode())

    def mend(self):
        """Older saved pages went to another town when somebody was only asked about something."""
        page=self.s.get("page") or {}
        who=next((k for k in self.sites[self.s["town"]]["cast"] if self.j.name(k)==page.get("title")),None)
        for c in page.get("choices",[]) if who else []:
            act=c[2]
            if c[0].startswith("Ask about") and act[0]=="go" and len(act)>2 and act[2] and act[2][0]=="event":
                c[1],c[2]="",["hear",act[2][1],who]

    @classmethod
    def load(cls,folder):
        """The journey that was last saved, or nothing when there is none that can be read."""
        folder=Path(folder)
        try:
            s=json.loads((folder/"journey.json").read_text())
            game=cls(s["seed"])
            game.s=s
            if s["errand"]:
                if (folder/"world.txt").read_text()!=game.code:
                    return None
                game.doc,game.trace=json.loads(gzip.decompress((folder/"world.json.gz").read_bytes()))
                journal.write(game.doc,s["log"])
                game.read_world()
                game.mend()
            return game
        except (OSError,ValueError,KeyError,TypeError,EOFError):
            return None


def replace(path,data):
    """Write a file so that a crash leaves the old one."""
    new=path.with_name(path.name+".new")
    new.write_bytes(data)
    os.replace(new,path)


def folder():
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home()/".local/share")/"worldbook-traveler"


def main():
    from argparse import ArgumentParser
    from textwrap import fill
    p=ArgumentParser(description="A text story in a generated world.")
    p.add_argument("--seed",help="a word that always gives the same world")
    p.add_argument("--new",action="store_true",help="begin another journey instead of going on with the last one")
    a=p.parse_args()
    game=None if a.new or a.seed else Game.load(folder())
    game=game or Game(a.seed)
    while True:
        page=game.page
        print("\n"+"—"*60+f'\n{page["title"]}'+(f'   ({page["where"]})' if page["where"] else "")+"\n")
        for t in page["text"]:
            print(fill(t,78)+"\n")
        for n,(label,more,_) in enumerate(page["choices"],1):
            print(fill(f"{n}. {label}"+(f"  ({more})" if more else ""),78,subsequent_indent="   "))
        try:
            answer=input("\nA number, n for what you know, q to stop: ").strip().lower()
        except EOFError:
            answer="q"
        if answer=="q":
            break
        if answer=="n":
            game.notes()
        elif answer.isdigit() and 0<int(answer)<=len(page["choices"]):
            game.choose(int(answer)-1)
            game.save(folder())


if __name__=="__main__":
    main()
