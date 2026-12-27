"""Build the original, bounded candidate catalog. No generation/simulation."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RELEASE = "starter.v1"

# No type implies a diet, culture, moral alignment, skill, political system, or plot.
types = {
    "world": "world", "realm": "realm", "location": "entity", "being": "entity",
    "deity": "entity", "community": "entity", "monument": "entity", "technique": "entity",
    "institution": "entity", "resource": "entity", "concept": "entity", "scope": "scope", "time_domain": "time_domain",
    "law": "law", "exception": "exception", "event": "event", "constraint": "constraint",
    "reservation": "reservation", "thread": "thread",
}

def role(key, mode="record", kind=None, min_count=1, max_count=1):
    return {"key": key, "mode": mode, "target_kind": kind, "min": min_count, "max": max_count}

predicates = {
    "topology": [role("realm",kind="realm"),role("description","scalar")],
    "located_in": [role("subject"),role("place")],
    "route": [role("origin"),role("destination"),role("condition","scalar",min_count=0)],
    "sustained_by": [role("consumer"),role("resource")],
    "depends_on_weather": [role("subject"),role("condition","scalar")],
    "practices": [role("community"),role("practice","scalar")],
    "treats_as": [role("actor"),role("target"),role("treatment","scalar")],
    "uses_technique": [role("actor"),role("technique")],
    "access_to": [role("actor"),role("technique"),role("condition","scalar")],
    "capability": [role("actor"),role("capacity","scalar")],
    "worships": [role("community"),role("subject")],
    "built_by": [role("structure"),role("builder")],
    "state": [role("subject"),role("property","scalar"),role("value","scalar")],
    "affected_by": [role("subject"),role("event",kind="event")],
    "exchanges_with": [role("actor"),role("partner"),role("resource"),role("condition","scalar",min_count=0)],
}

def r(name, binding, type_id=None):
    return {"name": name, "source": binding, **({"type": type_id} if type_id else {})}

def add(name, type_id, label, body=None):
    return {"op":"add_record","role":name,"type":type_id,"label":label,"body":body or {}}

def fact(predicate, **bindings):
    return {"op":"add_assertion","predicate":predicate,"polarity":"positive","bindings":bindings}

def pattern(id, family, intent, roles, effects, not_entails, guards=(), note=""):
    return {
        "id":id, "version":1, "family":family, "intents":[intent],
        "roles":roles,
        "guards":["authorized_scope","allowed_effects","protected_facts_preserved",*guards],
        "effects":effects, "does_not_entail":not_entails,
        "failure":{"optional":"skip_or_hold","required":"unresolved_with_findings"},
        "limits":{"max_effects":len(effects),"max_new_records":sum(e["op"] in ("add_record","add_assertion","add_claim") for e in effects)},
        "note":note,
    }

# '$name' is a typed placeholder; literal strings never become expressions.
P = [
    pattern("topology.impossible_interior","topology","realm_expansion",
        [r("realm","existing","type.realm"),r("shape","author_value")],
        [fact("topology",realm="$realm",description="$shape")],
        ["Euclidean dimensions","inhabitants","portal","creator"],["compatible_scoped_laws"],
        "Explicit premise may be opaque. No forced explanation."),
    pattern("topology.conditional_route","topology","realm_expansion",
        [r("origin","existing"),r("destination","existing"),r("condition","author_value")],
        [fact("route",origin="$origin",destination="$destination",condition="$condition")],
        ["reverse route","shared law","ordinary distance"]),
    pattern("ecology.local_dependence","subsistence","world_brief",
        [r("community","existing","type.community"),r("resource","existing","type.resource"),r("weather","author_value")],
        [fact("sustained_by",consumer="$community",resource="$resource"),
         fact("depends_on_weather",subject="$resource",condition="$weather")],
        ["universal hunger","necessary scarcity","civilizational collapse"],["applicability_known"]),
    pattern("society.shared_practice","culture","world_brief",
        [r("community","existing","type.community"),r("practice","author_value")],
        [fact("practices",community="$community",practice="$practice")],
        ["biological ancestry","every individual's practice","moral superiority"]),
    pattern("society.unequal_access","culture","society_expansion",
        [r("actor","existing"),r("target","existing"),r("treatment","author_value")],
        [fact("treats_as",actor="$actor",target="$target",treatment="$treatment")],
        ["inherent inferiority","universal hostility","inevitable war"]),
    pattern("magic.restricted_technique","magic_technology","world_brief",
        [r("actor","existing"),r("technique","existing","type.technique"),r("condition","author_value")],
        [fact("access_to",actor="$actor",technique="$technique",condition="$condition")],
        ["species-wide skill","magic equals religion","industrial revolution"]),
    pattern("power.indifferent_colossus","magic_technology","world_brief",
        [r("being","new","type.being"),r("name","author_value"),r("capacity","author_value")],
        [add("being","type.being","$name"),fact("capability",actor="$being",capacity="$capacity"),
         fact("state",subject="$being",property="interest_in_local_affairs",value="indifferent")],
        ["action taken","inevitable catastrophe","vulnerability","divinity"]),
    pattern("divinity.attributed_creator","divinity","history_expansion",
        [r("structure","existing","type.monument"),r("candidate","existing"),r("attribution","author_value")],
        [{"op":"add_claim","predicate":"built_by","polarity":"positive",
         "bindings":{"structure":"$structure","builder":"$candidate"},"attribution":"$attribution"}],
        ["actual creator","actual deity","resolution of reserved origin"]),
    pattern("divinity.explicit_absence_policy","divinity","world_brief",
        [r("constraint","new","type.constraint")],
        [add("constraint","type.constraint","No objective gods in this scope",
             {"policy":"forbid_type","target_type":"type.deity"})],
        ["absence of religion","absence of magic","absence of attributed beliefs"],
        ["explicit_author_policy_authorization"],"Scope is author-selected; policy is not automatically a negative proposition."),
    pattern("history.ruin_unknown_origin","history","history_expansion",
        [r("ruin","new","type.monument"),r("name","author_value"),r("reservation","new","type.reservation")],
        [add("ruin","type.monument","$name"),fact("state",subject="$ruin",property="condition",value="ruined"),
         add("reservation","type.reservation","Origin deliberately unsettled",{"predicate":"built_by","status":"open"}),
         {"op":"add_link","from":"$reservation","link_kind":"targets","to":"$ruin"}],
        ["extinct builders","advanced technology","past apocalypse"],["reservation_authorized"]),
    pattern("history.catastrophe_state","history","history_expansion",
        [r("event","new","type.event"),r("name","author_value"),r("phase","author_value"),r("subject","existing")],
        [add("event","type.event","$name",{"temporal_phase":"$phase"}),
         fact("affected_by",subject="$subject",event="$event")],
        ["global extinction","recovery","heroic resolution"],["catastrophe_phase_and_effect_authorized"],
        "Author provides before/during/after-relative premise; timing and effects need specific validation."),
    pattern("narrative.quiet_observation","narrative","narrative_view",
        [r("subject","existing")],
        [{"op":"select_view","record":"$subject","mode":"reference","device":"quiet_observation"}],
        ["new crisis","new historical event","plot convergence"],["disclosure_permitted"]),
    pattern("control.hold_open","control","world_brief",[],
        [{"op":"hold","reason":"Leave unrequested dimensions open"}],
        ["missing required output is satisfied"],note="Only optional/deferred or already satisfied slots may return successful hold."),
]

def dumps(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"))

def quote(value):
    return "NULL" if value is None else str(value) if isinstance(value,int) else "'" + value.replace("'","''") + "'"

def sql_insert(table, cols, values):
    return f"INSERT INTO {table}({','.join(cols)}) VALUES ({','.join(map(quote,values))});"

def build():
    catalog={"release_id":RELEASE,"status":"candidate; not executable generator","types":types,"predicates":predicates,"patterns":P}
    (HERE/"starter_catalog.json").write_text(json.dumps(catalog,indent=2,ensure_ascii=False)+"\n")
    sql=["-- Generated from catalog/build_seed.py; no world data or simulations.",
         "PRAGMA foreign_keys=ON;","PRAGMA recursive_triggers=ON;","BEGIN IMMEDIATE;",
         sql_insert("catalog_release",["release_id","label"],[RELEASE,"Original Phase 38 starter candidate"])]
    def definition(id, kind, body):
        sql.append(sql_insert("definition",["release_id","definition_id","version","kind","body_json"],[RELEASE,id,1,kind,dumps(body)]))
    for name, kind in types.items():
        definition("type."+name, "type", {"record_kind":kind})
    for name, roles in predicates.items():
        definition(name,"predicate",{"roles":roles,"scope":"explicit","truth":"open_world",
            "semantic_validation":"application_required","cardinality_across_facts":"not_inferred"})
        for spec in roles:
            sql.append(sql_insert("predicate_role",["release_id","predicate_id","role_key","value_mode","target_kind","min_count","max_count"],
                [RELEASE,name,spec["key"],spec["mode"],spec["target_kind"],spec["min"],spec["max"]]))
    for p in P:
        definition(p["id"],"pattern",p)
    definition("quiet_observation","device",{"category":"presentation","canon_writes":False})
    sql.extend([f"UPDATE catalog_release SET sealed=1 WHERE release_id={quote(RELEASE)};","COMMIT;"])
    (HERE.parent/"schema"/"002_starter_catalog.sql").write_text("\n".join(sql)+"\n")

if __name__ == "__main__":
    build()
