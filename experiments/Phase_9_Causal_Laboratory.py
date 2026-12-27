"""Toy adoption/maintenance experiment; not a historical calibration."""
import csv, random, statistics
from pathlib import Path

def run(seed, reform, training, shock=True):
    rng=random.Random(seed); users=[False]*100; skill=4; rule=0.15; adopted=lost=changes=0; service=0
    for t in range(80):
        # Common random numbers across interventions; all draws unconditional.
        draws=[(rng.random(),rng.random()) for _ in users]; vote=rng.random()
        cost=0.8 if shock and 20<=t<36 else 0.25
        n=sum(users); unmet=max(0,n-5*skill)
        if reform and vote < min(0.9,0.04+0.006*unmet+0.25*cost):
            new=min(0.95,rule+0.12); changes+=new>rule; rule=new
        # skill stock: retirement plus bounded training; no automatic survival
        skill=max(0,skill-1)+min(training, max(0,20-skill), int(1+rule*4))
        capacity=min(100,5*skill)
        next_users=[]
        for u,(a,b) in zip(users,draws):
            if u:
                keep=b>=0.03+0.45*max(0,n-capacity)/max(1,n); lost+=not keep; next_users.append(keep)
            else:
                use=a < rule*(0.015+0.12*cost+0.12*n/100); adopted+=use; next_users.append(use)
        users=next_users; service+=min(sum(users),capacity)
        assert 0<=skill<=20 and 0<=sum(users)<=100 and 0<=rule<=1
    assert adopted-lost==sum(users)
    return dict(seed=seed,reform=reform,training=training,shock=shock,final_users=sum(users),final_skill=skill,rule_changes=changes,mean_served=service/80,abandonments=lost)

def main():
    rows=[run(s,r,k,h) for s in range(30) for r in (False,True) for k in (1,4) for h in (False,True)]
    assert run(0,True,4)==run(0,True,4)
    assert all(x['rule_changes']==0 for x in rows if not x['reform'])
    p=Path(__file__).with_name('Phase_9_Causal_Laboratory_Results.csv')
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    for r in (False,True):
        for k in (1,4):
            for h in (False,True):
                a=[x for x in rows if (x['reform'],x['training'],x['shock'])==(r,k,h)]
                print(r,k,h,*(round(statistics.mean(x[z] for x in a),2) for z in ('final_users','final_skill','rule_changes','mean_served','abandonments')))
if __name__=='__main__':main()
