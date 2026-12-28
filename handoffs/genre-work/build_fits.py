"""Writes genre_fits.py from the sortings. usage: build.py"""
import os,re,sys,json,collections
H=os.path.dirname(os.path.abspath(__file__))
S=H+"/sortings/"
P=os.path.abspath(H+"/../..")+"/"
G="epic sword cozy tale gothic mystery folk court grit hope comic voyage".split()
def text(f):
    if not os.path.exists(S+f) or not os.path.getsize(S+f): return ""
    t=open(S+f).read()
    return json.loads(t)["result"] if f.endswith("json") else t
def parse(f):
    d={}
    for l in text(f).splitlines():
        p=l.split("|")
        if len(p)<2: continue
        k=lambda i:[g for g in re.findall("[a-z]+",p[i].lower()) if g in G] if len(p)>i else []
        d[p[0].strip().strip("#* ")]=(k(1),k(2))
    return d
sets=[("sagas",("cs.ans","fs.ans","ds.json")),("events1",("ce1.ans","fe1.ans","de1.json")),("events2",("ce2.ans","fe2.ans","de2.json")),("tales1",("ct1.ans","cu1.ans")),("tales2",("ct2.ans","cu2.ans")),("scenes1",("m1.ans","n1.ans")),("scenes2",("m2.ans","n2.ans")),("new",("w1.ans","w2.ans")),("newscenes",("v1.ans","v2.ans"))]
OWN=json.load(open(S+"own.json"))
HOME,CLASH={},{}
for name,files in sets:
    names=[l[3:].strip() for l in open(S+f"work/{name}.md") if l.startswith("## ")]
    votes=[v for v in map(parse,files) if v]
    cnt=collections.Counter()
    for n in names:
        got=[v[n] for v in votes if n in v]
        if not got:
            if n in OWN: HOME[n]=[OWN[n]]
            else: print("MISSING",n)
            continue
        tally=lambda i:collections.Counter(g for v in got for g in dict.fromkeys(v[i]))
        need=min(2,len(got))
        h=[g for g,c in tally(0).most_common() if c>=need] or got[0][0][:1]
        if n in OWN: h=list(dict.fromkeys([OWN[n]]+h))[:3]
        c=[g for g,k in tally(1).items() if k>=need and g not in h]
        if h: HOME[n]=h
        if c: CLASH[n]=c
        cnt.update(h); cnt.update("-"+g for g in c)
    print(name,len(names),"sortings",len(votes),{g:(cnt[g],cnt["-"+g]) for g in G})
def table(n,d): return n+"={\n"+"".join(f" {json.dumps(t,ensure_ascii=False)}:({','.join(json.dumps(g) for g in v)},),\n" for t,v in d.items())+"}\n"
open(P+"genre_fits.py","w").write('"""Which stories are at home in which kind of story, and which would spoil one. Used by genres.py.\n\nSorted by several readers independently; kept where they agreed.\n"""\n'+table("HOME",HOME)+"\n"+table("CLASH",CLASH))
