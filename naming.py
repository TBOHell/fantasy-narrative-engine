"""Plain names: people by their trade, places by their ground and what they are for.

Nothing here is an invented word, so a story can be carried over into any other setting.
"""
import re

# Two words are enough to tell people apart: something a stranger would notice, and their work.
TRAITS=("old|young|left-handed|one-eyed|soft-spoken|gray-haired|red-haired|freckled|barefoot|sleepless|talkative|quiet|limping|"
 "widowed|newly married|sunburned|near-sighted|half-deaf|tall|broad-shouldered|stooped|careful|impatient|cheerful|gloomy|homesick|"
 "well-dressed|ink-stained|superstitious|honest|unlucky|well-read|stubborn|generous|thrifty|absent-minded|early-rising|foreign-born|"
 "much-traveled|scarred|toothless|whistling|pipe-smoking|twice-married|disgraced|reformed|self-taught|highborn|grieving|forgetful|"
 "boastful|polite|sharp-tongued|bald|curly-haired|hopeful|weary|nervous|retired|newly hired|long-serving|plain-spoken|gap-toothed|"
 "restless|patient|proud|shy|sharp-eyed|tireless|suspicious").split("|")

# (words for the land, trades that only make sense there)
LANDS={k:(a.split("|"),b.split("|")) for k,a,b in [
 ("desert","Dune|Oasis|Caravan|Dry River|Cistern","water seller|well digger|camel driver|date grower|glassblower|awning maker"),
 ("forest","Oak|Clearing|Timber|Woodland|Charcoal","charcoal burner|beekeeper|forester|bowl turner|mushroom picker|basket weaver"),
 ("peaks","High|Cliff|Ridge|Snowline|Quarry","goatherd|rope maker|stonecutter|mountain guide|cheese maker|ore sorter"),
 ("isles","Tidal|Causeway|Shoal|Sandbar|Mudflat","oyster farmer|boat caulker|pilot|cockle picker|sail mender|salt panner"),
 ("city","Upper|Lower|Bridge|Old Quarter|Canal","lamplighter|rent collector|roofer|street sweeper|pawnbroker|night porter"),
 ("tundra","Ice|Frozen|Snowfield|Winter|Glacier","fur trader|sled driver|ice cutter|reindeer herder|stove mender|bone carver"),
 ("ash","Cinder|Lava|Hot Ground|Black Sand|Smoke","vent watcher|sulfur digger|kiln worker|ash sweeper|obsidian cutter|vine grower"),
 ("fungi","Mushroom|Damp|Shaded|Spore|Hollow","spore sifter|cap cutter|lamp grower|cellar keeper|dyer|broth maker"),
 ("marsh","Reed|Fen|Willow|Peat|Stilt","eel catcher|peat cutter|reed cutter|duck keeper|punt maker|leech gatherer"),
 ("salt","Salt|White Flat|Brine|Dry Lake|Glare","salt raker|spring finder|lens grinder|mule driver|meat curer|well guard"),
 ("steppe","Grass|Windy|Horse|Open|Herders’","horse breeder|felt maker|shepherd|saddler|kite maker|dung carter"),
 ("crystal","Ravine|Echo|Quartz|Gorge|Bright","gem cutter|bell tuner|prospector|bridge keeper|lens maker|glass sorter"),
 ("farmland","Barley|Orchard|Hedge|Plow|River Meadow","tenant farmer|dairy worker|thatcher|field hand|cider maker|hedge layer"),
 ("moor","Heather|Bog|Stone Row|Upland|Fog","shepherd|peat cutter|wool carder|wall builder|bird catcher|drover"),
 ("coast","Cliff|Harbor|Shingle|Lighthouse|Gull","net mender|lighthouse keeper|shipwright|harbor pilot|wreck salvager|fish smoker"),
 ("jungle","Canopy|Green|Vine|Rain|River Bend","rubber tapper|fruit picker|path cutter|canoe builder|bird seller|medicine gatherer"),
 ("badlands","Canyon|Red Rock|Dust|Gully|Mesa","bone digger|mule driver|claim holder|well guard|bounty clerk|clay digger"),
 ("lakes","Lake|Jetty|Pine Shore|Fishing|Still Water","net fisher|ferry keeper|boat builder|ice cutter|heron keeper|lock keeper"),
 ("springs","Steam|Hot Spring|Bath|Mineral|Terrace","bath attendant|towel washer|mud seller|pipe fitter|masseur|egg boiler"),
 ("barrows","Barrow|Mound|Old Battlefield|Chalk|Standing Stone","grave keeper|sheep shearer|relic seller|chalk cutter|plow driver|memorial carver")]}

GUIDES=["The hired guide","The old pathfinder","The mule driver","The mapmaker’s apprentice","The retired scout","The night courier"]
KINDS={"Home":("Village","Town","Settlement","Hamlet"),"Market":("Market",),"Mill":("Mill",),"Storehouse":("Granary","Storehouse"),
       "Ruin":("Ruins",),"Lookout":("Lookout","Watch Post"),"Crossing":("Crossing",),"Observatory":("Watchtower","Signal Tower","Beacon"),
       "Resource":("Commons","Gathering Ground"),"Outpost":("Relay Station","Outpost"),"Camp":("Patrol Camp","Border Camp"),
       "Anchorage":("Landing","Wharf"),"Sanctuary":("Refuge","Guest House")}
CROSSINGS={"pass":("Pass",),"islands":("Strait","Channel"),"neck":("Border Crossing","Border Bridge"),"plain":("Crossing","Ford","Bridge")}
MARKETS={"The eel fishers":"The Fish Market","The kiln workers":"The Pottery Market","The orchard keepers":"The Orchard Market",
         "The sailmakers":"The Sailmakers’ Quay","The reed cutters":"The Reed Market","The ink makers":"The Ink Market"}
MILLS=("The Old Mill","The Upper Mill","The White Mill","The Stone Mill")
FALLS={"stars":"The Crater","sea":"The Sunken Steps","ash":"The Ash Fields"}
SIDES=["Old","Lower","Upper","Far","Hidden","North","South","Long","Back","Second"]
STOPS={"Toll":"Toll House","Rest":"Resting Place","Rubbing":"Marked Stone","Measure":"Weighing Post","Signal":"Signpost","Cache":"Cache",
       "Wick":"Lamp Post","Relay":"Relay Post","Track":"Trail Marker","Cargo":"Cargo Shed","Guest":"Way House","Vane":"Weather Vane","Reserve":"Food Store"}
STOP_WORDS=["Old","Halfway","Roadside","Lower","Upper","Lonely","Last","Shaded","Windy","Broken","Quiet","Painted","Forked Road","Hilltop","Crooked","Overgrown","New","Leaning","Mossy","Sunken"]


def settlement(kind,biome,layout,taken,rng):
    """A place name such as The Reed Granary. No two in a world begin with the same word if it can be helped."""
    words=LANDS[biome][0]
    first={re.split(" (?=[A-Z])",t)[1] for t in taken if " " in t}
    fresh=[w for w in words if w.split()[0] not in first]
    nouns=CROSSINGS[layout] if kind=="Crossing" else KINDS[kind]
    names=[f"The {w} {n}" for w in fresh or words for n in nouns if n.split()[0]!=w.split()[-1]]
    return rng.choice([n for n in names if n not in taken] or names)


def people(rng):
    """Hands out one trait after another, so nobody shares one until all are used."""
    pile=[]
    def next_name(trade):
        if not pile:
            pile.extend(rng.sample(TRAITS,len(TRAITS)))
        return f"The {pile.pop()} {trade}"
    return next_name


INSIDE=re.compile(r"(?<=[\w,;’)] )The (?=[A-Za-z“])")


def tidy(text):
    """A name that begins with an article loses its capital inside a sentence."""
    return INSIDE.sub("the ",text)
