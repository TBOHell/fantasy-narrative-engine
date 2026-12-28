"""One thread from every smaller place to somewhere else: a mention, an object or a person.

None of these carries the main story. They let someone who has visited one place recognize
something in another. Each has a text for both ends, because it can be found from either side.
"""
from random import Random
from composer import record,link
from events import fill
from semantics import check,payload
import voices

DENSITY={"few":"A few · half the smaller places","each":"One for every smaller place","many":"Two for every smaller place"}
TITLES={"mention":"A mention","item":"An object","encounter":"Someone you may meet"}

# (found here, found there)
MENTIONS=[
 ("Somebody has scratched “ask at {there}” into the wall, low down, where a small child would write it.","People remember a child who came here alone last year, asking the way to {here}. The child was looking for their mother."),
 ("Somebody counted the days on this wall. The last line says, “Gone to {there}, back by dark.” It is covered in years of dust.","A coat has been hanging here for years. Its owner walked over from {here} one day, left in a hurry, and never came back for it."),
 ("People here tell a joke about how stupid everybody is at {there}. Not everybody laughs.","People here know the joke that they tell about this place at {here}. They have a better one about {here}, and tell it to you."),
 ("A soup recipe is pinned up here. The last line says, “Not as good as at {there}.”","A cook used to make a famous soup here, and moved away to {here} after a quarrel. People still miss the soup."),
 ("Two names are carved here side by side, with the words, “We will meet at {there}, in the spring.”","Two names are carved here. One of them has been cut out. The same two names can still be read at {here}."),
 ("People here sing a song about {there}. Everybody goes silent for the third line, because nobody remembers it.","People here know the line that is missing from the song they sing at {here}. It is the name of a girl who drowned."),
 ("Somebody has drawn a map here in charcoal. {there} is drawn much too large, and everything else is tiny.","The person who drew the charcoal map at {here} grew up in this place, and still misses it."),
 ("A letter that says sorry has been left here. It was written at {there}, and does not say who it is for.","Somebody here has tried eleven times to write a letter to say sorry. They left the best one at {here}, and are hoping that the right person will find it."),
 ("People here can see the morning smoke from {there}, and get up by it. This week it has been an hour late.","The person who lights the first fire here has been sleeping badly, and gets up late. They do not know that people at {here} get up by their smoke."),
 ("Somebody has left a list of places that they want to see before the winter. They are all crossed out except {there}.","A traveler ate here last week, and said that this was the last place on their list. They had written the list at {here}."),
 ("Two old people here are arguing about whether it ever snowed at {there}. They argue about it every week, and enjoy it.","It did snow here once, and somebody has a letter that proves it. They have not sent it to {here}, because it would spoil two old people’s favorite argument."),
 ("There is a signpost to {there} here, and somebody has turned it so that it points at the ground.","Few people come here from {here}. The ones who do complain that somebody has turned the signpost."),
 ("People here say a short prayer for anybody who is going to {there}, because the road is dangerous.","There is a grave here for a traveler from {here} who died on the road. Nobody knew their name."),
 ("There is a bet on here: the first person to bring back a stone from {there} wins a cheese.","There is a hole in the wall here, because visitors from {here} keep taking stones. They say that it is for a bet about a cheese."),
 ("A child’s height is marked on the wall here, once a year. The marks stop at nine years old, with the words, “Moved to {there}.”","A child’s height is marked here from ten years old and up. Beside the first mark it says, “The rest are at {here}.”"),
 ("Somebody has written a lesson for the children here: how far it is to {there}, and how much water to carry.","The children who walk here from {here} always bring exactly the right amount of water. They say that they learned it from a wall."),
 ("People here tell a story about a huge dog that walked all the way home from {there}. The dog gets bigger every year.","The dog in the story that they tell at {here} is buried in this place. It was quite small."),
 ("There is an old bill here from a shop at {there}, for one lamp, one blanket and a great deal of blue paint.","Almost every door here is painted blue. The painter left for {here} before the last one was done."),
]
ITEMS=[
 ("A well-made glove for the left hand is lying here. Somebody has lost it.","The right-hand glove of a good pair is nailed up here, in case its owner comes back. The left one is at {here}."),
 ("There is a small brass key here on a red thread. It does not fit any lock nearby.","There is a small locked box here, with a piece of red thread caught in the hinge. The key is at {here}."),
 ("Half of a painted plate is on a shelf here. It shows a bird, but the head is missing.","Half of a painted plate hangs here, and shows the head of a bird. The other half is at {here}."),
 ("There is a storybook here with the last page torn out. The bookmark comes from {there}.","The last page of a story is here, folded into a paper boat. The rest of the book is at {here}."),
 ("A child’s wooden horse is here. It has only three of its four wheels.","There is a small wooden wheel here in a dish of buttons. It belongs to a toy horse at {here}."),
 ("There is a compass here that does not point north. Somebody has fixed the needle so that it always points to {there}.","A compass used to hang on the wall here. It was lent to somebody at {here}, so that they could always find their way back."),
 ("There is a wedding ring here in a jar of nails. Inside it are the words, “Ask me again.”","Somebody here wears a ring with the words, “Yes, this time.” The ring that goes with it was lost, and is at {here}."),
 ("There is a letter here that was never delivered. It is addressed to {there}, and it is very old.","People here have been waiting years for an answer to an important question. The letter with the answer never arrived. It is still at {here}."),
 ("Three black chess pieces are here, and one of them is the queen. The rest of the set is missing.","There is a chess set here with three pebbles in place of the missing black pieces. The real ones are at {here}."),
 ("There is a lantern here with one pane of green glass. The glass has a letter painted on it.","A row of colored panes here has one letter painted on each, and spells a word. The green one is missing. It is in a lantern at {here}."),
 ("There is a walking stick here with forty notches, one for each time that its owner walked to {there}.","There are forty stones here in a row. Somebody who walked over from {here} put one down on every visit."),
 ("There is a bell here, packed in straw. It cannot ring, because the clapper is missing.","People here use a heavy piece of iron to hold a door open. It is the clapper of a bell, and the bell is at {here}."),
 ("There is a tin of seeds here, with a label that says, “For her garden, at {there}.” They would still grow.","There is an empty flower bed here, and somebody waters it every spring. They were promised seeds that never came. The seeds are at {here}."),
 ("There is a pair of reading glasses here. Somebody left them behind.","Somebody here has stopped reading aloud in the evenings, and will not admit that they have lost their glasses. They left them at {here}."),
 ("There is a coil of good rope here, with a tag that says, “Borrowed from {there}. Sorry.”","People here keep a list of everything they have lent. One rope is underlined three times. It is at {here}."),
 ("There is a small picture here of somebody laughing. On the back it says, “Before I went to {there}.”","There is a picture here of somebody with a sad, tired face. In a picture at {here} the same person is laughing."),
 ("There is a flute here that has been mended with silver. Somebody left it where it would stay dry.","A silversmith here once mended a flute, and was never told who it was for. The flute is at {here}."),
 ("There is a bundle of clean bandages here, tied with an unusual knot. A note says, “For whoever needs them next.”","A healer taught people here to tie an unusual knot, and then moved on. The same knot can be seen on a bundle of bandages at {here}."),
]
ENCOUNTERS=[
 ("{who} of {home} comes here on their days off, because nobody here needs anything from them. They are happy to talk, but not about work.","People here often see {who} of {home} walking back from {here}, and say that they are always in a better mood afterward."),
 ("{who} of {home} is looking for a good place to bury their old cat. They ask you not to laugh.","Somebody here once gave {who} of {home} a kitten, and would like to know how it is. It has just died, and {who} is burying it at {here}."),
 ("{who} of {home} is making a drawing of this place for a friend who is too ill to travel. It is not a good drawing.","Somebody here is too ill to travel, and has a row of drawings by the bed. {who} of {home} made them. The newest one shows {here}."),
 ("{who} of {home} waits here every day at noon for a friend, with lunch for two. The friend has stopped coming.","Somebody here used to meet {who} of {home} for lunch at {here}. They have moved away, and are ashamed that they never said so."),
 ("{who} of {home} is practicing a speech here, out loud. They get stuck whenever they come to the part about themselves.","People here have asked {who} of {home} to give a speech. They have not told them that the feast is in their honor."),
 ("{who} of {home} is trying to get to {there}, and is lost. They are too proud to say so.","People here are waiting for {who} of {home}, who is very late. They were last seen near {here}, walking the wrong way."),
 ("{who} of {home} is writing a book about small places. They ask you what they should say about this one.","{who} of {home} is writing a book about small places, and there is a whole page about this one. The next page is about {here}."),
 ("{who} of {home} is mending something here that does not belong to them. They hope to finish before anybody comes to thank them.","Every year somebody secretly mends a broken thing here. It is the same neat work as at {here}, where {who} of {home} was seen with glue on their sleeve."),
 ("{who} of {home} is afraid of the dark, and comes here to practice being brave where nobody will see.","{who} of {home} has promised a frightened child here that they will walk through the dark together. {who} is afraid too, and is practicing at {here}."),
 ("{who} of {home} leaves food here every evening, and says that it is for the birds.","Somebody is hiding here, and is living on the food that {who} of {home} leaves for them at {here}."),
 ("{who} of {home} has a letter from somebody at {there}, and is afraid to open it.","Somebody here wrote to {who} of {home} to forgive them, and has had no answer. {who} is at {here}, and has not dared to open the letter."),
 ("{who} of {home} is trying to teach a young crow to say a name. So far it has learned only a very rude word.","A crow comes here and says one very rude word. {who} of {home} taught it by accident, at {here}."),
 ("{who} of {home} stole something from {there} as a child, and is on the way to give it back. They have stopped here because they are afraid to go on.","Something was stolen from here long ago, and the wrong person was blamed. {who} of {home} took it. They are at {here}, trying to find the courage to bring it back."),
 ("{who} of {home} is timing how long it takes to walk from here to {there}. They have a sick friend there, and want to be sure that they can come quickly.","Somebody here is ill. {who} of {home} has promised to come at once if they are needed, and keeps timing the walk from {here}."),
 ("{who} of {home} comes here to shout when they are angry, so that they never have to shout at anybody. Afterward they are very gentle.","On quiet days people here can hear somebody shouting at {here}. They know that it is {who} of {home}, and are too polite to mention it."),
 ("{who} of {home} is trying to catch a fish with stale bread, and has no idea how to do it.","The best angler for miles lives here, and has seen {who} of {home} trying to fish at {here}. They would like to offer a lesson."),
]

# The writers with a voice of their own.
MENTIONS+=voices.gather("MENTIONS")
ITEMS+=voices.gather("ITEMS")
ENCOUNTERS+=voices.gather("ENCOUNTERS")


def generate(doc,brief,sites,wild,local,nooks,homes):
    """Tie smaller places to ones that belong to somebody else. Depends on the seed only."""
    density=brief["direction"].get("echoes","each")
    check(density in DENSITY,"unknown number of connections")
    rng=Random("echoes:"+brief["seed"])
    parent={p["id"]:p["parent"] for p in local+nooks}
    sources=[p["id"] for p in local+nooks]
    if density=="few":
        sources=[k for k in sources if rng.random()<.5]
    elif density=="many":
        sources*=2
    rng.shuffle(sources)
    # Smaller places are the usual far end; settlements and discoveries are there to be mentioned too.
    ends=[p["id"] for p in local+nooks]*2+[p["id"] for p in sites+wild]
    people=list(homes)
    rng.shuffle(people)
    piles={"mention":[],"item":[],"encounter":[]}
    voice=voices.chosen(brief)
    pools={k:voices.allowed(voice,v) for k,v in dict(mention=MENTIONS,item=ITEMS,encounter=ENCOUNTERS).items()}
    met,pairs,load,out=0,set(),dict.fromkeys(ends,0),[]
    for n,here in enumerate(sources):
        root=parent[here]
        options=[k for k in rng.sample(ends,min(30,len(ends))) if parent.get(k,k)!=root and frozenset((here,k)) not in pairs]
        if not options:
            continue
        there=min(options,key=load.get)
        load[there]+=1
        pairs.add(frozenset((here,there)))
        kind=("mention","item","encounter")[n%3]
        if kind=="encounter":
            # Nobody can be in many places, so each person is met once.
            who=next((k for k in people if homes[k] not in (root,parent.get(there,there))),None)
            if who:
                people.remove(who)
            else:
                kind=("mention","item")[met%2]
                met+=1
        if not piles[kind]:
            piles[kind]=rng.sample(pools[kind],len(pools[kind]))
            piles[kind].sort(key=lambda e:voices.own(voice,e))
        near,far=piles[kind].pop()
        key=f"echo.{n}"
        record(doc,key,"type.concept",TITLES[kind],"home",dict(near=near,far=far),{"origin":"connections-v1"})
        link(doc,key,"support",here)
        link(doc,key,"targets",there)
        item=dict(id=key,kind=kind,here=here,there=there)
        if kind=="encounter":
            link(doc,key,"participant",who)
            item["who"]=who
        out.append(item)
    return out


def found(meta,rows,web,place):
    """Everything that can be noticed at one place, as (kind, text, the other place)."""
    result=[]
    for e in meta.get("echoes",[]):
        if place not in (e["here"],e["there"]):
            continue
        near=place==e["here"]
        who=e.get("who")
        names=dict(here=rows[e["here"]]["label"],there=rows[e["there"]]["label"],
                   who=rows[who]["label"] if who else "",home=rows[web.home[who]]["label"] if who else "")
        text=fill(payload(rows[e["id"]])["near" if near else "far"],names)
        result.append((e["kind"],text,e["there"] if near else e["here"]))
    return result


def answer(meta,rows,web,line):
    """What explains something noticed earlier, as (text, where the answer is, where it was noticed)."""
    for e in meta.get("echoes",[]):
        for here,there in ((e["here"],e["there"]),(e["there"],e["here"])):
            if any(text==line and other==there for _,text,other in found(dict(echoes=[e]),rows,web,here)):
                return next(text for _,text,other in found(dict(echoes=[e]),rows,web,there) if other==here),there,here
    return None
