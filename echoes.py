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
 ("Someone has scratched “ask at {there}” at knee height, where a child would write it.","A child was here last year asking everyone the same question. It was about {here}, and nobody could answer it."),
 ("A tally of days ends with the words “gone to {there}, back by dark.” The dust on it is years old.","A walking coat has been hanging here for years. In the pocket is a note of the way back to {here}."),
 ("Travelers here tell a joke about {there}. It is not a kind joke, and somebody always leaves before the end.","People here know the joke that is told about them at {here}. They have a better one, and are waiting for a visitor to try it on."),
 ("A recipe has been pinned up. The last line reads: “not as good as at {there}.”","The cook who taught half the district is remembered here. They left after a quarrel over salt, and the last letter came from {here}."),
 ("The oldest name carved here has a second name beside it, and under both: “{there}, in the spring.”","Two names are carved here, and one has been carefully cut out. The same pair can still be read at {here}."),
 ("A song that people hum here has a verse about {there}. Everyone goes quiet at the third line and picks up again at the fourth.","The missing third line of a song from {here} is known by heart in this place. It is only a name."),
 ("A map drawn in charcoal shows {there} much larger than it is, and everything else very small.","Whoever drew the charcoal map at {here} was born in this place. An older one, just as wrong, is still on the wall."),
 ("An apology has been left here in a neat hand, addressed to nobody, and dated from {there}.","Someone here has written the same apology eleven times and thrown away ten. The good copy went to {here}."),
 ("People here set their day by smoke from the direction of {there}. This week it has come an hour late.","The person who lights the first fire here has been sleeping badly. They have no idea that anyone at {here} was counting on it."),
 ("A list of places to see before winter has been left here. All are crossed out but {there}.","A visitor here bought two meals and ate one. They said that this was the last place on a list, and that they had begun it at {here}."),
 ("Two people are arguing about whether it ever snowed at {there}. They have had this argument before and are enjoying it.","A letter pinned up here settles an argument at {here}, with a date and three witnesses. Nobody has had the heart to send it."),
 ("The word “{there}” has been painted on a plank, with an arrow. The arrow has been turned to point at the ground.","Few visitors come here from {here}. The ones who do say that the sign is wrong, and look at you as if you had done it."),
 ("A prayer for safe travel is said here for everyone going to {there}. Those going anywhere else get a nod.","There is a grave here with no name and a fresh ribbon each year. The ribbons are the kind that they sell near {here}."),
 ("A bet is written up: the first to bring a stone from {there} wins a cheese. The cheese has been replaced twice.","There is a gap in the wall here, where visitors keep taking stones. They all say something about a cheese."),
 ("Someone’s height is marked here year by year. The marks stop at nine, and beside the last is written “{there}.”","A child’s height is marked here from ten years up. There is no mark for nine, and the first one says: “see {here}.”"),
 ("A lesson has been chalked up for children: how far to {there}, how much water, and what to say if you are asked who sent you.","Children who come here from {here} all give the same polite answer when asked who sent them. It is plainly not true."),
 ("There is a story here about a dog that walked home from {there}. It gets longer every year, and so does the dog.","The dog from the story they tell at {here} is buried in this place. It was quite small."),
 ("A receipt from {there} has been used to stop a draft. It is for one lamp, one blanket and a very large quantity of blue paint.","Everything here that could be painted blue has been. The painter got as far as the last door and left for {here}."),
]
ITEMS=[
 ("A single glove, left hand, very well made. The initials inside have been picked out with a needle.","A right-hand glove is nailed up here as a joke. Its pair is at {here}."),
 ("A small brass key on a red thread. It fits nothing nearby.","A locked box the size of a loaf sits here with a scrap of red thread caught in the hinge. The key is at {here}."),
 ("Half of a painted plate. The half with the bird’s head is missing.","Half of a plate hangs here, and shows the head of a bird. The rest of it is at {here}."),
 ("A book with the last page torn out, and a bookmark from {there}.","The last page of a story has been folded into a paper boat and left here. The rest of the book is at {here}."),
 ("A child’s wooden horse with three wheels. It has been mended often, by someone who loved it.","A small wooden wheel is kept here in a dish of buttons. It would fit a toy horse at {here}."),
 ("A compass that has been stopped with wax, so that it always points toward {there}.","A pale square of wall here shows where a compass once hung. It was lent to somebody going to {here} and never came back."),
 ("A wedding ring in a jar of nails. It is engraved: “ask me again.”","Somebody here wears a ring engraved “yes, again.” They have been looking for its fellow. It is at {here}."),
 ("A sealed letter addressed to whoever looks after {there}. The stamp is long out of date.","People here have been waiting for an answer for so long that waiting has become a custom. The letter is still at {here}."),
 ("Three chess pieces from a set of black stone. One is the queen.","A game stands unfinished here, with pebbles in place of three black pieces. They are at {here}."),
 ("A lantern with a pane of green glass. It throws a mark on the wall that looks like a letter.","A row of colored panes here spells out a word when the sun is low. The green one is missing and is at {here}."),
 ("A walking stick notched forty times, with room for one notch more.","Forty stones have been set out here in a row, one for each journey made from {here}. The space for the next has been swept."),
 ("A bell without a clapper, packed in straw with great care.","The clapper of a bell is used here to hold a door open. It has a clear, sad note. The bell is at {here}."),
 ("A tin of seeds, labeled only “hers.” They would still grow.","There is an empty bed here, dug and watered each spring by someone who will not say what they are waiting for. The seeds are at {here}."),
 ("A pair of spectacles, one lens cracked. Everything is clear through them at exactly the distance of a page.","Someone here has stopped reading aloud in the evenings and says that they have grown tired of books. Their spectacles are at {here}."),
 ("A coil of good rope with a tag: “borrowed from {there}. Sorry.”","A line in the record of loans here is underlined three times: one rope. It is at {here}."),
 ("A small portrait of a laughing person. On the back someone has written “before {there}.”","A portrait here shows a grave, tired face. It is the same person who is laughing in the picture at {here}."),
 ("A flute with a repair in silver at the fourth hole. It has been left where it would stay dry.","A silversmith’s bill is kept here, for the repair of one flute, paid in full by a stranger. The flute is at {here}."),
 ("A bundle of clean bandages and a note: “for next time.” The knot is an unusual one.","The knots used here are all of one unusual kind, taught by a healer who went on to {here}."),
]
ENCOUNTERS=[
 ("{who} of {home} comes here on rest days, to be somewhere that nobody needs anything from them. They will talk if they are not asked about work.","People here know {who} of {home} by sight. They always seem to have just come from {here}, and to be in a better temper for it."),
 ("{who} of {home} is here, looking for a good place to bury something small. It is only a pet, but they would rather you did not laugh.","Someone at {there} gave {who} of {home} a kitten eleven years ago. News that it has died at last has not arrived."),
 ("{who} of {home} is drawing this place, badly, and has been at it for a month. The drawings are for somebody who can no longer travel.","A row of bad drawings hangs here, each signed by {who} of {home}. They show {here}, and are plainly treasured."),
 ("{who} of {home} waits here at midday for a person who used to come. They have brought two lunches again.","The person whom {who} of {home} waits for at {here} moved to this place in the autumn and has not known how to say so."),
 ("{who} of {home} is practicing a speech here, out loud, to nobody. It is quite good until the part about themselves.","A gathering here has asked {who} of {home} to speak. Nobody has told them that it is in their honor."),
 ("{who} of {home} has lost their way and is too proud to say so. They are walking with great purpose in the wrong direction for {there}.","{who} of {home} is expected here and is late. They set out by way of {here}."),
 ("{who} of {home} collects the names of small places and has a book of them. This one has no page yet, and they want to know what you would call it.","The book kept by {who} of {home} has a whole page on this place. Whoever told them about it was homesick. The next page is {here}."),
 ("{who} of {home} is mending something here that is not theirs, and hopes to be gone before anyone comes to thank them.","Something is mended here every year by a person nobody has seen. The same neat work can be found at {here}, and {who} of {home} has glue on their sleeve."),
 ("{who} of {home} is learning to swim, or to climb, or not to be afraid of the dark. It changes with whoever asks. They come here so that no one will see.","{who} of {home} has promised a child here that they will do something brave by midsummer. They are practicing at {here}."),
 ("{who} of {home} leaves food here in the evening and goes before it is eaten. They say that it is for the birds.","Someone is hiding here, and is eating better than they did at home. The food comes by way of {here}, from {who} of {home}."),
 ("{who} of {home} is sitting here with a letter that has not been opened. It came from {there} on market day.","A person here wrote to {who} of {home} to forgive them, and has heard nothing. The letter is still sealed, at {here}."),
 ("{who} of {home} is teaching a young crow to say a name. It has learned a different word entirely.","A crow visits this place and says one very rude word. It was taught at {here} by {who} of {home}, by accident."),
 ("{who} of {home} has come to give back something they stole as a child. They have been standing here for some time.","A thing went missing from this place long ago, and someone innocent was blamed. {who} of {home} knows, and has got as far as {here}."),
 ("{who} of {home} is timing the walk from here to {there}, over and over, with a borrowed watch. They want to be sure that it can be done in an hour.","If the lamps go out here, {who} of {home} has promised to come within the hour. They have been testing the road from {here}."),
 ("{who} of {home} comes here to shout. Afterward they are very gentle and will help with anything.","On still days, shouting can be heard here from the direction of {here}. It is {who} of {home}, and people have agreed not to mention it."),
 ("{who} of {home} is here with a sack of stale bread, a hopeful look and no idea how to fish.","The best angler in the region lives quietly here and has seen {who} of {home} at {here}. It is painful to watch, and they are close to offering."),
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
