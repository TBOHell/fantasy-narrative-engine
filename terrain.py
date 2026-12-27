"""Seeded relief grid, shoreline-aware placement and drainage. Elevations in metres."""
import base64
from functools import lru_cache
from heapq import heappop, heappush
from math import cos,sin,hypot,exp
from random import Random
from struct import pack
from semantics import check

W,H=216,140
FORMS={"random":"Random island formation","massif":"Mountain continent","chain":"Island arc",
       "basin":"Inland sea","rift":"Rift valley","shield":"Volcanic caldera","neck":"Isthmus",
       "mainland":"Continental interior","coast":"Continental coast","varied":"Random · all formations"}
SEA={"normal":"Balanced","high":"High water","low":"Low water"}


def noise(rng,span):
    """Bicubic fade on a coarse random lattice, interpolated in two passes."""
    def axis(n):
        for i in range(n):
            base,rem=divmod(i,span)
            u=rem/span
            yield base,u*u*(3-2*u)
    X=list(axis(W))
    lines=[]
    for j in range(H//span+2):
        points=[rng.uniform(-1,1) for _ in range(W//span+2)]
        lines.append([points[i]+(points[i+1]-points[i])*u for i,u in X])
    return [a+(b-a)*v for j,v in axis(H) for a,b in zip(lines[j],lines[j+1])]


@lru_cache(maxsize=32)
def grid(seed,form,sea):
    rng=Random("relief2/"+seed)
    if form=="varied":
        form=Random("formation:"+seed).choice(list(FORMS)[1:-1])
    if form=="random":
        form=rng.choice(list(FORMS)[1:7])
    mainland=form in ("mainland","coast")
    warp=noise(rng,36)
    tilt=noise(rng,44)
    rough=[0.]*(W*H)
    ridges=[0.]*(W*H)
    for scale,amp in [(47,.38),(24,.25),(12,.14),(6,.08),(3,.046),(1,.021)]:
        layer=noise(rng,scale)
        for i,v in enumerate(layer):
            rough[i]+=amp*v
            ridges[i]+=amp*(1-abs(v))**3
    phase=rng.uniform(-1.4,1.4)
    values=[]
    for i,n in enumerate(rough):
        x=(i%W)/(W-1)*2-1
        y=(i//W)/(H-1)*2-1
        u=x+.15*warp[i]
        v=y+.17*tilt[i]
        r=hypot(u,v)
        edge=max(abs(x),abs(y))
        rim=max(0,edge-.8)*4.6
        ridge=ridges[i]
        if mainland:
            # Sample across the frame instead of tapering a continent to sea level.
            rim=0
            band=u*cos(phase)+v*sin(phase)
            h=.36*exp(-14*(band+.21*sin(v*4))**2)+.18*sin(3*u+v+phase)
            if form=="coast":
                h+=.96*(u if phase>0 else -u)
        elif form=="massif":
            a=abs(u-.14*sin(5*v+phase))
            h=.63-.53*r+.62*exp(-a*8)-.32*exp(-20*(v*v+a*a))
        elif form=="chain":
            h=.19-.63*abs(v-.35*sin(3*u+phase))+.15*cos(u*14+phase)
        elif form=="basin":
            h=.48-1.06*abs(r-.67)-.47*exp(-8*r*r)
        elif form=="rift":
            h=.52-.46*r-.58*exp(-48*(u+.13*sin(5*v+phase))**2)
        elif form=="shield":
            h=.87-1.02*r+.6*exp(-40*(r-.39)**2)-1.45*exp(-22*r*r)
        else:
            h=.56-.42*r-1.35*abs(x)*exp(-17*y*y)
        values.append(h+n*(1.45 if form=="chain" else .94)+.3*(ridge-.35)-rim)
    # Quantile sea level ensures usable land even on a fragmented map.
    ocean={"high":.63,"normal":.40,"low":.22}[sea]+(.08 if form=="chain" else 0)
    if form=="mainland":
        ocean={"high":.14,"normal":.048,"low":.008}[sea]
    ordered=sorted(values)
    level=ordered[int(len(values)*ocean)]
    factor=rng.uniform(2250,4350)/max(.01,ordered[-1]-level)
    heights=[]
    for i,h in enumerate(values):
        d=min(i%W,W-1-i%W,i//W,H-1-i//W)
        m=(h-level)*factor
        if not mainland and d<4:
            m=min(m,(d-3)*240)
        heights.append(round(m if m>=0 else max(-3900,m*.72)))
    return form,tuple(heights)


def settings(brief,layout):
    data=brief.get("direction",{})
    form=data.get("formation","auto")
    if form=="auto":
        form={"pass":"massif","islands":"chain","neck":"neck","plain":"random"}[layout]
    sea=data.get("sea","normal")
    check(form in FORMS and sea in SEA,"unknown terrain controls")
    seed=brief["seed"]+"/"+str(brief.get("relief",0))
    if form=="varied":
        form=Random("formation:"+seed).choice(list(FORMS)[1:-1])
    actual,z=grid(seed,form,sea)
    return dict(seed=seed,form=actual,sea=sea,peak=max(z),version=1)


# What each environment looks for: (elevation rank, weight), (steepness, weight),
# (nearness to water, weight), weight of nearness to the sea, weight of being north.
GROUND={
 "marsh":((0,1.7),(0,.7),(1,1.1),0,0),"desert":((.35,.9),(.15,.7),(0,1.1),0,-.35),
 "salt":((.12,1.4),(0,.9),(.3,.4),0,-.1),"isles":((0,1.4),(.2,.2),(.8,.5),1,0),
 "city":((.25,.9),(.1,.8),(.8,.5),0,0),"forest":((.42,.9),(.45,.3),(.6,.4),0,0),
 "fungi":((.3,.8),(.3,.3),(.8,.6),0,0),"steppe":((.5,1),(.1,1),(.2,.5),0,0),
 "crystal":((.72,1.1),(.9,.8),(.5,.1),0,0),"ash":((.82,1.2),(.7,.5),(0,.2),0,0),
 "tundra":((.75,.8),(.35,.2),(.3,.1),0,.9),"peaks":((1,1.8),(.9,.6),(0,.1),0,0),
 "farmland":((.28,1),(.05,1.1),(.65,.7),0,0),"moor":((.65,1),(.3,.6),(.55,.4),0,.35),
 "coast":((.15,.8),(.65,.7),(.4,.2),1.1,0),"jungle":((.28,.9),(.4,.3),(.85,.8),0,-.6),
 "badlands":((.55,.9),(.85,.9),(0,.9),0,-.3),"lakes":((.4,.6),(.2,.5),(1,1.5),0,.2),
 "springs":((.65,1),(.5,.5),(.8,.7),0,.1),"barrows":((.42,1),(.2,.9),(.35,.5),0,0)}
PULL=26000


@lru_cache(maxsize=16)
def ground(seed,form,sea):
    """Elevation rank, steepness rank, nearness to water and nearness to the sea, 0 to 1."""
    _,z=grid(seed,form,sea)
    land=[i for i,h in enumerate(z) if h>0]
    def ranked(value):
        rank=[0.]*len(z)
        order=sorted(land,key=value)
        for n,i in enumerate(order):
            rank[i]=n/len(order)
        return rank
    def slope(i):
        x,y=i%W,i//W
        return (abs(max(0,z[i+min(2,W-1-x)])-max(0,z[i-min(2,x)]))+
                abs(max(0,z[i+W*min(2,H-1-y)])-max(0,z[i-W*min(2,y)])))
    def near(starts,reach):
        left=[0.]*len(z)
        layer=list(starts)
        for i in layer:
            left[i]=1.
        for step in range(1,reach):
            after=[]
            for i in layer:
                for j in (i-1,i+1,i-W,i+W):
                    if 0<=j<len(z) and abs(j%W-i%W)<=1 and not left[j]:
                        left[j]=1-step/reach
                        after.append(j)
            layer=after
        return left
    sea_cells=[i for i,h in enumerate(z) if h<=0]
    flow=currents(seed,form,sea)[0]
    rivers=[i for i in land if flow[i]>=65]
    return ranked(z.__getitem__),ranked(slope),near(sea_cells+rivers,14),near(sea_cells,20)


@lru_cache(maxsize=96)
def misfit(biome,seed,form,sea):
    """How badly each cell suits an environment. Zero is ideal."""
    (h,hw),(s,sw),(w,ww),cw,nw=GROUND[biome]
    high,steep,wet,coast=ground(seed,form,sea)
    if not any(coast):
        cw=0
    result=[]
    for i in range(W*H):
        north=1-(i//W)/(H-1)
        result.append(hw*abs(high[i]-h)+sw*abs(steep[i]-s)+ww*abs(wet[i]-w)
                      +cw*(1-coast[i])+(nw*(1-north) if nw>0 else -nw*north))
    return result


@lru_cache(maxsize=32)
def _regions(args,sites):
    from environments import BIOMES
    names=list(BIOMES)
    _,z=grid(*args)
    centers=[(x,y,names.index(b),misfit(b,*args)) for x,y,b in sites]
    result=bytearray([255])*len(z)
    for i,h in enumerate(z):
        if h<=0:
            continue
        a,b=xy(i)
        best=1e20
        for x,y,code,bad in centers:
            d=(a-x)**2+(b-y)**2
            # Close to a settlement its own environment always wins.
            cost=d+PULL*bad[i]*min(1,d/9000)
            if cost<best:
                best=cost
                result[i]=code
    for _ in range(2):
        before=bytes(result)
        for i in range(W+1,len(z)-W-1):
            if before[i]==255:
                continue
            around=[c for c in (before[i-1],before[i+1],before[i-W],before[i+W],
                                before[i-W-1],before[i-W+1],before[i+W-1],before[i+W+1]) if c!=255]
            if around:
                common=max(around,key=around.count)
                if around.count(common)>=5:
                    result[i]=common
    return bytes(result)


def regions(settings,sites):
    """Environment of each cell as an index into BIOMES. 255 is water."""
    return _regions((settings["seed"],settings["form"],settings["sea"]),
                    tuple((p["x"],p["y"],p["biome"]) for p in sites))


def place(pins,settings):
    """Fit sites to the nearest available dry, low-gradient terrain."""
    args=settings["seed"],settings["form"],settings["sea"]
    _,z=grid(*args)
    used=[]
    land=[(i,4*(i%W),round((i//W)*554/(H-1))) for i in range(0,len(z),7) if z[i]>18]
    for pin in pins:
        x,y=pin["x"],pin["y"]
        high=pin["kind"] in ("Observatory","Lookout","Crossing")
        bad=misfit(pin["biome"],*args) if pin.get("biome") else None
        def score(p):
            i,a,b=p
            gradient=abs(z[i+1]-z[i-1])+abs(z[i+W]-z[i-W])
            return ((a-x)**2+(b-y)**2 + min(gradient,800)*4
                    + (PULL*bad[i] if bad else 0 if high else z[i]*1.35)
                    + sum(max(0,1-((a-u)/163)**2-((b-v)/91)**2)*120000 for u,v in used))
        candidates=[p for p in land if 80<=p[1]<=780 and 58<=p[2]<=492
                    and all((p[1]-a)**2+(p[2]-b)**2>68**2 for a,b in used)]
        i,a,b=min(candidates or [p for p in land if (p[1],p[2]) not in used],key=score)
        pin.update(x=a,y=b,elevation=z[i],cell=i)
        used.append((a,b))


def orient(pins,settings):
    """Turn the travel plan so that its environments start near suitable ground."""
    args=settings["seed"],settings["form"],settings["sea"]
    def cost(flip):
        total=0
        for p in pins:
            x=860-p["x"] if flip[0] else p["x"]
            y=554-p["y"] if flip[1] else p["y"]
            total+=misfit(p["biome"],*args)[min(H-1,round(y*(H-1)/554))*W+min(W-1,round(x/4))]
        return total
    a,b=min(((0,0),(0,1),(1,0),(1,1)),key=cost)
    for p in pins:
        p.update(x=860-p["x"] if a else p["x"],y=554-p["y"] if b else p["y"])


@lru_cache(maxsize=16)
def currents(seed,form,sea):
    """Priority flood drains enclosed basins over their lowest spill point."""
    _,z=grid(seed,form,sea)
    seen=bytearray(len(z))
    q=[]
    downstream={}
    order=[]
    offsets=(1,-1,W,-W,W+1,W-1,-W+1,-W-1)
    for i,h in enumerate(z):
        boundary=i%W in (0,W-1) or i<W or i>=len(z)-W
        if boundary and h>0:
            seen[i]=1
            heappush(q,(h,i))
        elif h<=0:
            seen[i]=1
            if boundary or any(z[i+d]>0 for d in offsets):
                heappush(q,(0,i))
    while q:
        level,i=heappop(q)
        for d in offsets:
            j=i+d
            if 0<=j<len(z) and abs(j%W-i%W)<=1 and not seen[j]:
                seen[j]=1
                downstream[j]=i
                order.append(j)
                heappush(q,(max(level,z[j]),j))
    flow=[1]*len(z)
    for i in reversed(order):
        flow[downstream[i]]+=flow[i]
    return flow,downstream,order


@lru_cache(maxsize=16)
def drainage(seed,form,sea):
    """River lines in three widths."""
    flow,downstream,order=currents(seed,form,sea)
    groups=[[],[],[]]
    def point(i):
        return f"{4*(i%W)} {round((i//W)*554/(H-1))}"
    for i in order:
        if flow[i]>=65:
            groups[int(flow[i]>185)+int(flow[i]>520)].append(f'M{point(i)}L{point(downstream[i])}')
    return tuple("".join(g) for g in groups)


def base(settings,sites):
    seed,form,sea=(settings[k] for k in ("seed","form","sea"))
    _,z=grid(seed,form,sea)
    data=base64.b64encode(pack("<%dh"%len(z),*z)).decode("ascii")
    html=[f'<rect width="860" height="554" fill="#b7d0cb"/><image class="relief" width="860" height="554" data-grid="{data}" data-width="{W}" data-height="{H}"/>']
    for path,width in zip(drainage(seed,form,sea),(1.25,2,3)):
        html.append(f'<path d="{path}" stroke="#267d9b" stroke-linecap="round" fill="none" stroke-width="{width}"/>')
    return html


@lru_cache(maxsize=512)
def route(seed,form,sea,start,stop):
    """Least-cost trail: prefer passes to steep grades and land to open water."""
    _,z=grid(seed,form,sea)
    q=[(0,0,start)]
    cost={start:0}
    previous={}
    while q:
        _,g,i=heappop(q)
        if i==stop:
            break
        if g>cost[i]:
            continue
        for delta in (1,-1,W,-W,W+1,W-1,-W+1,-W-1):
            j=i+delta
            if j<W or j>=len(z)-W or j%W in (0,W-1):
                continue
            length=1 if abs(delta) in (1,W) else 1.414
            slope=abs(max(0,z[i])-max(0,z[j]))/185
            h=g+length*(1+slope+(1.15 if z[j]<=0 else 0))+(7 if (z[i]<=0)!=(z[j]<=0) else 0)
            if h<cost.get(j,1e20):
                cost[j]=h
                previous[j]=i
                heappush(q,(h+hypot(j%W-stop%W,j//W-stop//W),h,j))
    path=[stop]
    while path[-1]!=start:
        path.append(previous[path[-1]])
    return tuple(reversed(path))


def xy(i):
    return (4*(i%W),round((i//W)*554/(H-1)))


def contours_svg(settings,sites,fitted=False):
    from environments import BIOMES
    pins=";".join(f'{s["x"]},{s["y"]},{BIOMES[s["biome"]][1][1:]}' for s in sites.values())
    parts=base(settings,sites)
    parts[0]=parts[0].replace('class="relief"',f'class="relief" data-colors="{pins}"')
    if fitted:
        area=base64.b64encode(regions(settings,list(sites.values()))).decode("ascii")
        palette=",".join(b[1][1:] for b in BIOMES.values())
        parts[0]=parts[0].replace('class="relief"',f'class="relief" data-area="{area}" data-palette="{palette}"')
    return parts

SCRIPT=r"""
document.querySelectorAll('.relief').forEach(img=>{
 const root=img.closest('.atlas'), nx=+img.dataset.width,ny=+img.dataset.height;
 const raw=atob(img.dataset.grid),grid=new Int16Array(nx*ny);
 for(let i=0;i<grid.length;i++)grid[i]=raw.charCodeAt(2*i)+256*raw.charCodeAt(2*i+1);
 const colors=img.dataset.colors.split(';').map(s=>{const [x,y,c]=s.split(',');return [+x,+y,c.match(/../g).map(n=>parseInt(n,16))]});
 const area=img.dataset.area&&atob(img.dataset.area),hue=c=>c.match(/../g).map(n=>parseInt(n,16)),palette=area&&img.dataset.palette.split(',').map(hue);
 const canvas=document.createElement('canvas'),w=canvas.width=1290,h=canvas.height=831;
 const ctx=canvas.getContext('2d'), data=ctx.createImageData(w,h),pix=data.data;
 const z=new Float32Array(w*h);
 for(let y=0;y<h;y++){
   const fy=y*(ny-1)/h, j=Math.floor(fy),v=fy-j;
   for(let x=0;x<w;x++){
     const fx=x*(nx-1)/w,i=Math.floor(fx),u=fx-i,k=j*nx+i;
     z[y*w+x]=(grid[k]*(1-u)+grid[k+1]*u)*(1-v)+(grid[k+nx]*(1-u)+grid[k+nx+1]*u)*v;
   }
 }
 const ramp=[[0,215,211,153],[150,156,186,124],[550,103,151,106],[1000,154,166,109],[1600,192,167,119],[2300,161,132,112],[2900,202,187,164],[3500,244,243,228],[5000,255,255,255]];
 function render(){
  const biomes=root.querySelector('.tint').checked, contours=root.querySelector('.isolines').checked;
  root.classList.toggle("biome",biomes);
  for(let i=0;i<z.length;i++){
    const x=i%w,y=(i-x)/w,v=z[i],gx=z[x?i-1:i]-z[x<w-1?i+1:i],gy=z[y?i-w:i]-z[y<h-1?i+w:i];
    let r,g,b;
    if(v<=0){
      const t=Math.exp(v/540);
      r=25+94*t;g=69+119*t;b=91+95*t;
      if(v>-45){r+=35;g+=25;b+=20}
    }else{
      if(biomes){
        let best=Infinity, c;
        const a=x/1.5-8*Math.sin(y/34.5)-3*Math.sin((x+y)/10.5),d=y/1.5-7*Math.cos(x/40.5)-3*Math.sin((x-y)/9);
        if(area){
          const i=Math.max(0,Math.min(nx-1,Math.round((x/1.5+3*Math.sin(y/9)+2*Math.sin((x+y)/5))/4))),j=Math.max(0,Math.min(ny-1,Math.round((y/1.5+3*Math.cos(x/9))*(ny-1)/554)));
          c=palette[area.charCodeAt(j*nx+i)];
        }
        if(!c)for(const p of colors){let f=(a-p[0])**2+(d-p[1])**2;if(f<best){best=f;c=p[2]}}
        [r,g,b]=c;
      }else{
        let k=1;while(k<ramp.length-1&&ramp[k][0]<v)k++;
        const l=ramp[k-1],u=ramp[k],t=(v-l[0])/(u[0]-l[0]);
        r=l[1]+t*(u[1]-l[1]);g=l[2]+t*(u[2]-l[2]);b=l[3]+t*(u[3]-l[3]);
      }
      const slope=Math.sqrt(gx*gx+gy*gy);
      let shade=1-(gx+gy)*.44/Math.sqrt(4000+slope*slope);
      if(contours && v>110 && Math.abs(v-Math.round(v/250)*250)<Math.min(40,.31*slope))
          shade*=Math.round(v/250)%4===0?.55:.76;
      if(v<30)shade*=.81;
      r*=shade;g*=shade;b*=shade;
    }
    pix[4*i]=r;pix[4*i+1]=g;pix[4*i+2]=b;pix[4*i+3]=255;
  }
  ctx.putImageData(data,0,0);img.setAttribute('href',canvas.toDataURL());
 }
 root.querySelectorAll('.isolines,.tint').forEach(el=>el.onchange=render);
 root.querySelector('.showplaces').onchange=e=>root.classList.toggle('bare',!e.target.checked);
 root.querySelector('.showstops').onchange=e=>root.classList.toggle('nostops',!e.target.checked);
 root.querySelector('svg').addEventListener('pointermove',e=>{
    const box=img.getBoundingClientRect(),x=Math.floor(w*(e.clientX-box.left)/box.width),y=Math.floor(h*(e.clientY-box.top)/box.height);
    if(x>=0&&x<w&&y>=0&&y<h) root.querySelector('output').textContent=Math.round(z[y*w+x]).toLocaleString()+' m';
 });
 render();
});
"""


@lru_cache(maxsize=64)
def positions(seed,form,sea,locations):
    pins=[dict(x=x,y=y,kind=k,biome=b) for x,y,k,b in locations]
    place(pins,dict(seed=seed,form=form,sea=sea))
    return tuple((p["x"],p["y"],p["cell"],p["elevation"]) for p in pins)


def apply(pins,meta,fitted=False):
    if fitted:
        orient(pins,meta)
    original=tuple((p["x"],p["y"],p["kind"],p["biome"] if fitted else None) for p in pins)
    for p,(x,y,i,z) in zip(pins,positions(meta["seed"],meta["form"],meta["sea"],original)):
        p.update(x=x,y=y,cell=i,elevation=z)


def outward_roads(meta,pins):
    """Roads leave this regional map through low, dry points on open borders."""
    if meta["form"] not in ("mainland","coast"):
        return []
    args=meta["seed"],meta["form"],meta["sea"]
    z=grid(*args)[1]
    edges={"North":(range(12,W-12),W),"South":(range(W*(H-1)+12,W*H-12),-W),
           "West":(range(12*W,W*(H-12),W),1),"East":(range(13*W-1,W*(H-12),W),-1)}
    result=[]
    for name,(indices,step) in edges.items():
        choices=[i for i in indices if min(z[i],z[i+step],z[i+2*step])>0]
        if not choices:
            continue
        def distance(i,p):
            x,y=xy(i)
            return hypot(x-p["x"],y-p["y"])
        end=min(choices,key=lambda i:z[i]*.06+min(distance(i,p) for p in pins))
        start=min(pins,key=lambda p:distance(end,p))
        path=route(*args,start["cell"],end+step)
        result.append(dict(side=name,origin=start["id"],path=[xy(i) for i in (*path,end)]))
    return result
