"""Local exploration sites: graph ownership is independent of map placement."""
from math import cos, sin, pi
from random import Random
from functools import lru_cache
from composer import record,link
from semantics import check,payload
import habitats
import naming
import sidestories
import voices
import outcomes
import terrain

DENSITY={"light":"Light · 3 per place","dense":"Dense · 5 per place","packed":"Packed · 8 per place"}
# A signature site for each settlement or landmark type.
SIGNATURE={
 "Home":("gate","The Understreet","A second set of house numbers runs along a buried street beneath the settlement.","Follow the buried street and find where its house numbers begin."),
 "Market":("trade","False Bottom Row","A row of market stalls shares one cellar. Every stallholder claims a different door is the only entrance.","Go down to the shared cellar and look for a delivery that went missing."),
 "Mill":("mill","The Tailrace","A disused wheel turns against the current when the mill gates close.","Follow the water to find out what turns the wheel at night."),
 "Storehouse":("trade","The Cold Rooms","A line of numbered shelves disappears beneath the storeroom floor.","Scrape the frost from the shelves and read the storage list behind it."),
 "Ruin":("ruin","The Lower Gallery","Fresh scaffolds surround an arch set inside a much older wall. No one agrees which side was the entrance.","Make a charcoal rubbing of the arch to find out which side was the entrance."),
 "Lookout":("watch","The Signal Pit","From below the watch platform, a polished disc can flash a message beyond the horizon line.","Stay after the watch ends and find out who is answering the signals."),
 "Crossing":("gate","The Third Passage","A line of boot prints leaves the official route just before the toll station.","Follow the boot prints to see how people avoid the toll."),
 "Observatory":("watch","The Blind Lens","A shuttered telescope points down into a narrow gorge. Its log records a single bright light every winter.","Point the telescope into the gorge at night and look for the light."),
 "Resource":("mine","The Claim Steps","Old boundary marks run down a stair cut into the exposed ground.","Follow the boundary marks and find the one that is missing."),
 "Outpost":("watch","The Pigeon Loft","Half the message tubes bear the name of an outpost absent from every chart.","Follow a pigeon to the outpost that is on no chart."),
 "Camp":("camp","The Abandoned Ring","The ashes are cold but the cooking pots have been freshly scrubbed.","Turn over the largest pot and read the marks on the bottom."),
 "Anchorage":("trade","The Dry Berth","The outline of a hull is pressed into a platform well above the waterline.","Find out how a ship was brought so far above the water."),
 "Sanctuary":("shrine","The Quiet Chamber","The inner door is worn smooth at the height of a child’s hand.","Look in the oldest guest book for the children who used this door.")}
EXTRA=[
 ("mine","Saltworks","White crystals outline a sealed door at the end of a disused shaft.","Find another way round to see what is behind the sealed door."),
 ("camp","Wayhouse","Three beds are made for a party that has never arrived.","Ask who has been paying for the three empty beds."),
 ("watch","Watchtower","A signal flag is sewn from pieces of two rival banners.","Read the message sewn into the edge of the flag."),
 ("garden","Physic Garden","Half the plants are labeled with the names of illnesses nobody remembers.","Ask an old gardener what the unlabeled plant is."),
 ("gate","Floodgate","The gatekeeper has chained one wheel open, even through the dry season.","Climb down and see why the gatekeeper leaves one wheel open."),
 ("ruin","Sunken Court","The benches face a chair buried to the armrests in silt.","Dig out the judge’s chair and read what is carved under it."),
 ("trade","Counting House","All the ledgers list a small payment to the same absent worker.","Search the old pay chest to learn who the absent worker is."),
 ("den","Hollow Den","A trail of shed fur leads under a wall into a warm nest of stolen blankets.","Look at the collar in the nest without waking the pups."),
 ("camp","Bathhouse","A bitter mineral spring has turned the public baths green overnight.","Follow the green water uphill to where it comes from."),
 ("garden","Apiary","The bees have sealed one empty hive with a thick layer of red wax.","Follow the bees to find out where the red wax comes from."),
 ("watch","Bell Foundry","A cracked bell hangs from an iron frame beside a stack of rejected molds.","Compare the crack in the bell with the molds, to find out why it broke."),
 ("ruin","Archive Vault","A sealed shelf contains letters addressed to houses lost generations ago.","Put the undelivered letters in order and work out which street they were for.")]
ROOTS="Ember Briar Juniper Hollow Green Ash Pale Quartz Heron Blue Silver Drift Amber Thorn Salt Copper Flint Crow Raven Willow Frost Dusk Wren Wolf Dawn Fox Iron Red Glass Honey Moth Fern".split()
CAVES=[
 ("Vein","A cold draft blows from a seam in the limestone.","Chalk vestibule → rope descent → flooded gallery","Follow the cold draft to find a second way out of the cave."),
 ("Mouth","The entrance narrows to a crawl beneath a shelf of stone.","Fox crawl → root chamber → echoing well","Climb down to the well and find out whose voices you can hear."),
 ("Deep","A broken winch hangs over a deep vertical shaft.","Winch platform → hanging bridge → crystal grotto","Cross the hanging bridge and bring back a piece of the blue mineral."),
 ("Warren","Small paw prints disappear through a gap in a collapse.","Bone chamber → narrow chimney → nest ledge","Look at the nest, and find a way out before the mother comes back.")]
SHRINES=[
 ("Lantern","A flame suspended in an empty lantern burns brighter when someone tells a lie.","Find out which promise keeps the lantern alight."),
 ("Mirror","The shrine pool reflects the streets as they appeared a hundred years ago.","Draw the lost doorway that shows in the pool."),
 ("Thread","A red thread runs between the names of strangers who will meet tomorrow.","Follow the red thread to its end and read the last name."),
 ("Rain","Rain falls upward from a basin into a cloud trapped beneath the dome.","Catch one drop of the rising rain in a cup.")]


def assign_positions(parent,pins,occupied,count,z,rng):
    """Prefer dry sites near their parent, clear of the parent's label and other markers."""
    x,y=parent["x"],parent["y"]
    candidates=[]
    for b in range(max(4,parent["cell"]//terrain.W-21),min(terrain.H-4,parent["cell"]//terrain.W+22)):
        for a in range(max(4,parent["cell"]%terrain.W-21),min(terrain.W-4,parent["cell"]%terrain.W+22)):
            cell=b*terrain.W+a
            if z[cell]<=0:
                continue
            u,v=terrain.xy(cell)
            d=(u-x)**2+(v-y)**2
            if not 24**2<=d<=83**2:
                continue
            if any((u-s["x"])**2+(v-s["y"])**2<25**2 for s in pins):
                continue
            candidates.append((cell,u,v))
    candidates=rng.sample(candidates,min(165,len(candidates)))
    result=[]
    phase=rng.random()*2*pi
    for j in range(count):
        angle=phase+2*pi*j/count
        radius=rng.randrange(39,68)
        def score(t):
            i,u,v=t
            return ((u-x-radius*cos(angle))**2+(v-y-radius*sin(angle))**2
                +sum(max(0,21**2-(u-a)**2-(v-b)**2)*40 for a,b in occupied if abs(u-a)<21)
                +sum(7000 for s in pins if abs(u-s["x"])<68 and abs(v-s["y"]-(27 if s["y"]<420 else -27))<11))
        # A tiny island can have several underground entrances at one settlement.
        if not candidates:
            result.append((parent["cell"],x,y))
            continue
        best=min(candidates,key=score)
        candidates.remove(best)
        occupied.append(best[1:])
        result.append(best)
    return result


@lru_cache(maxsize=48)
def placement(seed,form,sea,n,sites,other):
    z=terrain.grid(seed,form,sea)[1]
    pins=[dict(id=k,x=x,y=y,cell=c) for k,x,y,c in sites]
    occupied=list(other)
    return [assign_positions(p,pins,occupied,n,z,Random(seed+p["id"])) for p in pins]


def generate(doc,brief,pins,stops,wild,settings,fact,fitted=False):
    density=brief["direction"].get("density","dense")
    check(density in DENSITY,"unknown local density")
    n={"light":3,"dense":5,"packed":8}[density]
    _,z=terrain.grid(settings["seed"],settings["form"],settings["sea"])
    locations=placement(settings["seed"],settings["form"],settings["sea"],n,
        tuple((p["id"],p["x"],p["y"],p["cell"]) for p in pins),
        tuple((p["x"],p["y"]) for p in stops+wild))
    magic=brief["themes"]["fantasy"] not in ("grounded","low")
    targets={e["from_record_id"]:e["to_record_id"] for e in doc["record_link"]
             if e["link_kind"]=="targets" and e["from_record_id"].startswith("atlas.goal.")}
    owners={e["from_record_id"]:e["to_record_id"] for e in doc["record_link"] if e["link_kind"]=="participant"}
    out=[]
    # Each regional site and cave is used once; common sites fill the rest.
    fresh={}
    for p in pins if fitted else []:
        if p["biome"] not in fresh:
            land=habitats.LAND[p["biome"]]
            fresh[p["biome"]]=([s for s in land["sites"] if magic or s[1] not in habitats.UNCANNY],[land["cave"]])
            Random("sites:"+brief["seed"]+p["biome"]).shuffle(fresh[p["biome"]][0])
    pile=sidestories.Pile(brief["seed"],magic,brief["godless"],voices.chosen(brief)) if fitted and brief.get("sidestories") else None
    seen,spent=set(),set()
    for i,p in enumerate(pins):
        rng=Random("district-v1:"+brief["seed"]+":"+p["id"])
        positions=locations[i]
        roots=rng.sample(ROOTS,n)
        if brief.get("plain"):
            words=list(dict.fromkeys([*naming.SIDES,*(naming.LANDS[p["biome"]][0] if "biome" in p else [])]))
            rng.shuffle(words)
            roots=["The "+w for w in sorted(words,key=lambda w:w in spent)[:n]]
            spent.update(r[4:] for r in roots[1:3])
        kind,name,story,task=SIGNATURE[p["kind"]]
        cave,cave_story,rooms,cave_task=rng.choice(CAVES)
        shrine,shrine_story,shrine_task=rng.choice(SHRINES)
        if not magic:
            shrine_story="Generations of travelers have left a token here in exchange for safe passage."
            shrine_task="Look in the shrine’s book for the owner of a token that was left here today."
        options=[(kind,name,story,task,""),
                 ("cave",roots[1]+" "+cave,cave_story,cave_task,rooms),
                 ("shrine",roots[2]+(" "+shrine if magic else "")+" Shrine" if brief.get("plain") else "Shrine of the "+roots[2]+" "+shrine,shrine_story,shrine_task,"")]
        for j,(k,label,story,task) in enumerate(rng.sample(EXTRA,n-3),3):
            options.append((k,roots[j]+" "+label,story,task,""))
        tales={}
        if fitted:
            own,caves=fresh[p["biome"]]
            cave_used=not caves
            if caves:
                cave,cave_story,rooms,cave_task=caves.pop()
                options[1]=("cave",roots[1]+" "+cave,cave_story,cave_task,rooms)
            # Leave some for the region's other settlements.
            regional=range(n-1,1,-1)[:max(1,(n-1)//2)]
            if pile:
                regional=regional[:{3:0,5:1,8:2}[n]]
            open_slots=set(range(2,n))
            for slot in regional:
                if own:
                    options[slot]=(*own.pop(),"")
                    if brief.get("plain") and not options[slot][1].startswith(("The ","A ")):
                        options[slot]=(options[slot][0],"The "+options[slot][1],*options[slot][2:])
                    open_slots.remove(slot)
            if pile:
                # A small story takes every slot that would otherwise repeat a common site.
                if p["kind"] in seen:
                    open_slots.add(0)
                if cave_used:
                    open_slots.add(1)
                seen.add(p["kind"])
                shown={options[slot][0] for slot in range(n) if slot not in open_slots}
                for slot in sorted(open_slots):
                    tale=pile.draw(p["biome"],("cave",) if slot==1 else None,shown) or pile.draw(p["biome"],avoid=shown)
                    if tale:
                        options[slot]=(tale["kind"],tale["name"],tale["story"],"","")
                        tales[slot]=tale
                        shown.add(tale["kind"])
            positions=match(options,positions,z)
        goals=[k for k,dest in targets.items() if dest==p["id"]]
        for j,(kind,name,story,task,rooms) in enumerate(options):
            key=f"district.{i}.{j}"
            cell,x,y=positions[j]
            goal=goals[j%len(goals)]
            owner=owners[goal]
            contact=p["cast"][j%len(p["cast"])]
            content=sidestories.body(tales[j]) if j in tales else dict(story=story,task=task,rooms=rooms)
            record(doc,key,"type.location",name,"home",content,
                   {"origin":"connections-v1"})
            fact("district."+key,"located_in",subject=key,place=p["id"])
            link(doc,key,"participant",owner)
            # Small stories stand on their own, outside every faction's objectives.
            if j not in tales:
                link(doc,key,"support",goal)
            link(doc,key,"targets",contact)
            out.append(dict(id=key,parent=p["id"],owner=owner,contact=contact,goal=goal,
                            kind=kind,x=x,y=y,elevation=z[cell],**({"aside":True} if j in tales else {})))
    return out


HEIGHT={"cave":3,"mine":3,"watch":4,"den":2,"shrine":2,"ruin":1,"gate":1,"camp":1,"trade":0,"garden":0,"mill":-1}


def match(options,positions,z):
    """Watches, mines and caves take the higher spots, gardens and mills the lower ones."""
    order=sorted(range(len(options)),key=lambda j:HEIGHT[options[j][0]])
    result=[None]*len(options)
    for j,spot in zip(order,sorted(positions,key=lambda p:z[p[0]])):
        result[j]=spot
    return result


# Small map symbols on a 12 unit square: moves, lines and closures only.
SHAPES={
 "cave":("#4a4440","M-6 5L-5 -2 0 -6 5 -2 6 5 2 5 2 1 0 -1 -2 1 -2 5Z"),
 "shrine":("#8a5a9c","M0 -7L5 -2 4 -2 4 5 -4 5 -4 -2 -5 -2Z"),
 "gate":("#6b6256","M-6 5L-6 -5 -3 -5 -3 -2 3 -2 3 -5 6 -5 6 5 2 5 2 1 -2 1 -2 5Z"),
 "trade":("#b57a21","M-6 -1L-4 -5 4 -5 6 -1 5 -1 5 5 -5 5 -5 -1Z"),
 "mill":("#7a6a3a","M-1 -7L1 -7 1 -1 7 -1 7 1 1 1 1 7 -1 7 -1 1 -7 1 -7 -1 -1 -1Z"),
 "ruin":("#87806f","M-6 5L-6 -4 -3 -4 -3 2 -1 2 -1 -6 2 -6 2 2 4 2 4 -1 6 -1 6 5Z"),
 "watch":("#2f6177","M-3 5L-2 -2 -4 -2 -4 -6 4 -6 4 -2 2 -2 3 5Z"),
 "mine":("#5b4a78","M0 -6L5 -1 0 6 -5 -1Z"),
 "camp":("#a34f2c","M0 -6L6 5 1 5 0 1 -1 5 -6 5Z"),
 "garden":("#4d7a36","M0 -7L4 -1 2 -1 5 3 1 3 1 6 -1 6 -1 3 -5 3 -2 -1 -4 -1Z"),
 "den":("#7b2f2f","M-6 -5L-2 -2 2 -2 6 -5 5 3 0 6 -5 3Z")}


def context(p,rows):
    body=payload(rows[p["id"]])
    if p.get("aside"):
        return [body["rooms"]] if body["rooms"] else []
    owner=rows[p["owner"]]["label"]
    contact=rows[p["contact"]]["label"]
    goal=rows[p["goal"]]["label"]
    return [s for s in (body.get("rooms"),f"Local contact · {contact}",f"{owner} · {goal}",outcomes.task(body["task"])[0]) if s]


def aside(p,rows):
    """A small story after its hook: who asks, then the parts that are kept back until asked for."""
    if not p.get("aside"):
        return [],[]
    parts=[(a,naming.tidy(b)) for a,b in sidestories.lines(payload(rows[p["id"]]),rows[p["contact"]]["label"])]
    return parts[:1],parts[1:]


def small_stories(rows,meta):
    """Every small story in the world as one line each."""
    return [f'{rows[p["id"]]["label"]} ({rows[p["parent"]]["label"]}): {payload(rows[p["id"]])["story"]}'
            for p in meta.get("districts",[]) if p.get("aside")]
