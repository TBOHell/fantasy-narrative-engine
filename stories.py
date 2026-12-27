"""The main story of a world, the regional tales around it, and how they meet."""
from math import hypot
from random import Random
import environments
import habitats
import patterns
import terrain
from naming import tidy
from composer import record,link
from semantics import payload

# How a regional tale touches the main one.
BRIDGES=[
 "People driven out by this are already on the road to {home}.",
 "At {market} it is blamed on the same cause as the main story. That is half right.",
 "Whoever settles this first will have the allies needed at {lair}.",
 "It began in the same week as the trouble at {lair}. Nobody has compared the dates.",
 "It has emptied the only safe road around {crossing}.",
 "Someone from here has been to {lair} and come back. They are not saying so.",
 "What was carried off from here was last seen on its way to {lair}."]


def plan(brief,pins):
    """Decide which tales exist. Uses the seed only, so new terrain keeps every story."""
    rng=Random("stories:"+brief["seed"])
    biomes=list(dict.fromkeys(p["biome"] for p in pins))
    away=[b for b in biomes if b!=pins[0]["biome"]] or biomes
    main=rng.choice(away)
    return [main]+[b for b in biomes if b!=main]


def generate(doc,brief,pins,wild,tales,settings):
    rng=Random("tales:"+brief["seed"])
    grounded=brief["themes"]["fantasy"]=="grounded"
    bridges=rng.sample(BRIDGES,len(BRIDGES))
    out=[]
    for n,biome in enumerate(tales):
        land=habitats.LAND[biome]
        places=[p for p in pins if p["biome"]==biome]
        lair=next((w["id"] for w in wild if w.get("tale")==biome),None)
        witness=rng.choice([k for p in places for k in p["cast"]])
        key="story."+biome
        record(doc,key,"type.thread",land["title"],"home",
               dict(short=land["short"],story=land["trouble"],rumor=grounded,
                    bridge=bridges[(n-1)%len(bridges)] if n else ""),{"origin":"connections-v1"})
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


STEPS=("The first sign","The price","The way through","The source")


def overview(doc,meta,web):
    """Render every tale from live records: names stay right after a reroll."""
    rows=web.rows
    sites=[p["id"] for p in meta["sites"]]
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
        item=dict(t,title=rows[t["id"]]["label"],short=body["short"],text=trouble,beats=[],land=motifs.land(t["tale"]),turns=motifs.turns(t["id"]))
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
    lines=[f'{tale["land"][0]}: {tale["land"][1]} {tale["land"][2]}'] if tale["land"] else []
    return lines+[f"{stage}. {title}: {text} {choice}" for stage,title,text,choice,*_ in tale["turns"]]
