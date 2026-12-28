"""Original regional layouts based on travel constraints in fantasy cartography."""
from math import cos,sin,pi

LAYOUTS={"auto":"Match landscape","pass":"Mountain divide","islands":"Island chain",
         "neck":"Two realms & a narrow border","plain":"Open country"}
PASS=[(254,276),(628,275),(103,388),(270,119),(434,271),(604,119),
      (297,434),(766,179),(95,177),(755,402),(562,442)]
NECK=[(365,175),(515,374),(164,125),(575,106),(433,275),(285,440),
      (745,429),(117,373),(750,155),(134,475),(508,470)]
PASS_EDGES=[(0,4),(4,1),(0,2),(0,3),(1,5),(0,6),(2,6),(1,7),(5,7),(3,8),(8,2),(1,9),(7,9),(9,10),(10,1)]
NECK_EDGES=[(0,4),(4,1),(0,2),(0,3),(1,5),(1,6),(5,7),(8,3),(7,9),(5,9),(1,10),(10,6)]
ISLE_EDGES=[(2,3),(3,0),(0,4),(4,1),(1,5),(6,4),(7,5),(8,2),(9,1),(10,6),(3,5)]
CROSSINGS={
 "pass":("Windglass Pass","Survey a winter trail","Snow blocks the high path in winter. Somebody has to find a lower one that pack animals can use."),
 "islands":("Lantern Strait","Chart a night channel","Ships cannot pass the reef in the dark. Somebody has to measure the depth at low tide and mark a safe way through."),
 "neck":("Treaty Narrows","Map the unmarked ford","When the border gates close, families are cut off from each other. There is said to be a shallow place where they could cross."),
 "plain":("","Survey a second crossing","When the usual way is closed, travelers are stuck. Somebody has to find a way around and mark it.")}
TRAVEL={"pass":"ridge trail","neck":"border road","islands":"sea lane","plain":"country road"}


def islands(sites,rng):
    paths=[]
    for s in sites.values():
        x,y=s["x"],s["y"]
        pts=[]
        offset=rng.random()*6
        for j in range(64):
            a=j*2*pi/64
            radius=1+.14*sin(3*a+offset)+.09*cos(7*a+offset)+rng.uniform(-.08,.08)
            pts.append(f"{int(x+70*radius*cos(a))},{int(y+53*radius*sin(a))}")
        paths.append("M"+" ".join(pts)+"Z")
    for _ in range(65):
        x,y=rng.randrange(20,840),rng.randrange(20,535)
        if all((x-s["x"])**2+(y-s["y"])**2>105**2 for s in sites.values()):
            r=rng.randint(3,10)
            paths.append(f'M{x} {y}q{r} -{2*r} {2*r} 0t-{2*r} 0Z')
    return "".join(paths)


def relief(layout,rng):
    if layout=="pass":
        return "".join(f'<use href="#ridge" transform="translate({int(438+23*sin(y/48)+rng.randint(-19,19))} {y}) scale({rng.uniform(1,1.55):.2f})"/>'
                       for y in range(76,510,11) if abs(278-y)>48)
    if layout=="neck":
        return '<path d="M345 270 Q410 298 505 269" stroke="#a2462a" stroke-width="3" stroke-dasharray="5 5" fill="none"/>'
    return ""
