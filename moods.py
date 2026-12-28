"""Which stories a world tells most, and how often they do not come out well.

No two worlds have the same mix. Each leans toward a few kinds of story and has little of some
others, in its small scenes, its events and its long stories alike. The outlook tilts how much goes
wrong, but every world has its own measure of that too. A cozy world has no hard stories at all.
If the author chose a genre, it leans on all of this. See genres.py.
Worlds made before all this do not have "moods" in their brief, and stay as they were.
"""
from math import exp
from random import Random
import genre_scenes
import genres
import hard_stories
import kinds
import meetings_hard
import meetings_home
import meetings_love
import meetings_others

WEIGHT={"warm":0,"hope":.5,"wonder":.5,"epic":1,"open":1.5,"dark":3,"bleak":4}
HARD={id(e) for e in hard_stories.SAGAS+hard_stories.EVENTS+meetings_hard.SCENES}
WAIT=1.5
HOME=-2  # what is at home in the chosen genre comes before all others,
OPEN=24  # but only so many of them, so that there is room for the rest
LONG=3   # the same for the long stories
KINDS=("love","family","quarrel","riddle","feast","work","road","land","wonder")
SCENES={id(e):kind for kind,file in (("love",meetings_love),("family",meetings_home),("road",meetings_others)) for e in file.SCENES}
SCENES.update((id(e),kind) for _,kind,e in genre_scenes.ROWS)
TITLES={title:kind for table in (kinds.SAGAS,kinds.EVENTS) for kind,titles in table.items() for title in titles}


def hard(entry):
    return id(entry) in HARD


def kind(entry):
    return None if hard(entry) else SCENES.get(id(entry)) or TITLES[entry["title"]]


def lean(brief):
    """How much more or less often than usual this world tells each kind. "hard" is among them."""
    rng=Random("lean:"+brief["seed"])
    order=rng.sample(KINDS,len(KINDS))
    likes=[rng.uniform(1,2) for _ in range(rng.randint(1,3))]
    lacks=[-rng.uniform(1,2.5) for _ in range(rng.randint(2,4))]
    ways=likes+lacks
    ways+=[rng.uniform(-.4,.4) for _ in range(len(KINDS)-len(ways))]
    ways=dict(zip(order,ways),hard=rng.uniform(-1,.8))
    more=genres.chosen(brief)["leans"]
    return {k:exp(w+more.get(k,0)) for k,w in ways.items()}


def weight(brief):
    return WEIGHT[genres.tone(brief)]*lean(brief)["hard"] if brief.get("moods") else 0


def share(brief,pool):
    """How much of what is told should be hard."""
    sad=weight(brief)*sum(map(hard,pool))
    return sad/(sad+sum(not hard(e) for e in pool))


def allowed(brief,pool):
    """What fits the outlook, in the same order."""
    return [e for e in pool if not genres.breaks(brief,e) and (weight(brief) or not hard(e))]


def pick(brief,pool,amount,label):
    """The pool for so many tellings, in the same order, with only as many hard ones as the outlook asks for."""
    pool=allowed(brief,pool)
    sad=[n for n,e in enumerate(pool) if hard(e)]
    if not sad:
        return pool
    drawn=Random(f"{label} moods:"+brief["seed"]).sample(sad,len(sad))
    drawn.sort(key=lambda n:not genres.home(brief,pool[n]))
    kept=set(drawn[:max(1,round(amount*share(brief,pool)))])
    return [e for n,e in enumerate(pool) if n in kept or not hard(e)]


def worn(entry,used):
    """How used up an entry is. The hard ones that were picked all get their turn, and then wear out like any other."""
    return used if used or not hard(entry) else -1


def turn(entry,used,wait):
    """When an entry gets its turn: the smaller the sooner. A head start only counts once."""
    return worn(entry,used)+(max(wait,0) if used else wait)


def weave(brief,pool,rng):
    """Spread the hard stories through a shuffled pool, as thickly as the outlook asks for."""
    sad,rest=[e for e in pool if hard(e)],[e for e in pool if not hard(e)]
    if not sad:
        return pool
    part=share(brief,pool)
    out,due=[],rng.random()
    while sad and rest:
        due+=part
        out.append((sad if due>=1 else rest).pop(0))
        due%=1
    return out+rest+sad


def order(brief,pool,label):
    """The pool with the kinds that this world likes mostly in front."""
    if not brief.get("moods"):
        return pool
    rng,liked=Random(f"{label} order:"+brief["seed"]),lean(brief)
    return sorted(pool,key=lambda e:-rng.random()**(1/liked.get(kind(e),1)/genres.favor(brief,e)))


def front(brief,pool):
    """The same pool, beginning with a few long stories that are at home in the chosen genre."""
    own=[e for e in pool if genres.home(brief,e)][:LONG]
    return own+[e for e in pool if not any(e is o for o in own)]


def later(brief,pool,amount,label):
    """How long each entry waits for its turn, counted in tellings. Only what this world likes comes up at once."""
    if not brief.get("moods"):
        return [0]*len(pool)
    rest=order(brief,[e for e in pool if not hard(e)],label)
    first={id(e) for e in rest[:amount]}
    ahead={id(e) for e in [e for e in order(brief,pool,label) if genres.home(brief,e)][:OPEN]}
    return [HOME if id(e) in ahead else 0 if hard(e) or id(e) in first else WAIT for e in pool]
