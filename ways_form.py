"""How one way of surviving in a harsh land is written down. See livelihoods.py."""
import re


def W(land,odd,title,how,cost,work,custom,mistake,trade,event,scene):
    """`odd` ways need magic. {p} is the settlement that lives this way.

    `event` is (title, at {a}, at {b}, at {c}, what is behind it, one way, another way, what stays afterward).
    {a} lives this way, {b} is a settlement it deals with, and {c} is a place out in the land.
    `scene` is (title, what you see, what is behind it, one way, another way, what stays afterward)."""
    names=("title","a","b","c","behind","either","other","after")
    return dict(key=re.sub(r"[^a-z]+","-",title.lower()).strip("-"),land=land,odd=odd,title=title,how=how,cost=cost,work=work,
        custom=custom,mistake=mistake,trade=trade,event=dict(zip(names,event,strict=True)),
        scene=dict(zip(("title","scene","behind","one","two","after"),scene,strict=True)))
