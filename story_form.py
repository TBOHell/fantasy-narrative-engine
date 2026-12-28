"""The shape of a long story, an event, a small story and an aftermath, for writers who keep a file of their own.

What the parts mean is explained in `sagas`, `happenings`, `sidestories` and `aftermaths`.
"""


def S(title,hook,needs,steps,ends,gate,secret,odd=False):
    return dict(title=title,hook=hook,needs=dict(zip("abcd",needs)),odd=odd,gate=gate,secret=secret,ends=ends,
                steps={k:dict(at=v[0],text=v[1],choices=[list(c) for c in v[2:]]) for k,v in steps.items()})


def E(title,a,b,c,behind,either,other,after,odd=False):
    return dict(title=title,odd=odd,steps=[a,b,c],behind=behind,either=either,other=other,after=after)


def T(kind,name,story,ask,truth,either,other,grows,odd=False):
    return dict(kind=kind,name=name,ground="",odd=int(odd),story=story,ask=ask,truth=truth,either=either,other=other,grows=grows)


def G(title,text,one,two):
    return dict(title=title,text=text,one=list(one),two=list(two))
