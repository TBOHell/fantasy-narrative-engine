"""Writers who each have a voice of their own, and a file with everything they have written.

A file holds long stories (SAGAS), events (EVENTS), small stories (TALES), what grows out of finished
stories (RULES) and threads between places (MENTIONS, ITEMS, ENCOUNTERS). The pools take them in, so
one world is told by all the voices. To add a writer, add a file and name it here.
"""
import voice_evening
import voice_gossip
import voice_saga

VOICES={"the saga teller":voice_saga,"the town gossip":voice_gossip,"the evening storyteller":voice_evening}


def gather(pool):
    """One pool from every writer. RULES come as one dict for each of them."""
    found=[getattr(v,pool) for v in VOICES.values()]
    return found if pool=="RULES" else [entry for entries in found for entry in entries]
