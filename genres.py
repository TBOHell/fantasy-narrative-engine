"""What kind of story a world promises, if anybody chose one.

A genre leans on what a world tells. It never fences it in: stories that are at home in it come
first and most often, others still turn up, and only what would break its promise is kept out.
Which stories are at home where is in genre_fits.py. The research is in research/fantasy-genres.md.
"""
from genre_fits import CLASH, HOME

FAVOR=6

# label and line: what somebody reads who has to choose. magic: how much of it suits the genre.
# tone, society: used where the author left these open. leans: more or less of each kind of story, and
# "hard" for those that end badly. themes: one of these leads the main story.
GENRES={
 "epic":dict(label="An epic quest",line="It is larger than you, and it is a long way off.",magic=("classic","high"),tone="epic",
    society=dict(tension="uneasy"),leans=dict(land=.8,wonder=.8,road=.5,feast=-.8),
    themes=("power-has-a-price","small-hands-move-great-things","the-crown-nobody-should-want","the-prophecy-that-was-only-advice","nobody-is-chosen","borrowed-time")),
 "sword":dict(label="Sword and sorcery",line="Thieves, hired hands, old ruins and money that is owed.",magic=("low","classic"),tone="open",
    society=dict(tension="rivals"),leans=dict(quarrel=.8,road=.8,work=.3,family=-.6,feast=-.5,hard=.3),
    themes=("the-tool-that-uses-you","enough-is-a-hard-word","power-has-a-price","the-hero-was-not-there","both-sides-are-lying")),
 "cozy":dict(label="A cozy one",line="Small troubles, good soup, and people who come round.",magic=("low","classic","high"),tone="warm",
    society=dict(tension="peace"),leans=dict(work=.8,love=.8,feast=.7,family=.4),
    themes=("the-kindness-of-a-kitchen","chosen-family","love-is-stubborn","redemption-is-daily-work","everything-is-alive-and-listening")),
 "tale":dict(label="A fairy tale",line="Bargains, warnings, and one door that you should not open.",magic=("classic","high"),tone="wonder",
    society={},leans=dict(wonder=1.2,family=.5,riddle=.3,work=-.5),
    themes=("the-wish-granted-exactly","the-name-you-were-not-given","everything-is-alive-and-listening","beauty-is-a-poor-witness","the-weight-of-a-promise","twins-apart")),
 "gothic":dict(label="A gothic one",line="An old house, an old family, and something that was never settled.",magic=("low","grounded","classic"),tone="dark",
    society={},leans=dict(riddle=.8,family=.7,feast=-.7,road=-.4),
    themes=("the-past-is-not-finished","sins-of-the-house","grief-makes-its-own-weather","forgetting-is-a-kind-of-death","death-is-not-the-enemy")),
 "mystery":dict(label="A mystery",line="Somebody did it, and somebody saw.",magic=("grounded","low","classic"),tone="open",
    society={},leans=dict(riddle=1.3,quarrel=.5,wonder=-.5,feast=-.4),
    themes=("a-useful-lie","history-was-written-by-someone","knowledge-behind-a-locked-door","the-mask-grows-on","the-outsider-sees-clearly","law-and-justice-are-strangers")),
 "folk":dict(label="The old ways",line="A village that does something every year, and does not say why.",magic=("low","grounded","classic"),tone="dark",
    society=dict(belief="ancestors"),leans=dict(land=1,feast=.8,riddle=.4,road=-.4,hard=-.2),
    themes=("the-land-keeps-accounts","fear-builds-the-wall","a-useful-lie","the-outsider-sees-clearly","the-weight-of-a-promise")),
 "court":dict(label="Seals and councils",line="Who will rule, who has the letter, and who is smiling.",magic=("grounded","low","classic"),tone="open",
    society=dict(government="crown",tension="rivals"),leans=dict(quarrel=1.1,riddle=.6,family=.5,land=-.6,wonder=-.5),
    themes=("the-crown-nobody-should-want","the-good-tyrant","law-and-justice-are-strangers","both-sides-are-lying","the-mask-grows-on","sins-of-the-house")),
 "grit":dict(label="A hard one",line="A war is over. Nobody has been paid.",magic=("grounded","low"),tone="bleak",
    society=dict(tension="war"),leans=dict(quarrel=.6,work=.4,wonder=-.7,feast=-.8,hard=.5),
    themes=("after-the-victory","both-sides-are-lying","the-war-nobody-remembers-starting","mercy-is-a-risk","the-enemy-has-a-mother","enough-is-a-hard-word")),
 "hope":dict(label="Building it up again",line="The worst has been. Now there is a bridge to mend.",magic=("grounded","low","classic"),tone="hope",
    society=dict(tension="uneasy"),leans=dict(work=1.1,land=.6,love=.4,riddle=-.4),
    themes=("hope-is-a-discipline","every-ending-feeds-something","redemption-is-daily-work","after-the-victory","chosen-family","the-golden-age-never-was")),
 "comic":dict(label="A funny one",line="Sensible people, in an unreasonable situation.",magic=("grounded","low","classic","high"),tone="open",
    society={},leans=dict(quarrel=.7,feast=.7,work=.4,hard=-2),
    themes=("the-hero-was-not-there","the-prophecy-that-was-only-advice","a-useful-lie","nobody-is-chosen","the-wish-granted-exactly")),
 "voyage":dict(label="Wonders of the road",line="Places that nobody believes in when you come home.",magic=("classic","high"),tone="wonder",
    society={},leans=dict(road=1.1,wonder=1,land=.6,family=-.5,quarrel=-.5),
    themes=("you-cannot-go-home-unchanged","the-outsider-sees-clearly","the-last-of-its-kind","forgetting-is-a-kind-of-death","the-wild-will-outlast-us")),
}
CHOICES={"open":"A bit of everything",**{k:g["label"] for k,g in GENRES.items()}}


def key(brief):
    return brief.get("direction",{}).get("genre","open")


def chosen(brief):
    """The genre of this world, or an empty one that leans nowhere."""
    return GENRES.get(key(brief)) or dict(tone="open",society={},leans={},themes=())


def tone(brief):
    """The author's own outlook comes first."""
    own=brief.get("themes",{}).get("tone","open")
    return chosen(brief)["tone"] if own=="open" else own


def home(brief,entry):
    return key(brief) in HOME.get(entry["title"],())


def breaks(brief,entry):
    return key(brief) in CLASH.get(entry["title"],())


def favor(brief,entry):
    return FAVOR if home(brief,entry) else 1
