"""Twelve journeys of thirty pages for blind readers. usage: blind.py EMPTY_FOLDER (the key goes beside it)"""
import sys,os,random,json
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../..")
sys.path[:0]=[R,R+"/tests"]
import genres,traveler
from test_traveler import pull
G=os.path.abspath(sys.argv[1])+'/'; os.makedirs(G,exist_ok=True)
keys=list(genres.GENRES); order=random.Random(5).sample(keys,12); key={}
for n,k in enumerate(order,1):
    g=traveler.Game(); r=random.Random(n)
    while g.page["choices"][0][2][0]=="genre":
        acts=[c[2] for c in g.page["choices"]]
        g.choose(acts.index(["genre",k]) if ["genre",k] in acts else next(i for i,a in enumerate(acts) if a[0]=="genres"))
    out=[];pages=0
    while pages<30 and not g.s["over"]:
        c=g.page["choices"]
        if g.started:
            pages+=1
            out.append("### "+g.page["title"]+"\n"+"\n".join(g.page["text"])+"\nChoices: "+" / ".join(a for a,_,_ in c))
        # a curious player: mostly acts, seldom only looks
        i=r.randrange(len(c)) if r.random()<.35 else min(range(len(c)),key=lambda i:(pull(c[i])==0,pull(c[i]),r.random()))
        if g.started: out.append("> "+c[i][0]+"\n")
        g.choose(i)
    open(G+f"j{n}.md","w").write("\n".join(out)); key[n]=(k,g.code)
json.dump(key,open(G.rstrip("/")+"-key.json","w"))
open(G+"kinds.md","w").write("\n".join(f"{k}: {g['label']}. {g['line']}" for k,g in genres.GENRES.items()))
