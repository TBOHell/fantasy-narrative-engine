"""Original example briefs and author-facing projection for the local studio."""
import json
import themes
import direction
from connections import enrich, closure
from copy import deepcopy
from composer import record, compose, draw, SAMPLER, PATTERNS
from repository import RELEASE, identifier
from semantics import check, validate, roles, payload

OPTIONS = {
    "shape": ["the river flows uphill to the sea", "the sky lies below the orchard roots",
              "the inside of each hill is wider than the valley", "two afternoons share a single dusk"],
    "practice": ["press the first leaves of spring into the town ledger",
                 "leave a little blue glass in each newly built windowsill",
                 "gather at low tide to tune the bronze bells along the shore",
                 "mark the last frost by lending a neighbour a favourite book"],
    "weather": ["a week of salt fog", "the first dry thunder of spring",
                "an unbroken night of rain", "sunlight through falling snow"],
    "ruin": ["The Stair of Reeds", "The Porcelain Weir", "The Nine Empty Wells", "The Bell Orchard"],
    "maker": ["the Keeper of Shells", "the Nameless Masons", "the Ash Librarian", "the Lantern Court"],
    "gift": ["fold a sea into a cup", "turn an island over in its sleep",
             "lift the winter stars out of the sky", "remember a mountain back into existence"],
    "craft": ["while the tide is turning", "on the longest morning of winter",
              "in the shadow of an open door", "when a witness offers a memory"],
}
MODES = {"woven":["shape","weather","practice","ruin","maker","gift","craft"],"quiet":["practice","weather"], "mythic":["shape","practice","ruin","maker","gift","craft"],
         "mystery":["shape","practice","ruin","maker"]}
GRANTS = ["reservation_authorized","applicability_known","disclosure_permitted"]


def create_brief(seed, mode, title, people, godless=False, controls=None, **preferences):
    check(mode in MODES, "unknown brief")
    for s in (seed,title,people):
        check(len(identifier(s)) <= 80, "use 1–80 characters")
    settings = direction.normalize(controls,OPTIONS)
    # Continue the land past the frame unless the author asked for islands.
    if "formation" not in (controls or {}):
        islands=settings.get("layout")=="islands" or settings.get("landscape")=="isles"
        settings["formation"]="auto" if islands else "mainland"
    slots = list(MODES[mode])
    if preferences.get("fantasy") in ("low","grounded","everyday"):
        slots = [k for k in slots if k not in ("shape","gift","craft")]
        if "weather" not in slots:
            slots.append("weather")
    if preferences.get("fantasy")=="grounded":
        settings["price"]="open"
    return dict(moods=True,ways=True,regions=True,lore=True,plain=True,sagas=True,motifs=True,wilds=True,echoes=True,events=True,meetings=True,sidestories=True,habitats=True,districts=True,topography=True,environments=True,atlas=True,direction=settings,seed=seed,mode=mode,title=title,people=people,godless=bool(godless),
                themes=themes.normalize(preferences),connections=1,chronicle=mode=="woven",turns={k:0 for k in slots},locked=[k for k in slots if k in settings.get("picks",{})])


def slots_for(brief):
    return [key for key in dict.fromkeys(MODES[brief["mode"]]+list(OPTIONS)) if key in brief["turns"]]


def choice(brief, key):
    if key in brief.get("locked",[]) and key in brief.get("direction",{}).get("picks",{}):
        return brief["direction"]["picks"][key]
    values = OPTIONS[key]
    initial = int(draw(brief["seed"],key,"detail",{str(i):1 for i in range(len(values))}))
    return values[(initial + brief["turns"][key]) % len(values)]


def build(base, brief):
    doc = deepcopy(base)
    check(not doc["record_snapshot"], "expected empty foundation")
    record(doc,"home","type.scope","Local scope")
    for key, kind, label in [("realm","realm",brief["title"]),("folk","community",brief["people"])]:
        record(doc,key,"type."+kind,label,"home")
    values = {k:choice(brief,k) for k in brief["turns"]}
    if "maker" in values:
        record(doc,"candidate","type.concept",values["maker"],"home",{"referent_status":"claimed"})
    if "craft" in values:
        record(doc,"art","type.technique","glasswalking","home")
    if "weather" in values:
        record(doc,"crop","type.resource","silver barley","home")
    tasks = []
    def task(slot, pattern, **inputs):
        tasks.append(dict(slot=slot,patterns=[pattern],intent=PATTERNS[pattern]["intents"][0],
                          values=inputs,seed=brief["seed"]+"/"+str(brief["turns"].get(slot,0))))
    grants = list(GRANTS)
    if brief["godless"]:
        task("policy","divinity.explicit_absence_policy")
        grants.append("explicit_author_policy_authorization")
    if "shape" in values:
        task("shape","topology.impossible_interior", realm="realm",shape=values["shape"])
    task("practice","society.shared_practice",community="folk",practice=values["practice"])
    if "weather" in values:
        task("weather","ecology.local_dependence",community="folk",resource="crop",weather=values["weather"])
    if "ruin" in values:
        task("ruin","history.ruin_unknown_origin",name=values["ruin"])
        task("maker","divinity.attributed_creator",structure="gen.ruin.ruin",candidate="candidate",
             attribution="The ferry keepers")
    if "gift" in values:
        task("gift","power.indifferent_colossus",name="The Long Sleeper" if brief.get("plain") else "Orr of the Long Sleep",capacity=values["gift"])
        task("craft","magic.restricted_technique",actor="folk",technique="art",condition=values["craft"])
    task("view","narrative.quiet_observation",subject="realm")
    result = compose(doc,"home",tasks,brief["seed"],grants)
    check(result["outcome"] == "ready",str(result["trace"][-1]))
    graph = enrich(result["snapshot"],brief,OPTIONS["practice"]) if brief.get("connections") else None
    validate(result["snapshot"])
    return result["snapshot"], dict(graph=graph,source="studio",sampler=SAMPLER,brief=brief,
                                    choices=result["trace"],views=result["views"])


def reroll(doc, trace, slot):
    brief = deepcopy(trace["brief"])
    check(slot not in brief["locked"],"detail locked")
    if slot=="terrain" and brief.get("topography"):
        brief["relief"]=brief.get("relief",0)+1
    elif slot in ("history","charter") and brief.get("chronicle"):
        brief[slot] = brief.get(slot,0) + 1
    elif slot == "market" and brief.get("connections"):
        brief["market"] = brief.get("market",0) + 1
    else:
        check(slot in brief["turns"],"unknown detail")
        brief["turns"][slot] += 1
    blank = dict(doc,record_snapshot=[],fact_role=[],record_link=[])
    generated, new_trace = build(blank,brief)
    edited = deepcopy(doc)
    def owned(row):
        if slot=="terrain":
            return row["record_id"]=="atlas.terrain"
        if row["kind"] in ("reservation", "constraint"):
            return False
        return (json.loads(row["provenance_json"]).get("slot") == slot or
                (slot == "maker" and row["record_id"] == "candidate"))
    replacements = {r["record_id"]:r for r in generated["record_snapshot"] if owned(r)}
    check(set(replacements) == {r["record_id"] for r in doc["record_snapshot"] if owned(r)},
          "slot no longer matches its template")
    affected = closure(doc,replacements)
    if brief.get("connections"):
        original,_ = build(blank, trace["brief"])
        for field,key in (("record_snapshot","record_id"),("fact_role","fact_id")):
            def selected(snapshot):
                return sorted(json.dumps(r,sort_keys=True) for r in snapshot[field] if r[key] in affected)
            check(selected(original) == selected(doc),"manual change in affected records")

    check(affected == closure(generated,replacements),"dependency graph changed")
    for r in generated["record_snapshot"]:
        if r["record_id"] in affected and r["record_id"] not in replacements:
            check(json.loads(r["provenance_json"]).get("origin") == "connections-v1",
                  "dependent record requires manual review")
            replacements[r["record_id"]] = r
    check(set(replacements) == affected,"unknown dependent")
    def links(snapshot):
        return sorted((e["from_record_id"],e["link_kind"],e["to_record_id"])
                      for e in snapshot["record_link"] if e["from_record_id"] in affected)
    check(links(doc) == links(generated),"dependent links changed")
    edited["record_snapshot"] = [replacements.get(r["record_id"],r) for r in edited["record_snapshot"]]
    edited["fact_role"] = ([r for r in edited["fact_role"] if r["fact_id"] not in replacements] +
                           [r for r in generated["fact_role"] if r["fact_id"] in replacements])
    from atlas import reconcile
    reconcile(doc,trace,edited,new_trace)
    validate(edited,doc)
    return edited, new_trace


def project(doc):
    """Render only stored facts and distinctly attributed accounts."""
    rows = {r["record_id"]:r for r in doc["record_snapshot"]}
    args = roles(doc)
    def label(key):
        return rows[key]["label"]
    text = {}
    facts = [(r["definition_id"],args[k]) for k,r in rows.items()
             if r["kind"] == "assertion" and r["polarity"] == "positive"]
    for key,r in rows.items():
        if r["kind"] not in ("assertion","claim") or r["polarity"] != "positive":
            continue
        if key.startswith("local."):
            continue
        v = args[key]
        p = r["definition_id"]
        if r["kind"] == "claim" and p != "built_by":
            continue
        if p == "topology":
            text["shape"] = f'In {label(v["realm"])}, {v["description"]}.'
        elif p == "practices":
            text["practice"] = f'{label(v["community"])} {v["practice"]}.'
        elif p == "depends_on_weather":
            consumers = [x["consumer"] for pred,x in facts if pred == "sustained_by" and x["resource"] == v["subject"]]
            if consumers:
                text["weather"] = f'{label(consumers[0])} rely on {label(v["subject"])}, which needs {v["condition"]}.'
        elif p == "state" and v["property"] == "condition" and v["value"] == "ruined":
            text["ruin"] = f'{label(v["subject"])} stands in ruins. Its origin remains open.'
        elif p == "built_by" and r["kind"] == "claim":
            text["maker"] = f'{payload(r)["attribution"]} credit {label(v["builder"])} with its construction.'
        elif p == "capability":
            indifferent = ("state",dict(subject=v["actor"],property="interest_in_local_affairs",value="indifferent")) in facts
            suffix = ", but takes no interest in local affairs" if indifferent else ""
            text["gift"] = f'{label(v["actor"])} can {v["capacity"]}{suffix}.'
        elif p == "access_to":
            text["craft"] = f'{label(v["actor"])} have access to {label(v["technique"])} {v["condition"]}.'
    return text
