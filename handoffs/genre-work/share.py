"""Share of home stories among what a player meets first: the first two events and the scenes at each place."""
# Run from the project folder.
import sys;sys.path[:0]=[".","tests"]
import test_genres as t, genres
from collections import defaultdict
def early(k,seed):
    (long,_,scenes),tr=t.told(k,seed)
    import re
    seen=defaultdict(list)
    ev=tr["graph"]["atlas"]["events"]; titles=t.told(k,seed)[0][1]
    for e,title in zip(ev,titles):
        for p in e["places"]: seen[p].append(title)
    return [x for v in seen.values() for x in v[:2]],scenes,long
def one(k):
    m=[0]*6
    for seed in ("a","b"):
        a,s,l=early(k,seed);b,u,w=early("open",seed)
        for i,(x) in enumerate((a,b,s,u,l,w)): m[i]+=t.part(k,x)/2
    return (f"{k:8} first events {m[0]:.0%} (usual {m[1]:.0%})  scenes {m[2]:.0%} ({m[3]:.0%})  long {m[4]:.0%} ({m[5]:.0%})")
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p:
        for l in p.imap(one,genres.GENRES): print(l)
