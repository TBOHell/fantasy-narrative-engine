"""Illustrative cultural transmission experiment, not a historical model.
Python 3 + numpy. 6 communities, 200 learners per community per 25-year step.
One binary public practice, no demographics or biological groups. Each cell is a
frequency, not a claim about individual identities. Paired random uniforms across
conditions. Contact ring, local instruction, copying and innovation.
"""
import numpy as np
import csv
from pathlib import Path

N=200; STEPS=80; SEEDS=range(30)
INITIAL=np.array([.95,.85,.75,.25,.15,.05])
def run(seed,contact,teaching,innovation=.01):
    rng=np.random.default_rng(seed)
    draws=rng.random((STEPS,6,N))
    p=INITIAL.copy(); history=[p.copy()]
    for u in draws:
        neighbor=(np.roll(p,1)+np.roll(p,-1))/2
        exposure=(1-contact)*p+contact*neighbor
        # teaching means instruction in the locally inherited reference practice,
        # an intentionally fixed institution, not intrinsic preference.
        target=(1-teaching)*exposure+teaching*INITIAL
        prob=innovation+(1-2*innovation)*target
        assert np.all((prob>=0)&(prob<=1))
        p=(u<prob[:,None]).mean(axis=1)
        history.append(p.copy())
    h=np.array(history); final=h[-1]
    within=(2*final*(1-final)).mean()
    between=final.std()
    local=np.where(INITIAL>.5,final,1-final).mean()
    return h,within,between,local

def stage(year,start,end):
    assert start<end
    return 'future' if year<start else 'active' if year<end else 'historical'

def main():
    assert [stage(t,3000,3100) for t in (2000,3000,3099,3100)]==['future','active','active','historical']
    rows=[]
    for c in (0,.05,.25):
        for t in (0,.15):
            for seed in SEEDS:
                h,w,b,l=run(seed,c,t)
                assert h.shape==(81,6) and np.all((h>=0)&(h<=1))
                assert np.array_equal(h,run(seed,c,t)[0])
                rows.append((c,t,seed,w,b,l,*h[-1]))
    out=Path(__file__).with_name('Phase_8_Causal_Laboratory_Results.csv')
    with out.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['contact','teaching','seed','within_diversity','between_sd','local_reference_retention',*[f'community_{i+1}_practice_A' for i in range(6)]]);w.writerows(rows)
    for c in (0,.05,.25):
        for t in (0,.15):
            x=np.array([r[3:6] for r in rows if r[:2]==(c,t)])
            print(c,t,'mean',np.round(x.mean(axis=0),3),'sd',np.round(x.std(axis=0,ddof=1),3))
    for i in (0,.01,.05):
        x=np.array([run(s,.25,.15,i)[1:] for s in SEEDS]);print('sensitivity',i,np.round(x.mean(axis=0),3))
    print('runs in CSV',len(rows))
if __name__=='__main__':main()
