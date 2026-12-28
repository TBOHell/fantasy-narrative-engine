"""Unaligned places in the gaps between settlements and routes."""
from random import Random
from math import hypot
import terrain
import districts
import environments
import habitats
import wilds
import outcomes
from composer import record,link
from semantics import check,payload
from html import escape

DENSITY={"none":"None","sparse":"Sparse · 3","normal":"Scattered · 7","many":"Abundant · 12"}
WILD=[
 ("Witch’s Bog","A crooked hut walks on a raft of roots. The witch trades remedies for memories of ordinary afternoons. A visitor has left a whole summer in a green bottle.","low"),
 ("The Cursed Fen","Every footprint in the black mud fills with clear water. Looking into one shows the last thing its owner saw. A line of prints ends at your feet.","low"),
 ("The Molt","A monster’s shed skin hangs between two stone pillars. Inside the lair a smaller creature has patched the skin with scraps of sailcloth and made a home.","high"),
 ("Singing Teeth","Something enormous sleeps under a mound of ivory spines. The gaps whistle with each breath. The smallest spine has a little iron door.","high"),
 ("The Hollow Stag","A stag with a lantern between its ribs grazes here. Through the openings in its sides you can see a starlit meadow in another season.","any"),
 ("The Salt Bride","A figure made of salt stands in a dry basin. Each time it rains, the figure is found a little closer to the water, its wedding clothes freshly pressed.","low"),
 ("The Borrowed Moon","A pond reflects two moons. One of them follows the first visitor to draw water, shining from the bottom of the pail.","low"),
 ("The Bone Nursery","A family of feathered drakes tends a nest of skulls. From time to time one of the skulls sneezes, and a parent hurries over with a worm.","high"),
 ("Glass Orchard","The fruit of these clear trees contains tiny storms. One cracked pear has kept a patch of grass green through thirty dry years.","any"),
 ("The Long Echo","A voice in this hollow repeats whatever it hears a year later. Today it is rehearsing a very bad excuse for missing a wedding.","high"),
 ("The Sleeper’s Cairn","The stones grow warm when someone nearby falls asleep. Under one of them is a drawing of the dream you had last night.","high"),
 ("The Upside Well","Water climbs out of a broken well and vanishes overhead. Little silver fish swim down against the current to spawn.","any")]
ORDINARY=[
 ("The Blue Kettle","An abandoned kettle whistles whenever the wind blows from the east. The handle is polished from people stopping to warm their hands.","any"),
 ("Foxglove Hollow","A family of foxes has lined its den with playing cards. Only one suit is missing.","any"),
 ("The Leopard’s Table","A spotted cat has dragged a deer into a rocky cleft. The bones of older meals are arranged in a fan by the wind.","high"),
 ("The Sunken Bath","Warm water rises through a floor of painted tiles. A stone shelf still holds a comb and a small bottle of rose oil.","low"),
 ("The Absent Choir","Rows of rough seats face a cliff. From the last row a whisper at the foot of the cliff sounds as clear as a song.","high"),
 ("The Paper Nest","Wasps have built a nest from fragments of a diary. A few sentences can still be read along the folds.","any"),
 ("The Reed Maze","A channel twists between tall reeds. The only way out is marked by little boats made of leaves.","low"),
 ("The Old Kiln","The kiln has collapsed around a final load of unglazed bowls. Each bears the thumbprint of a different child.","any"),
 ("The White Steps","A mineral spring deposits a fresh white rim on each pool. Tiny flowers grow in the cracks.","low"),
 ("Seven Flutes","Wind has bored holes in a rock shelf. A patient visitor can play a tune by covering them in turn.","high"),
 ("The Empty Saddle","A wild pony grazes beside a leather saddle half buried in the grass. It will let people approach only if they sing.","any"),
 ("The Last Bench","A low bench has been carved directly into the ridge. Someone comes here often enough to keep it swept.","high")]


DETAILS={
 "Witch’s Bog":"The stopper is warm. Inside the bottle, a boy is trying to teach a dog to swim. The witch keeps turning the label toward the wall.",
 "The Cursed Fen":"The final print is a bare left foot. It shows a hand offering a lantern. Beyond the reeds a lantern swings, though no one holds it.",
 "The Molt":"A tiny coat hangs beside the entrance. Each pocket holds a polished tooth bigger than its owner’s head.",
 "The Paper Nest":"One line reads, ‘If she asks, tell her I took the river road.’ The rest of the page is still being chewed.",
 "The Blue Kettle":"The underside bears a dozen pairs of initials, each set scratched over the last. Only the first pair has been filled with gold.",
 "Foxglove Hollow":"The missing suit is pinned to the underside of a nearby log. There is fresh mud on the queen’s face.",
 "Singing Teeth":"A folded note beneath the door asks visitors to knock very quietly. The handwriting is enormous.",
 "The Borrowed Moon":"A child has left a row of empty pails by the water, arranged from new moon to full.",
 "The Empty Saddle":"There is a lullaby stitched along the strap in a dozen uneven stitches. Someone has worn away the last line."
}


def cast(tales,count,fantasy,rng,picks={}):
    """Choose stories for the regions: every lair first, then curiosities in turn."""
    piles={b:habitats.stories(b,fantasy not in ("grounded","low"),rng) for b in tales}
    if fantasy=="low":
        # One real wonder per region; everything around it stays ordinary.
        for b in tales:
            piles[b][0]=habitats.LAND[b]["lair"]
    for b in picks:
        piles[b][0]=picks[b]["lair"]
    chosen=[(b,*piles[b].pop(0)) for b in tales]
    while any(piles.values()):
        chosen+=[(b,*piles[b].pop(0)) for b in tales if piles[b]]
    extra=[(n,s,"",spot) for n,s,spot,odd in habitats.ANYWHERE if not odd or fantasy not in ("grounded","low")]
    rng.shuffle(extra)
    for n,e in enumerate(extra):
        chosen.append((tales[n%len(tales)],*e))
    # A few places that fit anywhere keep a small region from feeling sorted.
    if count>len(tales)+3:
        chosen.insert(count-1,(tales[0],*extra[0]))
        chosen=[c for n,c in enumerate(chosen) if c[1] not in [x[1] for x in chosen[:n]]]
    return chosen[:count]


def settle(doc,brief,sites,stops,settings,tales,picks={}):
    """Place each story on ground that suits it, inside its own environment."""
    density=brief["direction"].get("discoveries","normal")
    check(density in DENSITY,"unknown discovery density")
    count={"none":0,"sparse":3,"normal":7,"many":12}[density]
    rng=Random("curiosities-v2:"+brief["seed"])
    args=settings["seed"],settings["form"],settings["sea"]
    z=terrain.grid(*args)[1]
    high,_,wet,_=terrain.ground(*args)
    region=terrain.regions(settings,sites)
    codes={b:n for n,b in enumerate(environments.BIOMES)}
    used=[(p["x"],p["y"]) for p in sites+stops]
    roads=[xy for s in stops for xy in s["path"][::5]]
    land=[i for i,h in enumerate(z) if h>0 and 6<i%terrain.W<terrain.W-7 and 6<i//terrain.W<terrain.H-7]
    def clearance(i,points):
        a,b=terrain.xy(i)
        return min((hypot(a-x,b-y) for x,y in points),default=200)
    out=[]
    for j,(biome,name,story,detail,spot) in enumerate(cast(tales,count,brief["themes"]["fantasy"],rng,picks)):
        code=codes[biome]
        cells=[i for i in land if region[i]==code] or land
        cells=rng.sample(cells,min(260,len(cells)))
        bad=terrain.misfit(biome,*args)
        def score(i):
            fit={"w":wet[i],"h":high[i],"l":1-high[i],"":0}[spot]
            gap=clearance(i,used)
            return min(75,gap)+.4*min(60,clearance(i,roads))-(200 if gap<34 else 0)+75*fit-55*bad[i]
        cell=max(cells,key=score)
        x,y=terrain.xy(cell)
        used.append((x,y))
        key=f"wild.{j}"
        record(doc,key,"type.location",name,"home",dict(story=story,detail=detail or DETAILS.get(name,""),**(wilds.body(name) if brief.get("wilds") else {})),{"origin":"connections-v1"})
        link(doc,key,"scope_anchor","realm")
        place=dict(id=key,x=x,y=y,elevation=z[cell],biome=biome)
        if j<len(tales):
            place["tale"]=biome
        out.append(place)
    return out


def scatter(doc,brief,sites,stops,settings):
    density=brief["direction"].get("discoveries","normal")
    check(density in DENSITY,"unknown discovery density")
    count={"none":0,"sparse":3,"normal":7,"many":12}[density]
    rng=Random("curiosities:"+brief["seed"])
    grounded=brief["themes"]["fantasy"]=="grounded"
    choices=ORDINARY[:] if grounded else WILD[:3]+rng.sample(WILD[3:]+ORDINARY,9)
    if grounded:
        rng.shuffle(choices)
    _,z=terrain.grid(settings["seed"],settings["form"],settings["sea"])
    used=[(p["x"],p["y"]) for p in sites+stops]
    roads=[xy for s in stops for xy in s["path"][::5]]
    land=[i for i,h in enumerate(z) if h>0 and 6<i%terrain.W<terrain.W-7 and 6<i//terrain.W<terrain.H-7]
    sample=rng.sample(land,min(650,len(land)))
    def clearance(i,points):
        a,b=terrain.xy(i)
        return min(hypot(a-x,b-y) for x,y in points)
    trail={i:clearance(i,roads) for i in sample}
    gaps={i:clearance(i,used) for i in sample}
    out=[]
    for j,(name,story,kind) in enumerate(choices[:count]):
        def score(i):
            fit=0 if kind=="any" else min(35,z[i]/45)*(1 if kind=="high" else -1)
            return min(130,gaps[i])+.55*min(110,trail[i])+fit
        pool=[i for i in sample if gaps[i]>=44 and trail[i]>=18] or sample
        cell=max(pool,key=score)
        x,y=terrain.xy(cell)
        sample.remove(cell)
        for i in sample:
            gaps[i]=min(gaps[i],clearance(i,[(x,y)]))
        key=f"wild.{j}"
        record(doc,key,"type.location",name,"home",dict(story=story,detail=DETAILS.get(name,"")),{"origin":"connections-v1"})
        link(doc,key,"scope_anchor","realm")
        out.append(dict(id=key,x=x,y=y,elevation=z[cell]))
    return out


def pages(doc,places):
    for p in places:
        key="notes."+p["id"]
        p["page"]=key
        record(doc,key,"type.thread","Author page","home",dict(prose="",cast=""),{"origin":"author"})
        link(doc,key,"targets",p["id"])


def notes(rows,page,live):
    """The author's own writing for a place or story."""
    note=payload(rows[page])["prose"]
    if live:
        return f'<label>Your story &amp; lore<textarea rows="4" maxlength="30000" name="{page}.prose">{escape(note)}</textarea></label><button name="action" value="save" class="small page-save" formaction="/#atlas">Save world &amp; writing</button>'
    return f'<p style="white-space:pre-wrap">{escape(note)}</p>' if note else ""


def parts(p,rows):
    """What any smaller place shows at once, then what it keeps back, as (title, text)."""
    if "owner" in p:
        return districts.aside(p,rows)
    shown,kept=wilds.parts(p,rows)
    detail=payload(rows[p["id"]]).get("detail")
    return shown,kept or ([("a closer look",detail)] if detail else [])


def folded(kept):
    return "<details><summary>Look closer</summary>"+"".join(
        f'<p>{f"<small>{escape(title.capitalize())}</small><br>" if n else ""}{escape(line)}</p>' for n,(title,line) in enumerate(kept))+"</details>"


def panel(doc,meta,sites,groups,live,extra=lambda key:""):
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    markers=[]
    panels=[]
    for p in meta.get("stops",[])+meta.get("wild",[])+meta.get("districts",[])+meta.get("nooks",[]):
        key=p["id"]
        item=rows[key]
        body=payload(item)
        road="path" in p
        parent=sites.get(p.get("parent"))
        color="#b35a23" if road else "#643967"
        shape='<path d="M0 -10L10 0 0 10 -10 0Z"/>' if road else '<path d="M0 -11L3 -3 11 0 3 3 0 11 -3 3 -11 0 -3 -3Z"/>'
        category="way" if road else "wild"
        if parent:
            color,d=districts.SHAPES[p["kind"]]
            shape=f'<path d="{d}"/>'
            category="sub"
            if p.get("aside"):
                shape='<circle r="9.5" fill="#f3c34f" stroke="none"/>'+shape
        if p.get("nook"):
            color,d=districts.SHAPES[p["kind"]]
            shape=f'<path d="{d}"/>'
        name=escape(item["label"])
        markers.append(f'<g class="extra {category}" role="button" tabindex="0" aria-label="{name}" data-extra="{key}" transform="translate({p["x"]} {p["y"]})"><title>{name}</title><circle r="14" fill="transparent"/><g fill="{color}" stroke="#fff6dc" stroke-width="1.6">{shape}</g></g>')
        tag="Independent discovery" if not road else ("Sea crossing" if p["elevation"]<=0 else "Wayside stop")
        if p.get("nook"):
            tag=p["kind"].title()+" near "+escape(rows[p["parent"]]["label"])
        if parent:
            tag=("Small story · " if p.get("aside") else "")+p["kind"].title()+" · "+escape(parent["name"])
        address=f'{p["elevation"]:,} m' if p["elevation"]>0 else "At sea"
        text=f'<div hidden class="info minor" data-detail="{key}"><small>{tag} · {address}</small><h2>{name}</h2>'
        if road:
            a,b=sites[p["source"]],sites[p["target"]]
            goal=b["goals"][0]
            text+=f'<small>{escape(a["name"])} → {escape(b["name"])}</small>'
        text+='<p>'+escape(body["story"])+'</p>'
        shown,kept=parts(p,rows)
        text+="".join(f"<p>{escape(line)}</p>" for _,line in shown)
        if parent:
            text+="".join(f"<p>{escape(line)}</p>" for line in districts.context(p,rows))
        if kept:
            text+=folded(kept)
        near=[s["id"] for s in meta.get("nooks",[]) if s["parent"]==key]+([p["parent"]] if p.get("nook") else [])
        for k in near:
            text+=f'<button type="button" class="small" data-go="{k}">{escape(rows[k]["label"])} ↗</button> '
        if road:
            text+=f'<p>{escape(outcomes.task(body["task"])[0])}</p><div class="scene"><small>{escape(groups[goal["owner"]])} · {escape(goal["title"])}</small><p>{escape(goal["context"] or goal["reason"])}</p></div>'
            for site in (a,b):
                text+=f'<button type="button" class="small" data-go="{site["id"]}">{escape(site["name"])} ↗</button> '
        if parent:
            text+=f'<button type="button" class="small" data-go="{parent["id"]}">{escape(parent["name"])} ↗</button> '
        text+=extra(key)
        text+=notes(rows,p["page"],live)
        panels.append(text+"</div>")
    return "".join(markers),"".join(panels)
