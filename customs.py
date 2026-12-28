"""How a world lives from day to day: its sky, its tables, its evenings and the peoples in it.

Everything is worked out from the seed, the land and the kind of place, so worlds that
were saved before this module existed have customs as well. Strangers are never invented
from nothing: somebody from elsewhere keeps the habits of the place they really come from.
"""
from random import Random

SKY="Day and night"
TABLE="How people eat"
NIGHT="When night falls"
AWAY="Somebody from elsewhere"
OTHERS="Another people"

# The sky over the whole world: a short name, what it does, why, how people live with it,
# and the light in the morning, in the afternoon and in the evening.
PLAIN_SKIES=[
("two sleeps","The nights are long here, and people sleep them in two halves.","Lamp oil has always cost more than sleep, so most people go to bed at dark and wake around midnight.","For an hour or so in the middle of the night the whole street is up. People feed the fire, visit next door and settle quarrels, and then they go back to bed.",
 ("The sun is just over the roofs, and the shadows are long and blue.","The light is plain and strong, and it shows every crack in every wall.","It is getting dark, and one shutter after another is being closed for the first sleep.")),
("the dim sun","The sun is paler than it was. At noon you can look straight at it for a moment, and it is the color of a peeled turnip.","A mountain far away burned for a whole year when the oldest people were small, and its dust has never quite come down.","People paint their walls white to make the most of the light, and they plant a month later than the old books say.",
 ("The morning is gray and slow, more like a lamp being turned up than a sunrise.","The sun is a pale disk behind the dust, and nothing has a sharp shadow.","The west has gone a deep, dirty red that covers half the sky.")),
("covered fires","Every fire must be covered at dusk, and nobody may carry an open flame until dawn.","A single dropped candle once burned eleven villages in one dry week. The rule was made that winter, and nobody has dared to end it.","People eat before dark, carry closed lanterns, and know their own stairs by touch. A lit window at midnight means a birth, a death or a thief.",
 ("Smoke goes up from every chimney at once, now that the fires are uncovered again.","The light is warm and even, and people are hurrying to get their cooking done by it.","A bell has rung, the fires are covered, and the lanterns that are left are small and closed.")),
("the white noon","For three hours around noon nobody works outside, because the light is too strong.","The old people say that the summers used to be milder. The young ones have never known it otherwise.","Shutters close, streets empty, and business starts again when a wall’s shadow is as long as the wall is high. Markets run far into the evening.",
 ("The morning is clear and still cool, and everybody is out, working fast.","The light is white and hard. People keep to the shaded side and squint at you.","The heat is going out of the walls, and people have come outdoors to sit against them.")),
("the long dusk","The sun does not set here so much as lie down. Dusk takes three hours.","People who have traveled say that it is quicker in the south, and that nobody there knows what to do with an evening.","Dusk has a meal, a set of songs and a working day of its own. Visits are paid then, and most agreements are made, because everybody can still see each other’s faces.",
 ("The light comes in low and yellow, and every pebble has a shadow.","The sun is halfway down already and seems in no hurry about the rest.","The whole sky is the pink of the inside of a shell, and it will stay that way for hours.")),
("the night fog","A thick fog comes up at sunset on most nights and is gone by breakfast.","It rises where the ground is warmer than the air. People will explain it to you with a pot and a lid.","Ropes run between the houses at hand height, with a different knot for every door. Children learn the knots before they learn letters.",
 ("The last of the fog is leaving in strips, and everything it touched is dripping.","The air is clear, with one low white bank waiting at the edge of the fields.","The fog has come up to knee height, and people wade home through it, one hand on the rope.")),
("the counted hours","Nobody goes by the sun. A water clock drips in every settled place, and somebody is paid to call the hours.","There was a time when each town kept its own noon, and two armies missed each other by an hour. The clocks were part of the peace.","Work, meals and prayers all have a number. The clock keeper may not drink, may not marry another clock keeper and is asked to every wedding.",
 ("Somebody is calling the second hour in a flat, trained voice.","The seventh hour has just been called, and half the doors opened together.","The hour of lamps has been called, and the lamps go on in the order of the houses.")),
]
STRANGE_SKIES=[
("the rising dark","Night does not fall here. It rises. The dark comes up out of cellars and wells at the end of the day and fills the streets like water.","People say that something under the ground was broken in the last great war and that it has leaked ever since.","Bedrooms are on the ground floor, and kitchens are at the top of the house, where there is light the longest. Every well has a lid, and the lids are locked at noon.",
 ("The last dark is draining away into the gutters and the cellar gratings.","The light is good, but it is already dusk at the bottom of the wells.","The dark is up to people’s waists, and the upper windows are still in full sun.")),
("the uneven nights","No night is the same length as the one before. Some last two hours, and some last for three days.","It began on the day the great towers fell. The people who built them had been trying to make the harvest days longer.","Every house has a shelf of food marked for the night and candles with notches. People go to bed with a loaf in reach, and nobody makes a promise for tomorrow. They say after the next dark.",
 ("The sun came up without any warning about an hour ago, and people are still tying their aprons.","It is bright, and people keep glancing at the sky the way others glance at a clock.","The light has begun to flicker at the edges. People are walking home quickly and counting their children.")),
("the broken moon","The moon is in pieces. They cross the sky in a long bright line, with a gap where the largest one used to be.","It was whole in the time of the great-grandparents. There are four stories about who broke it, and each of them blames a neighbor.","In autumn small pieces come down. Roofs are built thick for it, moon iron makes the best knives, and every child has a pebble that fell in the year they were born.",
 ("The pieces of the moon are still up, thin and white in the blue.","It is a clear day, with one bright crumb of the moon showing over the hills.","The line of broken moon is rising, and it gives every single thing several shadows.")),
("the still hour","At noon the sun stops, and it stays where it is for about an hour.","Nobody knows why. Learned people have written to each other about it for three hundred years and have become very rude.","Nothing cooks in the still hour, nothing grows, and no wound bleeds. Surgeons work then. It is thought to be bad manners to ask for payment for it.",
 ("The sun is climbing, and people are trying to get things finished before it stops.","The sun has only just started to move again, and there is a feeling of everybody breathing out.","The light is going at an ordinary speed, and lamps are being lit one after another.")),
("the leaving colors","The colors go out of everything at dusk. By full dark there is only gray, even by lamplight, and they come back at sunrise.","The story is that a queen sold them to pay for a war, and that the buyer agreed to let people have them in the daytime.","Cloth is only bought in the morning. Important letters are sealed with wax that has a smell, and people tie a knot in anything red that they must find in the dark.",
 ("The colors are still coming back. The reds are here, and the greens are a little late.","Everything is as bright as it ever gets, and people wear as much color as they can carry.","The blue has gone already, and the yellow is thinning out of the lamp flames.")),
("the shadows left behind","After sunset, shadows no longer follow the people they belong to.","It has been so since the old temple was opened. Whoever opened it never said what was inside.","People leave their shadow on the inside of the door at dusk, by standing with their back to a lamp until it stays. They collect it in the morning. Somebody who walks about at night with a shadow is a stranger or in trouble.",
 ("People stop in their doorways for a moment as they come out, and their shadows catch up with them.","The shadows are short and well-behaved, and nobody pays them any attention.","The people who are still out have no shadows, and yours looks very large.")),
("the second sun","There are two suns. The old one is large and red, and the small white one was made by people.","The old sun was failing. The builders of the new one left no instructions, and it has begun to come up a little later each year.","People tell the time by the white sun and the season by the red one. A day with only the red one in the sky is a holiday, and nobody enjoys it much.",
 ("The small white sun is up, and the big red one is only a glow behind the hills.","Both suns are up, and everything has a sharp shadow and a soft one.","The white sun has set, and the red one lies on the edge of the land and turns everything to copper.")),
("the stars that come close","On clear nights the stars come low enough to light a road, and some of them move about as if they were looking for something.","They used to keep their distance. They began to come down in the year that the great observatory burned.","People draw their curtains out of politeness. Nobody points, nobody counts aloud, and lost things are asked for from an open window.",
 ("A few late stars are still hurrying up into the pale part of the sky.","The sky is empty and very blue, and people seem glad of it.","The first stars are out, and two of them are lower than the chimneys.")),
]

# How a land eats: the dish, what it is, why, and the manners that go with it.
MEALS={
"desert":[("bread baked in the sand","Bread is baked in hot sand under the fire and shaken clean, and there is a bowl of sour milk to dip it in.","Wood is worth more than flour here, so one small fire has to cook, warm and light at the same time.","nobody touches the food until the oldest person has poured water over everybody’s hands"),
 ("date and barley porridge","The big meal is a porridge of barley and dates, eaten an hour before sunrise.","A full stomach in the heat makes people ill, so the day is lived on what was eaten in the dark.","people eat before sunrise and then only drink until dark")],
"forest":[("acorn cakes and mushrooms","Supper is flat acorn cakes with whatever mushrooms the children brought home.","Fields are small under the trees. The oaks were here first, and in a bad year they feed more people than the barley does.","a little of every meal is put out on a stump for the wood"),
 ("pork and honey","A pig that has lived on beechnuts is eaten with dark honey, and the whole row of houses shares it.","No family can finish a pig before it spoils, so the lanes take turns, and everybody remembers whose turn it is.","nobody eats meat alone, and a closed door at supper is an insult")],
"peaks":[("hard cheese and barley soup","There is barley soup, with a hard cheese grated into it until the spoon stands up.","Cheese keeps through a winter and is easy to carry down a cliff. Not much else is.","everybody eats from one pot, and the spoon goes round to the left"),
 ("tea with butter and salt","People drink a salty tea with butter in it, twelve cups a day, and roll roasted flour into balls with what is left.","It keeps the cold out, and it is ready in a moment for anybody who comes in off the path.","a cup is never allowed to be empty, so a guest who has had enough must leave it full")],
"isles":[("smoked eel and seaweed bread","The bread is dark and salty, with seaweed baked into it, and goes with smoked eel.","Grain comes by boat and costs money. Seaweed comes by itself, so people stretch one with the other.","people eat when the tide is out, even if that is at three in the morning"),
 ("a pot of the day’s catch","Everything small or ugly in the nets goes into one pot with onions, and the good fish are sold.","People here say that you can either eat your best fish or have a roof.","the first bowl goes to whoever has somebody out at sea")],
"city":[("pies from a cart","Hardly anybody cooks. Supper is a hot pie from a cart, eaten in the street.","Most rooms have no hearth, because the landlords fear fire. The carts have made a living from that for two hundred years.","people eat standing up and think that sitting down to a meal is for weddings and invalids"),
 ("bread by weight and pickles","A family buys its bread by weight each evening and eats it with pickles from a barrel.","Every law about bread was made after a riot, and people know the date of each riot.","the bread is weighed again at home, in front of everybody, before it is cut")],
"tundra":[("frozen fish in thin slices","Fish is eaten frozen, shaved into curls so thin that they melt on the tongue.","There is little to burn, and it was noticed long ago that people who cooked everything lost their teeth.","the best of the fat goes to children and strangers, and refusing it is a serious thing"),
 ("blood soup with berries","There is a dark soup of blood and marrow, with a spoon of sour berries in it.","An animal is a great deal of work to raise, and wasting any part of it is thought to be rude to the animal.","people thank the animal by name before they eat it")],
"ash":[("stew from the hot ground","Stew is buried in the warm ash in the morning and dug up at noon.","The ground does the cooking for nothing. It is the one kindness that the mountain ever did anyone, people say.","people rinse their mouths before they eat, because of the grit, and it would be strange not to"),
 ("black bread and smoky wine","The bread is black, the wine tastes of smoke, and the two go together better than you would expect.","Vines like the old ash and wheat does not, so people have more wine than bread and trade it for flour.","a little wine is poured on the ground first, for the mountain")],
"fungi":[("a steak cut from a mushroom","People cut slabs from a mushroom as large as a table and fry them in nut oil.","Nothing else grows in this shade, and one good mushroom will feed a street if it is cut from the correct side.","the person who picked the food takes the first bite, and the others wait and watch"),
 ("gray beer and mushroom bread","The bread is soft and gray and tastes of nuts, and the beer is almost the same thing with more water in it.","People began by eating what the beetles ate. The beetles are still treated with respect.","nobody eats anything blue, and nobody makes jokes about it")],
"marsh":[("eel and rush root","Eels are stewed with rush root, which is peeled, pounded and washed three times.","The first water takes out the bitterness, the second takes out the mud, and nobody will say what the third is for.","people eat with their boots on and their backs to the wall, from the years when the water came in at night"),
 ("duck eggs and sour porridge","There are duck eggs at every meal and a porridge that has been left to go sour on purpose.","In the damp it will go sour anyway. People decided to like it.","porridge is given to a visitor before any question is asked")],
"salt":[("salt fish soaked for three days","Fish comes in from elsewhere, dried as hard as a board, and is soaked for three days before anybody can eat it.","Nothing grows on the salt. Everything on the table has traveled, and people can tell you how far.","people taste a little plain salt before the meal, to show that the food was not bought on credit"),
 ("flat cakes with sheep’s butter","Thin cakes are baked on a hot stone and stacked with butter between them.","Fresh water is dear, and this is the bread that needs the least of it.","water is poured last and drunk in silence")],
"steppe":[("mutton in its own broth","A sheep is boiled in one great kettle, and each part of it belongs to somebody by right: the shoulder to a guest, the ears to the children.","People here have been killed over a badly shared sheep, so the shares were settled long ago.","everybody gets a set part of the animal, and nobody asks for another"),
 ("mare’s milk and hard curds","Supper is sour mare’s milk and curds so hard that they are carried in a pocket.","People who move four times a year want food that does not need a table.","nobody steps over the cloth that the food lies on")],
"crystal":[("root vegetables under glass","People eat pale roots and leaves grown under sheets of clear crystal, with a very little meat.","The ground is too sharp to plow, but it holds the warmth, and a pit with a crystal lid gives three harvests.","people put a drop of oil in each other’s bowl and never in their own"),
 ("clear soup","The soup is as clear as water and takes two days to make.","Splinters get into everything here. People learned to eat only what they could see through.","everybody holds the bowl up to the light before the first sip")],
"farmland":[("beans, bacon and brown bread","It is beans and bacon with brown bread on six days, and on the seventh it is the same with pudding.","The good wheat is sold to pay the rent, and the rent does not care what year it is.","the people who worked in the field are served first, and the owner of the field is served last"),
 ("a harvest pie","A pie with a crust as thick as a thumb goes to the field in the morning and is still warm at noon.","The crust was once only the box it was carried in. Then there was a hungry year, and people found out that they liked the box.","nobody cuts bread from both ends, because it is said to divide the family")],
"moor":[("oat cakes and mutton broth","Oat cakes hang on a string over the fire, and there is mutton broth under them.","Oats are the one grain that does not mind the rain. Sheep mind it, but nobody asks them.","an extra place is laid for anybody who may be lost outside"),
 ("bilberries and curds","In the short summer people eat curds with bilberries until their teeth are blue, and they dry the rest.","The berries were what people lived on when the soldiers took the sheep. They were kept as a treat afterward.","people eat facing the door")],
"coast":[("mussels in seawater","Mussels are boiled in seawater in a kettle on the beach, and the shells are thrown on one great heap.","The heap is older than any house. It shows that people have eaten well in the same spot for a thousand years.","people eat outside in any weather and call it weak to go in"),
 ("salt herring and potatoes","There is salt herring with potatoes, and on a good day there is an onion.","The herring come for three weeks, and the barrels have to last until they come again.","people never turn a fish over on the plate, because a boat might turn over too")],
"jungle":[("river fish baked in leaves","Fish is wrapped in leaves with lime and hot pepper and laid in the embers.","Meat goes bad in a day in this heat. The pepper hides the taste, and people have grown fond of the pepper.","everybody eats with the right hand and keeps the left behind the back, where the insects can have it"),
 ("breadfruit and forest honey","Roasted breadfruit is torn open and filled with honey, wax and all.","The trees give fruit for most of the year. People here have never understood why others go to the trouble of plowing.","people whistle before they reach into a basket, to let a snake leave")],
"badlands":[("beans cooked overnight","A pot of beans with smoked bone is left in the embers all night and eaten for two days.","Smoke is seen from far off, and there was a time when it brought raiders. People still cook in the dark.","the pot is kept by the door, ready to be carried off in a hurry"),
 ("dried meat and cactus fruit","People chew strips of dried meat all day and end with a red cactus fruit that stains the fingers.","Nobody trusts a well enough to stay by it, so most food is made for walking.","people share out the water first and the food after it, and always in that order")],
"lakes":[("pike with horseradish","The fish on the table is pike, full of bones, with enough horseradish to make a guest cry.","The trout are for the lord of the lake, whoever that is now. Nobody ever made a law about pike.","people do not talk while they eat, because of the bones"),
 ("wild rice and duck","Wild rice is knocked into boats with sticks and eaten with duck fat.","Half of the rice must be let fall back into the water. A greedy year taught people that.","the last spoonful is thrown back into the lake")],
"springs":[("eggs and greens boiled in the spring","Eggs and greens are lowered into the hot spring in a net and pulled up when the song ends.","There are three songs, for soft, middling and hard. Nobody owns a clock.","people wash all over before supper, and it is odd to come to the table dry"),
 ("steamed buns","White buns are steamed over a crack in the ground and filled with beans or pork.","The steam is free to all. The best cracks still go from mother to daughter.","whoever arrives last is served first, so that nobody has to hurry")],
"barrows":[("barley cakes marked with a thumb","There are small barley cakes, each with a thumbprint in the middle, and one more than there are people.","The extra one is for the dead on the hill. A dog generally gets it, and people say that this was understood.","one share is always set aside for the dead"),
 ("leek soup and cold lamb","People eat leek soup and cold lamb, and the fire is out by the time they sit down.","Smoke on the hill used to mean a funeral, and nobody wanted to give a false alarm.","people name one dead relative before the meal, and a new one each day")],
}

# What a kind of place does when it gets dark: said in short, as it looks, and why.
NIGHTS={
"Home":[("every household puts one lamp on the doorstep","One after another the doors open, and somebody comes out and sets a small lamp on the step. Nobody looks to see who else has done it, and everybody has seen.","It says that all are home. A dark step gets a knock within the hour. This began in a winter when a whole family was found too late."),
 ("the names of all who live here are read out by the well","A child with a loud voice stands on the edge of the well and reads out names, and out of the dark each one answers. Two names get no answer, and the child waits a little after those and goes on.","The two went out one evening long ago. As long as they are called, they are only late."),
 ("people carry their chairs out and sit in a circle until the fire is low","Chairs come out of the doors, each to its own spot, so that there are gaps for those who are late. One person mends, one hums, and most only sit.","A house with one candle is dull and dear. Forty people around one fire is neither, and it is hard to stay angry with somebody you must sit beside.")],
"Market":[("the traders wash the scales in public","A bucket is carried to the middle of the square, and each trader washes a set of scales there and holds it up empty, so that everybody can see it hang level.","There was once a false weight here, and the riot lasted three days. Clean scales are cheaper."),
 ("whatever was not sold is laid out on one cloth for anyone to take","A gray cloth is spread by the steps. Bruised fruit, ends of bread and one odd shoe are put on it. The traders turn their backs while people choose.","Nobody has to ask, and nobody has to thank. It was the idea of a trader who had once been hungry here."),
 ("the last bargain of the day is made with a joke instead of money","A crowd has formed around two people who are trading insults over a cracked jug. The better insult gets the jug.","Old traders say that a day which ends with counting ends badly. The jug has changed hands more than two hundred times.")],
"Mill":[("the wheel is stopped, and everybody listens for a moment","The great wheel groans and stands still. For the space of ten breaths nobody moves or speaks, and you can hear small things: water dripping, a mouse, somebody’s stomach.","A hand was once caught in the wheel, and nobody heard the shouting over the noise. Since then there has been a time each day when anyone would be heard."),
 ("a handful of the day’s flour is thrown to the wind","The youngest worker climbs the outside steps with a closed fist and opens it at the top. The flour hangs in the last light like breath.","The first miller promised a share to whatever turns the wheel. Nobody is sure whether that meant the water or the wind, so it is thrown where both can get at it.")],
"Storehouse":[("two people lock the door, and each keeps half of the key","An old person and a young one stand at the door. They fit two pieces of iron together, turn them once and walk off in different directions without a word.","In a hungry year one keeper let a family in at night, and another family starved for it. No one was ever asked to choose alone again."),
 ("the count of the stores is sung aloud","From inside comes a song with no tune to speak of: forty of barley, twelve of oil, nine of beans. People at their windows sing the last number back.","Everybody knows what there is, so nobody has to guess, and guessing is what makes people steal.")],
"Ruin":[("nobody says the old name of this place after dark","The talk goes on, but you notice a small gap in it. Where a name should be, people nod toward the broken walls.","Some say that it is for the dead. The mother of two boys who once went to answer a voice will give you a better reason."),
 ("people set a light in one empty window","Somebody climbs over the fallen stones with a shaded lamp and leaves it in a window that has no house behind it any more. It looks as if someone were at home.","The last person who lived there was waiting for a letter. It is a way of saying that the messenger will still find the house.")],
"Lookout":[("the watch is handed over with a question that must be answered wrong","One guard comes up as another goes down. “What did you see?” “A whale in a hat.” They both nod, quite seriously, and change places.","A guard who gives a sensible answer has a knife at the back. It worked once, and it has been funny ever since."),
 ("the smallest fire is lit in sight of the next hill, and people wait for the answer","A handful of straw goes up in a flare and is out again. Everybody looks at the dark hills. Then, very far off, a spark shows and is gone, and the talk begins again.","It only says that somebody is still there. People sleep better for it on both sides.")],
"Crossing":[("the last person over must pay with a story","The bar is let down, and one late traveler stands before it, embarrassed, telling something about a goat. The keeper listens to the very end before the bar goes up.","The toll money was stolen so often that people stopped taking it at night. A story cannot be stolen from the box."),
 ("a rope is pulled across, and a bell is hung on it","The keeper hangs a cracked bell in the middle of the rope and gives it one tap. People in the houses close their doors at the sound.","Anyone who has to cross in the dark rings it, and somebody will get up and hold a light. People here are proud that nobody has ever been left standing.")],
"Observatory":[("everybody puts out the lamps so that the watchers can see the sky","The lights go out from the bottom of the hill upward, and the sky seems to step nearer. Somebody up there calls thank you, as they do every night.","The people below grumble about it. They also know the names of more stars than most scholars."),
 ("the youngest person is asked what the sky looks like","A small girl is lifted onto the wall. She thinks about it and says that it looks like a dropped plate. An old scholar writes that down under the date.","There are ninety years of such answers. The scholars began it as a joke, and it has turned out to be the only record with no gaps.")],
"Resource":[("the tools are counted, and one empty hook is touched","The tools go back on the wall, each to its painted outline. One outline stays empty, and everybody touches it in passing.","It belonged to someone who went back in for another person and did not come out. The outline is painted fresh every year."),
 ("the workers wash together and leave the day’s quarrels in the water","There is a long trough, and everybody stands at it with sleeves rolled up. People say one thing that annoyed them, out loud, into the water. Then somebody pulls the plug.","Those who work with heavy things should not work angry. There have been fewer accidents since, and people have learned a good deal about each other.")],
"Outpost":[("a full plate is put outside the gate","A guard carries out a plate with a proper supper on it and sets it on a flat stone. The gate is closed again, and nobody watches through the slot, or nobody admits to it.","There is somebody out there who does not come in. The plate is always clean by morning, and there has been no trouble since it began."),
 ("letters from home are read aloud, even the old ones","They sit close to the stove, and somebody unfolds a letter that has been unfolded many times. The others move their lips along with it.","The post comes four times a year. A new letter belongs to the one who got it, and after a week it belongs to everybody.")],
"Camp":[("the tents are turned so that every door faces the fire","People take hold of the poles, somebody counts, and a whole tent walks a quarter of the way around. When it is over, every opening is lit.","Nobody can come or go without being seen, which stops thieves. It also stops anyone from being alone when they should not be."),
 ("the fire is lit from a coal that was carried here","A woman unwraps a clay pot from a blanket, as if there were a baby in it, and blows. There is one red coal inside, and that is enough.","It is the same fire that burned where these people used to live. As long as it is not let out, they have not left altogether.")],
"Anchorage":[("a cup is emptied into the water for those who are still out","They walk out along the boards in no order, and each one tips a little out of a cup. The water takes it with no sound at all.","It used to be for the drowned. Then somebody said that it should be given to people while they can still come back."),
 ("the boats are said good night to, one by one","An old man goes along the mooring posts and pats each boat on the side with a word for it. The young ones laugh and have been seen to do the same.","He is feeling for damp, he says. In forty years nobody has lost a boat at its mooring.")],
"Sanctuary":[("the door is propped open with a stone, and it stays open until morning","Someone rolls a round stone against the door. The stone has worn a hollow in the floor. Cold air comes in, and nobody closes it out.","A person once died on the step with a hand on the latch. The hinges have not been allowed to close at night since."),
 ("people write down what troubles them and burn it unread","There is a tray of paper scraps and a stub of pencil. People write, fold and feed a small flame, and one of them uses up four scraps.","The ones who cannot write make a mark. The keeper says that the marks burn just as well.")],
}

# Peoples who have ways of their own. The first list is made up of ordinary human beings.
# name, how you know them, where they come from, how they eat, their nights, and where it rubs.
PEOPLES=[
("the boat families","They wear bright scarves and bare feet, and they walk a little wide, as if the ground might move.","They were pushed off their land four generations ago and decided not to own any again. They live on the water or in wagons built like boats.","They eat from the pot and give the first spoon to the river.","At night they pull up the gangplank, even when the boat is standing in a field.","Others say that they steal. They say that others leave good things lying about unused."),
("the people who sign","They speak with their hands, all of them, whether they can hear or not, and they are the best company in a noisy room.","Their valley had many deaf children, and it was easier for everybody to learn the signs than to leave anybody out.","At their tables people put the food down in order to talk.","They sit where the light is good in the evening, and their arguments throw enormous shadows.","Traders do not trust what they cannot overhear, so there are always rumors about what was said."),
("the veiled people","They cover the lower half of the face in front of strangers, men and women alike, and the cloth tells you which family they belong to.","There was a sickness, long ago, and those who covered their mouths lived. What was sense then is manners now.","They turn away to eat, and it is polite not to notice.","The cloths are washed at night and hung up in a row, and then you can see who is staying in which house.","A bare face looks greedy to them, and a covered one looks sly to everyone else. Both sides know it, and it does not help."),
("the night workers","They are pale and quiet and have very good manners, and you will only see them at the two ends of the day.","Their grandparents were prisoners who were made to work in the dark. Their children found that they liked the peace.","Their breakfast is at sunset, and it is the merriest meal of their day.","They sweep, bake, carry and mend while others sleep, and they hum so that nobody is startled.","People say that anything lost at night was taken by them. In fact they have a box of found things that nobody dares to ask for."),
("the herding clans","You hear them first. They wear a small bell for each child and each winter, and an old woman sounds like a sleigh.","They have followed their animals over the same ground since before there were borders, and they do not see why a line on paper should turn a cow.","They eat no vegetables, which they call feed.","They sleep in a ring with the animals inside and the people outside.","Farmers find their fences down. The clans find fences across a road that they have used for a thousand years."),
("the people of the drowned town","They dress with great care in clothes of an old cut, and they introduce themselves by a street that no longer exists.","Their town went under the water in one night. The survivors swore to keep its laws, its market day and its quarrels.","They sit at table in the order of the old houses and leave a gap for each house with nobody left.","At night they wind a clock that shows the hour of the flood and never let it run.","They pay fines to a town hall that is not there, and they are slow to pay the one that is."),
("the marked people","They have fine blue lines on their hands, a new one for each thing they have promised and done.","Their law was never written down, because the books were burned three times. Hands were harder to burn.","They do not eat in the house of a person whom they owe.","Before sleep they go over the lines on each other’s hands and tell the children what each one was.","They never sign anything. Officials take that for an insult, and it is not meant as one."),
]
STRANGE_PEOPLES=[
("the stone folk","They are broad, gray and slow, and what you took for a bench may turn its head.","They say that they were here when the hills were soft. They do not think of it as a boast.","They eat a handful of gravel in spring and in autumn, and they choose it with care.","At night they cool down and hardly move, and children are told not to lean on them until morning.","They finish a conversation after three days, when the other person has long since gone off offended."),
("the small folk under the hill","They come up to your belt and look you over as if you were a doorway built too high.","They lived here in the open until the plows came. There was a treaty, and they can recite it, and nobody else can.","They will not eat anything with salt in it, and they will not say why.","They come out at dusk to trade at the doorsteps. They leave the right price for what they take, to the penny.","Iron makes them ill. A horseshoe over a door is seen as good luck on one side of it and as an insult on the other."),
("the people who fell","They have gray skin, very large dark eyes and a wet cloth over the mouth, because the air here is too dry for them.","Their grandparents’ ship came down out of the sky and could not be mended. A field is still fenced off around it.","They eat only what has been boiled for a day, and then with every sign of joy.","On clear nights they stand on their roofs together. They look at one particular star, and they do not like to be asked which.","Their children have never seen the sky from the other side and are tired of hearing about it."),
("the river people","They have webbed fingers and sleek dark hair that never quite dries, and they leave wet prints on the floor.","Rivers were theirs and the land was ours, and that was fair until somebody invented the bridge.","They eat fish raw and find a cooked one sad.","They sleep under the water, holding hands so that nobody drifts away.","Millers and river people have been in court with each other for as long as there have been mills."),
("the horned herders","They have curling horns and slow yellow eyes, and they duck through doorways out of habit even when it is not necessary.","Their own story says that they were animals who made a bargain. The animals tell it differently, they say, and laugh.","They eat grass bread and will not sit at a table with meat on it.","They rub their horns with oil in the evening, each the other’s, and that is when things are talked over.","People touch the horns for luck without asking. It is about as welcome as you would think."),
("the made people","They are of fired clay and brass, with a maker’s stamp on the heel. Most of them have scratched the stamp out.","They were built as servants by a kingdom that is gone. Nobody ever told them to stop, so one day they told themselves.","They do not eat, but they sit at the table and like to be passed things.","They do not sleep. At night they do the work that they choose for themselves, and there are a great many small carvings.","The old law says that they belong to whoever finds them. Someone turns up with a paper about once in a year."),
("the root people","They are brown and knotted and smell of rain, and there are generally some leaves about the ears.","They came walking out of the wood in a dry year and asked, politely, for water.","They stand barefoot in good soil for an hour and call it lunch.","They stand still from dusk to dawn, and in winter they do not wake at all. Their neighbors sweep the snow off them.","People carry firewood past them with a cloth over it. They have noticed the cloth."),
("the moth people","They have soft gray shoulders and folded wings that have not carried anyone for a long time, and lamps make them lose the thread of a sentence.","They lived by the light of something that went out. They followed other lights here.","They drink sweet water, and they get drunk on ripe pears.","They gather around the largest lamp in the place, not talking, and they are quite happy.","People play tricks on them with candles. It is cruel, and it always works."),
("the borrowed folk","They look like ordinary people, but like people you have met before. Look away, and the face is a little different.","They have no faces of their own. They take on what they see around them, and they say that it is meant as a compliment.","They eat what you eat, and exactly as much of it.","At night, when nobody is looking, they are all alike, and they say that it is a great rest.","They are the first to be blamed for any theft. They have made a law that each of them must wear a yellow glove."),
]
TRADES=["cooper","weaver","midwife","rope maker","clerk","cook","gravedigger","tinsmith","schoolteacher","bricklayer","barber","saddler"]
COMING=["came here from {home} to work for one summer and stayed for nineteen years","married into this place from {home}","left {home} after a quarrel and does not say what it was about","was sent here from {home} as a child, to an aunt","came from {home} with a broken cart and has never got round to mending it"]
TAKING=["The neighbors laughed at first. Now two of their children do it too.","People here find it odd and are careful to say so only among themselves.","One neighbor cannot stand it and has moved a bench so as not to see.","People ask about it politely, about once a year, and get the same answer.","The neighbors have begun to join in on feast days, and nobody remembers who asked them."]

def strange(meta):
    """Whether this world has room for things that could not happen in ours."""
    return (meta.get("themes") or {}).get("fantasy","grounded") not in ("grounded","low")

def rng(meta,name):
    return Random("customs:"+str(meta.get("topography",{}).get("seed",""))+":"+name)

def named(label):
    """A place's name as it reads in the middle of a sentence."""
    return "the "+label[4:] if label.startswith("The ") else label


def upper(text):
    return text[:1].upper()+text[1:]

def sky(meta):
    """The day and the night of the whole world, as a dict."""
    r=rng(meta,"sky")
    pool=PLAIN_SKIES
    if strange(meta) and r.random()<.85:
        pool=STRANGE_SKIES
    name,what,why,living,light=r.choice(pool)
    return dict(name=name,what=what,why=why,living=living,light=light)

def peoples(meta):
    """The peoples of this world, each with the places where some of them live."""
    r=rng(meta,"peoples")
    chosen=r.sample(PEOPLES,2)
    if strange(meta):
        chosen=r.sample(STRANGE_PEOPLES,2)+chosen[:1]
    homes=[s["id"] for s in meta.get("sites",[])]
    r.shuffle(homes)
    out=[]
    for n,(name,look,origin,food,night,rub) in enumerate(chosen):
        out.append(dict(name=name,look=look,origin=origin,food=food,night=night,rub=rub,places=homes[n::len(chosen)]))
    return out

def meal(meta,site):
    """What one place eats. Two places in the same land may well differ."""
    dish,what,why,manner=rng(meta,"meal:"+site["id"]).choice(MEALS.get(site["biome"],MEALS["farmland"]))
    return dict(dish=dish,what=what,why=why,manner=manner)

def night(meta,site):
    """What people do together when it gets dark. Places of one kind differ as far as they can."""
    pool=NIGHTS.get(site["kind"],NIGHTS["Home"])
    alike=[s["id"] for s in meta["sites"] if s["kind"]==site["kind"]]
    n=rng(meta,"night:"+site["kind"]).randrange(len(pool))+alike.index(site["id"])
    short,seen,why=pool[n%len(pool)]
    return dict(short=short,seen=seen,why=why)

def at(meta,rows,key):
    """The customs of one place, or None where nobody lives by a clock at all."""
    site=next((s for s in meta.get("sites",[]) if s["id"]==key),None)
    if not site:
        return None
    r=rng(meta,"away:"+key)
    own=dict(sky=sky(meta),meal=meal(meta,site),night=night(meta,site),other=None,away=None)
    others=[s for s in meta["sites"] if s["id"]!=key]
    r.shuffle(others)
    differs=[s for s in others if meal(meta,s)["manner"]!=own["meal"]["manner"]]
    if differs:
        home=differs[0]
        theirs=meal(meta,home)
        own["away"]=dict(home=home["id"],trade=r.choice(TRADES),how=r.choice(COMING).format(home=named(rows[home["id"]]["label"])),habit=theirs["manner"],dish=theirs["dish"],taken=r.choice(TAKING))
        own["next"]=(differs[-1]["id"],meal(meta,differs[-1]))
    own["other"]=next((p for p in peoples(meta) if key in p["places"]),None)
    return own

def stranger(own):
    """The person from elsewhere, in a few sentences."""
    a=own["away"]
    article="an" if a["trade"][0] in "aeiou" else "a"
    return f"There is {article} {a['trade']} who {a['how']}. Back there, {a['habit']}, and the {a['trade']} still keeps to it. {a['taken']}"

def daily(meta,rows,key):
    """More rows for a page of daily life: (title, text, where it points to)."""
    own=at(meta,rows,key)
    if not own:
        return []
    s,m,n,p=own["sky"],own["meal"],own["night"],own["other"]
    eats=f"{m['what']} {m['why']} At table, {m['manner']}."
    if own["away"]:
        where,theirs=own["next"]
        eats+=f" In {named(rows[where]['label'])} it is {theirs['dish']}, and each place is a little sorry for the other."
    out=[(SKY,f"{s['what']} {s['why']} {s['living']}",None),(TABLE,eats,None),(NIGHT,f"At dark, {n['short']}. {n['why']}",None)]
    if own["away"]:
        out.append((AWAY,stranger(own),own["away"]["home"]))
    if p:
        out.append((OTHERS,f"Some of {p['name']} live here. {p['look']} {p['origin']} {p['food']} {p['night']} {p['rub']}",None))
    return out
