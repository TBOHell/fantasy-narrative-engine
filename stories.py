"""The main story of a world, the regional tales around it, and how they meet."""
from math import hypot
from random import Random
import genres
import environments
import habitats
import outlands
import patterns
import regions
import roots
import terrain
import wilds
from naming import tidy
from composer import record,link
from repository import encode
from semantics import check,payload

wilds.TALES.update(regions.TELLS)

# How a regional tale touches the main one.
BRIDGES=[
 "People driven out by this are already on the road to {home}.",
 "At {market} it is blamed on the same cause as the main story. That is half right.",
 "Whoever settles this first will have the allies needed at {lair}.",
 "It began in the same week as the trouble at {lair}. Nobody has compared the dates.",
 "It has emptied the only safe road around {crossing}.",
 "Someone from here has been to {lair} and come back. They are not saying so.",
 "What was carried off from here was last seen on its way to {lair}."]
MORE_BRIDGES=[
 "Two families from here have moved in with cousins at {home}, and the cousins are being very patient.",
 "The price of nearly everything at {market} has gone up because of it.",
 "A cart from here reached {crossing} with no driver and a full load.",
 "Everyone here has heard about {lair}, and is glad to have something else to worry about.",
 "The one person who knows the way into {lair} is stuck here until this is settled.",
 "Letters between here and {home} have been arriving opened.",
 "A map of {lair} hangs in a kitchen here. The family thinks it is a drawing of a cow.",
 "Hired hands who should have gone to {lair} came here instead, because the pay was better.",
 "The quarrel here was a small one until somebody from {market} began to lend money to both sides.",
 "People here once had the same trouble as {home}, and still have the tools that ended it.",
 "Whoever gets to {crossing} first will carry the news, and there are two versions of it.",
 "Nobody here has time to help with {lair}. They might, if somebody helped them first."]

# How often a region’s trouble is a magical one, by the kind of fantasy.
ODDS={"grounded":0,"low":0,"everyday":.2,"classic":.5,"high":.85}


def plan(brief,pins):
    """Decide which tales exist. Uses the seed only, so new terrain keeps every story."""
    rng=Random("stories:"+brief["seed"])
    biomes=list(dict.fromkeys(p["biome"] for p in pins))
    away=[b for b in biomes if b!=pins[0]["biome"]] or biomes
    main=rng.choice(away)
    return [main]+[b for b in biomes if b!=main]


def chosen(brief,tales):
    """Which of its many stories each region tells, by the seed. Older worlds have only the one."""
    if not brief.get("regions"):
        return {}
    fantasy=brief["themes"]["fantasy"]
    result={}
    def draw(rng,pool):
        """Those that are at home in the genre, if there are any, and otherwise those that do not spoil it."""
        return rng.choice([t for t in pool if genres.home(brief,t)] or [t for t in pool if not genres.breaks(brief,t)] or pool)
    for biome in tales:
        rng=Random("regional:"+brief["seed"]+":"+biome)
        odd=rng.random()<ODDS[fantasy]
        result[biome]=draw(rng,[t for t in regions.TALES if t["biome"]==biome and bool(t["odd"])==odd])
    if fantasy=="low" and len(tales)>1:
        # One real wonder at most, and never at the heart of the main story.
        rng=Random("wonder:"+brief["seed"])
        biome=rng.choice(tales[1:])
        if rng.random()<.6:
            result[biome]=draw(rng,[t for t in regions.TALES if t["biome"]==biome and t["odd"]])
    for biome,title in brief.get("told",{}).items():
        result.update({biome:t for t in regions.TALES if biome in result and t["biome"]==biome and t["title"]==title})
    return result


def swap(doc,trace,key):
    """Tell another story in one region. Its people, its bridge to the main story and the author’s notes stay."""
    brief=trace["brief"]
    meta=(trace.get("graph") or {}).get("atlas") or {}
    t=next((t for t in meta.get("stories",[]) if t["id"]==key),None)
    check(t and brief.get("regions"),"nothing to swap here")
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    magic=ODDS[brief["themes"]["fantasy"]]>0
    pool=[e for e in regions.TALES if e["biome"]==t["tale"] and (magic or not e["odd"])]
    Random(brief["seed"]+key).shuffle(pool)
    at=[e["title"] for e in pool].index(rows[key]["label"])
    entry=pool[(at+1)%len(pool)]
    def put(k,label,**body):
        rows[k]["label"]=label
        rows[k]["body_json"]=encode({**payload(rows[k]),**body})
    put(key,entry["title"],short=entry["short"],story=entry["trouble"],**{k:entry[k] for k in CONTEXT})
    if t["lair"]:
        name,story,detail,_=entry["lair"]
        put(t["lair"],name,story=story,detail=detail,**wilds.body(name))
        for p,nook in zip([p for p in meta["nooks"] if p["parent"]==t["lair"]],wilds.TALES[name]["nooks"]):
            put(p["id"],nook["name"],**{k:nook[k] for k in ("story","truth","choice")})
            p["kind"]=nook["kind"]
    brief["told"]={**brief.get("told",{}),t["tale"]:entry["title"]}
    return doc,trace


def generate(doc,brief,pins,wild,tales,settings,picks={}):
    rng=Random("tales:"+brief["seed"])
    grounded=brief["themes"]["fantasy"]=="grounded"
    pool=BRIDGES+MORE_BRIDGES if picks else BRIDGES
    bridges=rng.sample(pool,len(pool))
    out=[]
    for n,biome in enumerate(tales):
        land=picks.get(biome) or habitats.LAND[biome]
        places=[p for p in pins if p["biome"]==biome]
        lair=next((w["id"] for w in wild if w.get("tale")==biome),None)
        witness=rng.choice([k for p in places for k in p["cast"]])
        key="story."+biome
        record(doc,key,"type.thread",land["title"],"home",
               dict(short=land["short"],story=land["trouble"],rumor=grounded and not picks,
                    bridge=bridges[(n-1)%len(bridges)] if n else "",**{k:land[k] for k in CONTEXT if picks}),{"origin":"connections-v1"})
        link(doc,key,"participant",witness)
        if lair:
            link(doc,key,"targets",lair)
        for p in places:
            link(doc,key,"affects",p["id"])
        if n:
            link(doc,key,"affects","story."+tales[0])
        out.append(dict(id=key,tale=biome,main=not n,lair=lair,witness=witness,places=[p["id"] for p in places]))
    captions(out,pins,wild,settings)
    return out


def captions(tales,pins,others,settings):
    """Give each tale's title the clearest ground in its own region."""
    region=terrain.regions(settings,pins)
    names=list(environments.BIOMES)
    points=[(p["x"],p["y"]+12,1) for p in pins]+[(p["x"],p["y"],.8) for p in others]
    for t in tales:
        code=names.index(t["tale"])
        cells=[i for i in range(0,len(region),5) if region[i]==code]
        best=None
        for i in cells:
            x,y=terrain.xy(i)
            if not (105<x<755 and 34<y<520):
                continue
            # Titles are wide, so neighbors to the left and right matter most.
            gap=min(hypot((x-a)/2.1,y-b)/w for a,b,w in points)
            if best is None or gap>best[0]:
                best=gap,x,y
        if not best:
            home=next(p for p in pins if p["id"]==t["places"][0])
            best=0,min(755,max(105,home["x"])),max(34,home["y"]-34)
        t.update(x=best[1],y=best[2])
        points.append((best[1],best[2],.55))


# What a story shows besides the trouble itself.
CONTEXT=("before","daily","talk")
STEPS=("The first sign","The price","The way through","The source")


def overview(doc,meta,web):
    """Render every tale from live records: names stay right after a reroll."""
    rows=web.rows
    sites=[p["id"] for p in meta["sites"]]
    lands={p["id"]:p.get("biome") for p in meta["sites"]}
    home,market,crossing=sites[0],sites[1],sites[4]
    folk,neighbor=web.group("folk"),web.group("neighbor")
    goods=rows["goods"]["label"]
    name=web.name
    main=meta["stories"][0]
    end=main["lair"] or main["places"][-1]
    motifs=patterns.Reader(rows,meta)
    result=[]
    for t in meta["stories"]:
        body=payload(rows[t["id"]])
        lair=t["lair"] or t["places"][0]
        trouble=("The story people tell: " if body["rumor"] else "")+body["story"]
        item=dict(t,title=rows[t["id"]]["label"],short=body["short"],text=trouble,beats=[],land=motifs.land(t["tale"]),turns=motifs.turns(t["id"]),life=life(body),swap="before" in body)
        # A lair may be far from any house: then it is the nearest people of the tale who stand to lose something.
        close=[p for p in (lair,*t["places"]) if p in sites]
        home_of=next((p for p in close if p==lair or lands[p]==t["tale"]),close[0] if close else lair)
        risk=roots.stake(meta,rows,home_of)
        if risk and item["life"]:
            item["life"].append(("What the people nearby stand to lose",risk))
        others=[p for p in t["places"] if p!=lair]
        if t["main"]:
            short=body["short"][0].lower()+body["short"][1:]
            item["premise"]=((f'People say {short}. ' if body["rumor"] else body["short"]+". ")+
                             f'{folk[0].upper()+folk[1:]} depend on {goods}, which {neighbor} bring to {name(market)}. The trail ends at {web.group(end)}.')
            low=next(p for p in meta["sites"] if p["id"]==market)["cast"][0]
            first=next(p for p in meta["sites"] if p["id"]==home)["cast"][0]
            item["beats"]=[
                (home,STEPS[0],f'{name(first)} brings the news to {name(home)}: {body["short"][0].lower()+body["short"][1:]}. {folk[0].upper()+folk[1:]} have supplies for one season.'),
                (market,STEPS[1],f'At {name(market)} {neighbor} stop selling {goods} on credit. {name(low)} knows more than the price list says.'),
                (crossing,STEPS[2],f'{name("atlas.guide")} will take a party by way of {name(crossing)}, on one condition: nobody goes back alone.'),
                (end,STEPS[3],f'{name(end)}. '+(payload(rows[end]).get("detail") or "Whatever is there has been expecting someone."))]
        else:
            item["bridge"]=body["bridge"].format(home=name(home),market=name(market),crossing=name(crossing),lair=name(end))
            if others:
                item["beats"].append((others[0],"Where it is felt",", ".join(name(p) for p in others)+"."))
            item["beats"].append((lair,"Where it comes from",name(lair)+"."))
        item["witness_text"]=f'{web.of(t["witness"])} has seen it up close.'
        for field in ("premise","bridge"):
            if field in item:
                item[field]=tidy(item[field])
        item["beats"]=[(place,step,tidy(text)) for place,step,text in item["beats"]]
        result.append(item)
    item=result[0]
    item["lines"]=[f"{n}. {title}: {text}" for n,(_,title,text) in zip(("I","II","III","IV"),item["beats"])]
    item["themes"]=motifs.themes()
    near=[p for p,_,_ in result[0]["beats"]]+result[0]["places"]
    result[0]["plots"]=web.plots(near)[:5]
    return result


def life(body):
    """What led to a story and how people live with it, as (title, text). Older worlds have none."""
    if "before" not in body:
        return []
    return [("What came before",body["before"]),("How people live with it",body["daily"]),("What people say"," ".join(body["talk"]))]


def outline(tales):
    """The whole narrative as plain paragraphs, for exports and the world page."""
    if not tales:
        return []
    main=tales[0]
    lines=["THE MAIN STORY · "+main["title"],main["premise"],main["text"],*main["lines"],main["witness_text"]]
    if main["plots"]:
        lines.append("WHAT COULD HAPPEN BETWEEN PEOPLE")
        lines.extend(p["title"]+": "+p["text"] for p in main["plots"])
    lines.extend(more(main))
    for t in tales[1:]:
        lines.extend(["REGIONAL STORY · "+t["title"],t["text"]+" "+t["bridge"],t["witness_text"],*more(t)])
    for n,t in enumerate(main["themes"]):
        lines.extend([("ANOTHER THEME · " if n else "THE MAIN THEME · ")+t["title"],t["idea"]+" "+t["question"],*(text for _,text in t["signs"])])
    return lines


def more(tale):
    """The land a tale crosses and the turns it could take, as lines of text."""
    lines=[f"{title}: {text}" for title,text in tale["life"]]
    lines+=[f'{tale["land"][0]}: {tale["land"][1]} {tale["land"][2]}'] if tale["land"] else []
    return lines+[f"{stage}. {title}: {text} {choice}" for stage,title,text,choice,*_ in tale["turns"]]
