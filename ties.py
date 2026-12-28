"""The web between people, factions and places, and the plots that follow from it.

Only plain relationships are stored. Every plot hook is worked out from the stored
links when it is shown, so it always agrees with the graph.
"""
from collections import defaultdict
from random import Random
from composer import record,link
from naming import tidy
from semantics import check,payload,roles

DENSITY={"few":"Loose · about 1 per person","normal":"Close · about 2 per person","many":"Tangled · about 3 per person"}
RATE={"few":.7,"normal":1.4,"many":2.4}
# Sentence for the pair, then possible particulars.
KINDS={
 "kin":("{a} and {b} are family",[
  "each was told the other had died","one left on the morning of the other’s wedding","they were raised under different surnames",
  "both were promised the same house","they write once a year and never mention it","one gave up an apprenticeship so the other could take it",
  "a grandmother’s ring is worn by one and claimed by the other","they agreed on a story about the fire and only one still keeps to it"]),
 "owes":("{a} owes {b}",[
  "the money for a roof that leaked the first night","three winters of rent, never written down","a favor promised at a graveside",
  "the price of a cart lost on a road that was closed","an alibi","passage for two, only one of whom arrived",
  "a year’s work, half of it done","the name of whoever opened the gate"]),
 "rival":("{a} and {b} are rivals",[
  "both signed for the same piece of land","each says the other copied the masterwork","one was chosen for the council by a single vote",
  "they were partners until the books were checked","both claim the discovery that made one of them known","neither will sit while the other is in the room",
  "each has paid for the other’s bad reviews","they wanted the same apprentice, who went to neither"]),
 "trusts":("{a} trusts {b}",[
  "with the only spare key","with a letter to be opened after a funeral","to say plainly when something is a bad idea",
  "with the true story of an old scar","to keep the children if it comes to that","with a map that was supposed to be burned",
  "because of one night neither will describe","more than the evidence supports"]),
 "suspects":("{a} suspects {b}",[
  "of selling the same goods twice","of knowing who broke the seal","of reading letters before passing them on",
  "of having been somewhere else that night","of taking payment from both sides","of moving the boundary stone",
  "of using a dead person’s name","of having found it and said nothing"]),
 "teaches":("{a} is teaching {b}",[
  "to read a ledger that has been altered","the old road signs","how to leave a place without being noticed",
  "a trade the family disapproves of","to copy a signature, for what sounds like a good reason","the names of everyone who is owed an apology",
  "which guides to refuse","the version of the story that is not told to visitors"])}
# These only come about while a world is played, so each has a sentence of its own for what made it so.
SINCE={
 "friends":"{a} and {b} have been friends",
 "parted":"{a} and {b} have not spoken to each other",
 "rival":"{a} and {b} have been rivals",
 "trusts":"{a} has trusted {b}",
 "suspects":"{a} has suspected {b}"}
COLORS={"kin":"#2f8f5b","owes":"#e0a526","rival":"#c8372d","trusts":"#2f7fc1","suspects":"#8b4bb8","teaches":"#17a2a2","friends":"#3fb6e8","parted":"#8a8a8a","clue":"#fff6d8","echo":"#ffab6b"}
NAMES={"kin":"family","owes":"debt","rival":"rivals","trusts":"trust","suspects":"suspicion","teaches":"teaching",
       "friends":"friends","parted":"no longer speaking"}
ORDER=["owes","kin","rival","trusts","suspects","kin","owes","trusts","rival","teaches"]
CLUES=[
 "A sketch found at {here} shows {there} from an angle nobody can stand at.",
 "Someone has scratched the way to {there} into the stone at {here}, then tried to scratch it out.",
 "A glove dropped at {here} has a twin hanging on a stick at {there}.",
 "Mud on the threshold of {here} is a color found only around {there}.",
 "A list left at {here} counts the days since something was taken to {there}. It stops yesterday.",
 "The rope at {here} was cut from a longer one. The rest of it is still tied at {there}.",
 "A child at {here} sings a rhyme that gives the number of steps to {there}.",
 "A torn map at {here} is missing one corner. The missing corner would show {there}.",
 "Three separate visitors have asked at {here} how to reach {there}. None of them came back the same way.",
 "Tally marks at {here} repeat at {there} in the same hand, one higher.",
 "A small carved figure sits in a niche at {here}. The empty niche at {there} is the same size.",
 "A supply cache at {here} is addressed to whoever keeps watch over {there}.",
 "An old guide’s notes at {here} warn against visiting {there} on a full stomach, underlined twice.",
 "The token left at {here} belongs to a set. Two more have turned up near {there}.",
 "Candle stubs at {here} are the same odd green as those burned at {there}.",
 "A name cut into a beam at {here} appears again at {there}, with a much later date."]


def generate(doc,brief,pins,wild,local,tales,rows,fact):
    density=brief["direction"].get("ties","normal")
    check(density in DENSITY,"unknown relationship density")
    rng=Random("ties:"+brief["seed"])
    people=[(k,i) for i,p in enumerate(pins) for k in p["cast"]]
    rng.shuffle(people)
    ties,pairs,used=[],set(),defaultdict(list)
    for n in range(round(len(people)*RATE[density])):
        a,i=people[n%len(people)]
        options=[(k,j) for k,j in people if k!=a and frozenset((a,k)) not in pairs]
        if not options:
            continue
        # Neighbors know each other best, but most stories travel.
        b,_=rng.choices(options,[3 if j==i else 2 for _,j in options])[0]
        pairs.add(frozenset((a,b)))
        kind=ORDER[n%len(ORDER)]
        if not used[kind]:
            used[kind]=rng.sample(KINDS[kind][1],len(KINDS[kind][1]))
        ties.append(fact(f"tie.{n}","treats_as",actor=a,target=b,treatment=kind+": "+used[kind].pop()))
    sides=[k for k in ("folk","neighbor","millers","fair.council") if k in rows]
    for k,_ in people:
        if rng.random()<.6:
            ties.append(fact("side."+k,"treats_as",actor=k,target=rng.choice(sides),treatment="loyal"))
    # Physical clues lead from ordinary sites toward the strange ones, and between towns.
    clues,texts=[],[]
    aims=[(w["id"],None) for w in wild]
    parents={p["id"]:p["parent"] for p in local}
    asides={p["id"] for p in local if p.get("aside")}
    plain=[p for p in local if p["id"] not in asides]
    aims+=[(p["id"],p["parent"]) for p in rng.sample(plain,min(len(plain),round(len(pins)*RATE[density])))]
    sources=rng.sample(sorted(parents),len(parents))
    # Small stories hold a clue only when the other sites run out.
    sources.sort(key=lambda k:k in asides)
    for n,(there,parent) in enumerate(aims):
        here=next((k for k in sources if k!=there and parents[k]!=parent),None)
        if not here:
            break
        sources.remove(here)
        if not texts:
            texts=rng.sample(CLUES,len(CLUES))
        key=f"clue.{n}"
        record(doc,key,"type.concept","Clue","home",dict(text=texts.pop()),{"origin":"connections-v1"})
        link(doc,key,"support",here)
        link(doc,key,"targets",there)
        clues.append(key)
    return dict(ties=ties,clues=clues)


class Web:
    """Read the stored links back as relationships with live names."""
    def __init__(self,doc,meta):
        self.rows={r["record_id"]:r for r in doc["record_snapshot"]}
        self.home={k:p["id"] for p in meta.get("sites",[]) for k in p.get("cast",[])}
        self.edges,self.side=[],{}
        web=meta.get("web") or {}
        args=roles(doc) if web else {}
        for key in web.get("ties",[]):
            v=args[key]
            kind,_,why=v["treatment"].partition(": ")
            if kind=="loyal":
                self.side[v["actor"]]=v["target"]
            else:
                self.edges.append((v["actor"],kind,v["target"],why))
        self.clues=[]
        ends={(e["from_record_id"],e["link_kind"]):e["to_record_id"] for e in doc["record_link"]
              if e["from_record_id"].startswith("clue.")}
        for key in web.get("clues",[]):
            here,there=ends[key,"support"],ends[key,"targets"]
            self.clues.append((here,there,tidy(payload(self.rows[key])["text"].format(here=self.name(here),there=self.name(there)))))

    def name(self,key):
        return self.rows[key]["label"]

    def group(self,key):
        name=self.name(key)
        return name[0].lower()+name[1:] if name.startswith("The ") else name

    def of(self,person):
        return tidy(f'{self.name(person)} of {self.name(self.home[person])}')

    def sentence(self,edge,place=None):
        a,kind,b,why=edge
        def who(k):
            return self.name(k) if self.home[k]==place else self.of(k)
        if why.startswith("since “"):
            return tidy(SINCE[kind].format(a=who(a),b=who(b))+" "+why+".")
        text=KINDS[kind][0].format(a=who(a),b=who(b))
        return tidy(text+(": " if kind in ("kin","rival","owes") else " ")+why+".")

    def around(self,place):
        """Ties of the people who live here, as (sentence, other place)."""
        result=[]
        for e in self.edges:
            ends=self.home[e[0]],self.home[e[2]]
            if place in ends:
                result.append((self.sentence(e,place),ends[ends[0]==place]))
        return result

    def legend(self):
        """What the colors of the lines mean, as (color, name). What only comes about in play is left out until it does."""
        there={e[1] for e in self.edges}
        return [(COLORS[k],name) for k,name in NAMES.items() if k in KINDS or k in there]

    def lines(self,place):
        """Relationships and clues that leave a place, as (kind, other place)."""
        found=[(kind,b if a==place else a) for a,kind,b in self.pairs() if place in (a,b) and a!=b]
        return list(dict.fromkeys(found))

    def pairs(self):
        return [(self.home[a],kind,self.home[b]) for a,kind,b,_ in self.edges]+[(a,"clue",b) for a,b,_ in self.clues]

    def loyal(self,place):
        return [f"{self.name(k)} sides with {self.group(s)}." for k,s in self.side.items() if self.home[k]==place]

    def leads(self,place):
        return [(text,there if here==place else here) for here,there,text in self.clues if place in (here,there)]

    def plots(self,near=()):
        """Situations that follow from two or more links meeting. Closest to `near` first."""
        found=[]
        def add(title,text,people):
            found.append((title,tidy(text),list(dict.fromkeys(self.home[k] for k in people)),frozenset(people)))
        by=defaultdict(list)
        for a,kind,b,why in self.edges:
            by[kind].append((a,b,why))
        trust={(a,b) for a,b,_ in by["trusts"]}
        side=self.side
        for a,b,why in by["kin"]:
            if a in side and b in side and side[a]!=side[b]:
                add("A divided family",f"{self.of(a)} and {self.of(b)} are family, but one sides with {self.group(side[a])} and the other with {self.group(side[b])}. When those two groups disagree, both will be asked to choose.",(a,b))
        for a,b,why in by["owes"]:
            if a in side and b in side and side[a]!=side[b]:
                add("A debt with a use",f"{self.of(a)} sides with {self.group(side[a])} and owes {self.of(b)}: {why}. {self.group(side[b])[0].upper()+self.group(side[b])[1:]} could collect in secrets instead.",(a,b))
            for c,d,_ in by["owes"]:
                if c==b and d!=a:
                    add("A chain of debts",f"{self.of(a)} owes {self.of(b)}, who owes {self.of(d)}. If the first cannot pay, all three fall.",(a,b,d))
        for a,b,why in by["rival"]:
            for c in self.home:
                if c not in (a,b) and {(a,c),(c,a)}&trust and {(b,c),(c,b)}&trust:
                    add("The go-between",f"{self.of(a)} and {self.of(b)} are rivals: {why}. {self.of(c)} is close to both, and is the only one who could carry a message between them.",(c,a,b))
            for x,y in ((a,b),(b,a)):
                for c,d,_ in by["owes"]:
                    if c==x and d!=y:
                        add("An opening for a rival",f"{self.of(x)} owes {self.of(d)}. {self.of(y)}, a rival, would pay well to own that debt.",(y,x,d))
        for a,b,why in by["suspects"]:
            for c,d,_ in by["trusts"]+[(b0,a0,w) for a0,b0,w in by["kin"]]+by["kin"]:
                if d==b and c!=a:
                    add("Two opinions",f"{self.of(a)} suspects {self.of(b)} {why}. {self.of(c)} would vouch for them. Only one can be right.",(b,a,c))
        for a,b,why in by["teaches"]:
            for c,d,_ in by["rival"]+[(d0,c0,w) for c0,d0,w in by["rival"]]:
                if c==a and d!=b:
                    add("The rival’s pupil",f"{self.of(a)} is teaching {self.of(b)} {why}. {self.of(d)}, a rival of the teacher, has begun to take an interest.",(b,a,d))
        near=set(near)
        found.sort(key=lambda p:-len(near&set(p[2]))/len(p[2]))
        # Spread the choice over different people and different kinds of plot.
        result,seen,titles=[],set(),defaultdict(int)
        for title,text,places,people in found:
            if len(people&seen)>1 or titles[title]>1:
                continue
            seen|=people
            titles[title]+=1
            result.append(dict(title=title,text=text,places=places))
        return result
