"""Independent author controls for premise, society and narrative threads."""
from html import escape
import terrain, genres, discoveries, districts, ties, echoes, events, patterns, journal, voices, livelihoods
from atlas import SCALES
import environments as env
from geography import LAYOUTS
from gazetteer import COUNT
from semantics import check

# Each selection contributes a concrete practice to the world graph.
AXES = {
 "era": ("World era", {
    "dawn":("First settlements","carry a coal from the founding hearth to each new settlement"),
    "gold":("Golden age","fund public kitchens and free schools from the season’s surplus"),
    "empire":("Imperial expansion","keep two maps, one showing the imperial border and one showing the paths families still use"),
    "decline":("Age of decline","take turns repairing the last working span of the old highway"),
    "revival":("Renaissance","copy the newly translated manuals by hand and test their designs in public")}),
 "government": ("Power structure", {
    "crown":("Monarchy","keep the royal seal in a public chest and witness each decree before it takes effect"),
    "clans":("Clans","send a speaker from each extended family to the seasonal council"),
    "guild":("Guild rule","assign council seats to the trades that keep the settlement supplied"),
    "temple":("Temple rule","settle disputes in the shrine courtyard under the eye of an elected priesthood"),
    "assembly":("Direct democracy","draw lots for a new meeting chair every morning"),
    "free":("Independent households","negotiate water and passage rights directly with neighboring households")}),
 "technology": ("Technology", {
    "hand":("Handcraft","keep patterns for tools in a common workshop where anyone can copy them"),
    "bronze":("Bronze working","melt broken tools into a communal casting at the end of every season"),
    "clock":("Clockwork","set a hundred brass messenger birds winding at the same hour"),
    "steam":("Steam industry","run a night shift to keep the district boilers hot"),
    "electric":("Electric grid","sell surplus power to the next valley through a cable strung along the old road"),
    "relic":("Lost technology","teach children to recognize the warning lights on machines nobody can rebuild")}),
 "landscape": ("Landscape", {
    "desert":("Desert","cover the cisterns before sunrise and travel between shade towers at night"),
    "forest":("Ancient forest","mark paths with woven cords so no living trunk has to be cut"),
    "isles":("Archipelago","keep a spare berth for a boat from every neighboring island"),
    "peaks":("High mountains","pass news between ridges with signal mirrors"),
    "city":("Vast city","give directions by rooftop gardens because the streets change names at every ward"),
    "tundra":("Frozen frontier","store summer berries in vaults cut into the frozen ground")}),
 "tension": ("Social tension", {
    "peace":("Cooperation","share a storehouse with their trading partners and settle shortages over a common meal"),
    "uneasy":("Uneasy truce","check the treaty marks on every cart before opening the gates"),
    "rivals":("Rival factions","keep two sets of weights because neither faction accepts the other’s seal"),
    "war":("Open war","move the market before dawn to keep the supply wagons out of sight of the front")}),
 "belief": ("Religion", {
    "ancestors":("Ancestor traditions","leave an empty chair for the ancestors at each household vote"),
    "many":("Many faiths","share a procession road among shrines that observe different calendars"),
    "one":("One public faith","close the market at the first call from the central sanctuary"),
    "secular":("Secular life","register births and marriages with neighborhood witnesses rather than a priest")}),
 "price": ("Cost of magic", {
    "memory":("Memories","write their names inside their sleeves before casting, in case the spell takes that memory"),
    "time":("Years of life","record every year of life paid for a spell in a family ledger"),
    "matter":("Rare materials","weigh out a grain of sky iron for every spell"),
    "oath":("Binding promises","name a witness and swear a binding promise before each spell"),
    "free":("No cost","teach that casting consumes no fuel, life or memory")})
}

THREADS = {
 "adventure":("Exploration","A survey party has returned with a second map folded inside the first. It shows a road beyond the last known settlement."),
 "intrigue":("Political intrigue","Two messengers arrive carrying the same seal and opposite instructions for the next public gathering."),
 "horror":("Horror","Every household receives a list of its missing relatives. Someone has written tomorrow’s date beside one name."),
 # The key is an old one, and is stored in saved worlds.
 "romance":("Friendship","Two old friends on opposite ends of the trade road have been adding a sentence to the same letter for seven years."),
 "mystery":("Mystery","A child recognizes the handwriting on a sealed archive box that predates the settlement."),
 "nature":("Wilderness","A migrating herd has returned to a trail that now runs through the middle of the market."),
 "rebellion":("Rebellion","A forbidden song turns up in the first letters of the market prices. By noon everyone is humming it."),
 "family":("Family saga","Three generations gather to decide who will inherit the family’s unfinished journey."),
 "cozy":("Everyday life","A traveling cook wants one recipe from every household before the season turns."),
 "discovery":("Lost knowledge","An apprentice has worked out how to read the marks beneath the oldest road signs."),
 "heist":("Heist","A crew has one market day to exchange the contents of two guarded chests without breaking their seals."),
 "faith":("Faith and doubt","A revered teacher returns to the gathering place to publicly retract a lifelong teaching.")
}


AXES["landscape"]=("Home environment",{key:(b[0],b[2]) for key,b in env.BIOMES.items()})


def preferences(form, options):
    result = {k:form[k] for k in AXES if k!="era" and k in form}
    for field,default in (("density","dense"),("formation","mainland"),("sea","normal"),("discoveries","normal"),("ties","normal"),("echoes","each"),("events","five"),("motifs","normal"),("sagas","normal"),("pace","still"),("theme","open"),("genre","open"),("voice",""),("ways","auto"),("way","")):
        result[field]=form.get(field,default)
    result["diversity"]=form.get("diversity","regional")
    result["boundary"]=form.get("boundary","auto")
    result["biomes"]=[k for k in env.BIOMES if "biome_"+k in form]
    result["population"]=form.get("population","one")
    result["layout"]=form.get("layout","auto")
    result["scale"]=form.get("scale","region")
    result["threads"] = [key for key in THREADS if "thread_"+key in form]
    result["notes"] = form.get("notes","").strip()
    result["picks"] = {k:form["pick_"+k] for k in options if form.get("pick_"+k)}
    return result


def normalize(raw,options):
    data = dict(raw or {})
    check(len(data.get("notes",""))<=600,"premise too long")
    for k,(_,choices) in AXES.items():
        if k!="era":
            check(data.get(k,"open") in ("open",*choices),"unknown setting")
    check(all(k in THREADS for k in data.get("threads",[])),"unknown thread")
    check(data.get("voice","") in voices.CHOICES,"unknown narrator")
    check(data.get("genre","open") in genres.CHOICES,"unknown genre")
    check(data.get("ways","auto") in livelihoods.MODES and data.get("way","") in ("",*livelihoods.WAYS),"unknown way of living")
    for k,v in data.get("picks",{}).items():
        check(k in options and v in options[k],"unknown pinned detail")
    return data


def select(name,title,values,current):
    items = "".join(f'<option value="{escape(v)}" {"selected" if v==current else ""}>{escape(label)}</option>'
                    for v,label in values.items())
    return f'<label>{escape(title)}<select name="{name}">{items}</select></label>'


def fields(brief,options,names):
    d=brief.get("direction",{})
    env_fields=select("diversity","Environment variety",env.MODES,d.get("diversity","regional"))
    env_fields+=select("landscape","Home environment",{"open":"Choose from seed",**{k:b[0] for k,b in env.BIOMES.items()}},d.get("landscape","open"))
    env_fields+=select("ways","How people survive in harsh lands",livelihoods.MODES,d.get("ways","auto"))
    env_fields+=select("way","One way that has to be there",livelihoods.named(env.BIOMES),d.get("way",""))
    env_fields+='<details class="palette"><summary>Environment palette &amp; borders</summary><div class="hint">Choose any mix. Empty allows all. Your home is always included.</div><div class="threads">'
    for k,b in env.BIOMES.items():
        checked="checked" if k in d.get("biomes",[]) else ""
        env_fields+=f'<label><input type=checkbox name="biome_{k}" {checked}>{b[0]}</label>'
    env_fields+='</div>'+select("boundary","Why the borders change",env.CAUSES,d.get("boundary","auto"))+'</details>'
    topo=select("formation","Land formation",{"auto":"Match layout",**terrain.FORMS},d.get("formation","mainland"))
    topo+=select("density","Sites per major place",districts.DENSITY,d.get("density","dense"))
    topo+=select("sea","Sea level",terrain.SEA,d.get("sea","normal"))
    topo+=select("discoveries","Independent discoveries",discoveries.DENSITY,d.get("discoveries","normal"))
    topo+=select("ties","Relationships",ties.DENSITY,d.get("ties","normal"))
    topo+=select("echoes","Links between small places",echoes.DENSITY,d.get("echoes","each"))
    topo+=select("events","Events",events.DENSITY,d.get("events","five"))
    topo+=select("sagas","Long stories",journal.DENSITY,d.get("sagas","normal"))
    topo+=select("pace","How long stories affect each other",journal.PACE,d.get("pace","still"))
    topo+=select("voice","Who tells the stories",voices.CHOICES,d.get("voice",""))
    topo+=select("motifs","Themes and story turns",patterns.DENSITY,d.get("motifs","normal"))
    topo+=select("theme","Main theme",patterns.CHOICES,d.get("theme","open"))
    html=select("genre","Kind of story",genres.CHOICES,d.get("genre","open"))+select("layout","Map layout",LAYOUTS,d.get("layout","auto"))+select("scale","Map size",SCALES,d.get("scale","region"))+topo+env_fields+select("population","Population",COUNT,d.get("population","one"))+'<details open><summary>Story themes · mix freely</summary><div class="threads">'
    for key,(title,_) in THREADS.items():
        checked = "checked" if key in d.get("threads",[]) else ""
        html+=f'<label><input type=checkbox name="thread_{key}" {checked}>{title}</label>'
    html+='</div></details><details><summary>Land, society &amp; magic</summary>'
    for k,(label,choices) in AXES.items():
        if k not in ("era","landscape"):
            html+=select(k,label,{"open":"Leave open",**{v:p[0] for v,p in choices.items()}},d.get(k,"open"))
    html+='</details><details><summary>Pin individual details</summary>Only details used by this brief appear in the world.'
    for key,choices in options.items():
        html+=select("pick_"+key,names[key],{"":"Choose from seed",**{v:v for v in choices}},d.get("picks",{}).get(key))
    return html+'</details><label>Your own premise<textarea name=notes rows=3 maxlength=600 placeholder="Saved verbatim with this world">'+escape(d.get("notes",""))+'</textarea></label>'


def custom(brief,key):
    """What was chosen for a setting. The kind of story fills in what was left open."""
    chosen=brief.get("themes",{}).get("era") if key=="era" else brief.get("direction",{}).get(key,"open")
    if chosen=="open" and not (key=="belief" and brief["godless"]):
        chosen=genres.chosen(brief)["society"].get(key)
    return chosen


def generate(doc,brief,fact,record):
    data=brief.get("direction",{})
    for key,(_,choices) in AXES.items():
        chosen=custom(brief,key)
        if chosen in choices:
            label,practice=choices[chosen]
            fact("setting."+key,"practices",["local.place.folk"],community="folk",practice=practice)
    for key in data.get("threads",[]):
        name,hook = THREADS[key]
        row=record(doc,"thread."+key,"type.thread",name,"home",{"hook":hook},{"origin":"author-selection"})
        doc["record_link"].append(dict(from_record_id=row["record_id"],link_kind="targets",to_record_id="folk"))


def display(doc,brief):
    from semantics import roles,payload
    d=brief.get("direction",{})
    result=[]
    if d.get("notes"):
        result.append(("Author premise",d["notes"]))
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    values=roles(doc)
    for key,(_,choices) in AXES.items():
        rid="local.setting."+key
        if rid in rows:
            result.append((choices[custom(brief,key)][0],rows["folk"]["label"]+" "+values[rid]["practice"]+"."))
    for k in d.get("threads",[]):
        r=rows["thread."+k]
        result.append((r["label"]+" · Story hook",payload(r)["hook"]))
    return result


def panel(doc,brief):
    return "".join(f'<article><div><small>{escape(label)}</small><p>{escape(text)}</p></div></article>'
                   for label,text in display(doc,brief))
