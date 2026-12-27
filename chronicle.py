"""Three communities, a dated public record and separately attributed explanations."""
import json
import naming
import themes
from composer import link, record
from repository import encode, resource
from semantics import roles, payload

HISTORIES = json.loads((resource("catalog") / "histories.json").read_text(encoding="utf8"))
MILLS = ("Lark Mill", "Alder Wheel", "The White Stones", "Seven Arches")
SECTIONS = {
    "local.millers":"The third community", "local.incident":"Fair record",
    "local.growers":"Growers’ account", "local.traders":"Traders’ account",
    "local.founding":"Founding", "local.reform":"Charter revision",
    "local.duty":"At the mill", "local.sowing":"Among the growers", "local.delivery":"At the market"
}


def generate(doc,brief,rows,fact,anchor,select):
    index = (select("history",HISTORIES)+brief.get("history",0)) % len(HISTORIES)
    story = HISTORIES[index]
    opts = brief.get("themes",{})
    if opts.get("era") == "after":
        cause = themes.cause_for(opts,select)
        index = brief.get("history",0) % (len(HISTORIES)+1)
        story = HISTORIES[index-1] if index else themes.AFTERMATH[cause]
        if not index and cause=="stars" and opts["fantasy"] in ("low","grounded","everyday"):
            story = dict(story,event="A retreating crater lake exposed a stretch of imperial highway and a caravan of empty wagons.",
                         growers="the passengers escaped by climbing the ridge",
                         traders="a passing fleet carried the passengers to the islands",
                         purpose="trace the descendants of the missing passengers")
    choice = (select("charter",story["reforms"])+brief.get("charter",0)) % len(story["reforms"])
    rule,duty,sowing,delivery = story["reforms"][choice]
    mill = (naming.MILLS if brief.get("plain") else MILLS)[select("mill",MILLS)]
    present = 40
    start = 12 + select("first-year",range(10))

    def add(key,kind,label,parents=(),slot=None,body=None,year=None):
        origin = {"origin":"connections-v1"}
        if slot:
            origin["slot"] = slot
        timing = {} if year is None else dict(time_domain_id="fair.years",temporal_kind="point",start_tick=year)
        rows[key] = record(doc,key,"type."+kind,label,"home",body,origin,**timing)
        for source in parents:
            link(doc,key,"derived_from",source)
        return key

    add("fair.years","time_domain","Fair calendar",body={"mode":"linear","present":present})
    add("mill","location",mill)
    add("millers","community","The millers of "+(mill.replace("The ","the ",1) if brief.get("plain") else mill))
    anchor("mill")
    anchor("millers","mill")
    fact("millers","exchanges_with",["local.fair"],actor="folk",partner="millers",
         resource="crop",condition="in return for a share of the flour")
    event = add("local.incident","event",story["name"],["local.millers","local.sample"],
                "history",{"summary":story["event"]},start)
    institution = add("fair.council","institution",story["institution"],[event],
                      body={"purpose":story["purpose"]})
    founding = add("local.founding","event","Founding",[institution],year=start+2)
    reform = add("local.reform","event","Charter revision",[founding],"charter",{"rule":rule},start+12)
    link(doc,event,"precedes",founding)
    link(doc,founding,"precedes",reform)
    for key in (event,founding,reform):
        link(doc,key,"targets","landing")
        for party in ("folk","neighbor","millers"):
            link(doc,key,"participant",party)
    link(doc,founding,"affects",institution)
    link(doc,reform,"affects",institution)
    for name,speaker in (("growers","folk"),("traders","neighbor")):
        key = fact(name,"state",[event,speaker],subject=event,property="explanation",value=story[name])
        rows[key].update(kind="claim",body_json=encode({"attribution":rows[speaker]["label"]}))
        link(doc,key,"claimant",speaker)
    for key,community,practice in (("duty","millers",duty),("sowing","folk",sowing),
                                  ("delivery","neighbor",delivery)):
        fact(key,"practices",[reform],community=community,practice=practice)
    return dict(history=index,charter=choice,mill=mill)


def render(doc):
    rows = {r["record_id"]:r for r in doc["record_snapshot"]}
    if "local.incident" not in rows:
        return {}
    args = roles(doc)
    def label(key):
        return rows[key]["label"]
    def date(key):
        return "Year "+str(rows[key]["start_tick"])+" · "
    event,org = rows["local.incident"],rows["fair.council"]
    trade = args["local.millers"]
    millers = label(trade["partner"]).removeprefix("The ")
    lines = {
        "local.millers":f'{label(trade["actor"])} send {label(trade["resource"])} to the {millers} {trade["condition"]}.',
        "local.incident":date("local.incident")+f'{event["label"]}{naming.tidy(" at "+label("landing"))}. {payload(event)["summary"]}',
        "local.founding":date("local.founding")+f'The three communities founded the {org["label"]} to {payload(org)["purpose"]}.',
        "local.reform":date("local.reform")+payload(rows["local.reform"])["rule"],
        "local.duty":f'Year {payload(rows["fair.years"])["present"]} · {label(args["local.duty"]["community"])} {args["local.duty"]["practice"]}.'
    }
    for key in ("local.sowing","local.delivery"):
        lines[key] = f'{label(args[key]["community"])} {args[key]["practice"]}.'
    for key in ("local.growers","local.traders"):
        if rows[key]["kind"] == "claim":
            lines[key] = f'{payload(rows[key])["attribution"]} say {args[key]["value"]}.'
    return {k:lines[k] for k in SECTIONS if k in lines}
