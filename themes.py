"""Composable world premises. Each is independent of the requested brief size."""
from html import escape
from direction import AXES
import genres
from composer import record, link
from semantics import check, roles, payload

CONTROLS = {
    "fantasy": ("Magic", {"classic":"Classic · some magic","grounded":"Grounded · no magic","low":"Low · magic is rare","high":"High · magic everywhere","everyday":"Everyday magic"}),
    "era": ("World era", {"open":"Open era",**{k:v[0] for k,v in AXES["era"][1].items()},"after":"Post-apocalypse"}),
    "fall": ("Cause of the apocalypse", {"seeded":"Choose from seed","stars":"Shattered sky",
                                          "sea":"Drowned kingdoms","ash":"Ash winter"}),
    "tone": ("Outlook", {"open":"Open","hope":"Rebuilding","bleak":"Bleak survival","wonder":"Wonder","dark":"Gothic","warm":"Cozy","epic":"Heroic"})
}
DEFAULTS = {k:next(iter(values)) for k,(_,values) in CONTROLS.items()}
EXAMPLE = dict(fantasy="high",era="after",fall="stars",tone="hope")
LABELS = {"local.fall":"Year zero","local.legacy":"What remains","local.high":"Living magic",
          "local.survival":"Daily life","local.passage":"Trade","local.outlook":"Outlook"}

FALLS = {
    "stars": ("The Breaking of the Crown",
              "The ring of stone above the world broke apart. In one night its falling mountains buried the imperial capitals and cut the great roads into islands of pavement.",
              "Crater lakes fill the old provinces. The tips of the palace towers still rise through the ice.",
              "keep a second set of street names for the drowned avenues below the ice",
              "exchange pieces of the old road map, each drawn on a strip of roof copper",
              "wake the stone dragons sleeping under the craters. For one hour their wings hold the broken roads together"),
    "sea": ("The Ninth Tide",
            "The ocean crossed the continental divide. Three kingdoms vanished beneath the same sheet of water and the last royal fleet ran aground in a forest.",
            "The surviving towns occupy the upper floors of the old world. Each spring the water reaches another stair.",
            "measure the depth of the water in their kitchens against the carved names of former tenants",
            "mark safe channels with the bright metal plates that once numbered houses",
            "sing air into the great bells of the drowned cities. Salvagers can breathe beneath each bell until its last note fades"),
    "ash": ("The Long Noon",
            "The mountain chain split open from end to end. Ash blotted out three summers, and the granary cities emptied before the sun returned.",
            "A shovel rarely goes deeper than a handspan without touching a roof tile. The old capital is a plain of chimneys.",
            "plant seed in circles around the chimneys that still carry heat from below",
            "pack each shipment in a second skin of waxed cloth against the ash",
            "bind a phoenix ember beneath each greenhouse. The price of a warm winter is a summer spent feeding the fire with songs")
}
TONES = {
    "dark":("drape the portraits in black whenever a family secret comes to light","keep a candle burning in the shuttered west wing for a guest who never arrived"),
    "warm":("leave the bakery door open so travelers can sleep beside the oven","take turns cooking breakfast for the oldest households"),
    "epic":("carry a banner sewn from the coats of those who survived the great crossing","send a volunteer each year to attempt the journey nobody has finished"),
    "hope":("send apprentices to reopen a road between two settlements that have been apart for a generation",
            "keep a place at the council table for the next settlement to join"),
    "bleak":("take the hinges off abandoned homes because even a single iron pin buys a meal",
             "keep the names of their last seed stores out of the public ledger"),
    "wonder":("hold a midnight festival whenever a traveler brings a map of a place nobody remembers",
              "teach children to draw the world twice, once as it is and once as it might be")
}


def normalize(values):
    check(not set(values)-set(DEFAULTS),"unknown theme")
    choices = {**DEFAULTS,**values}
    for k,v in choices.items():
        check(v in CONTROLS[k][1],"unknown "+k)
    if choices["era"] != "after":
        choices["fall"] = "seeded"
    return choices


def fields(brief):
    choices = normalize(brief.get("themes",{}))
    html = "<h3>World themes</h3>"
    for key,(title,values) in CONTROLS.items():
        options = "".join(f'<option value="{k}" {"selected" if k==choices[key] else ""}>{v}</option>'
                          for k,v in values.items())
        html += f'<label class="{key}">{title}<select name="{key}">{options}</select></label>'
    return html


def generate(doc,brief,rows,fact,select):
    opts = normalize(brief.get("themes",{}))
    after = opts["era"]=="after"
    high = opts["fantasy"]=="high"
    sources = ["local.place.folk"]
    if after:
        cause = cause_for(opts,select)
        name,summary,legacy,living,trade,magic = FALLS[cause]
        origin = {"origin":"connections-v1"}
        if "fair.years" not in rows:
            rows["fair.years"] = record(doc,"fair.years","type.time_domain","Years after the fall","home",
                                         {"mode":"linear","present":40},origin)
        rows["local.fall"] = record(doc,"local.fall","type.event",name,"home",
            {"summary":summary,"cause":cause,"temporal_phase":"after"},origin,
            time_domain_id="fair.years",temporal_kind="interval",start_tick=0,end_tick=1)
        link(doc,"local.fall","affects","realm")
        if "local.incident" in rows:
            link(doc,"local.fall","precedes","local.incident")
            link(doc,"local.incident","derived_from","local.fall")
        fact("legacy","state",["local.fall"],subject="realm",property="aftermath",value=legacy)
        sources.append("local.legacy")
        fact("survival","practices",sources,community="folk",practice=living)
        fact("passage","practices",["local.legacy","local.exchange"],community="neighbor",practice=trade)
    if high:
        if not after:
            magic = ("raise a flight of moonlit stairs to the archipelago above the clouds. "
                     "Each dawn the lowest step becomes a pearl")
        fact("high","practices",sources,community="folk",practice=magic)
    elif opts["fantasy"] in ("low","everyday"):
        practice = ("save a single healing charm for the worst illness of the winter" if opts["fantasy"]=="low"
                    else "teach children to charm the laundry dry and call lost keys home")
        fact("high","practices",sources,community="folk",practice=practice)
    tone = genres.tone(dict(brief,themes=opts))
    if tone in TONES:
        practice = TONES[tone][select("outlook",range(2))]
        fact("outlook","practices",sources,community="folk",practice=practice)
    return dict(opts,fall=cause if after else None)


def render(doc):
    rows = {r["record_id"]:r for r in doc["record_snapshot"]}
    args = roles(doc)
    lines = {}
    for key in LABELS:
        if key not in rows:
            continue
        r = rows[key]
        if key=="local.fall":
            lines[key]=r["label"]+". "+payload(r)["summary"]
        elif r["kind"]=="assertion" and r["polarity"]=="positive":
            v=args[key]
            lines[key] = v["value"] if key=="local.legacy" else rows[v["community"]]["label"]+" "+v["practice"]+"."
    return lines


def panel(doc,brief):
    lines = render(doc)
    if not lines:
        return ""
    opts = brief["themes"]
    title = " · ".join(CONTROLS[k][1][v] for k,v in opts.items() if k!="fall" and v!=DEFAULTS[k])
    html = f'<h3>{escape(title)}</h3>'
    for key,text in lines.items():
        label = "Year 40 · Daily life" if key=="local.survival" else LABELS[key]
        html += f'<div class="response"><small>{label}</small><p>{escape(text)}</p></div>'
    return html


def cause_for(opts,select):
    return list(FALLS)[select("fall",FALLS)] if opts["fall"]=="seeded" else opts["fall"]


AFTERMATH = {
    "stars": {
        "name":"The Missing Mile",
        "event":"A span of the imperial highway rose out of a crater lake, carrying a caravan last seen on the night the sky broke. None of its passengers had aged.",
        "growers":"the travelers spent the missing years asleep in the ice",
        "traders":"the road itself still runs through a single hour of the old empire",
        "institution":"Office of Lost Roads",
        "purpose":"reunite returning travelers with their surviving families",
        "reforms":[
            ["An old address is enough to claim a bed for the winter.","carve the old street plan into the mill door","leave a spare quilt at every crossroads","carry copies of the old city register"],
            ["Every returning traveler may appoint a guide for one year.","train guides to read old boundary stones","walk the broken mile in pairs","offer a free seat to guides on their first journey"]]},
    "sea": {
        "name":"The Lower Market",
        "event":"At low water a market opened on the drowned palace roof. Its stalls held the royal seed reserve, still dry in their salt-glass jars.",
        "growers":"the last gardeners put the jars there before the flood",
        "traders":"a crew from the forest fleet delivered them only last winter",
        "institution":"Roof Garden Compact",
        "purpose":"plant the recovered seed above the next high-water line",
        "reforms":[
            ["Each roof must share half its crop with a lower street.","float flour down the stairwells in sealed tins","keep rope ladders beside the gardens","bring empty tins back at the next tide"],
            ["Every roof must keep a floating nursery ready.","turn worn sieves into nursery baskets","tie seedlings to rafts","trade old spars for the first fruit of the season"]]},
    "ash": {
        "name":"The Breathing Street",
        "event":"Warm air began rising from the chimneys of a buried district. A voice calling for water came up through one of them.",
        "growers":"a community still lives under the ash",
        "traders":"the chimneys repeat voices from the last day of the capital",
        "institution":"Order of the Open Flue",
        "purpose":"keep the buried streets connected to the surface",
        "reforms":[
            ["Each open chimney must receive water at dusk.","lower a cup of water before closing the mill","take turns listening at dusk","carry spare rope between districts"],
            ["A watch must record every sound before anyone answers.","stop the wheels for an hour at sunset","teach children the old names of the buried streets","circulate the watch records at every fair"]]}
}
