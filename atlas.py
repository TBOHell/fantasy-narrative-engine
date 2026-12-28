"""Regional atlas. Map pins reference stable graph identities, never cloned labels."""
from collections import defaultdict
from random import Random
import re
import terrain as topo
import waypoints, discoveries
import districts, wilds, echoes, events, meetings, patterns, journal
import habitats, livelihoods, lore, stories, ties
import geography
import environments as env
import gazetteer
import naming
from composer import record,link
from semantics import roles, payload, check

SCALES = {"local":"Local · 5 places","region":"Regional · 8 places","frontier":"Frontier · 11 places"}
# Sites are spaced in a staggered layout. Positions vary with the seed.
CELLS = [(390,280),(657,279),(161,305),(303,128),(554,448),
         (533,115),(290,447),(736,131),(91,146),(760,432),(93,455)]
ROADS = [(0,1),(0,2),(0,3),(0,4),(1,4),(2,3),(1,5),(3,5),(2,6),(4,6),
         (5,7),(7,1),(8,3),(8,2),(9,4),(9,1),(10,2),(10,6)]
LAND = {"desert":"Sunwell","peaks":"High Cairn","forest":"Rootgate","isles":"Kelp Sound",
        "tundra":"Frostbank","city":"Copper Ward"}
NAMES = [
    ["Reedhaven","Low Lantern","Mothwick","Hearthwater","Saltbridge"],
    [],["Seven Staves","Crowsbank","Limehouse"],["Raven Tor","Ivory Steps","Greywall"],
    ["Copper Gate","The Long Ford","Split Rock"],["Beacon Hill","Starwatch","Brass Tower"],
    ["Thistle Marsh","The Old Quarry","Heron Pool"],["Eastward Post","Tallow Fort","Wren Keep"],
    ["Westward Camp","Old Boundary","Lost Signal"],["White Harbor","Last Anchorage","Needle Bay"],
    ["Fern Hollow","Green Vault","Root Cellar"]]


def generate(doc,brief,rows,fact,anchor):
    rows.update({r["record_id"]:r for r in doc["record_snapshot"]})
    rng = Random("atlas-v1:"+brief["seed"])
    data = brief.get("direction",{})
    scale = data.get("scale","region")
    check(scale in SCALES,"unknown map scale")
    count = {"local":5,"region":8,"frontier":11}[scale]
    origin = {"origin":"connections-v1"}
    def entity(key,kind,name):
        rows[key]=record(doc,key,"type."+kind,name,"home",origin=origin)
        return key

    scout = entity("atlas.guide","being",rng.choice(["Ira Reed","Senn Vale","Orla Finch","Kes of the Narrows"]))
    if brief.get("plain"):
        rows[scout]["label"]=Random("guide:"+brief["seed"]).choice(naming.GUIDES)
    pins = []
    terrain = data.get("landscape","open")
    layout=data.get("layout","auto")
    check(layout in geography.LAYOUTS,"unknown layout")
    if layout=="auto":
        layout={"isles":"islands","peaks":"pass","desert":"plain","city":"plain"}.get(terrain,"pass")
    cells={"pass":geography.PASS,"neck":geography.NECK}.get(layout,CELLS)
    edges={"pass":geography.PASS_EDGES,"neck":geography.NECK_EDGES,"islands":geography.ISLE_EDGES}.get(layout,ROADS)
    use_mill = "mill" in rows
    use_ruin = "gen.ruin.ruin" in rows
    kinds = ["Home","Market","Mill" if use_mill else "Storehouse","Ruin" if use_ruin else "Lookout",
             "Crossing","Observatory","Resource","Outpost","Camp","Anchorage","Sanctuary"]
    fixed = {1:"landing"}
    if use_mill:
        fixed[2]="mill"
    if use_ruin:
        fixed[3]="gen.ruin.ruin"
    fitted=bool(brief.get("habitats") and brief.get("topography") and brief.get("environments"))
    flip_x,flip_y = rng.choice([True,False]),rng.choice([True,False])
    for i,(x,y) in enumerate(cells[:count]):
        x = 860-x if flip_x else x
        y = 554-y if flip_y else y
        key = fixed.get(i)
        if not key:
            name = rng.choice(NAMES[i])
            if i==4 and layout!="plain":
                name=geography.CROSSINGS[layout][0]
            if i==0:
                name = LAND.get(terrain,name)
            if i==6 and "local.fall" in rows:
                name={"stars":"Crown Crater","sea":"The Sunken Steps","ash":"Ash Fields"}[payload(rows["local.fall"])["cause"]]
            key=entity("atlas.site."+str(i),"location",name)
            anchor(key)
        pins.append(dict(id=key,x=x+rng.randint(-21,21),y=y+rng.randint(-17,17),kind=kinds[i]))
    regions=env.plan(brief,pins,fact) if brief.get("environments") else None
    relief=None
    if brief.get("topography"):
        relief=topo.settings(brief,layout)
        topo.apply(pins,relief,fitted)
        record(doc,"atlas.terrain","type.concept","Topographic survey","home",relief,origin)
        link(doc,"atlas.terrain","targets","realm")
    if fitted:
        christen(rows,pins,layout,brief)
    gazetteer.populate(doc,brief,pins,anchor)
    ids=[p["id"] for p in pins]
    fact("atlas.home","located_in",subject="folk",place=ids[0])
    anchor(scout,ids[4])
    if use_mill:
        anchor("fair.council",ids[1])
    # Explicit routes are separate from the original realm-wide access condition.
    roads=[]
    for a,b in edges:
        if layout=="plain" and (a,b) in ((1,4),(2,3),(3,5),(4,6),(8,2),(9,1),(10,2)) and rng.random()<.35:
            continue
        if max(a,b)>=count:
            continue
        key=f"atlas.road.{a}.{b}"
        fact(key,"route",origin=ids[a],destination=ids[b],condition=env.passage(pins[a],pins[b],"plain" if fitted and layout=="pass" else layout) if regions else geography.TRAVEL[layout])
        roads.append("local."+key)

    def goal(owner,site,title,reason,basis=None):
        key="atlas.goal."+str(len(goals))
        record(doc,key,"type.thread",title,"home",{"reason":reason,"status":"open"},origin)
        link(doc,key,"participant",owner)
        link(doc,key,"targets",ids[site])
        if basis:
            link(doc,key,"support",basis)
        goals.append(key)
        return key
    goals=[]
    home_goal=goal("folk",0,"Find carriers for the next delivery","Supplies are running low, and two people are needed to carry the next load in.","local.use")
    delivery=goal("neighbor",1,"Reopen the market road","Goods are waiting to be sent. Somebody has to walk the road first and see that carts can get through.","local.exchange")
    if use_mill:
        goal("millers",2,"Get the mill ready","The mill has to be cleaned and its tools sharpened before the grain comes in.","local.duty")
        goal("fair.council",1,"Write down what the witnesses saw","The council wants to know what really happened. Each witness has to be heard alone, so that they do not copy one another.","local.incident")
    else:
        goal("folk",2,"Stock the storehouse","If a delivery fails, people here will go short. Enough has to be put aside to last until the next one.","local.exchange")
    if use_ruin:
        goal(scout,3,"Find out who built the ruins","The ferry keepers tell one story about the builders. Somebody has to look at the stones and see whether it is true.","gen.maker.0")
    else:
        goal(scout,3,"Watch for the change in the weather","The harvest depends on it. Somebody has to keep watch and give word at the first sign.","gen.weather.1")
    crossing=geography.CROSSINGS[layout]
    if fitted and layout in ("pass","plain"):
        crossing=habitats.LAND[pins[4]["biome"]]["crossing"]
    survey=goal(scout,4,*crossing[1:],"local.route")
    tension=data.get("tension","open")
    if tension in ("rivals","war","uneasy"):
        passage=goal("neighbor",4,"Close the crossing to strangers","Only caravans on the list are to be let across, and nobody is to be told about the new route.","local.setting.tension")
    else:
        passage=goal("neighbor",4,"Bring supplies to the path makers","They are marking a way around, and they need posts, paint and food.","local.exchange")
    link(doc,delivery,"affects",home_goal)
    link(doc,passage,"affects",survey)
    if count>=8:
        beacon=goal("folk",5,"Keep the beacon lit","The beacon tells travelers when the way is open. People are needed to take turns looking after it at night.","local.route")
        if "local.fall" in rows:
            goal(scout,6,"Find the old boundary stones","The disaster destroyed the maps. If one of the old stones can be found, the land can be measured again.","local.legacy")
        else:
            goal("folk",6,"Protect the common land","People are taking more from it than grows back. They need to agree on how much each household may gather.","local.response.practice")
        relay=goal("neighbor",7,"Find a courier","Messages from the outpost arrive late. Somebody is needed to meet the riders and carry the letters on.","local.journey")
        link(doc,beacon,"affects",delivery)
        link(doc,relay,"affects",delivery)
    if count==11:
        goal(scout,8,"Find the missing patrol","A patrol went out along the boundary stones and has not come back. Somebody has to follow the same path.")
        goal("neighbor",9,"Find room for the next cargo","A load of goods is on its way, and there is nowhere dry to put it. Somebody has to ask for the use of a warehouse.","local.exchange")
        goal("folk",10,"Get the travelers’ house ready","It needs food, blankets and a guest book before the bad weather comes.")
    if regions:
        for i in (0,4,6,9):
            if i>=count:
                continue
            b=env.BIOMES[pins[i]["biome"]]
            goal([scout,"neighbor","folk"][i%3],i,b[4],f"It is too much for one person, so everybody who can help is asked to come. The guides here tell travelers to {b[3]}.",pins[i]["environment"])
    for i,thread in enumerate(data.get("threads",[])):
        hook=rows["thread."+thread]
        goal([scout,"folk","neighbor"][i%3],rng.randrange(count),"Investigate "+hook["label"].lower(),
             payload(hook)["hook"],"thread."+thread)
    life=[]
    stops,wild,local,exits,tales,web,nooks,threads,happenings,scenes,motifs,sagas,ways=[],[],[],[],[],None,[],[],[],[],[],[],[]
    if relief:
        stops=waypoints.generate(doc,brief,pins,roads,relief)
        if fitted:
            order=stories.plan(brief,pins)
            picks=stories.chosen(brief,order)
            wild=discoveries.settle(doc,brief,pins,stops,relief,order,picks)
        else:
            wild=discoveries.scatter(doc,brief,pins,stops,relief)
        if brief.get("districts"):
            local=districts.generate(doc,brief,pins,stops,wild,relief,fact,fitted)
            exits=topo.outward_roads(relief,pins)
        if fitted and brief.get("wilds"):
            nooks=wilds.surround(doc,wild,pins+stops+local,relief)
        if fitted:
            tales=stories.generate(doc,brief,pins,stops+wild,order,relief,picks)
            if brief.get("lore"):
                life=lore.generate(doc,brief,pins,[(ids[a],ids[b]) for a,b in (map(int,k.split(".")[-2:]) for k in roads)],tales)
            web=ties.generate(doc,brief,pins,wild,local,tales,rows,fact)
            homes={k:p["id"] for p in pins for k in p["cast"]}
            if brief.get("echoes"):
                threads=echoes.generate(doc,brief,pins,wild,local,nooks,homes)
            if brief.get("events"):
                happenings=events.generate(doc,brief,pins,stops,wild,local,nooks,ties.Web(doc,dict(sites=pins,web=web)),layout)
            if brief.get("meetings"):
                scenes=meetings.generate(doc,brief,pins,stops,wild,local,nooks,ties.Web(doc,dict(sites=pins,web=web)),layout)
            if brief.get("motifs"):
                motifs=patterns.generate(doc,brief,pins,tales,ties.Web(doc,dict(sites=pins,web=web)))
            if brief.get("sagas") and happenings:
                sagas=journal.generate(doc,brief,pins,stops,wild,local,nooks,ties.Web(doc,dict(sites=pins,web=web)),happenings,tales,layout)
            if brief.get("ways"):
                ways=livelihoods.generate(doc,brief,pins,[(ids[a],ids[b]) for a,b in (map(int,k.split(".")[-2:]) for k in roads)],stops,wild,local,happenings,scenes)
        discoveries.pages(doc,stops+wild+local+nooks+tales)
    return dict(version=6,**({"themes":dict(brief["themes"])} if brief.get("themes") else {}),**({"lore":life} if life else {}),**({"ways":ways} if ways else {}),**({"meetings":scenes} if scenes else {}),nooks=nooks,echoes=threads,events=happenings,motifs=motifs,sagas=sagas,stories=tales,web=web,districts=local,beyond=exits,topography=relief,stops=stops,wild=wild,regions=regions,layout=layout,sites=pins,roads=roads,goals=goals,terrain=terrain,
                opposed=[passage] if tension in ("rivals","war","uneasy") else [])


def christen(rows,pins,layout,brief):
    """Name the settlements after the ground they stand on."""
    rng=Random("names:"+brief["seed"])
    taken=set()
    for i,p in enumerate(pins):
        land=habitats.LAND[p["biome"]]
        row=rows[p["id"]]
        if brief.get("plain"):
            if i==6 and "local.fall" in rows:
                row["label"]=naming.FALLS[payload(rows["local.fall"])["cause"]]
            elif p["id"].startswith("atlas.site."):
                row["label"]=naming.settlement(p["kind"],p["biome"],layout,taken,rng)
            taken.add(row["label"])
            continue
        if not p["id"].startswith("atlas.site.") or i==6 and "local.fall" in rows:
            continue
        if i==4 and layout in ("pass","plain"):
            row["label"]=land["crossing"][0]
        elif i!=4:
            words={w for name in taken for w in name.split()}
            fresh=[n for n in land["names"] if not words&set(n.split())]
            row["label"]=rng.choice(fresh or [n for n in land["names"] if n not in taken])
        taken.add(row["label"])


def resolve(doc,atlas):
    """Join live roles and links so a reroll never leaves copied names behind."""
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    args=roles(doc)
    sites={s["id"]:dict(s,name=rows[s["id"]]["label"],goals=[],exits=[]) for s in atlas["sites"]}
    links=defaultdict(list)
    for edge in doc["record_link"]:
        links[edge["from_record_id"],edge["link_kind"]].append(edge["to_record_id"])
    for key in atlas["roads"]:
        a,b=args[key]["origin"],args[key]["destination"]
        sites[a]["exits"].append(b)
        sites[b]["exits"].append(a)
    groups={}
    for key in atlas["goals"]:
        owner,=links[key,"participant"]
        site,=links[key,"targets"]
        groups[owner]=rows[owner]["label"]
        goal=rows[key]
        basis=links[key,"support"]
        reason=payload(goal)["reason"]
        context=""
        if basis:
            ref=basis[0]
            v=args[ref]
            if ref=="local.exchange":
                context=f'Trade in {rows[v["resource"]]["label"]} with {rows[v["partner"]]["label"].lower()} {v["condition"]}.'
            elif ref=="local.incident":
                context=payload(rows[ref])["summary"]
            elif ref=="gen.maker.0":
                context=f'{payload(rows[ref])["attribution"]} credit {rows[v["builder"]]["label"]}.'
            elif ref=="local.route":
                context="The way through opens "+v["condition"]+"."
            elif "practice" in v:
                context=rows[v["community"]]["label"]+" "+v["practice"]+"."
            elif "condition" in v:
                context="The crop needs "+v["condition"]+"."
            elif v.get("property")=="environment":
                biome=env.BIOMES[v["value"]]
                context=f'{biome[0]} · People here {biome[2]}.'
            elif "value" in v:
                context=v["value"]
        sites[site]["goals"].append(dict(id=key,owner=owner,title=goal["label"],reason=reason,
                                        context=naming.tidy(context),status=payload(goal)["status"]))
    goals={g["id"]:g for s in sites.values() for g in s["goals"]}
    for key,g in goals.items():
        g["related"]=[]
    for key,g in goals.items():
        for other in links[key,"affects"]:
            opposed=key in atlas.get("opposed",[])
            for a,b,title in ((key,other,"Supports"),(other,key,"Supported by")):
                dest,=links[b,"targets"]
                goals[a]["related"].append(dict(site=dest,title=goals[b]["title"],
                    relation="Competes with" if opposed else title,owner=groups[goals[b]["owner"]],
                    done=goals[b]["status"]=="done"))
    descriptions = {
        "Home": f'This is the home of {re.sub("^The ","the ",rows["folk"]["label"])}.',
        "Market": f'This is a market town. {rows["neighbor"]["label"]} bring {rows["goods"]["label"]} here to sell.',
        "Mill": "There is a mill here. It grinds the silver barley into flour, and keeps a part of the flour as its fee.",
        "Storehouse": "There is a storehouse here, above the trade road. It holds the food that people will need if a harvest fails.",
        "Ruin": "There are old ruins here. Nobody is certain who built them, although the ferry keepers have a story about it.",
        "Lookout": "There is a high platform here, where somebody always keeps watch over the silver barley fields.",
        "Crossing": "This is where people cross from one side of the region to the other. The way through opens "+args["local.route"]["condition"]+".",
        "Observatory": "There is a watchtower here. From the top you can see everybody who is on the way to the market.",
        "Resource": args["local.legacy"].get("value","Families from several settlements come here to gather food and wood."),
        "Outpost": "This is a relay station. The market caravans stop here to rest, and to pass on letters.",
        "Camp": "This is a patrol camp, the last one before the border.",
        "Anchorage": "Boats can land here out of the wind. There are warehouses along the shore, and most of them are empty.",
        "Sanctuary": "This is a travelers’ house. It takes in anybody who has gone farther than the regular roads."
    }
    for site in sites.values():
        site["description"]=naming.tidy(descriptions[site["kind"]])
    gazetteer.describe(rows,sites,atlas.get("layout","plain"),bool(atlas.get("stories")))
    env.describe(sites,rows)
    livelihoods.describe(sites,atlas,rows,env.BIOMES)
    return sites,groups


def set_status(doc,trace,key,done):
    from repository import encode
    atlas=trace["graph"]["atlas"]
    check(key in atlas["goals"],"unknown objective")
    row=next(r for r in doc["record_snapshot"] if r["record_id"]==key)
    body=payload(row)
    body["status"]="done" if done else "open"
    row["body_json"]=encode(body)
    complete=set(atlas.get("complete",[]))
    if done:
        complete.add(key)
    else:
        complete.discard(key)
    if complete:
        atlas["complete"]=sorted(complete)
    else:
        atlas.pop("complete",None)


def reconcile(before,old,edited,new):
    """Carry progress only when owner, place and briefing are unchanged."""
    oldmap=(old.get("graph") or {}).get("atlas")
    if not oldmap or not oldmap.get("complete"):
        return
    def briefings(doc,meta):
        sites,owners=resolve(doc,meta)
        return {g["id"]:(s["name"],owners[g["owner"]],g["title"],g["reason"],g["context"])
                for s in sites.values() for g in s["goals"]}
    a=briefings(before,oldmap)
    b=briefings(edited,new["graph"]["atlas"])
    for key in oldmap["complete"]:
        set_status(edited,new,key,a[key]==b[key])
