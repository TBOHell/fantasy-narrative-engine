"""Seeded environmental regions and the stories behind their borders."""
from math import sin,cos,hypot
from random import Random
from semantics import check

MODES={"single":"Single environment","regional":"Broad regions","mosaic":"Dense contrasts"}
CAUSES={"auto":"Match the world","engines":"Ancient climate works","pacts":"Seasonal pacts",
        "memory":"Landscape remembers","unknown":"Unexplained borders"}
# Title, chart color, adaptation, travel constraint, local task, sensory details.
BIOMES={
 "desert":("Dune sea","#edc175","collect dew from sailcloth","travel before the sand heats up",
           "Clear the buried mouths of the rain cisterns",["Sand hisses across the thresholds","A line of sunshades turns toward the east","A water seller measures out the last cup"]),
 "forest":("Ancient forest","#89b686","train young branches into footbridges","follow the white bark blazes",
           "Find which living bridge can bear a laden cart",["Honey drips from a split trunk","A woodpecker drums above the rafters","Rain ticks against leaves as broad as shields"]),
 "peaks":("High peaks","#c6b9ac","hang signal mirrors on the ridges","wait for the ridge flags to rise",
          "Replace the frayed ropes on the upper ledge",["The sound of a hammer crosses the gorge","Cloud pours down the ridge","A loose stone skips out of sight"]),
 "isles":("Tidal flats","#91cebf","keep skiffs tied to the doorposts","cross the flats on the ebb",
          "Mark the shoals revealed by the last tide",["The tide leaves a lace of foam on the steps","A crab scrapes at a mooring post","A skiff settles into the soft mud"]),
 "city":("City sprawl","#cf9b88","raise gardens above the alleys","take the roof walk before the gates shut",
         "Reopen the stair shared by the upper and lower wards",["Laundry casts moving shadows on the street","A rooftop garden sheds a shower of petals","The lamps of the lower ward go out in sequence"]),
 "tundra":("Ice fields","#d6e8ef","cut windows from thin sheets of ice","probe for hollow ice with a staff",
           "Mark a safe line across the new cracks",["Blue light shines through a wall of ice","Snow squeaks under the first pair of boots","A long crack runs across the frozen ground"]),
 "ash":("Volcanic ashlands","#b39083","filter the air through damp wool","cover the vents on the supply chests",
        "Check the hot fissures beneath the old path",["A warm wind turns the washing gray","Ash drifts into the bowls set out for rain","A red seam opens in the black ground"]),
 "fungi":("Fungal towers","#c1a1d6","grow lamps from luminous spores","wait for the spore clouds to settle",
          "Bring a living lamp to the dark stretch of the trail",["A violet cap opens high overhead","A scatter of spores glows underfoot","Drops of amber sap gather on the gills"]),
 "marsh":("Reed marsh","#aabe7e","lash floating gardens to willow stakes","test the reed mats before stepping",
          "Recover the mooring stakes swept away in the night",["A heron lifts from the reeds","A floating garden bumps the landing","Frogs fall silent all along the bank"]),
 "salt":("Salt wastes","#f0dfc7","seal the wells against blowing salt","use dark lenses against the glare",
         "Locate a fresh spring beneath the crust",["Brine dries in white rings on the stones","The horizon doubles in the glare","A brittle crust breaks beneath a heel"]),
 "steppe":("Wind steppe","#d8cf82","weave windbreaks from the tall grass","follow the grass knots west of the trail",
           "Find a sheltered place to rest the pack animals",["The grass bends in a single long wave","A strip of red wool snaps in the wind","A dust plume rises behind a distant herd"]),
 "crystal":("Crystal ravines","#94b6d9","tune hollow stones to carry messages","muffle the cart bells in the echoing cuts",
            "Trace the warning chime to its source",["A clear note answers every footstep","A shard splits the sunlight into seven bands","The walls of the cut hum in the breeze"])
}

BORDERS={
 "engines":"Buried weather engines still hold each district at its last setting. The crews that knew how to change them are gone.",
 "pacts":"Each settlement bargained for a season. The land keeps those bargains down to the last boundary stone.",
 "memory":"The land remembers what stood here before the old kingdoms fell. Each road crosses into a different memory.",
 "unknown":"Travelers mark the exact steps where the air changes. No two guides agree on why."
}


def plan(brief,pins,fact):
    data=brief.get("direction",{})
    mode=data.get("diversity","regional")
    cause=data.get("boundary","auto")
    check(mode in MODES and cause in CAUSES,"unknown environment mode")
    rng=Random("environments-v1:"+brief["seed"])
    pool=list(dict.fromkeys(data.get("biomes",[]))) or list(BIOMES)
    check(all(k in BIOMES for k in pool),"unknown environment")
    rng.shuffle(pool)
    main=data.get("landscape","open")
    if main!="open":
        pool=[main]+[k for k in pool if k!=main]
    size=min(len(pool),len(pins),{"single":1,"regional":3,"mosaic":len(pins)}[mode])
    def distance(a,b):
        return hypot(a["x"]-b["x"],a["y"]-b["y"])
    # Space broad-region centers apart, then attach nearby settlements.
    centers=[pins[0]]
    while len(centers)<size:
        centers.append(max(pins,key=lambda p:min(distance(p,c) for c in centers)))
    seen={}
    for i,p in enumerate(pins):
        region=min(range(size),key=lambda j:distance(p,centers[j]))
        k=pool[region]
        p["biome"]=k
        p["variation"]=seen.get(k,0)
        seen[k]=p["variation"]+1
        p["environment"]=fact("biome."+str(i),"state",subject=p["id"],property="environment",value=k)
    opts=brief.get("themes",{})
    if cause=="auto":
        cause=("engines" if opts.get("fantasy")=="grounded" or data.get("technology")=="relic"
               else "memory" if opts.get("era")=="after" else "pacts" if opts.get("fantasy")=="high" else "unknown")
    if opts.get("fantasy")=="grounded" and cause in ("memory","pacts"):
        cause="unknown"
    if size>1:
        fact("boundary","state",subject="realm",property="border_origin",value=BORDERS[cause])
    return dict(mode=mode,cause=cause if size>1 else None)


def passage(a,b,layout):
    x,y=a["biome"],b["biome"]
    from geography import TRAVEL
    if x==y:
        return f'{TRAVEL[layout]} · {BIOMES[y][3]}'
    return f'{TRAVEL[layout]} · {BIOMES[x][0]} / {BIOMES[y][0]}'


def describe(sites,rows):
    for site in sites.values():
        if "biome" not in site:
            continue
        key=site["biome"]
        title,_,habit,travel,task,details=BIOMES[key]
        site["description"]+=" People here "+habit+"."
        n=site["variation"]
        lead=details[n%len(details)]
        if n>=len(details):
            lead+=[" at first light"," as the market closes"," in the middle of the night"][n//len(details)-1]
        site["opening"]=lead+". "+site["opening"]
        site["crossings"]={}
        for end in site["exits"]:
            dest=sites[end]
            other=dest["biome"]
            hint=BIOMES[other][3]
            if other!=key:
                hint=f'{title} → {BIOMES[other][0]} · {hint}'
            site["crossings"][end]=hint


def cell(s,sites):
    """Intersect half-planes to find the nearest settlement for each point."""
    poly=[(-30,-30),(890,-30),(890,584),(-30,584)]
    for t in sites:
        if t is s:
            continue
        dx,dy=t["x"]-s["x"],t["y"]-s["y"]
        mx,my=(t["x"]+s["x"])/2,(t["y"]+s["y"])/2
        out=[]
        for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]):
            a,b=(x-mx)*dx+(y-my)*dy,(u-mx)*dx+(v-my)*dy
            if a<=0:
                out.append((x,y))
            if (a<=0)!=(b<=0):
                f=a/(a-b)
                out.append((x+f*(u-x),y+f*(v-y)))
        poly=out
    pts=[]
    for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]):
        n=max(1,round(hypot(u-x,v-y)/6))
        for i in range(n):
            a,b=x+(u-x)*i/n,y+(v-y)*i/n
            # A shared displacement keeps the borders of adjoining cells aligned.
            pts.append(f'{a+8*sin(b/23)+3*sin((a+b)/7):.1f},{b+7*cos(a/27)+3*sin((a-b)/6):.1f}')
    return "M"+" ".join(pts)+"Z"


ICONS={
 "desert":'<path d="M-14 2Q-3 -11 13 2M-3 1Q4 -5 12 1" stroke="#b07538" fill="none"/>',
 "forest":'<use href="#pine"/>',"peaks":'<use href="#ridge"/>',
 "isles":'<path d="M-12 0q6 -5 12 0t12 0M-8 5q6 -5 12 0" fill="none" stroke="#447f80"/>',
 "city":'<path d="M-9 0v-11l5 -5 5 5v11zm10 0v-7l4 -4 4 4v7z" fill="#c58b60" stroke="#754931"/>',
 "tundra":'<path d="M0 -9V9M-8 -4L8 4M-8 4L8 -4" stroke="#80aec4" stroke-width="2"/>',
 "ash":'<path d="M-14 1L-4 -14H4L14 1Z" fill="#785650"/><path d="M-5 -14h9l3 7" stroke="#f0ac69" fill="none" stroke-width="3"/>',
 "fungi":'<path d="M0 0V-14" stroke="#fff0c8" stroke-width="5"/><path d="M-12 -10Q0 -29 12 -10Q0 -5 -12 -10" fill="#825482" stroke="#593855"/>',
 "marsh":'<path d="M-6 -9L0 0V-16M0 0L7 -12M-9 2H9" stroke="#58704a" fill="none" stroke-width="2"/>',
 "salt":'<path d="M-11 0L-4 -4 4 -1 11 -5M-4 -4L-6 -10" stroke="#bc9b77" fill="none"/>',
 "steppe":'<path d="M-9 0Q-4 -7 3 -8M-2 0Q3 -6 9 -6" stroke="#96893e" fill="none" stroke-width="2"/>',
 "crystal":'<path d="M0 1L-5 -10 0 -20 4 -12Z M1 1L9 -11 10 -5Z" fill="#d5f4ed" stroke="#496b8d"/>'}


def paint(sites,rng):
    result=[]
    values=list(sites.values())
    for s in values:
        color=BIOMES[s["biome"]][1]
        result.append(f'<path d="{cell(s,values)}" fill="{color}" stroke="{color}" stroke-width="1.5"/>')
    for y in range(15,555,30):
        for x in range(20,860,39):
            a,b=x+rng.randint(-15,15),y+rng.randint(-12,12)
            nearest=min(values,key=lambda s:hypot(s["x"]-a,s["y"]-b))
            if abs(nearest["x"]-a)<68 and abs(nearest["y"]-b)<43:
                continue
            if rng.random()<.58:
                continue
            icon=ICONS[nearest["biome"]]
            result.append(f'<g transform="translate({a} {b}) scale({rng.uniform(.55,1.05):.2f})">{icon}</g>')
    return "".join(result)
