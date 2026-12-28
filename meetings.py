"""Small human scenes: an argument, a debt, somebody long lost who turns up.

Every place in the world has at least one, down to a gate or a garden, and towns have several. Each
is complete in itself, with two ways to act and something that stays afterward. Which scene happens
where depends on the seed only.
"""
from collections import defaultdict
from random import Random
import events
import moods
from composer import record,link
from genre_scenes import SCENES as GENRE
from meetings_hard import SCENES as HARD
from meetings_home import SCENES as HOME
from meetings_love import SCENES as LOVE
from meetings_others import SCENES as OTHERS
from semantics import payload

SCENES=LOVE+HOME+OTHERS+GENRE+HARD
TOWN=4  # scenes in every settlement


def generate(doc,brief,sites,stops,wild,local,nooks,web,layout):
    rng=Random("meetings:"+brief["seed"])
    places=sites+stops+wild+local+nooks
    group={p["id"]:p["kind"] for p in local+nooks}
    group.update({p["id"]:"town" for p in sites})
    group.update({p["id"]:"road" for p in stops})
    group.update({p["id"]:"wild" for p in wild})
    wet={p["id"] for p in stops} if layout=="islands" else set()
    cast={p["id"]:p["cast"] for p in sites}
    spot={p["id"]:p for p in sites+wild}
    def people(p):
        """Who lives here or nearest."""
        home=p.get("parent",p["id"])
        if home not in cast:
            at=spot.get(home,p)
            home=min(cast,key=lambda k:((spot[k]["x"]-at["x"])**2+(spot[k]["y"]-at["y"])**2,k))
        return cast[home] or sorted(web.home)
    busy=dict.fromkeys(sorted(web.home),0)
    need=[p for p in places for _ in range(TOWN if p["id"] in cast else 1)]
    scenes=moods.pick(brief,SCENES,len(need),"meetings")
    wait=moods.later(brief,scenes,len(need),"meetings")
    used=[0]*len(scenes)
    rng.shuffle(need)
    fits={}
    for p in places:
        kind=group[p["id"]]
        fits.setdefault((kind,p["id"] in wet),[events.fit(s["where"],kind," ".join((s["scene"],s["behind"],s["one"][1],s["two"][1])),p["id"] in wet) for s in scenes])
    # Places with few scenes to choose from go first, so that the general ones are left for the rest.
    need.sort(key=lambda p:sum(f>0 for f in fits[group[p["id"]],p["id"] in wet]))
    told=defaultdict(set)
    out=[]
    for p in need:
        key=p["id"]
        fit=fits[group[key],key in wet]
        options=[(moods.turn(scenes[n],used[n],wait[n])*6-fit[n]+rng.random()*2,n) for n in range(len(scenes)) if fit[n] and n not in told[key]]
        if not options:
            continue
        n=min(options)[1]
        scene=scenes[n]
        used[n]+=1
        told[key].add(n)
        who=None
        if "{who}" in scene["scene"]:
            who=min(people(p),key=lambda k:busy[k]+rng.random())
            busy[who]+=1
        row=f"meeting.{len(out)}"
        record(doc,row,"type.thread",scene["title"],"home",{k:scene[k] for k in ("scene","behind","one","two","after")},{"origin":"connections-v1"})
        link(doc,row,"targets",key)
        if who:
            link(doc,row,"participant",who)
        out.append(dict(id=row,place=key,**({"who":who} if who else {})))
    return out


class Book:
    """The scenes of one world, read back with live names."""
    def __init__(self,rows,meta):
        self.rows=rows
        self.all={m["id"]:m for m in meta.get("meetings",[])}
        self.series=defaultdict(list)
        for m in self.all.values():
            self.series[m["place"]].append(m["id"])

    def at(self,place):
        return self.series.get(place,[])

    def tell(self,key):
        m,body=self.all[key],payload(self.rows[key])
        names=dict(p=self.rows[m["place"]]["label"],who=self.rows[m["who"]]["label"] if "who" in m else "")
        said=lambda text:events.fill(text,names)
        return dict(id=key,place=m["place"],people=[m["who"]] if "who" in m else [],title=self.rows[key]["label"],
            scene=said(body["scene"]),behind=said(body["behind"]),after=said(body["after"]),
            ways={k:(said(body[k][0]),said(body[k][1])) for k in ("one","two")})
