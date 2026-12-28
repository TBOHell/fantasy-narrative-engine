"""Small narrative stops attached to both a route and a specific world objective."""
from random import Random
from html import escape
import naming
import terrain
from composer import record,link

SCENES={
 "Market":("Toll","A trader has paid the toll twice, once in coin and once in goods. The two receipts give different dates for the next delivery.","Take both receipts to the weighmaster and ask which one is right."),
 "Home":("Rest","Two empty carrying frames lean together. Their owners have crossed out the rates on the hiring board and written a single word, ‘together’.","Ask at the next house why the two carriers will only travel together."),
 "Ruin":("Rubbing","A scrap of charcoal paper bears a mason’s mark. Beneath it, in a different hand, someone has written the ferry keepers’ version of the story.","Look for the same mason’s mark on the stones of the ruin."),
 "Mill":("Measure","Someone has left a pair of identical scoops. One holds a handful less grain than the other.","Ask the millers which of the two scoops is the honest one."),
 "Crossing":("Signal","Two sets of waymarks diverge here. One is freshly painted. The other has been rubbed smooth by hundreds of hands.","Copy both sets of waymarks and show them to a guide."),
 "Resource":("Cache","A waxed map inside a split cane marks places where the ground used to be safe. One has been scratched out.","Find the last person who used the map, and ask about the scratched-out place."),
 "Observatory":("Wick","A glazed box holds a coil of lamp wick and a log of every night the beacon failed. The dates repeat at even intervals.","Compare the nights when the beacon failed with the list of who was on watch."),
 "Outpost":("Relay","A relay pouch hangs from a hook, still sealed. The name of the next courier has been cut out of the leather.","Carry the sealed pouch to the relay station."),
 "Camp":("Track","A torn patrol ribbon has been tied into a knot used to mark a safe return.","Look for the next knotted ribbon along the patrol’s path."),
 "Anchorage":("Cargo","A crate addressed to a warehouse that closed last year has just been unloaded.","Ask who has the key to the closed warehouse."),
 "Sanctuary":("Guest","A page torn from a guest book has been folded into a cup. There are six names and only five departure dates.","Take the page to the keeper of guests and ask about the sixth guest."),
 "Lookout":("Vane","A little weather vane points against the wind. A copper strip on its tail records a change in the harvest season.","Compare the copper strip with the lookout’s records of the weather."),
 "Storehouse":("Reserve","A hidden store of flour is marked with the date of the next missed delivery.","Find out who hid the flour, and how they knew that a delivery would be missed.")}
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
