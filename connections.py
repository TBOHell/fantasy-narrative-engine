"""Additional local facts with explicit, inspectable dependencies."""
import chronicle
import atlas
import naming
import themes
import direction
from collections import defaultdict
import json

from composer import CAT, draw, link, record
from repository import encode, resource
from semantics import check, roles

RESPONSES = json.loads((resource("catalog") / "responses.json").read_text(encoding="utf8"))
CRAFTS = json.loads((resource("catalog") / "crafts.json").read_text(encoding="utf8"))
TRADE = ("local.route","local.exchange","local.journey","local.use","local.fair","local.sample")
NEIGHBORS = [
    ("The eel fishers","Rush Landing","waxed cord","mend nets"),
    ("The kiln workers","Redbank","clay seals","mark their jars"),
    ("The orchard keepers","Pear Steps","dried pears","pack the last fruit"),
    ("The sailmakers","Needle Quay","linen scraps","cut their sails"),
    ("The reed cutters","Green Narrows","woven mats","bind the rushes"),
    ("The ink makers","Oak Ford","gall ink","fill their ink pots"),
]
# The route reflects a local premise. Its availability is not universal.
PASSAGES = {
    "the river flows uphill to the sea":("when the uphill current slackens","in boats with a second bow"),
    "the sky lies below the orchard roots":("when the roots cast shadows on the sky below","along the orchard bridges"),
    "the inside of each hill is wider than the valley":("when the inner mileposts have been checked","through the long interior road"),
    "two afternoons share a single dusk":("during the second afternoon","by the later ferry"),
    "a week of salt fog":("once the seventh morning of salt fog clears","along the white tide line"),
    "the first dry thunder of spring":("after the first dry thunder of spring","along the spring drove road"),
    "an unbroken night of rain":("on the morning after an unbroken night of rain","by the rain channels"),
    "sunlight through falling snow":("while sunlight shines through falling snow","on bright wooden sledges"),
}


def closure(doc, roots):
    """Follow only explicit generation dependencies, never belief or proximity."""
    reverse = defaultdict(set)
    for edge in doc["record_link"]:
        if edge["link_kind"] == "derived_from":
            reverse[edge["to_record_id"]].add(edge["from_record_id"])
    found, todo = set(roots), list(roots)
    while todo:
        for child in reverse[todo.pop()] - found:
            found.add(child)
            todo.append(child)
    return found


def enrich(doc, brief, customs):
    args = roles(doc)
    rows = {r["record_id"]:r for r in doc["record_snapshot"]}
    premises = {}
    for key, row in rows.items():
        if row["kind"] == "assertion" and row["polarity"] == "positive":
            premises[row["definition_id"],json.loads(row["provenance_json"]).get("slot")] = key
    seed = brief["seed"]
    def select(key, choices):
        return int(draw(seed,key,"connections-v1",{str(i):1 for i in range(len(choices))}))

    def fact(key, pred, sources=(), **bindings):
        key = "local."+key
        check(all(x in rows and rows[x]["kind"] != "claim" and rows[x]["scope_id"] == "home"
                  for x in sources),"invalid local source")
        row = record(doc,key,"type.concept",pred,"home",origin=dict(origin="connections-v1"))
        row.update(kind="assertion",definition_kind="predicate",definition_id=pred,polarity="positive")
        rows[key] = row
        for role in CAT["predicates"][pred]:
            name = role["key"]
            if name not in bindings:
                check(not role["min"],"missing role "+name)
                continue
            value = bindings[name]
            ref = role["mode"] == "record"
            doc["fact_role"].append(dict(fact_id=key,predicate_id=pred,role_key=name,ordinal=0,
                target_record_id=value if ref else None,scalar_json=None if ref else encode(value)))
        for parent in sources:
            link(doc,key,"derived_from",parent)
        return key

    def anchor(subject, place="realm"):
        return fact("place."+subject,"located_in",subject=subject,place=place)

    village = anchor("folk")
    for subject in ("crop","gen.ruin.ruin","gen.gift.being"):
        if subject in rows:
            anchor(subject)
    details = {}
    fields = {"shape":("topology","description"),"practice":("practices","practice"),
              "weather":("depends_on_weather","condition"),"craft":("access_to","condition"),
              "gift":("capability","capacity"),"ruin":("state","subject")}
    for slot,(pred,field) in fields.items():
        if (pred,slot) not in premises:
            continue
        parent = premises[pred,slot]
        value = args[parent][field]
        sources = [parent,village]
        if slot == "ruin":
            sources.extend([value,"local.place."+value])
            value = rows[value]["label"]
        if slot == "weather":
            sources.append(premises["sustained_by",slot])
        if slot == "gift":
            sources.extend([premises["state",slot],"local.place.gen.gift.being"])
        options = RESPONSES[value]
        pick = select(slot+":"+value,options)
        fact("response."+slot,"practices",sources,community="folk",practice=options[pick])
        details[slot] = dict(premise=parent,value=value,choice=pick)

    index = (select("neighbor",NEIGHBORS) + brief.get("market",0)) % len(NEIGHBORS)
    people,place,item,work = NEIGHBORS[index]
    if brief.get("plain"):
        place = naming.MARKETS[people]
    for key,kind,label in [("neighbor","community",people),("landing","location",place),
                           ("goods","resource",item)]:
        rows[key] = record(doc,key,"type."+kind,label,"home",origin={"origin":"connections-v1","slot":"market"})
    landing = anchor("landing")
    neighbor = anchor("neighbor","landing")
    anchor("goods","landing")
    driver = details.get("shape") or details["weather"]
    when,how = PASSAGES[driver["value"]]
    sources = [driver["premise"],landing,village,"landing"]

    route = fact("route","route",sources,
                 origin="realm",destination="landing",condition=when)
    trade = fact("exchange","exchanges_with",[route,neighbor,"goods","neighbor"],actor="folk",partner="neighbor",
                 resource="goods",condition=when)
    fact("journey","practices",[trade],community="neighbor",
         practice=f"travel {how} to deliver {item} before they {work}")
    use = CRAFTS[item][customs.index(details["practice"]["value"])]
    fact("use","practices",[trade,details["practice"]["premise"]],community="folk",practice=use)
    if "shape" in details and "weather" in details:
        weather = details["weather"]
        season = PASSAGES[weather["value"]][0]
        fair = fact("fair","practices",[route,weather["premise"],premises["sustained_by","weather"],"landing"],
                    community="folk",practice=f"set out for the seed fair at {place} on the first passage available {season}")
        fact("sample","practices",[fair,trade],community="neighbor",
             practice=f"reserve a place beside the {item} stall for growers to compare silver barley seed")
    graph = dict(version=1,details=details,neighbor=index)
    if brief.get("chronicle") and "local.fair" not in rows:
        fair = fact("fair","practices",[route,"landing"],community="folk",practice=f"hold the seed fair at {place} {when}")
        fact("sample","practices",[fair,trade],community="neighbor",practice=f"set out silver barley samples beside the {item} stall")
    if brief.get("chronicle") and "local.fair" in rows:
        graph["chronicle"] = chronicle.generate(doc,brief,rows,fact,anchor,select)
    if brief.get("themes"):
        graph["themes"] = themes.generate(doc,brief,rows,fact,select)
    direction.generate(doc,brief,fact,record)
    if brief.get("atlas"):
        graph["atlas"] = atlas.generate(doc,brief,rows,fact,anchor)
    return graph


def connections(doc):
    rows = {r["record_id"]:r for r in doc["record_snapshot"]}
    bindings = roles(doc)
    def label(key):
        return rows[key]["label"]
    result = {}
    for key in sorted(rows):
        if not key.startswith("local.") or rows[key]["kind"] != "assertion" or rows[key]["polarity"] != "positive":
            continue
        v = bindings[key]
        if key.startswith("local.response.") or key in TRADE[2:]:
            result[key] = naming.tidy(f'{label(v["community"])} {v["practice"]}.')
        elif key == "local.route":
            result[key] = naming.tidy(f'The way from {label(v["origin"])} to {label(v["destination"])} opens {v["condition"]}.')
        elif key == "local.exchange":
            result[key] = f'{label(v["actor"])} trade with {label(v["partner"]).lower()} for {label(v["resource"])}.'
    result.update(chronicle.render(doc))
    return result


def impact(doc):
    """Return the actual consequence paths of each editable group."""
    roots = defaultdict(set)
    edges = defaultdict(set)
    for row in doc["record_snapshot"]:
        slot = json.loads(row["provenance_json"]).get("slot")
        if slot and row["kind"] not in ("constraint","reservation"):
            roots[slot].add(row["record_id"])
    for edge in doc["record_link"]:
        if edge["link_kind"] == "derived_from":
            edges[edge["to_record_id"]].add(edge["from_record_id"])
    result = {}
    for slot,keys in roots.items():
        levels = []
        seen = set(keys)
        while keys:
            keys = set().union(*(edges[key] for key in keys)) - seen
            if keys:
                levels.append(sorted(keys))
                seen.update(keys)
        result[slot] = levels
    return result
