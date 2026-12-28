"""Why life is the way it is at each place: what is scarce there, what people risk, and everything that follows from it.

Worked out from the seed each time, so that worlds saved earlier have it too."""
import re

import customs
import roots_cold
import roots_hot
import roots_mild
import roots_wet

SHEETS={s["key"]:s for part in (roots_hot,roots_cold,roots_wet,roots_mild) for s in part.SHEETS}
ALWAYS=dict(lack="What there is never enough of",stake="What people risk here",staple="Where the food comes from",guest="What a traveler can expect")
SOMETIMES=dict(sleep="Who sleeps when",lean="In a bad year",birth="When a child is born",grown="When somebody is grown up",wedding="At a wedding",
    death="When somebody dies",law="How quarrels are settled",insult="The worst thing to say",play="What children play")
HEAD="Why life is like this here"
QUARREL="A quarrel of this land"
WAYS=("one way it could go","another way")


def shared(meta):
    """Every place with the key of its sheet."""
    out={p:w["way"] for w in meta.get("ways",[]) for p in w["places"] if w["way"] in SHEETS}
    lands={}
    for s in meta.get("sites",[]):
        if s["id"] not in out and "biome" in s:
            lands.setdefault(s["biome"],[]).append(s["id"])
    for land,places in lands.items():
        pool=[k for k,s in SHEETS.items() if s["land"]==land]
        customs.rng(meta,"roots:"+land).shuffle(pool)
        if pool:
            out.update((p,pool[n%len(pool)]) for n,p in enumerate(places))
    return out


def sheet(meta,key):
    """The sheet of one place, or None."""
    return SHEETS.get(shared(meta).get(key))


def turn(meta,key):
    """Which of the places that live alike this one is, and how many there are."""
    all_of=shared(meta)
    alike=[p for p,k in all_of.items() if k==all_of[key]]
    return alike.index(key),len(alike)


def fill(meta,rows,key,text):
    """Put the names of this place into a text."""
    p=next((p for p in meta.get("lore",[]) if p["place"]==key),{})
    label=lambda row,other: customs.named(rows[row]["label"]) if row in rows else other
    names=dict(road=label(p.get("road"),"the next market town"),who=label(p.get("who"),"one of the elders"),two=label(p.get("two"),"the next-door neighbor"))
    text=re.sub(r"\{(road|who|two)\}",lambda m:names[m[1]],text)
    return re.sub(r"(^|[.!?] )([a-z])",lambda m:m[1]+m[2].upper(),text)


def at(meta,rows,key):
    """What follows from the land at one place, as (title, text). Places that live alike share out the smaller things."""
    s=sheet(meta,key)
    if not s:
        return []
    n,count=turn(meta,key)
    own=[*ALWAYS.items(),*list(SOMETIMES.items())[n::count]]
    return [(title,fill(meta,rows,key,s[k])) for k,title in own]


def book(meta,rows,key):
    """The same for a book that is read from front to back: places that live alike do not repeat the main things."""
    out=at(meta,rows,key)
    if not out or not turn(meta,key)[0]:
        return out
    all_of=shared(meta)
    first=next(p for p,k in all_of.items() if k==all_of[key])
    return [("What life turns on",f"The same things are scarce and dangerous here as in {customs.named(rows[first]['label'])}."),*out[len(ALWAYS):]]


def stake(meta,rows,key):
    """What anybody at this place stands to lose, or None."""
    s=sheet(meta,key)
    return fill(meta,rows,key,s["stake"]) if s else None


def quarrel(meta,rows,key):
    """A quarrel that could only start in this land, or None. Only one of the places that live alike has it."""
    s=sheet(meta,key)
    if not s or turn(meta,key)[0]:
        return None
    q=s["quarrel"]
    return dict(title=q["title"],text=fill(meta,rows,key,q["start"]+" "+q["now"]),
        kept=[("what could come of it","It could go two ways.")]+[(title,fill(meta,rows,key,q[k][0]+". "+q[k][1])) for title,k in zip(WAYS,("one","two"))])
