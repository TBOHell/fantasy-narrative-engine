"""Original comparative fantasy-history prototype. Python 3 stdlib only.
A stylized deterministic model, not calibrated historical/demographic science.
Run: python 'Fantasy History Prototype.py' --output .
"""
from __future__ import annotations
import argparse, copy, hashlib, json, math, pathlib, random, statistics

REGIONS = [
    dict(id="rainward", name="Rainward Vale", biome="wet temperate valley", base_food=46., water=0.90, materials=0.58, access=0.75, cohorts={"humans":9.,"reedfolk":5.,"cragfolk":2.}),
    dict(id="ridge", name="High Cinder Ridge", biome="mountain uplands", base_food=25., water=0.63, materials=0.92, access=0.32, cohorts={"humans":5.,"reedfolk":1.,"cragfolk":8.}),
    dict(id="basin", name="Leeward Basin", biome="dry rain-shadow basin", base_food=29., water=0.35, materials=0.55, access=0.47, cohorts={"humans":8.,"reedfolk":2.,"cragfolk":3.}),
    dict(id="coast", name="Saltglass Coast", biome="cool estuary and coast", base_food=40., water=0.78, materials=0.43, access=0.92, cohorts={"humans":7.,"reedfolk":7.,"cragfolk":2.}),
]
ROUTES=[("rainward","ridge",0.50),("rainward","basin",0.75),("rainward","coast",0.95),("ridge","basin",0.32),("basin","coast",0.68)]
GROUPS={
    "humans":{"description":"Flexible terrestrial physiology; cultures vary by region; no innate moral or skill ranking.","food_unit":1.0,"water_dependency":0.0},
    "reedfolk":{"description":"Amphibious people; require accessible wet shelter; not inherently maritime or magical.","food_unit":1.02,"water_dependency":0.12},
    "cragfolk":{"description":"Stockier upland-adapted people; increased material food demand in this fictional model; learned craft is independent.","food_unit":1.12,"water_dependency":0.0},
}
DOMAINS=["food","materials","energy","transport","information","medicine","construction","arcane"]
PROFILES=[
    dict(id="grounded", title="Vows and Harvests", style="Low magic / grounded heroic", magic=0.06, reliability=0.12, arcane_access=0.15, science=0.85, cooperation=0.52, trade=0.78, gods="absent", magic_failure=0., shock_year=1125, shock_duration=75, shock="Multi-decade dry cycle", shock_impacts={"basin":0.60,"ridge":0.83,"rainward":0.90,"coast":0.96}, catastrophe="future threat (outside simulation, not an event)"),
    dict(id="arcane", title="The Reservoir Crown", style="High magic / arcane-industrial, distant aftermath", magic=0.9, reliability=0.85, arcane_access=0.64, science=1.0, cooperation=0.65, trade=0.90, gods="real, active but domain-limited", magic_failure=0.67, shock_year=1000, shock_duration=150, shock="Arcane reservoir network failure", shock_impacts={"basin":0.52,"ridge":0.80,"rainward":0.68,"coast":0.81}, catastrophe="mid-history catastrophic infrastructure failure"),
    dict(id="coexist", title="The Shared Shores", style="Ecological, anthropomorphic/cooperative analogue / late cataclysm", magic=0.30, reliability=0.45, arcane_access=0.38, science=0.95, cooperation=0.94, trade=1.0, gods="unresolved", magic_failure=0.18, shock_year=1975, shock_duration=100, shock="Coastal inundation and watershed disruption", shock_impacts={"basin":0.81,"ridge":0.96,"rainward":0.72,"coast":0.49}, catastrophe="active at end of simulation"),
]
SEED=64129
def rnd(*keys):
    b="|".join(map(str,(SEED,)+keys)).encode()
    return random.Random(int.from_bytes(hashlib.sha256(b).digest()[:8],"big"))
def clamp(x,lo=0.,hi=1.):return max(lo,min(hi,x))
def size(r):return sum(r["cohorts"].values())
def demand(r):return sum(v*GROUPS[k]["food_unit"] for k,v in r["cohorts"].items())
def event(ev, year, kind, region, message, causes=(), effects=None):
    ev.append(dict(id=f"EV{len(ev)+1:04d}",year=year,kind=kind,region=region,summary=message,causes=list(causes),effects=effects or {}))
    return ev[-1]["id"]

def run(p):
    rs={}
    events=[]; series=[]; sites=[]; claims=[]; relationship_history=[]
    trust={(a,b):.35+.2*p["cooperation"] for a,b,w in ROUTES}
    treaty=set()
    for base in REGIONS:
        r=copy.deepcopy(base)
        r.update(tech={"food":.18,"materials":.18+base["materials"]*.08,"energy":.12,"transport":.15+base["access"]*.08,"information":.12,"medicine":.12,"construction":.17,"arcane":.05}, stock=2., stability=.80, institutions=.20, infrastructure=.22, last_coverage=1., loss=0., born_sites=set(), last_levels={}, last_magic=0., last_trade=0., last_migration=0.)
        rs[r["id"]]=r
        event(events,0,"foundation",r["id"],f'{r["name"]} communities establish seasonal provisions and shared paths.',effects={"population_k":round(size(r),2)})
        sites.append(dict(id=f"{r['id']}_founding",region=r["id"],built_year=0,purpose="settlement storehouse and assembly shelter",function="food storage and meeting place",status="maintained",history=[{"year":0,"action":"built"}]))
    event(events,0,"cosmology",None,f'Divine truth: {p["gods"]}. Culture can still produce religion, rival interpretations, shrines and rituals.')
    event(events,0,"institutions",None,f'Communities begin with multiple ancestries; relative access to education and exchange varies by locality, not inherent rank.')
    def snapshot(year):
        for r in rs.values():
            series.append(dict(year=year,region=r["id"],population_k=round(size(r),3),cohorts={k:round(v,3) for k,v in r["cohorts"].items()},food_coverage=round(r["last_coverage"],3),reserve_units=round(r["stock"],3),stability=round(r["stability"],3),institutions=round(r["institutions"],3),infrastructure=round(r["infrastructure"],3),magic_output_factor=round(r["last_magic"],3),net_trade_units=round(r["last_trade"],3),net_migration_k=round(r["last_migration"],3),technology={k:round(v,3) for k,v in r["tech"].items()}, occupational_access={
                "food_producers":round(clamp(.48*r["tech"]["food"]+.28*r["infrastructure"]+.24*p["cooperation"]),3),
                "craft_workers":round(clamp(.40*r["tech"]["materials"]+.28*r["tech"]["energy"]+.32*r["institutions"]),3),
                "mobile_traders":round(clamp(.50*r["tech"]["transport"]+.30*p["trade"]+.20*r["stability"]),3),
                "arcane_practitioners":round(clamp(r["tech"]["arcane"]*p["arcane_access"]*(.65+.35*r["institutions"])),3)}))
    snapshot(0)
    relationship_history.extend(dict(year=0,region_a=a,region_b=b,mutual_trust=round(v,3),formal_agreement=False) for (a,b),v in trust.items())
    crisis_id=None
    for year in range(25,2001,25):
        crisis=p["shock_year"]<=year<p["shock_year"]+p["shock_duration"]
        persistent=max(0.,p["magic_failure"]*(1-(year-p["shock_year"])/700.)) if year>=p["shock_year"] else 0.
        if year==p["shock_year"]:
            crisis_id=event(events,year,"cataclysm",None,p["shock"]+" disrupts local provision and connected networks.",effects={"duration_years_assumed":p["shock_duration"],"physical_shocks":p["shock_impacts"],"magical_capacity_loss_fraction":p["magic_failure"]})
            claims.extend([
                dict(id="CL1",date=year+25,claimant="temple chroniclers",claim="The crisis is interpreted as a broken covenant.",truth_status="canonical_deity_absent" if p["gods"]=="absent" else "belief_not_confirmed",event_id=crisis_id),
                dict(id="CL2",date=year+25,claimant="survey and provisioning guild",claim="The crisis followed observable failures in the affected network.",truth_status="partially_observed",event_id=crisis_id),
                dict(id="CL3",date=year+25,claimant="migrant storytellers",claim="The people survived because neighbors shared supplies.",truth_status="to_be_checked_against_trade_and_migration",event_id=crisis_id),
            ])
        if year==p["shock_year"]+p["shock_duration"]:
            event(events,year,"aftermath",None,"Acute disruption eases; lost capacity, abandoned sites and competing memories remain.",[crisis_id])
        prev={i:copy.deepcopy(r["tech"]) for i,r in rs.items()}
        supply={}; needs={}; flows={i:0. for i in rs}; weather={}; problems=[]; route_trade={(a,b):0. for a,b,w in ROUTES}
        for i,r in rs.items():
            climate=1.+rnd("climate",i,year).uniform(-.16,.16) # matched across profiles
            if crisis: climate*=p["shock_impacts"][i]
            weather[i]=climate
            develop=r["tech"]
            magic=(p["magic"]*p["reliability"]*develop["arcane"]*p["arcane_access"]*(1-persistent))
            # Active deity can make limited upstream relief at specific times; costs one institution capacity increment.
            if p["gods"].startswith("real") and crisis and i=="rainward" and year in (1000,1025):
                climate+=.10
                r["institutions"]=clamp(r["institutions"]-.025)
                event(events,year,"divine_intervention",i,"A verified river-domain intervention briefly sustains upstream flow; ritual capacity is expended.",[crisis_id],{"yield_modifier":.10,"institutional_cost":.025})
            output=r["base_food"]*climate*(.62+1.04*develop["food"]+.26*r["infrastructure"])*(1+1.15*magic)
            water_modifier=.85+.15*r["water"]
            output*=water_modifier
            if crisis: r["infrastructure"]=clamp(r["infrastructure"]-(1-p["shock_impacts"][i])*.10)
            r["last_magic"]=magic
            needs[i]=demand(r)
            supply[i]=output+r["stock"]*.80  # spoilage/retention abstraction
        # Directed flows only from present surplus; transfer cost increases with poor route capacity.
        for a,b,w in ROUTES:
            for sender,receiver in [(a,b),(b,a)]:
                spare=max(0.,supply[sender]-needs[sender]*1.08)
                deficit=max(0.,needs[receiver]-supply[receiver])
                cap=4.+18.*w*min(rs[sender]["tech"]["transport"],rs[receiver]["tech"]["transport"])*p["trade"]
                q=min(spare,deficit/(.88+.09*w),cap)
                if q>0:
                    supply[sender]-=q; supply[receiver]+=q*(.88+.09*w)
                    flows[sender]-=q; flows[receiver]+=q*(.88+.09*w)
                    route_trade[(a,b)]+=q
        for i,r in rs.items():
            coverage=min(1.0,supply[i]/max(needs[i],.01))
            r["last_coverage"]=coverage; r["last_trade"]=flows[i]; r["last_migration"]=0.
            r["stock"]=min(needs[i]*.18,max(0.,supply[i]-needs[i])*.45)
            if coverage<.90:
                problems.append(i)
                if not r.get("prior_short",False) or year%100==0:
                    event(events,year,"food_stress",i,f'{r["name"]}: provisions cover {coverage:.0%} of modeled need; households seek reserves and support.',[crisis_id] if crisis else [],{"coverage":round(coverage,3),"combined_weather_shock_factor":round(weather[i],3),"net_trade":round(flows[i],3)})
            elif r.get("prior_short",False):
                event(events,year,"food_recovery",i,"Food provision returns above shortage threshold.",effects={"coverage":round(coverage,3)})
            r["prior_short"]=coverage<.9
            # Growth intentionally very coarse per 25-year step; not calibrated to historical population rates.
            spare=max(0.,supply[i]-needs[i])
            growth=.030+.034*r["tech"]["medicine"]+.025*p["cooperation"]+min(.025,spare/max(needs[i],1)*.02)
            growth*=clamp((coverage-.92)/.08)
            decline=(1-coverage)*.16
            if crisis: decline+=(1-p["shock_impacts"][i])*.035
            multiplier=clamp(1+growth-decline,.78,1.09)
            for k in r["cohorts"]: r["cohorts"][k]*=multiplier
            r["stability"]=clamp(r["stability"]+.012*p["cooperation"]-(1-coverage)*.16-(.015 if crisis else 0))
            r["institutions"]=clamp(r["institutions"]+.008+.014*p["cooperation"]+(.006 if spare>0 else 0)-(1-coverage)*.035)
            r["infrastructure"]=clamp(r["infrastructure"]+.014*r["tech"]["construction"]+.010*p["cooperation"]-(1-coverage)*.04)
            # Each domain advances separately; neighbors' stronger expertise can diffuse.
            for d in DOMAINS:
                neigh=[prev[b][d] if a==i else prev[a][d] for a,b,w in ROUTES if a==i or b==i]
                diff=max(0.,max(neigh,default=prev[i][d])-prev[i][d])*.05*p["trade"]
                base_rate=(.009+.010*r["institutions"])*p["science"]*(.65+.35*r["stability"])*coverage
                if d=="arcane": base_rate*=p["magic"]*p["reliability"]*p["arcane_access"]*2.0
                if d=="materials": base_rate*=.70+.55*r["materials"]
                if d=="transport": base_rate*=.75+.5*r["access"]
                if d=="food": base_rate*=1.1
                delta=base_rate*(1-prev[i][d])+diff
                if year==p["shock_year"]:
                    if d=="arcane": delta-=prev[i][d]*p["magic_failure"]*.55
                    if d in ("energy","transport","construction"): delta-=prev[i][d]*(1-p["shock_impacts"][i])*.16
                r["tech"][d]=clamp(prev[i][d]+delta)
                old=prev[i][d]; new=r["tech"][d]
                for threshold, label in [(0.30,"specialized"),(.55,"networked"),(.78,"mature")]:
                    if old<threshold<=new:
                        event(events,year,"technology_transition",i,f'{r["name"]}: {d} capability becomes {label}.',effects={"domain":d,"threshold":threshold,"portfolio_value":round(new,3)})
                    if new<threshold<=old:
                        event(events,year,"technology_loss",i,f'{r["name"]}: {d} capability falls below {label} level.',[crisis_id] if crisis else [],{"domain":d,"threshold":threshold})
            # Structures get built when needed and actually possible. Their reason survives independently of names.
            conditions=[("waterworks",r["tech"]["construction"]>=.36 and r["tech"]["food"]>=.35 and (i in ("rainward","basin")), "capture and distribute water for farms"),
                        ("exchange",r["tech"]["transport"]>=.42 and r["institutions"]>=.38,"trade warehouse, teaching and exchange"),
                        ("archive",r["tech"]["information"]>=.42 and r["institutions"]>=.45,"preserve observations, laws, inventories and oral accounts"),
                        ("arcane_relay",r["tech"]["arcane"]>=.43 and r["tech"]["energy"]>=.40,"stabilize and distribute industrial arcane effects")]
            for tag,eligible,purpose in conditions:
                if eligible and tag not in r["born_sites"]:
                    r["born_sites"].add(tag)
                    site=dict(id=f"{i}_{tag}",region=i,built_year=year,purpose=purpose,function=purpose,status="maintained",history=[dict(year=year,action="built")])
                    sites.append(site); event(events,year,"structure_built",i,f'{tag.replace("_"," ").title()} built to {purpose}.',effects={"site":site["id"]})
            for s in sites:
                if s["region"]!=i: continue
                if crisis and s["status"]=="maintained" and (weather[i]<.62 or (s["id"].endswith("arcane_relay") and persistent>.35)):
                    s["status"]="abandoned"; s["history"].append(dict(year=year,action="abandoned",cause=crisis_id))
                    event(events,year,"site_abandoned",i,f'{s["id"]} loses original function under crisis conditions.',[crisis_id],{"site":s["id"]})
                if s["status"]=="abandoned" and not crisis and coverage>.95 and r["tech"]["construction"]>.4 and year-s["history"][-1]["year"]>=75:
                    s["status"]="adaptively_reused"
                    s["function"]="shelter, archive, storage or repair workshop (regional reuse)"
                    s["history"].append(dict(year=year,action="adaptively_reused")); event(events,year,"site_reused",i,f'{s["id"]} repurposed for present community needs.',effects={"site":s["id"]})
                elif s["status"]=="abandoned" and year-s["history"][-1]["year"]>=100:
                    s["status"]="ruin"; s["history"].append(dict(year=year,action="ruined"))
        # Migration driven by food stress and wet-shelter needs. Composition travels with cohort mass,
        # not a cultural label or predetermined racial allegiance.
        migration=[]
        for a,b,w in ROUTES:
            for origin,dest in [(a,b),(b,a)]:
                ro,rd=rs[origin],rs[dest]
                if ro["last_coverage"]<.85 and rd["last_coverage"]>.97 and rd["stability"]>.38:
                    frac=min(.048,(.9-ro["last_coverage"])*.10)*w*p["cooperation"]
                    for k in ro["cohorts"]:
                        wet_factor=1.0+GROUPS[k]["water_dependency"]*(rd["water"]-ro["water"])
                        moved=ro["cohorts"][k]*frac*wet_factor
                        ro["cohorts"][k]-=moved; rd["cohorts"][k]+=moved
                        ro["last_migration"]-=moved; rd["last_migration"]+=moved
                    if frac>.006: migration.append((origin,dest))
        for a,b in migration:
            if year%50==0 or year==p["shock_year"]:
                event(events,year,"migration",a,f'Households move toward {rs[b]["name"]} in response to provisioning gaps; mixed communities change in both regions.',[crisis_id] if crisis else [])
        for a,b,w in ROUTES:
            key=(a,b); old=trust[key]
            exchange=route_trade[key]
            trust[key]=clamp(old+.006*p["cooperation"]+.012*min(1.,exchange/5.)-(.012 if crisis and min(rs[a]["last_coverage"],rs[b]["last_coverage"])<.65 else 0))
            if trust[key]>=.68 and key not in treaty:
                treaty.add(key); event(events,year,"treaty",None,f'{rs[a]["name"]} and {rs[b]["name"]} formalize a mutually supportive corridor agreement.',effects={"region_a":a,"region_b":b,"trust":round(trust[key],3)})
            relationship_history.append(dict(year=year,region_a=a,region_b=b,mutual_trust=round(trust[key],3),formal_agreement=key in treaty,food_exchanged_units=round(exchange,3)))
        if year%100==0 and any(r["last_trade"]>0.05 for r in rs.values()):
            event(events,year,"exchange",None,"Trade corridors redistribute some food to shortfall regions.",effects={"net_import_units":{i:round(r["last_trade"],3) for i,r in rs.items() if r["last_trade"]>0.05}})
        if year in (250,750,1250,1750):
            event(events,year,"memory",None,"Generational retelling adds versions of founding events, local customs, and accounts of prior innovations; canonical dates remain separate.")
        snapshot(year)
    # Claims must not be recorded before their actual claimed date.
    claims=[c for c in claims if c["date"]<=2000]
    total0=sum(sum(r["cohorts"].values()) for r in REGIONS)
    end=sum(size(r) for r in rs.values())
    assert all(x["population_k"]>=0 and 0<=x["food_coverage"]<=1 for x in series)
    assert len(series)==81*4
    return dict(profile=p,seed=SEED,years=2000,step_years=25,regions=REGIONS,ancestries=GROUPS,events=events,sites=sites,claims=claims,snapshots=series,relationships=relationship_history,summary={
        "initial_population_k":round(total0,2),"final_population_k":round(end,2),
        "worst_regional_coverage":round(min(x["food_coverage"] for x in series),3),
        "region_epochs_below_90pct":sum(x["food_coverage"]<.9 for x in series),
        "sites_built":len(sites),"ruins":sum(s["status"]=="ruin" for s in sites),
        "abandoned":sum(s["status"]=="abandoned" for s in sites),
        "adaptively_reused":sum(s["status"]=="adaptively_reused" for s in sites),
        "technology_end_mean":{d:round(statistics.mean(r["tech"][d] for r in rs.values()),3) for d in DOMAINS},
        "event_count":len(events),"formal_corridor_agreements":len(treaty),
        "ending_phase":"active cataclysm" if p["shock_year"]+p["shock_duration"]>2000 else "distant aftermath/recovery",
    })
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--output",default="."); args=ap.parse_args()
    output=pathlib.Path(args.output); output.mkdir(parents=True,exist_ok=True)
    worlds=[run(p) for p in PROFILES]
    data={"purpose":"Controlled, original world-history prototype; scenario inputs are qualitative hypotheses; not calibrated historical science.","units":{"population_k":"thousands of fictional individuals","food":"abstract normalized population provisioning units per model interval, not calories or real nutritional advice","technology":"0..1 modeled capability index per domain, not overall progress or moral ranking","time":"25-year coarse epochs, not year-by-year individual simulation"},"worlds":worlds}
    path=output/"Fantasy World Histories - Simulation.json";path.write_text(json.dumps(data,indent=2)+"\n")
    for w in worlds:
        print(w["profile"]["title"],json.dumps(w["summary"]))
if __name__=="__main__":main()
