"""Finite semantic rules for starter.v1. SQL checks structural integrity."""
import json
from collections import defaultdict
from graphlib import TopologicalSorter, CycleError
from itertools import combinations


def check(ok, message):
    if not ok:
        raise ValueError(message)


def payload(row):
    return json.loads(row["body_json"])


def roles(doc):
    out = defaultdict(dict)
    for r in doc["fact_role"]:
        out[r["fact_id"]][r["role_key"]] = (r["target_record_id"] if
            r["target_record_id"] is not None else json.loads(r["scalar_json"]))
    return out


def interval(row):
    a, b = row["start_tick"], row["end_tick"]
    return a, a + 1 if row["temporal_kind"] == "point" else b


def overlaps(a, b):
    if "timeless" in (a["temporal_kind"], b["temporal_kind"]):
        return True
    if a["time_domain_id"] != b["time_domain_id"]:
        return False
    if "relative" in (a["temporal_kind"], b["temporal_kind"]):
        return False
    x, y = interval(a)
    u, v = interval(b)
    return not ((y is not None and u is not None and y <= u) or
                (v is not None and x is not None and v <= x))


def preserve(before, after):
    def attached(doc, key):
        return ([r for r in doc["record_snapshot"] if r["record_id"] == key],
                [r for r in doc["fact_role"] if r["fact_id"] == key],
                [r for r in doc["record_link"] if key in (r["from_record_id"], r["to_record_id"])])
    for r in before["record_snapshot"]:
        if r["kind"] not in ("constraint", "reservation"):
            continue
        key = r["record_id"]
        check(attached(before, key) == attached(after, key), f"protected policy: {key}")
        if payload(r).get("policy") == "lock":
            for link in before["record_link"]:
                if link["from_record_id"] == key and link["link_kind"] == "targets":
                    target = link["to_record_id"]
                    check(attached(before, target) == attached(after, target), f"locked: {target}")


def validate(doc, before=None):
    rows = {r["record_id"]: r for r in doc["record_snapshot"]}
    check(len(rows) == len(doc["record_snapshot"]), "duplicate record")
    if before:
        preserve(before, doc)
    edges = defaultdict(set)
    parents, order, derivations = defaultdict(set), defaultdict(set), defaultdict(set)
    for link in doc["record_link"]:
        a, kind, b = (link[k] for k in ("from_record_id", "link_kind", "to_record_id"))
        check(a in rows and b in rows, "missing link endpoint")
        edges[a, kind].add(b)
        if kind == "derived_from":
            derivations[a].add(b)
            if json.loads(rows[a]["provenance_json"]).get("origin") == "connections-v1":
                check(rows[a]["scope_id"] == rows[b]["scope_id"],"cross-scope derivation")
                check(rows[b]["kind"] != "claim","attribution cannot establish a local fact")
        if kind == "scope_parent":
            parents[a].add(b)
        if kind == "precedes":
            order[a].add(b)
            check(rows[a]["time_domain_id"] and rows[a]["time_domain_id"] == rows[b]["time_domain_id"],
                  "incomparable precedence")
            end, start = interval(rows[a])[1], interval(rows[b])[0]
            if end is not None and start is not None:
                check(end <= start, "reversed chronology")
        if kind == "overrides":
            check(rows[a]["kind"] == "exception" and rows[b]["kind"] == "law", "invalid override")
    ancestry = {}
    try:
        for key in TopologicalSorter(parents).static_order():
            ancestry[key] = {key}.union(*(ancestry[p] for p in parents[key]))
        list(TopologicalSorter(order).static_order())
        list(TopologicalSorter(derivations).static_order())
    except CycleError as error:
        raise ValueError("cyclic scope, time or derivation") from error

    def applies(rule, scope):
        return rule["scope_id"] in ancestry.get(scope, {scope})

    bindings = roles(doc)
    assertions, rules, laws, exceptions = [], [], [], []
    for key, r in rows.items():
        body, kind, scope = payload(r), r["kind"], r["scope_id"]
        check(isinstance(body, dict), f"object required: {key}")
        if scope is not None:
            check(scope in rows and rows[scope]["kind"] == "scope", "unknown scope")
        if kind in ("law","exception","constraint","reservation"):
            check(scope, "policy requires scope")
            check(r["temporal_kind"] in ("unspecified","timeless"), "timed policies unsupported")
        if r["time_domain_id"] is not None:
            domain = rows.get(r["time_domain_id"])
            check(domain and domain["kind"] == "time_domain", "unknown time domain")
            expected = "relative" if r["temporal_kind"] == "relative" else "linear"
            check(payload(domain).get("mode") == expected, "incompatible time domain")
        if kind == "time_domain":
            check(body.get("mode") in ("relative", "linear"), "unknown time mode")
            check("present" not in body or type(body["present"]) is int, "invalid present")
        if kind == "event" and "temporal_phase" in body:
            check(r["temporal_kind"] == "interval", "event needs linear interval")
            now = payload(domain).get("present")
            check(type(now) is int, "present required")
            a, b = interval(r)
            phase = "before" if a is not None and now < a else "after" if b is not None and now >= b else "during"
            check(body["temporal_phase"] == phase, "phase contradicts timing")
        if kind == "assertion":
            assertions.append(r)
        elif kind == "claim":
            source = body.get("attribution")
            check((isinstance(source, str) and source.strip()) or edges[key,"claimant"], "missing attribution")
        elif kind == "constraint":
            policy = body.get("policy")
            check((policy == "lock" and edges[key,"targets"]) or
                  (policy == "forbid_type" and body.get("target_type") == "type.deity"),
                  "unsupported constraint")
            rules.append(r)
        elif kind == "reservation":
            check(body == {"predicate":"built_by","status":"open"} and edges[key,"targets"],
                  "unsupported reservation")
            rules.append(r)
        elif kind in ("law","exception"):
            check(body.get("predicate") == "topology" and isinstance(body.get("description"),str)
                  and body["description"].strip(), "expected topology law")
            if kind == "law":
                check(type(body.get("overridable")) is bool, "specify override policy")
                laws.append(r)
            else:
                targets = edges[key,"overrides"]
                check(len(targets) == 1, "exception needs one law")
                law = rows[next(iter(targets))]
                check(payload(law).get("overridable") and applies(law, scope), "override denied")
                exceptions.append(r)

    for rule in rules:
        body = payload(rule)
        if body.get("policy") == "forbid_type":
            for r in rows.values():
                if r["definition_id"] == "type.deity":
                    check(r["scope_id"] and not applies(rule, r["scope_id"]), "deity forbidden")
        if rule["kind"] == "reservation":
            for r in assertions:
                if r["definition_id"] == "built_by":
                    check(bindings[r["record_id"]].get("structure") not in edges[rule["record_id"],"targets"],
                          "reserved origin")
    for scope, r in rows.items():
        if r["kind"] != "scope":
            continue
        active = set()
        for law in laws:
            if applies(law, scope):
                overrides = [e for e in exceptions if applies(e, scope) and
                             law["record_id"] in edges[e["record_id"],"overrides"]]
                active.update(payload(x)["description"] for x in overrides or [law])
        check(len(active) <= 1, "conflicting topology laws")
        for fact in assertions:
            if active and fact["scope_id"] == scope and fact["definition_id"] == "topology":
                matches = bindings[fact["record_id"]].get("description") in active
                check(matches == (fact["polarity"] == "positive"), "topology contradicts law")

    groups = defaultdict(list)
    for fact in assertions:
        groups[fact["scope_id"],fact["definition_id"]].append(fact)
    for (_, pred), group in groups.items():
        for a, b in combinations(group, 2):
            if not overlaps(a,b):
                continue
            x, y = bindings[a["record_id"]], bindings[b["record_id"]]
            same = lambda v: json.dumps(v, sort_keys=True)
            if a["polarity"] != b["polarity"]:
                check(same(x) != same(y), "opposite assertions")
            elif pred == "state" and a["polarity"] == "positive":
                if (x["subject"],x["property"]) == (y["subject"],y["property"]):
                    check(same(x["value"]) == same(y["value"]), "incompatible state")
