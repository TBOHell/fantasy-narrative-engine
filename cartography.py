"""Seeded relief, routes and accessible point-of-interest navigation."""
from html import escape
from math import sin,cos
from random import Random
from atlas import resolve
import geography
import terrain as topo
import discoveries
import environments as env
import gazetteer
import lore, roots, stories, ties, echoes, events, meetings, patterns

STYLE = """
.atlas .extra{cursor:pointer;outline:none}
.atlas .extra.active circle,.atlas .extra:focus circle,.atlas .extra:hover circle{stroke:#fff4c8;stroke-width:3;fill:#402e28aa}
.atlas.bare .pin,.atlas.bare .extra,.atlas.bare .paths,.atlas.nostops .way,.atlas.nowild .wild,.atlas.nosub .sub{display:none}
.atlas .layers{display:flex;gap:6px 12px;flex-wrap:wrap;align-items:center;font-size:13px;padding:8px 12px}
.layers label{margin:0}.layers output{margin-left:auto;font-weight:600}
.atlas .scale{height:9px;background:linear-gradient(to right,#32758c,#8dc4c3 16%,#d7d399 16%,#69966a 34%,#bda775 62%,#a18470 78%,#f5f6ec)}
.atlas.biome .scale,.atlas:not(.biome) .legend.topo{display:none}
.atlas .alt{display:flex;justify-content:space-between;font-size:11px;padding:3px 10px}
.atlas.biome .alt{display:none}
.premise{background:#fbe9bd;border-bottom:3px solid #c98a1b;padding:14px 18px;color:#3d2412}.premise p{font:18px/1.45 Georgia;margin:6px 0 10px}
.atlas .trail{fill:none;stroke:#ffcf4d;stroke-width:4;paint-order:stroke;filter:drop-shadow(0 0 1.5px #3c190a)}
.atlas .beat circle{fill:#ffcf4d;stroke:#5a2a0c;stroke-width:1.4}.atlas .beat text{font:bold 10px Georgia;fill:#4a1f06}.atlas .beat{pointer-events:none}
.atlas .tale text{font:italic bold 14px Georgia;fill:#f6e6ff;stroke:#2b1c33;stroke-width:4px;paint-order:stroke;stroke-linejoin:round}
.atlas .tale.chief text{font-size:18px;fill:#ffd970;stroke:#4a1606}.atlas .tale:hover text,.atlas .tale:focus text,.atlas .tale.active text{fill:#fff}
.atlas.notales .tales{display:none}
.atlas .minor p{margin:10px 0}
.atlas .course{display:none;fill:none;stroke:#e2572b;stroke-width:3;stroke-dasharray:7 4}.atlas .course.on{display:block}
.atlas .course circle{fill:#e2572b;stroke:#fff4d8;stroke-width:1.4;stroke-dasharray:none}.atlas .course text{fill:#fff;stroke:none;font:bold 10px system-ui}

.atlas{margin:18px 0 26px;border:1px solid #c3b898;border-radius:9px;overflow:hidden;background:#f5efdf}
.atlas .toolbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;padding:12px;background:#193e38;color:#fff8df}
.atlas .toolbar strong{font:21px Georgia;margin-right:auto}
.atlas .toolbar select{font-size:14px;width:auto;max-width:100%;border:0;border-radius:4px;color:#193e38}
.atlas svg{display:block;width:100%;height:auto}
.atlas .pin{cursor:pointer;outline:none}
.atlas .pin text{pointer-events:none;font:bold 18px Georgia;paint-order:stroke;stroke:#f8eed4;stroke-width:5px;stroke-linejoin:round;fill:#263c34}
.atlas .pin .marker{fill:#244d43;stroke:#fff4d4;stroke-width:3px}
.atlas .pin .number{fill:white;font:700 17px system-ui;stroke:none}
.atlas .pin:hover .marker,.atlas .pin:focus .marker,.atlas .pin.current .marker{fill:#a64221;stroke:white;stroke-width:4px}
.atlas .pin.current .ring{stroke:#a64221;stroke-width:2.5;fill:#f4b85566}
.atlas .pin.dim{opacity:.32}
.atlas .pin.dim:hover{opacity:1}
.atlas .road{stroke:#955736;stroke-width:2.6;stroke-dasharray:6 5;fill:none}
.atlas .road.active{stroke-width:4;stroke:#a94826;stroke-dasharray:none}
.atlas .places{padding:10px 14px;display:flex;align-items:center;gap:10px;font-size:14px}
.atlas .places select{flex:1;min-width:0}
.scene{border-left:3px solid #aa6934;padding:4px 14px;margin:18px 0;background:#f3ecd9}.atlas .info textarea{font:17px/1.5 Georgia;resize:vertical}.atlas .info{background:#fffaf0;padding:18px;border-top:1px solid #d2c6ac}
.atlas h2{font:26px Georgia;margin:0 0 4px}
.atlas .objective{padding:13px 0;border-top:1px solid #ddd1b6;margin-top:10px}
.atlas .objective p{font-size:17px}
.atlas .objective .why{font:14px/1.5 system-ui;color:#52685e}
.atlas .nearby{font-size:13px;margin:12px 0}
.atlas .nearby button{margin:3px 3px 0 0;padding:4px 9px}
.atlas button.finish{float:right;font-size:12px;margin-left:5px}
.atlas .complete strong{text-decoration:line-through;color:#677d71}
.legend{display:flex;flex-wrap:wrap;gap:5px 13px;padding:10px 14px;font-size:13px}
.legend i{display:inline-block;width:12px;height:12px;border:1px solid #0003;border-radius:3px;margin-right:5px;vertical-align:middle}
.border-story{font:17px/1.4 Georgia;padding:2px 14px 13px}
aside form:has(select[name=diversity] option[value=single]:checked) .palette{display:none}
.atlas .meta{font-size:12px;padding:6px 12px;text-align:center;background:#ede5ce}
.atlas .scroll{overflow:auto}
@media(max-width:600px){.atlas svg{min-width:610px}.atlas .places{flex-wrap:wrap}.atlas .places select{flex-basis:100%}}
"""

SCRIPT = """
document.querySelectorAll('.atlas').forEach(root=>{
 const pins=[...root.querySelectorAll('.pin')], places=root.querySelector('.location'), group=root.querySelector('.group');
 const infos=[...root.querySelectorAll('.info:not(.minor)')];
 const extras=[...root.querySelectorAll('.extra')];
 const details=[...root.querySelectorAll('.minor')];
 const wild=root.querySelector('.showwild');
 if(wild)wild.onchange=()=>root.classList.toggle('nowild',!wild.checked);
 const tales=root.querySelector('.showtales');
 if(tales)tales.onchange=()=>root.classList.toggle('notales',!tales.checked);
 const sub=root.querySelector('.showsub');
 if(sub)sub.onchange=()=>root.classList.toggle('nosub',!sub.checked);
 function select(key) {
    places.value=key;
    extras.forEach(el=>el.classList.toggle('active',el.dataset.extra===key));
    details.forEach(el=>el.hidden=el.dataset.detail!==key);
    root.querySelectorAll('.course').forEach(el=>el.classList.toggle('on',el.dataset.course===key));
    pins.forEach(p=>{
      p.classList.toggle('current',p.dataset.site===key);
      p.setAttribute('aria-pressed',String(p.dataset.site===key));
    });
    infos.forEach(p=>p.hidden=p.dataset.site!==key);
    root.querySelectorAll('.road').forEach(p=>p.classList.toggle('active',p.dataset.ends.split(' ').includes(key)));
    const pin=pins.find(p=>p.dataset.site===key), scroll=root.querySelector('.scroll');
    if(pin && scroll.scrollWidth>scroll.clientWidth) {
      scroll.scrollLeft+=pin.getBoundingClientRect().x-scroll.getBoundingClientRect().x-scroll.clientWidth/2+pin.getBoundingClientRect().width/2;
    }
 }
 function filter(){
   const owner=group.value;
   infos.forEach((info,i)=>{
     const cards=[...info.querySelectorAll('.objective')];
     cards.forEach(c=>c.hidden=!!owner && c.dataset.owner!==owner);
     const dim=cards.every(c=>c.hidden);
     pins[i].classList.toggle('dim',dim);
     places.options[i].disabled=dim;
   });
   if(places.selectedIndex<0 || places.selectedOptions[0].disabled) select([...places.options].find(o=>!o.disabled).value);
   else select(places.value);
 }
 function visit(key){
    if([...places.options].find(o=>o.value===key).disabled){group.value='';filter()}
    select(key);
 }
 pins.forEach(p=>{
   p.addEventListener('click',()=>visit(p.dataset.site));
   p.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();visit(p.dataset.site)}});
 });
 root.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>{
    if(b.hasAttribute('data-relation')){group.value='';filter()}
    visit(b.dataset.go);
 }));
 extras.forEach(p=>{
   p.addEventListener('click',()=>select(p.dataset.extra));
   p.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();select(p.dataset.extra)}});
 });
 const form=root.closest('form');
 if(form){
   let dirty=false;
   const saved=form.querySelector('button[value=save]');
   const update=()=>{
      dirty=[...root.querySelectorAll('textarea')].some(t=>t.value!==t.defaultValue);
      if(dirty) saved.disabled=false;
      root.querySelectorAll('.page-save').forEach(b=>b.disabled=saved.disabled);
   };
   root.addEventListener('input',update);
   form.addEventListener('submit',()=>{dirty=false});
   window.addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue=true}});
   update();
 }
 group.addEventListener('change',filter);
 places.addEventListener('change',()=>select(places.value));
 filter();
});
"""


SCRIPT+=topo.SCRIPT


def draw_map(sites,terrain,seed,layout="plain",meta=None,markers=""):
    rng=Random("relief:"+seed)
    desert=terrain=="desert"
    land={"tundra":"#e6e9e1","desert":"#efd39a","forest":"#cdd5a4","peaks":"#d5cfb8"}.get(terrain,"#e8dbb7")
    svg=['<svg viewBox="0 0 860 554" aria-label="Regional map" xmlns="http://www.w3.org/2000/svg">',
         '<defs><pattern id="waves" width="46" height="18" patternUnits="userSpaceOnUse"><path d="M3 8q7 -4 14 0t14 0" fill="none" stroke="#d7e7da" opacity=".44"/></pattern>',
         '<g id="pine"><path d="M0 0v-14" stroke="#515e40" stroke-width="2"/><path d="M-7 -4L0 -20 7 -4Z" fill="#668365" stroke="#42634f"/><path d="M0 -19V-5H6Z" fill="#466750"/></g>',
         '<g id="ridge"><path d="M-23 0L-8 -16 -1 -32 12 -12 24 0" fill="#c5b99b" stroke="#7f745c" stroke-width="1.6"/><path d="M-1 -31L12 -12 22 0 2 -6Z" fill="#93886e"/><path d="M-9 -15L-1 -32 9 -17 2 -20 -1 -16 -4 -20Z" fill="#fff4d6"/></g></defs>',
         '<rect width="860" height="554" fill="#91baba"/><rect width="860" height="554" fill="url(#waves)"/>']
    relief=(meta or {}).get("topography")
    if relief:
        svg.extend(topo.contours_svg(relief,sites,bool(meta.get("stories"))))
        svg.append('<g class="paths">')
        for stop in meta["stops"]:
            d="M"+" ".join(f"{x},{y}" for x,y in stop["path"])
            svg.append(f'<path d="{d}" stroke="#fff0ca" fill="none" stroke-width="4"/><path d="{d}" class="road" data-ends="{stop["source"]} {stop["target"]}"/>')
        for leave in meta.get("beyond",[]):
            d="M"+" ".join(f"{x},{y}" for x,y in leave["path"])
            svg.append(f'<path d="{d}" stroke="#fff0ca" fill="none" stroke-width="4"/><path d="{d}" class="road beyond" data-ends="{leave["origin"]}"><title>{leave["side"]} road · continues beyond this map</title></path>')
        svg.append("</g>"+markers)
    else:
        # The broad coast keeps all pins inland, with independent coves on each seed.
        coast=[]
        for x in range(0,861,10):
            coast.append((x,int(40+17*sin(x/60)+rng.uniform(-12,12))))
        for y in range(50,511,10):
            coast.append((int(832+10*sin(y/27)+rng.uniform(-8,8)),y))
        for x in range(860,-1,-10):
            coast.append((x,int(518+11*cos(x/49)+rng.uniform(-7,7))))
        for y in range(510,39,-10):
            coast.append((int(28+9*cos(y/28)+rng.uniform(-9,9)),y))
        if layout=="neck":
            coast=[(int(x+(1 if x<430 else -1)*335*max(0,1-abs(277-y)/88)),y) for x,y in coast]
        shore="M"+" ".join(f"{x},{y}" for x,y in coast)+"Z"
        if layout=="islands":
            shore=geography.islands(sites,rng)
        svg.append(f'<clipPath id="inland"><path d="{shore}"/></clipPath>')
        for width,color in [(17,"#b7d2c4"),(7,"#f7eac8"),(2,"#776f54")]:
            svg.append(f'<path d="{shore}" fill="{land}" stroke="{color}" stroke-width="{width}"/>')
        svg.append('<g clip-path="url(#inland)">')
        regional=all("biome" in s for s in sites.values())
        if regional:
            env_rng=Random("biome-art:"+seed)
            svg.append(env.paint(sites,env_rng))
        for _ in range(400):
            x,y=rng.randint(48,810),rng.randint(76,490)
            svg.append(f'<path d="M{x} {y}q4 -3 9 0" fill="none" stroke="#9b8656" opacity=".21"/>')
        for x in (() if layout=="islands" else (222,460,630)):
            path=f'M{x} 54 q-80 80 7 160 t-7 177 q-39 54 -10 134'
            if terrain=='isles':
                width=24
            else:
                width=2 if desert else 6
            svg.append(f'<path d="{path}" fill="none" stroke="#80afb0" stroke-width="{width}"/>')
        for n in range(0 if regional else (24 if terrain=="forest" else 16)):
            cx,cy=rng.randint(87,767),rng.randint(97,462)
            mountains=n%3==0 or terrain=="peaks" and n%2==0
            for _ in range(6 if mountains else 13):
                x,y=cx+rng.randint(-48,48),cy+rng.randint(-24,24)
                if any(abs(x-s["x"])<66 and abs(y-s["y"])<43 for s in sites.values()):
                    continue
                if desert and not mountains:
                    svg.append(f'<path d="M{x} {y}q15 -10 26 0" stroke="#be945e" fill="none"/>')
                else:
                    icon="ridge" if mountains else "pine"
                    svg.append(f'<use href="#{icon}" transform="translate({x} {y}) scale({rng.uniform(.64,1.2):.2f})"/>')
        svg.append(geography.relief(layout,rng)+"</g>")
        for key,s in sites.items():
            for end in s["exits"]:
                if end<key:
                    continue
                t=sites[end]
                d=f'M{s["x"]} {s["y"]} Q{(s["x"]+t["x"])//2+rng.randint(-40,40)} {(s["y"]+t["y"])//2+rng.randint(-40,40)} {t["x"]} {t["y"]}'
                svg.append(f'<path d="{d}" fill="none" stroke="#f5ebc9" stroke-width="6"/><path class="road" d="{d}" data-ends="{key} {end}"/>')
    svg.append('<g transform="translate(789 50)" fill="#274940"><text y="-24" text-anchor="middle" font-size="15">N</text><path d="M0 -20L8 12 0 5 -8 12Z"/></g>')
    for i,(key,s) in enumerate(sites.items(),1):
        name=escape(s["name"])
        label_y=38 if s["y"]<424 else -28
        size=' textLength="154" lengthAdjust="spacingAndGlyphs"' if len(name)>16 else ''
        svg.append(f'''<g transform="translate({s["x"]} {s["y"]})" class="pin" data-site="{key}" role="button" tabindex="0" aria-label="{name}">
        <title>{name} · {s["kind"]}</title><circle class="ring" r="23" fill="transparent"/>
        <circle class="marker" r="17"/><text class="number" text-anchor="middle" y="6">{i}</text>
        <text text-anchor="middle" y="{label_y}"{size}>{name}</text></g>''')
    return "".join(svg)+"</svg>"


def go(key,name):
    return f'<button type="button" class="small" data-go="{key}">{escape(name)} ↗</button>'


def linked(web,key):
    """Relationships and clues that lead away from one place."""
    around=[(t,p) for t,p in web.around(key)]+[(t,None) for t in web.loyal(key)]
    text=""
    for title,items in (("Ties &amp; secrets",around),("Clues",web.leads(key))):
        if items:
            text+=f'<div class="nearby"><b>{title}</b>'+"".join(
                f'<p>{escape(t)} {go(p,web.name(p)) if p and p!=key else ""}</p>' for t,p in items)+"</div>"
    return text


def swap(key,live):
    """Exchange one theme, turn, land or feature for another."""
    return f'<button class="small" name="action" formaction="/#atlas" value="swap.{key}">⇄ Swap</button>' if live else ""


def happenings(meta,rows,web,book,key,live):
    """What sets a place apart, links to other small places, then the events that can happen here."""
    text="".join(f'<div class="nearby"><b>{escape(title)}</b><p>{escape(line)} {go(story,"The story") if story else ""} {swap(item,live)}</p></div>'
                 for title,line,story,item in patterns.Reader(rows,meta).at(key))
    found=echoes.found(meta,rows,web,key)
    if found:
        text+='<div class="nearby"><b>Connections</b>'+"".join(
            f"<p><small>{echoes.TITLES[kind]}</small><br>{escape(line)} {go(p,web.name(p))}</p>" for kind,line,p in found)+"</div>"
    scenes=meetings.Book(rows,meta)
    for k in scenes.at(key):
        m=scenes.tell(k)
        text+=(f'<details class="nearby"><summary><b>{escape(m["title"])}</b></summary><p>{escape(m["scene"])}</p><p>{escape(m["behind"])}</p>'
               +"".join(f"<p><b>{escape(label)}.</b> {escape(line)}</p>" for label,line in m["ways"].values())+f'<p>{escape(m["after"])}</p></details>')
    series=book.at(key)
    if series:
        text+=f'<details class="nearby" open><summary><b>What can happen here</b> · {len(series)} events</summary><ol>'+"".join(
            f"<li>{escape(line)} {go(k,title)}</li>" for k,title,line in series)+"</ol></details>"
    return text


def courses(book,spots):
    """A map line and a panel for each event."""
    lines=panels=""
    for key,e in book.events.items():
        t=book.tell(key)
        at=[spots[k] for k in e["places"]]
        path=" ".join(f"{x},{y}" for x,y in at)
        lines+=f'<g class="course" data-course="{key}"><path d="M{path}"/>'+"".join(
            f'<g transform="translate({x+13} {y-13})"><circle r="8"/><text y="4" text-anchor="middle">{n}</text></g>' for n,(x,y) in enumerate(at,1))+"</g>"
        panels+=(f'<div hidden class="info minor" data-detail="{key}"><small>An event in three places</small><h2>{escape(t["title"])}</h2><ol>'
            +"".join(f"<li>{escape(line)} {go(k,book.rows[k]['label'])}</li>" for k,line in t["steps"])+"</ol>"
            +"".join(f'<p>{escape(line)} {go(k,book.rows[k]["label"]) if k else ""}</p>' for line,k in t["people"])
            +discoveries.folded(t["kept"])
            +"".join(f"<p>{escape(line)} {go(k,'Open')}</p>" for k,line in t["follows"])+"</div>")
    return lines,panels


def themed(themes,live):
    """The themes of a world, each with its question and where it shows."""
    return "".join(f'<p><b>{escape(t["title"])}</b><br>{escape(t["idea"])} <i>{escape(t["question"])}</i></p>'
                   +"".join(f"<p>{escape(line)} {go(k,'Show')}</p>" for k,line in t["signs"])+swap(t["id"],live) for t in themes)


def headline_story(tales,live):
    main=tales[0]
    steps="".join(f'<li>{escape(text)} {go(place,"Show")}</li>' for place,_,text in main["beats"])
    others=" ".join(go(t["id"],t["title"]) for t in tales[1:])
    return f'''<div class="premise"><small>The main story</small><h2>{escape(main["title"])}</h2><p>{escape(main["premise"])}</p>
    {go(main["id"],"Read the story")}<details><summary>Four steps</summary><ol type="I">{steps}</ol></details>
    {"<details><summary>Main theme: "+escape(main["themes"][0]["title"])+"</summary>"+themed(main["themes"],live)+"</details>" if main["themes"] else ""}
    {"<div class=nearby>Regional stories<br>"+others+"</div>" if others else ""}</div>'''


def tell(doc,meta,tales,web,live):
    """Story path and titles for the map, and a panel for each story."""
    spots={p["id"]:(p["x"],p["y"]) for k in ("sites","wild","stops","districts","nooks") for p in meta.get(k,[])}
    beats=[spots[p] for p,_,_ in tales[0]["beats"]]
    path=""
    for (a,b),(x,y) in zip(beats,beats[1:]):
        path+=f'<path class="trail" d="M{a} {b}Q{(a+x)/2-(y-b)*.12:.0f} {(b+y)/2+(x-a)*.12:.0f} {x} {y}"/>'
    titles=""
    for (x,y),n in zip(beats,("I","II","III","IV")):
        titles+=f'<g class="beat" transform="translate({x+16} {y-16})"><circle r="9"/><text y="4" text-anchor="middle">{n}</text></g>'
    panels=""
    rows=web.rows
    for t in tales:
        title=escape(t["title"])
        titles+=(f'<g class="extra tale{" chief" if t["main"] else ""}" role="button" tabindex="0" aria-label="{title}" data-extra="{t["id"]}" '
                 f'transform="translate({t["x"]} {t["y"]})"><title>{escape(t["short"])}</title><text text-anchor="middle">{"★ " if t["main"] else ""}{title}</text></g>')
        text=f'<div hidden class="info minor" data-detail="{t["id"]}"><small>{"The main story" if t["main"] else "Regional story"}</small><h2>{title}</h2>'
        text+=f'<p>{escape(t["text"])}</p>'+(f'<p>{escape(t["bridge"])}</p>' if t.get("bridge") else "")
        text+="".join(f'<p><b>{escape(name)}</b><br>{escape(line)}</p>' for name,line in t["life"])+(swap(t["id"],live) if t["swap"] else "")
        text+="".join(f'<p><b>{escape(name)}</b><br>{escape(line)} {go(place,web.name(place))}</p>' for place,name,line in t["beats"])
        text+=f'<p>{escape(t["witness_text"])} {go(web.home[t["witness"]],web.name(web.home[t["witness"]]))}</p>'
        if t["land"]:
            text+=f'<div class="scene"><small>{escape(t["land"][0])}</small><p>{escape(t["land"][1])} {escape(t["land"][2])}</p>{swap(t["land"][3],live)}</div>'
        if t["turns"]:
            text+="<h3>Turns this story could take</h3>"
        for stage,name,line,choice,place,item in t["turns"]:
            text+=f'<p><small>{stage}</small><br><b>{escape(name)}</b><br>{escape(line)} <i>{escape(choice)}</i> {go(place,web.name(place))} {swap(item,live)}</p>'
        for p in t.get("plots",[]):
            text+=f'<div class="scene"><small>{escape(p["title"])}</small><p>{escape(p["text"])}</p>{" ".join(go(k,web.name(k)) for k in p["places"])}</div>'
        text+=discoveries.notes(rows,t["page"],live)
        panels+=text+"</div>"
    return ('<g class="tales">'+path+"</g>",'<g class="tales">'+titles+"</g>"),panels


def panel(doc,trace,focus=None,live=True):
    atlas=(trace.get("graph") or {}).get("atlas")
    if not atlas:
        return ""
    sites,groups=resolve(doc,atlas)
    layout=atlas.get("layout","plain")
    web=ties.Web(doc,atlas) if atlas.get("web") else None
    tales=stories.overview(doc,atlas,web) if web else []
    book=events.Book(web.rows,atlas,web) if web else None
    choices=''.join(f'<option value="{k}">{escape(v)}</option>' for k,v in groups.items())
    place_options=''.join(f'<option value="{k}" {"selected" if k==focus else ""}>{i}. {escape(v["name"])}</option>'
                          for i,(k,v) in enumerate(sites.items(),1))
    markers,panels=discoveries.panel(doc,atlas,sites,groups,live,
        lambda key:linked(web,key)+happenings(atlas,web.rows,web,book,key,live) if web else "")
    lead=""
    if tales:
        art,texts=tell(doc,atlas,tales,web,live)
        markers=art[0]+markers+art[1]
        panels+=texts
        lead=headline_story(tales,live)
    if book:
        lines,texts=courses(book,{p["id"]:(p["x"],p["y"]) for k in ("sites","wild","stops","districts","nooks") for p in atlas.get(k,[])})
        markers+=lines
        panels+=texts
    layers=""
    relief=atlas.get("topography")
    if relief:
        rows={r["record_id"]:r for r in doc["record_snapshot"]}
        for item in atlas["stops"]+atlas["wild"]:
            key=item["id"]
            icon="◆" if "path" in item else "✦"
            place_options+=f'<option value="{key}" {"selected" if key==focus else ""}>{icon} {escape(rows[key]["label"])}</option>'
        for item in atlas.get("districts",[]):
            key=item["id"]
            place_options+=f'<option value="{key}" {"selected" if key==focus else ""}>{"❧" if item.get("aside") else "▪"} {escape(sites[item["parent"]]["name"])} · {escape(rows[key]["label"])}</option>'
        for item in atlas.get("nooks",[]):
            key=item["id"]
            place_options+=f'<option value="{key}" {"selected" if key==focus else ""}>▫ {escape(rows[item["parent"]]["label"])} · {escape(rows[key]["label"])}</option>'
        for t in tales:
            place_options+=f'<option value="{t["id"]}">{"★" if t["main"] else "☆"} {escape(t["title"])}</option>'
        for key in book.events if book else ():
            place_options+=f'<option value="{key}">⚑ {escape(book.title(key))}</option>'
        local=f'<label><input class="showsub" type=checkbox checked>▪ {len(atlas["districts"])} local sites</label>' if atlas.get("districts") else ""
        roll='<button class="small" name="action" value="terrain" formaction="/#atlas">⚄ Randomize terrain</button>' if live else ""
        layers=f"""<div class="layers">{roll}<output>Peak {relief["peak"]:,} m</output></div>
        <div class="scale"></div><div class="alt"><span>Deep sea</span><span>0 m</span><span>550</span><span>1,600</span><span>2,300</span><span>3,500 m</span></div>
        <div class="layers"><label><input class="isolines" type=checkbox checked>250 m contours</label>
        <label><input class="tint" type=checkbox{" checked" if tales else ""}>Environments</label>
        {"<label><input class=showtales type=checkbox checked>★ Stories</label>" if tales else ""}
        <label><input class="showplaces" type=checkbox checked>Places</label>
        <label><input class="showstops" type=checkbox checked>◆ {len(atlas["stops"])} stops</label>
        <label><input class="showwild" type=checkbox checked>✦ {len(atlas["wild"])} discoveries</label>{local}</div>"""
    done=sum(g["status"]=="done" for s in sites.values() for g in s["goals"])
    legend=""
    regions=atlas.get("regions")
    if regions:
        colors=dict.fromkeys(s["biome"] for s in sites.values())
        legend='<div class="legend">'+"".join(f'<span><i style="background:{env.BIOMES[k][1]}"></i>{env.BIOMES[k][0]}</span>' for k in colors)+'</div>'
        if regions["cause"]:
            legend+=f'<div class="border-story">{env.BORDERS[regions["cause"]]}</div>'
    if relief:
        legend=legend.replace('class="legend"','class="legend topo"')
    headline=topo.FORMS[relief["form"]] if relief else geography.LAYOUTS[layout]
    html=[f'''<div class="atlas" id="atlas">{lead}<div class="toolbar"><strong>{headline}</strong>
    <select class="group" aria-label="Filter by faction"><option value="">All factions &amp; entities</option>{choices}</select></div>
    <div class="scroll">{draw_map(sites,atlas["terrain"],trace["brief"]["seed"],layout,atlas,markers)}</div>{layers}
    {legend}<div class="meta">{len(sites)} places · {len(atlas["roads"])} routes · {len(groups)} actors · {done} of {len(atlas["goals"])} objectives complete</div>
    <div class="places"><b>Explore</b><select name="focus" class="location" aria-label="Point of interest">{place_options}</select></div>''']
    html.append(panels)
    for key,site in sites.items():
        region=" · "+env.BIOMES[site["biome"]][0] if "biome" in site else ""
        if "elevation" in site:
            region+=f' · {site["elevation"]:,} m'
        html.append(f'<div class="info" data-site="{key}" hidden><small>{site["kind"]}{region}</small><h2>{escape(site["name"])}</h2><div class="why">{escape(site["description"])}</div>')
        html.append(gazetteer.panel(site,live))
        _,life=lore.page(atlas,rows,key,site["description"])
        if life:
            html.append('<details class="life" open><summary>Daily life</summary>'+"".join(
                f'<p><small>{title}</small><br>{escape(text)} {go(to,rows[to]["label"]) if to else ""}</p>' for title,text,to in life)+"</details>")
        deeper=roots.at(atlas,rows,key)
        q=roots.quarrel(atlas,rows,key)
        if deeper:
            html.append(f'<details class="life"><summary>{roots.HEAD}</summary>'+"".join(
                f"<p><small>{title}</small><br>{escape(text)}</p>" for title,text in deeper)
                +(f'<p><small>{roots.QUARREL}: {escape(q["title"])}</small><br>{escape(q["text"])}</p>'+discoveries.folded(q["kept"]) if q else "")+"</details>")
        if web:
            for t in tales:
                if key in t["places"]:
                    html.append(f'<div class="nearby">{escape(t["text"])} {go(t["id"],t["title"])}</div>')
            html.append(linked(web,key)+happenings(atlas,web.rows,web,book,key,live))
        nearby=[p for p in atlas.get("districts",[]) if p["parent"]==key]
        if nearby:
            html.append('<div class="nearby">Sites to explore<br>'+"".join(
                f'<button type="button" class="small" data-go="{p["id"]}">{"❧ " if p.get("aside") else ""}{escape(rows[p["id"]]["label"])} ↗</button> ' for p in nearby)+"</div>")
        for g in site["goals"]:
            complete=g["status"]=="done"
            button=""
            if live:
                button=f'<button class="finish" name="action" formaction="/#atlas" value="toggle.{g["id"]}">{"Reopen" if complete else "Complete"}</button>'
            relations = "".join(f'<div class="nearby">{edge["relation"]} · {escape(edge["owner"])}'
                                f'<button type="button" class="small" data-go="{edge["site"]}" data-relation>'
                                f'{"✓ " if edge["done"] else ""}{escape(edge["title"])} ↗</button></div>'
                                for edge in g["related"])
            html.append(f'''<div data-owner="{g["owner"]}" class="objective {"complete" if complete else ""}">{button}
            <small>{escape(groups[g["owner"]])}</small><br><strong>{escape(g["title"])}</strong>
            <p>{escape(g["reason"])}</p><div class="why">{escape(g["context"])}</div>{relations}</div>''')
        html.append('<div class="nearby">Connected places<br>'+''.join(
            f'<button type="button" class="small" data-go="{k}">{escape(sites[k]["name"])} ↗</button>{escape(site.get("crossings",{}).get(k,""))}<br>' for k in site["exits"])+'</div></div>')
    return "".join(html)+'</div>'


def pictures(doc,trace):
    """Maps for the compiled document. The whole map is drawn once; close-ups look at the same drawing."""
    meta=(trace.get("graph") or {}).get("atlas") or {}
    if not meta:
        return lambda name:""
    sites,groups=resolve(doc,meta)
    web=ties.Web(doc,meta) if meta.get("web") else None
    markers=discoveries.panel(doc,meta,sites,groups,False)[0]
    if web:
        tales=stories.overview(doc,meta,web)
        path,titles=tell(doc,meta,tales,web,False)[0]
        markers=path+markers+titles
    whole=draw_map(sites,meta["terrain"],trace["brief"]["seed"],meta.get("layout","plain"),meta,markers)
    start=whole.index(">")+1
    whole=whole[:start]+'<g id="worldmap">'+whole[start:].replace("</svg>","</g></svg>")
    # Nothing on paper can be pressed.
    whole=whole.replace(' role="button" tabindex="0"',"")
    def frame(svg):
        return f'<div class="atlas{" biome" if web else ""}">{svg}</div>'
    def show(name):
        if name=="world":
            return frame(whole)
        if name=="ties":
            at={k:(p["x"],p["y"]) for k,p in sites.items()}
            lines=""
            for n,(a,kind,b,_) in enumerate(web.edges):
                (x,y),(s,t)=at[web.home[a]],at[web.home[b]]
                bend=.1+n%4*.05
                lines+=f'<path d="M{x} {y}Q{(x+s)/2-(t-y)*bend:.0f} {(y+t)/2+(s-x)*bend:.0f} {s} {t}" fill="none" stroke="{ties.COLORS[kind]}" stroke-width="3"/>'
            return frame(f'<svg viewBox="0 0 860 554" aria-label="Ties between people"><use href="#worldmap" opacity=".55"/>{lines}</svg>')
        p=sites[name[5:]]
        w,h=250,161
        x,y=min(max(p["x"]-w/2,0),860-w),min(max(p["y"]-h/2,0),554-h)
        return frame(f'<svg viewBox="{x:g} {y:g} {w} {h}" aria-label="{escape(p["name"])}"><use href="#worldmap"/></svg>')
    return show


def standalone(doc,trace,style):
    title=escape(trace["brief"]["title"])
    return f"""<!doctype html><html lang=en><meta charset=utf-8>
    <meta name=viewport content="width=device-width,initial-scale=1"><title>{title} · Atlas</title>
    <style>{style}{STYLE}main{{max-width:960px}}</style>
    <main><header><strong>Worldbook</strong><small>Travel atlas</small></header>
    <h1>{title}</h1>Select a numbered place or filter by faction. Follow a route or linked objective to explore.
    {panel(doc,trace,live=False)}</main><script>{SCRIPT}</script></html>"""
