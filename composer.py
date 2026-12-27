"""Bounded starter.v1 interpreter. No dynamic code or external services."""
from copy import deepcopy
from hashlib import sha256
import json


from repository import encode, identifier, RELEASE, resource
from semantics import check, validate

CAT = json.loads((resource("catalog") / "starter_catalog.json").read_text())
PATTERNS = {p["id"]: p for p in CAT["patterns"]}
SAMPLER = "counter-v1"
OPS = {"add_record","add_assertion","add_claim","add_link","select_view","hold"}
BASE = {"authorized_scope","allowed_effects","protected_facts_preserved","compatible_scoped_laws"}
GUARDS = {"applicability_known","explicit_author_policy_authorization","reservation_authorized",
          "catastrophe_phase_and_effect_authorized","disclosure_permitted"}


def record(doc, key, definition, label, scope=None, body=None, origin=None, **time):
    row = dict(record_id=key, kind=CAT["types"][definition.removeprefix("type.")],
               definition_id=definition, definition_kind="type", label=identifier(label),
               polarity=None, scope_id=scope, time_domain_id=None, temporal_kind="unspecified",
               start_tick=None, end_tick=None, body_json=encode(body or {}),
               provenance_json=encode(origin or {"origin":"manual"}))
    row.update(time)
    doc["record_snapshot"].append(row)
    return row


def link(doc, a, relation, b):
    doc["record_link"].append(dict(from_record_id=a, link_kind=relation, to_record_id=b))


def draw(seed, slot, stage, weights):
    pool = sorted(weights.items())
    check(all(type(w) is int and 0 <= w <= 10**6 for _, w in pool), "invalid weight")
    total = sum(weights.values())
    check(total, "empty pool")
    for count in range(32):
        n = int.from_bytes(sha256(encode([SAMPLER,seed,slot,stage,count]).encode()).digest(),"big")
        if n < 2**256 - (2**256 % total):
            roll = n % total
            for key, w in pool:
                if roll < w:
                    return key
                roll -= w
    raise ValueError("draw budget exhausted")


def apply(doc, pattern, task, scope, grants, allowed, seed):
    name = task["slot"]
    inputs = task.get("values", {})
    rows = {r["record_id"]:r for r in doc["record_snapshot"]}
    check(scope in rows and rows[scope]["kind"] == "scope", "scope required")
    for guard in pattern["guards"]:
        check(guard in BASE or (guard in GUARDS and guard in grants), guard)
    check(len(pattern["effects"]) <= min(8, pattern["limits"]["max_effects"]), "effect limit")
    origin = dict(origin="starter", slot=name, seed=seed, pattern=pattern["id"])
    prefix = "gen." + identifier(name) + "."
    bindings = {}
    for role in pattern["roles"]:
        key, source = role["name"], role["source"]
        if source == "new":
            bindings[key] = prefix + key
            continue
        check(key in inputs, "missing " + key)
        value = inputs[key]
        if source == "existing":
            check(isinstance(value,str) and value in rows, "missing reference " + key)
            target = rows[value]
            check(target["scope_id"] == scope, "outside scope")
            check(target["definition_id"] == role.get("type",target["definition_id"]), "wrong type " + key)
        else:
            check(source == "author_value" and (type(value) in (bool,int) or
                  (isinstance(value,str) and value.strip())), "invalid " + key)
        bindings[key] = value

    def resolve(v):
        if isinstance(v,str) and v.startswith("$"):
            check(v[1:] in bindings, "unbound placeholder")
            return bindings[v[1:]]
        return v

    view = None
    for i, effect in enumerate(pattern["effects"]):
        op = effect["op"]
        check(op in OPS and op in allowed, "effect denied: " + op)
        if op == "hold":
            check(task.get("optional"), "required slot cannot hold")
        elif op == "select_view":
            view = resolve(effect["record"])
        elif op == "add_link":
            check(effect["link_kind"] == "targets", "unsupported link")
            link(doc,resolve(effect["from"]),"targets",resolve(effect["to"]))
        elif op == "add_record":
            body = {k:resolve(v) for k,v in effect["body"].items()}
            time = {}
            if effect["type"] == "type.event":
                time = dict(temporal_kind="interval", time_domain_id=inputs.get("domain"),
                            start_tick=inputs.get("start"), end_tick=inputs.get("end"))
                check(time["time_domain_id"] in rows and rows[time["time_domain_id"]]["scope_id"] == scope and type(time["start_tick"]) is int
                      and type(time["end_tick"]) is int and time["start_tick"] < time["end_tick"],
                      "invalid event interval")
            record(doc,bindings[effect["role"]],effect["type"],resolve(effect["label"]),scope,body,origin,**time)
        else:
            pred = effect["predicate"]
            fact_id = prefix + str(i)
            body = {"attribution":resolve(effect["attribution"])} if op == "add_claim" else {}
            row = record(doc,fact_id,"type.concept",pred,scope,body,origin)
            row.update(kind=op[4:],definition_kind="predicate",definition_id=pred,polarity=effect["polarity"])
            for spec in CAT["predicates"][pred]:
                key = spec["key"]
                if key not in effect["bindings"]:
                    check(not spec["min"],"missing predicate role")
                    continue
                value = resolve(effect["bindings"][key])
                ref = spec["mode"] == "record"
                doc["fact_role"].append(dict(fact_id=fact_id,predicate_id=pred,role_key=key,
                    ordinal=0,target_record_id=value if ref else None,scalar_json=None if ref else encode(value)))
    return view


def compose(base, scope, tasks, seed, grants=(), allowed=OPS):
    check(base["release"] == RELEASE == CAT["release_id"], "wrong catalog")
    check(0 < len(tasks) <= 24 and len({t["slot"] for t in tasks}) == len(tasks), "invalid slots")
    doc = deepcopy(base)
    trace, views = [], []
    for task in tasks:
        slot = identifier(task["slot"])
        stream = str(task.get("seed",seed))
        entry = dict(slot=slot, seed=stream, eligible={}, skipped={})
        trace.append(entry)
        candidates = {}
        families = {}
        for key, pattern in sorted(PATTERNS.items()):
            if task["intent"] not in pattern["intents"] or key not in task.get("patterns",PATTERNS):
                continue
            family = pattern["family"]
            fw = task.get("families",{}).get(family,1)
            pw = task.get("weights",{}).get(key,1)
            check(all(type(w) is int and 0 <= w <= 10**6 for w in (fw,pw)), "invalid weight")
            try:
                check(fw and pw,"disabled")
                trial = deepcopy(doc)
                view = apply(trial,pattern,task,scope,grants,allowed,stream)
                validate(trial,base)
            except ValueError as exc:
                entry["skipped"][key] = str(exc)
                continue
            families[family] = fw
            candidates[key] = (trial,view)
            entry["eligible"][key] = [family,fw,pw]
        if not candidates:
            if task.get("optional"):
                entry["selected"] = "hold"
                continue
            return dict(outcome="unresolved", trace=trace, snapshot=None, views=[])
        family = draw(stream,slot,"family",families)
        weights = {k:w for k,(f,_,w) in entry["eligible"].items() if f == family}
        chosen = draw(stream,slot,"pattern",weights)
        entry["selected"] = chosen
        doc, view = candidates[chosen]
        if view:
            views.append(view)
    return dict(outcome="ready" if doc != base else "no_op", snapshot=doc, trace=trace, views=views)
