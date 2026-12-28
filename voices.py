"""Writers who each have a voice of their own, and a file with everything they have written.

A file holds long stories (SAGAS), events (EVENTS), small stories (TALES), what grows out of finished
stories (RULES) and threads between places (MENTIONS, ITEMS, ENCOUNTERS). The pools take them in. A world
is told by all the voices, or by one: its brief can name a voice, and then nothing from the others is
used, the writer's own stories come first, and the plain ones that belong to nobody fill the gaps.
To add a writer, add a file and name it here, and give the narrator a frame in `narrators.py`.
"""
import voice_evening
import voice_gossip
import voice_saga

VOICES={"the saga teller":voice_saga,"the town gossip":voice_gossip,"the evening storyteller":voice_evening}
PLAIN="the plain teller"
CHOICES={"":"All of them, mixed",PLAIN:"The plain teller",**{k:k[0].upper()+k[1:] for k in VOICES}}
POOLS=("SAGAS","EVENTS","TALES","MENTIONS","ITEMS","ENCOUNTERS")


def gather(pool):
    """One pool from every writer. RULES come as one dict for each of them."""
    found=[getattr(v,pool) for v in VOICES.values()]
    return found if pool=="RULES" else [entry for entries in found for entry in entries]


def entries(file):
    return [e for p in POOLS for e in getattr(file,p)]+[t for texts in file.RULES.values() for t in texts]


# The pools hold the same objects as the files, so an entry can be recognized by what it is.
WRITER={id(e):name for name,file in VOICES.items() for e in entries(file)}


def chosen(brief):
    return brief.get("direction",{}).get("voice","")


def allowed(voice,pool):
    """What a narrator can use from a pool, in the same order. Without a narrator that is everything."""
    return [e for e in pool if WRITER.get(id(e),voice)==voice] if voice else list(pool)


def own(voice,entry):
    return bool(voice) and WRITER.get(id(entry))==voice
