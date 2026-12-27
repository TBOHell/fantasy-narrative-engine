"""Small narrative stops attached to both a route and a specific world objective."""
from random import Random
from html import escape
import naming
import terrain
from composer import record,link

SCENES={
 "Market":("Toll","A trader has paid the toll twice, once in coin and once in goods. The two receipts give different dates for the next delivery.","Take both receipts to the weighmaster."),
 "Home":("Rest","Two empty carrying frames lean together. Their owners have crossed out the rates on the hiring board and written a single word, ‘together’.","Find out why the carriers refuse to travel separately."),
 "Ruin":("Rubbing","A scrap of charcoal paper bears a mason’s mark. Beneath it, in a different hand, someone has written the ferry keepers’ version of the story.","Compare the mark with the stones. A match alone cannot identify the builder."),
 "Mill":("Measure","Someone has left a pair of identical scoops. One holds a handful less grain than the other.","Ask the millers which scoop the charter recognizes."),
 "Crossing":("Signal","Two sets of waymarks diverge here. One is freshly painted. The other has been rubbed smooth by hundreds of hands.","Copy both sets of marks for the guide."),
 "Resource":("Cache","A waxed map inside a split cane marks places where the ground used to be safe. One has been scratched out.","Locate the last person to use the old map."),
 "Observatory":("Wick","A glazed box holds a coil of lamp wick and a log of every night the beacon failed. The dates repeat at even intervals.","Compare the dates with the watch roster."),
 "Outpost":("Relay","A relay pouch hangs from a hook, still sealed. The name of the next courier has been cut out of the leather.","Bring the pouch to the station without breaking the seal."),
 "Camp":("Track","A torn patrol ribbon has been tied into a knot used to mark a safe return.","Find the next knot before following the tracks."),
 "Anchorage":("Cargo","A crate addressed to a warehouse that closed last year has just been unloaded.","Ask who still has the warehouse key."),
 "Sanctuary":("Guest","A page torn from a guest book has been folded into a cup. There are six names and only five departure dates.","Bring the names to the keeper of guests."),
 "Lookout":("Vane","A little weather vane points against the wind. A copper strip on its tail records a change in the harvest season.","Check the strip against the lookout’s records."),
 "Storehouse":("Reserve","A hidden store of flour is marked with the date of the next missed delivery.","Find out who put it aside and why.")}
PREFIX=["Sparrow","Bent","Amber","Nine","Grey","Moss","Last","Fox","Reed","Hollow","Blind","West","Glass","Pale","Silver","Red","Black","North","Twin","Lost"]


def generate(doc,brief,pins,roads,settings):
    by_id={s["id"]:s for s in pins}
    rng=Random("stops:"+brief["seed"])
    names=(naming.STOP_WORDS if brief.get("plain") else PREFIX).copy()
    rng.shuffle(names)
    out=[]
    _,heights=terrain.grid(settings["seed"],settings["form"],settings["sea"])
    used=[(s["x"],s["y"]) for s in pins]
    for i,road in enumerate(roads):
        a,b=map(int,road.split(".")[-2:])
        if i%2:
            a,b=b,a
        u,v=pins[a],pins[b]
        path=terrain.route(settings["seed"],settings["form"],settings["sea"],u["cell"],v["cell"])
        def score(j):
            x,y=terrain.xy(path[j])
            dist=min(((x-X)**2+(y-Y)**2)**.5 for X,Y in used)
            return min(dist,68)-abs(j-len(path)/2)*.55
        mid=max(range(1,len(path)-1),key=score)
        cell=path[mid]
        x,y=terrain.xy(cell)
        used.append((x,y))
        category,story,task=SCENES[v["kind"]]
        key="waypoint."+str(i)
        name=names[i%len(names)]+" "+category
        if brief.get("plain"):
            name=f"The {names[i%len(names)]} {naming.STOPS[category]}"
        record(doc,key,"type.location",name,"home",dict(story=story,task=task),{"origin":"connections-v1"})
        link(doc,key,"targets",road)
        link(doc,key,"support",v["id"])
        out.append(dict(id=key,source=u["id"],target=v["id"],x=x,y=y,elevation=heights[cell],
                        path=[terrain.xy(p) for p in path]))
    return out
