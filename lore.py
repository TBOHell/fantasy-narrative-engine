"""Daily life: what people do, eat, remember and worry about when no story is looking at them.

None of this is a quest. It is what was going on before anybody arrived and what goes on afterwards.
{who} and {two} are people who live at the place, {other} is a settlement along the road and {news} is
the trouble of another region. Rows that need magic are marked with ODD and stay out of plain worlds.
"""
from random import Random
import customs
import livelihoods
import scenery
from composer import link,record
from naming import tidy
from patterns import GODS
from semantics import payload

ODD="~"

# How a region feeds itself: three kinds of work, then two things on the table.
LAND={
"desert":["Work starts before dawn and stops when the shadows are gone. The second half of the day begins at dusk, with lamps.","Most families keep one camel, one date palm and a share in a well, and could tell you the exact worth of each.","Caravans pay for everything here. When none come for a month, people mend awnings and pretend not to be counting.","Flat bread is baked in hot sand and slapped clean against the knee.","The good dates are for sale. The ones that people eat themselves are small, split and much better."],
"forest":["Charcoal is the money crop. The stacks burn for nine days, and somebody has to sit up with them every night.","Timber is cut in winter, when the sap is down and the sleds run. Summer is for bark, honey and mending.","Every household has a stretch of wood it may pick from. The borders are old trees, and everyone knows them by sight.","There is mushroom soup from the first rain to the first frost, and after that there is dried mushroom soup.","Acorn flour is for bad years. People keep a sack of it and hope to throw it away."],
"peaks":["The animals go up in spring and come down in autumn, and half the village goes with them. The other half quarries stone.","Every path has a family that looks after it, and strangers pay that family in coin or in carrying.","In winter there is no work outside. It is when most of the rope, cheese and children are made.","Hard cheese is eaten with everything, and at the end of winter it is eaten with nothing.","Tea comes salted, with butter. Guests are watched kindly as they try it."],
"isles":["The day follows the tide and not the sun. Shops may open at three in the morning and nobody finds it odd.","Oysters, salt and rope go out, and wood comes in. A broken chair is a serious matter here.","Children gather cockles before lessons. The best places are family secrets and are told at weddings.","Seaweed is dried on the roofs and goes into the bread, the soup and the mattress.","Smoked eel is for company. Everyone else gets the head."],
"city":["Nobody makes anything from start to finish. A shoe passes through six houses on one street, and all six blame the others.","The night trades are as large as the day ones. Bakers, carters and lamplighters have their own taverns, open at dawn.","Rent is due on the same day for the whole quarter, and on the evening before it the pawnshops stay open late.","Supper is bought on the way home from someone with a cart, and there is a great deal of loyalty to particular carts.","Bread is judged by weight, and the baker’s thumb is watched."],
"tundra":["The herd decides where people live. The houses are heavy, but they do come apart.","Ice is cut in blocks and sold in the south, which people here still find funny.","Nets go under the ice in the dark months. It is cold, dull work, so people sing, and the songs are filthy.","Fat is given to guests and children first. Refusing it is a way to start a feud.","Berries are picked for two weeks of the year and are spoken of for the other fifty."],
"ash":["Vines grow in the old ash, each in a hollow of its own, and the wine tastes a little of smoke.","Sulfur is dug by those who need money fast. They cough, they are paid well, and they retire at thirty.","Sweeping is a paid trade. Each roof is swept daily, because wet ash is heavier than snow.","Stews are buried in the hot ground in the morning and dug up at noon. Marks on the lids prevent arguments.","Everything has grit in it. People here chew carefully and have strong opinions about millstones."],
"fungi":["Logs are laid down in rows and watered like vegetables. A good log bears for six years and may be left in a will.","The big caps are cut for leather. It takes four people and a ladder, and nobody may sneeze.","Lamp growers sell light by the jar. It has to be fed, and it goes out if it is neglected.","Broth is kept going for years, and a newly married couple is given a ladle of their parents’ to start their own.","There are forty sorts for the pot and three that kill. The children’s rhyme is about the three."],
"marsh":["Reeds are cut in winter from the ice and in summer from boats. Half the roofs in the country started here.","Peat is dug in spring, stacked in summer and burned in winter. A family’s stack tells you how the year went.","Eels are the rent, the wages and the wedding present. They are counted in sticks of twenty-five.","Duck eggs come with every meal, and children are sent to find them in places where adults are too heavy to go.","The water is boiled and flavored with mint. Nobody drinks it cold twice."],
"salt":["Salt is raked into rows in the morning, while it is still soft. By noon it would break the rake.","Everyone wears a strip of dark cloth across the eyes. Good ones are handed down and lent for journeys.","Water comes in by mule and salt goes out. The mules know the way and are paid in the first bucket.","The meat is excellent and keeps for years. What people long for is lettuce.","Bread is baked without any salt at all, as a kind of rest."],
"steppe":["Wealth has four legs and can wander off, so people are generous while they have it.","Camp moves five times a year. A household can be packed before breakfast, and it is a point of pride.","Felt is made by everyone together: wool, water and a whole day of walking on it in a line.","Sour milk is offered at every tent, and it must be finished.","Meat is for autumn. In spring people eat cheese, and look at the animals, and wait."],
"crystal":["Prospectors come for a season and stay for ten years. Most now do something sensible, such as laundry.","Stones are sorted by the note they give. The best sorters have never needed to look.","Lenses are ground in cellars, by the light of one window, by people with very steady hands and short tempers.","Food is wrapped in cloth and eaten with wooden spoons, because a dropped fork can be heard for a mile.","Supper is a soft one here: porridge, dumplings and baked fruit."],
"farmland":["The year has two bad months, before the harvest and after the taxes. Everything else is weather.","Fields are worked in strips, so nobody has all the good soil. It is inefficient, and it keeps the peace.","Everyone owes a neighbor some days of work, and a notch is cut in the barn door for each one.","Bread, onions, cheese and small beer are carried out to the field at ten and again at three.","Pigs are killed in the first frost. For a week everyone is generous, and very tired of sausage."],
"moor":["Sheep, peat and stone are all there is, and the people do well enough by selling each to whoever lacks it.","Walls are repaired in winter. Each builder leaves one odd stone, and can find it again years later.","Wool is carded in the evening in whichever house has the best fire, so that only one fire is needed.","Mutton stew is started on the first day of the week and thinned until the last.","Oatcakes hang on a line across the kitchen, and tall visitors get them in the face."],
"coast":["Boats go out when an old person on the wall says so. No one has ever asked how it is decided.","Half the houses have a ship’s timber for a lintel. The law on salvage is known by heart, even by children.","Nets are mended in the street, and most of the news passes along them from one end to the other.","Fish is smoked, salted, pickled and stewed. On holidays there is chicken.","The last of the catch goes to whoever lost somebody at sea, and it is left on the step without knocking."],
"jungle":["People travel by river and measure distance in bends. A day’s walk through the trees is about half a bend.","Rubber, bark and resin go downriver. What comes back is needles, salt and gossip that is a month old.","Gardens move every few years. The old ones go wild, and anybody may pick there.","Fruit rots in a day, so the whole street eats the same thing at the same time.","Fish is baked in leaves, and the leaves tell you who cooked it."],
"badlands":["Most people came to dig, and most of them now sell things to people who come to dig.","Clay is good here, and so is the light. The potters would never say it is worth staying for.","A claim must be worked one day in thirty, or it lapses. On the thirtieth day, the hills are full of people with one shovel each.","Beans. There are a dozen ways to do them, and people will tell you that they’re different.","Coffee is boiled with the grounds in and drunk through the teeth."],
"lakes":["Everyone farms a little, fishes a little and ferries a little. Asked for a trade, they say “the lake”.","Boats are built in winter in the big sheds, and in spring the whole village carries them down.","Ice is stored in sawdust under the boathouses. By August it is worth more than fish.","There is trout for guests and perch for the family, with a lot of careful talk about bones.","Rye bread is baked twice a year in rings and hung on a pole. By the end it needs an axe."],
"springs":["Visitors come for their health, and the town lives from their boredom.","Pipes run under every street. The fitters know who has a leak, who has a guest and who has a secret bath.","Mud is dug, sieved, warmed and sold by the bucket, with a printed list of what it cures.","Eggs, dumplings and whole hams are lowered into the pools on a string with a name tag.","The water tastes of nails. People grow to like it, or say so."],
"barrows":["Sheep keep the grass short on the mounds, and the mounds keep the wind off the sheep.","Chalk goes out by the cartload. Everything here is a bit white: boots, dogs, washing.","Things turn up behind the plow. By custom, a third goes to the finder, a third to the village and a third back into the ground.","Lamb is for spring, and a dish of it is carried up to the nearest mound and brought back empty. Dogs are suspected.","People brew with heather and barrow herbs, and the beer is stronger than anyone warns you."]}

# An ordinary day at each kind of place.
DAYS={
"Home":["The first sound is always the same: {who} opening a shutter that sticks.","Washing is hung by quarter. A gray sheet on the wrong line leads to a week of talk.","At dusk somebody walks the length of the street and says good night at every door. They take it in turns."],
"Market":["The stalls have no numbers, only histories. The best corner has been in one family through four disputes.","The market is over by noon. The bargaining goes on in the tavern, where it is called conversation.","Whoever sells nothing all day is bought a drink by the one who sold the most. Some do quite well out of it."],
"Mill":["People wait for their flour and talk. More is settled on the bench outside than in any council.","The miller’s cat has a wage, written down, of one saucer a day.","When the wheel stops at night, those who live nearby wake up."],
"Storehouse":["The count is read aloud on the first of the month, sack by sack. People do come and listen.","Two people carry the keys. By rule, they may not be friends.","Children are paid by the tail for mice, and the tails are inspected."],
"Ruin":["Goats graze in the great hall, and a line of washing hangs between two columns.","Half the houses nearby have a carved stone in the wall, usually upside down.","{who} shows people around for a coin and invents at least a third of it."],
"Lookout":["The watch lasts four hours. The wall is covered in small, very good drawings of clouds.","Whoever is on duty may not be spoken to, so people go up and speak to the dog instead.","The log says “nothing seen” on nearly every line. {who} writes it in a different hand each day, for variety."],
"Crossing":["People who are waiting get talking, and there have been three marriages this year.","Everything is weighed, listed and argued over. The regulars bring a cushion.","{who} can tell from the way people stand whether they’ll be back."],
"Observatory":["The lamp has to be trimmed every two hours, so nobody here has slept a night through in years.","There is a chart of every light that has ever failed to answer. It is short, and people don’t like to look at it.","Visitors come for the view and are handed a cloth. The glass is always in need of cleaning."],
"Resource":["Nobody may begin before the bell, and everyone is already there, looking relaxed.","The baskets are all of one size, by agreement, and the agreement took nine years.","The last hour is for the old and the sick, and those who pick for them go first."],
"Outpost":["Letters come on two days in seven. On the other five, people play cards for letters.","The garrison has a vegetable garden and is far prouder of it than of the wall.","{who} has been due to be relieved for a year and a half."],
"Camp":["The best spot by the fire is given to whoever is worst at cooking, to keep them out of the way.","People here have one bag each, and what is in it is not asked about.","Boots are dried in a row. In the morning {who} hands them out, and always gets one pair wrong."],
"Anchorage":["The harbor wakes with the tide. Three taverns open at once, and one of them does breakfast.","Boats are named after people who are owed an apology.","Ropes are checked by feel in the dark. {who} can do the whole quay without a lamp."],
"Sanctuary":["Guests get soup, a bed and a job, in that order. The job is usually peeling.","Nobody asks for how long. After a month, someone puts up a hook for your coat.","The door is never locked, and the hinge is never oiled, so that people know when somebody has come in."]}

CUSTOMS=[
"Newcomers are lent a pot. They give it back when they have one of their own, and are then considered to live here.",
"On the shortest day, debts smaller than a loaf of bread are forgiven. People go to some trouble to keep them small.",
"The dead are spoken of in the present tense for one year. After that somebody holds a supper, and the tense changes.",
"A broom across the doorway means a quarrel in the house. Callers come back tomorrow.",
"Nobody pays the midwife. She is simply never charged for anything, for the rest of her life.",
"Weddings are held at the worst time of the year for work, so that everybody has the day off.",
"The youngest at the table speaks first and the oldest has the last word. It is a slow way to argue, and it works.",
"Anybody may ask a stranger where they slept last night. It is an old way of checking for sickness, and it now counts as good manners.",
"A borrowed tool goes back with something small tied to it. A tool that comes back bare is a declaration.",
"There is an empty chair at every meeting for whoever will be living with the decision in fifty years. It gets quoted.",
"Birthdays aren’t kept. People celebrate the day on which they first did something useful.",
"When a house burns, each neighbor brings one thing out of their own. Some houses have become very odd inside.",
"Apologies are made with bread and in front of a witness. The bread is then eaten by all three.",
"Doors are painted when a child leaves home, so that they will be sure to know it again.",
"Nobody whistles after dark. Once it was a smugglers’ signal, and now it’s just rude.",
"The council meets standing up. Meetings used to last all night.",
"One day a year the apprentices give the orders. Most of them ask for lunch, and one or two are remembered for longer.",
"Mourners wear their coats inside out, and shopkeepers give them the right change without counting it aloud.",
"A promise made at a table counts. A promise made in a doorway doesn’t, and people take care where they stand.",
"Every child has to spend a week with a family they don’t like. It is called “learning the other soup”.",
"Lost gloves are put on the fence posts. In a cold spring the whole road seems to be waving.",
"The first and last lines of any contract are read aloud by a child. If the child laughs, it’s written again.",
"Old people are asked for advice on market days, and they sit in a row to be asked. There’s competition for the end seat.",
"People knock on the wood of a cart before it leaves, for luck, and to hear whether the wood is rotten.",
"~A coin is left on the well for whatever lives in it. In dry years it gives change.",
"~Names aren’t spoken near the old oak, because it collects them. People there say “you with the hat”.",
"~When a house has a ghost, it is counted in the census and excused from tax.",
"~Lullabies are licensed. There was an accident, and the whole street slept until Thursday.",
"~Shadows are swept off the step in the morning, politely, in case one is a guest.",
"~The dead may vote for one year. They are conservative about roofs and surprisingly relaxed about marriage.",
"~Children’s first teeth are planted. Nothing has ever come up, but the row is kept weeded.",
"~Any animal that speaks is asked for its opinion once, and is then left in peace."]

SAYINGS=["“Ask twice, carry once.”","“Every road is uphill for the one with the sack.”","“A dry boot is a rich boot.”","“Nobody drowns in their own soup.”",
"“The wall you mend is the wall you own.”","“Good news walks, and bad news has a horse.”","“Count the spoons, then count your friends.”","“A short winter is only a slow one.”",
"“If it’s heavy, it’s yours.”","“The dog knows the way, so feed the dog.”","“You can’t salt it twice.”","“Lend a ladder, learn a neighbor.”",
"“Even the mayor sits down to eat.”","“An open gate asks a question.”","“Rain is nobody’s fault and everybody’s business.”","“First the roof, then the opinion.”",
"“What the cat saw, the cat keeps.”","“Late is a place, and people live there.”","“The last one out carries the lamp.”","“There’s always a second bridge, and it’s always worse.”"]

PAST=[
"Eleven years ago the winter took a third of the animals and none of the people. That is still how it’s told: “and none of the people”.",
"There used to be two villages. The other one was closed down by a fever, and its bell now hangs here and is rung only for them.",
"A company of soldiers was billeted here for one winter. Several families have their noses, and nobody brings it up.",
"The old bridge fell in the middle of a wedding procession. Both halves of the party had a feast, one on each bank, and the couple swam.",
"A tax collector was once lost here for four days. There was an inquiry, and everybody remembered the same story word for word.",
"There was a school until the roof went. {who} was the last pupil, and still has the key.",
"The great fire began in a bakery. The baker’s family stayed, and they’ve been first with a bucket at every fire since.",
"Two generations ago people here were on the losing side. The flag is in somebody’s attic, and most people know whose.",
"The town was promised a canal. The first mile was dug, and it’s now an excellent place for ducks.",
"A traveling show wintered here and left behind a tent, a debt and {who}’s grandmother.",
"In the hungry year people ate the seed grain, and a neighbor sent more without being asked. The neighbor’s name is still on the barn.",
"The council was once thrown out over the price of candles. The new one put the price up, and people were too embarrassed to do it again.",
"The river moved in a single night and took the boundary with it. Two farms have been in the wrong country ever since.",
"A rich family built the big house, lived in it for six summers and left. The curtains are still drawn, and children dare each other to knock.",
"There was a strike that lasted for a year. {who} and {two} were on different sides of it, and they have been polite ever since.",
"A visiting doctor stopped the sickness by having the lower well closed. It was the good-tasting one, and some have not forgiven it.",
"The oldest building was a prison. It’s now the dance hall, and the acoustics are said to be excellent.",
"For one summer there was gold. There are still forty holes behind the village, each with a family name.",
"A landslide opened the hill and showed a wall that nobody had built. It was covered over again by a vote of nineteen to eighteen.",
"The statue in the square lost its head in a riot. The replacement was modeled on whoever was cheapest.",
"Refugees came through in {who}’s childhood and were given a night’s shelter. About forty of them never did leave, and the best cook in town is one.",
"There was a hanging, and later it turned out to be the wrong person. The rope is kept in the council room where everybody has to look at it.",
"A bad harvest was once blamed on a widow who lived alone. Her garden is tended now by the grandchildren of the people who drove her out.",
"The road used to go somewhere else. When it was moved here, three inns opened in one week, and one is left.",
"~It rained frogs one spring. The frogs were courteous, and some of them settled.",
"~A giant slept in the lower fields for a month. When it left, it had folded the fences and put them in a pile.",
"~For nine days nobody could lie. Four marriages ended, two began, and the council resigned.",
"~The moon came down to drink from the millpond. People here are tired of not being believed about it.",
"~A wizard paid for a night’s lodging with a bag of weather. One small storm is left, in a jar in the cellar.",
"~Everyone under ten once vanished for an afternoon. They came back with excellent manners, and won’t say who taught them."]

WORRIES=[
"The well has begun to taste of iron, and each household thinks that it alone has noticed.",
"There are nine children in the village and there used to be thirty. The benches in the schoolroom have been quietly removed, one by one.",
"Somebody is buying land and paying too much for it. {who} has sold, and won’t say to whom.",
"The healer’s hands have begun to shake. There is no apprentice, and nobody wants to be the first to mention it.",
"Coins from the last fair have turned out to be plated. Everyone has some, and everyone is trying to be rid of them.",
"The bread price goes up next week. {two} heard it from the miller’s child, and flour has been selling since breakfast.",
"A letter with an official seal has been lying unopened at the council house for five days.",
"The old boundary oath has to be renewed this year, and the only person who knows the words is ninety and enjoying the attention.",
"Some of the young people have bought good boots. Their parents have seen the boots.",
"The roof of the meeting hall is going. There’s money for the roof or for the road, and people have stopped sitting together.",
"Dogs have been taken from three yards, and there are no tracks. The fourth dog now sleeps in {who}’s kitchen.",
"The new schoolteacher has taught the children to ask why. There’s been a meeting about it.",
"A family at the edge of the village has stopped lighting its chimney. People take the long way past, so as not to have to knock.",
"There was a stranger at the last funeral, who wept more than the family did.",
"The bridge has a crack as wide as a finger. {who} has been measuring it with an actual finger, which isn’t helping.",
"Two weddings have been set for the same day, on purpose, by families who share one hall.",
"Someone has been leaving money on the steps of the poor. It would be lovely if {two} had not recognized the purse.",
"The winter store is smaller than the book says. Two people know, and each believes the other did it.",
"A soldier’s widow has had a letter from her husband. It’s dated last month.",
"The rat-catcher has raised the price, and has been seen feeding something behind the barn.",
"The swallows haven’t come back. The old people have stopped saying “late”.",
"There’s a cough going around. {who} has begun to count, and keeps the figure private.",
"{who} won the vote by one, and there was one more vote than there are voters.",
"The best singer in the village has gone silent, and won’t write down why.",
"~The scarecrow has been facing the village since the full moon, and somebody has given it a better hat.",
"~Everyone’s reflection has been half a second late this week. So far people are being tactful about it.",
"~The house spirit at {who}’s has given notice. Nobody knows what it wants, and the milk has gone off in the whole street.",
"~A door has appeared in the churned-up field, with a frame and a polished handle. The cows avoid it.",
"~The town ghost has begun to look frightened.",
"~Someone has been selling memories at a good price. {two} can’t recall whether they’ve bought any."]

# What passes between two settlements on the same road.
ROADS=[
"Bread flour goes to {other}, and candles come back. Each side is sure that it’s being overcharged.",
"There is a yearly tug-of-war with {other}. The rope is older than either council, and so is the argument about who let go.",
"People marry into {other} and complain about the cooking there for the rest of their lives.",
"The same carter has gone to {other} on the same day for twenty years. Letters, gossip and two cures for a cold depend on it.",
"{other} still owes for the grain it was lent in the bad year. The debt’s been left alone, since it is worth more as a favor.",
"Children learn a rude rhyme about {other}. In {other} they learn the same one, the other way around.",
"Anyone who is banished goes to {other}, and theirs come here. It has worked out rather well.",
"The healer here and the healer at {other} haven’t spoken in years, and they send each other every difficult case.",
"The good clay is here, and the good kilns are at {other}. Neither can make a plate alone.",
"The road to {other} is mended by both sides, starting from both ends. In the middle there is a stretch that nobody mends.",
"Before every market, somebody walks to {other} to find out the prices, and meets their somebody coming the other way.",
"Apprentices are traded with {other} for a year, and one in three stays.",
"When the bell at {other} rings at the wrong hour, people here pick up buckets and go. It has been needed twice.",
"{other} got the road, the fair and the magistrate. People here say that they never wanted them.",
"A song that is known here has five verses. At {other} they know a sixth, and won’t sing it to outsiders.",
"Last year {other} sent a gift with no letter. People here have been trying ever since to work out what it was for."]

# How trouble in one region is heard in another.
NEWS=[
"Word has come that {news}. It is believed by those who have cousins there and by nobody else.",
"The carters say that {news}. Prices have already gone up, though nothing from there is sold here.",
"“{News}” is now what people say here when somebody makes a poor excuse.",
"Three travelers have told it three ways, but they agree that {news}. {who} has begun to put a little aside.",
"They say that {news}. {who} laughed, and then went home and checked the locks.",
"A family has arrived with one cart and says that {news}. They’ve been given the empty house by the pump.",
"Children play a game in which {news}. The rules have been getting stricter.",
"At the last council {two} asked what would be done here if it is true that {news}. The minutes say that there was a silence.",
"Somebody has made a song about how {news}. It’s catchy, it’s unfair, and it reached here before the facts.",
"{two} has a brother there and has heard nothing for a month, except from strangers who say that {news}.",
"The council has voted to send help, because {news}. The help is still being argued about, and some of it has been eaten.",
"It’s known here that {news}. What people discuss is whether it could cross the river."]

TITLES=dict(work="Making a living",day="An ordinary day",custom="A local custom",past="What people remember",worry="On people’s minds",road="Along the road",news="News from elsewhere")


# First scenes at each kind of place. They work in any setting, with or without magic.
SCENES={
"Home":["Every door in the street is open and nobody is indoors. {a} is standing at the pump with everyone else, listening to someone from {place} read out a list of names.",
 "{a} is carrying furniture out into the road, very calmly, one chair at a time. {b} of {place} has bought the house, and the family found out this morning.",
 "A supper has been laid for thirty people, and twelve have come. {a} asks any stranger who walks by to sit down, quickly, before {b} arrives from {place}."],
"Market":["{a} has refused a sale for the first time in years. The buyer from {place} is holding out the right money, and people have stopped to look.",
 "Two stalls are selling the same stolen blanket, cut in half. {a} has noticed, and so has {b} of {place}, whose blanket it was.",
 "A child is trying to sell a very good horse for the price of a pie. {a} recognizes the bridle. It comes from {place}."],
"Mill":["The queue for flour is out of the door and nobody is being served. {a} has found a wedding ring between the stones, and wants to know whose hand it was on.",
 "{a} is grinding at night, which is against the rules, and paying the helpers double to keep quiet. The sacks are marked for {place}.",
 "Two families have come for the same sack. {a} has the book open at the page, and {b} of {place} has asked that the page should not be read aloud."],
"Storehouse":["{a} has emptied the whole store onto the grass to count it. It’s going to rain, and the count is wrong for the second time.",
 "Someone has been sleeping behind the grain. {a} found a blanket, a candle end and half a letter to {b} of {place}, and has told no one yet.",
 "Three carts from {place} have come for grain that was promised in a good year. {a} stands in front of the door with the key held behind their back."],
"Ruin":["{a} has roped off the east wall and won’t say why. {b} of {place} has offered money for one hour alone with it.",
 "A family is living in the old gatehouse. They have hung a curtain and planted beans, and {a} has been told to move them on by tonight.",
 "The diggers have stopped work and are sitting in a row. {a} has found a floor under the floor, and there’s a modern button on it."],
"Lookout":["{a} has rung the alarm, and now wishes they hadn’t. The riders on the ridge are coming slowly, and one of them is carrying a white sheet on a broom.",
 "The night watch did not write anything down. {a} finds the book open, the pen dry and a warm cup, and the path toward {place} freshly trodden.",
 "From up here {a} can see both of them: {b} on the road from {place}, and the people waiting behind the wall."],
"Crossing":["{a} has stopped the line. One cart has been weighed three times and is heavier each time, and the driver from {place} has begun to sweat.",
 "An old couple have paid to cross, turned back and paid again. {a} has let it go on all morning. On the far side, {b} of {place} is waiting for them.",
 "There is a paper for {b} of {place}, with a seal on it. {a} is supposed to hold anyone by that description, and has just waved them through."],
"Observatory":["{a} has been answering signals from {place} for a month. Today a messenger arrived from there, and says that the tower has been empty since spring.",
 "The lamp oil has been watered. {a} has worked out who did it, and is waiting for {b} of {place} to come and deliver some more.",
 "{a} hands over the telescope without a word. It’s pointed at {place}, where people are taking down the flags."],
"Resource":["The bell has not rung, and two hundred people are standing with empty baskets. {a} has the rope in one hand and an order from {place} in the other.",
 "{a} has caught a thief, who is about seven. The basket is nearly as big as the child, and {b} of {place} wants an example to be made.",
 "Someone has picked everything overnight, neatly, and left payment. {a} is trying to work out whether that’s a crime."],
"Outpost":["The relief has come at last: one very young person from {place}, on foot, with the wrong papers. {a} is deciding whether to laugh.",
 "{a} has opened a letter that was not for them. It’s for the whole garrison, and says to be gone by morning.",
 "The flag is upside down. {a} says it is a mistake. The new cook, who arrived from {place} yesterday, says it’s a signal."],
"Camp":["The fire is out and still warm. {a} is putting stones back around it so that it won’t look as if they left in a hurry.",
 "Everyone here has been asked to turn out their bags. {a} goes first. {b} of {place} would rather go last.",
 "{a} is teaching a stranger to tie a sling, using the stranger’s own broken arm. The stranger won’t say what happened on the road from {place}."],
"Anchorage":["A ship from {place} is lying just out of reach with a yellow flag up. {a} is shouting questions across the water, and doesn’t care for the answers.",
 "{a} is painting out the name on a boat. {b} of {place} will be here with the evening tide, looking for it.",
 "A crowd has come to see somebody off. {a} has counted: there are eleven people weeping and one checking the time."],
"Sanctuary":["Two guests have recognized each other over the soup. {a} has put down the ladle, and is standing between them.",
 "{a} has given the last bed to someone from {place}, and now there are people at the gate, asking politely whether anyone has come in.",
 "Someone has paid for a whole month and asked not to be disturbed. It’s the fifth week. {a} is holding the spare key."]}

WANTS=["wants to sell the shop and has told nobody","is saving for a headstone with the right spelling","has been offered a better place and can’t decide","is teaching a grown child to read in secret",
"wants one apology and knows exactly whose","is feeding a family that isn’t theirs","needs to be out of here before the harvest accounts are read","is learning to dance for a wedding they don’t approve of",
"wants to be asked to stay","is writing down the old songs before the last singer dies","has found something in the wall and put it back","is looking for the person who bought a certain gray horse",
"wants to win the vegetable prize fairly, for once","has a bag packed under the bed","is paying off somebody else’s fine","is trying to find out who sends the money each spring",
"wants the footbridge moved ten paces to the left","is hiding a cough","keeps a list of everyone who was kind that winter","is waiting for a letter that is a year late",
"wants to be buried on the other side of the river","is trying to give up giving advice","would like the dog back","hasn’t told the family that the money is gone",
"is building a boat a long way from any water","wants a truthful opinion of a very long poem","is looking for two reliable witnesses","has promised the same field to two people"]


def generate(doc,brief,sites,roads,tales):
    """One page of daily life for every settlement. Nothing comes up twice while there is something new."""
    magic=brief["themes"]["fantasy"] not in ("grounded","low")
    rng=Random("lore:"+brief["seed"])
    piles={}
    def draw(name,rows):
        pile=piles.get(name)
        if not pile:
            pile=piles[name]=[r.lstrip(ODD) for r in rows if (magic or r[0]!=ODD) and not (brief["godless"] and GODS.search(r))]
            rng.shuffle(pile)
        return pile.pop()
    out=[]
    for i,p in enumerate(sites):
        p["scene"]=draw("scene"+p["kind"],SCENES[p["kind"]])
        near=[b if a==p["id"] else a for a,b in roads if p["id"] in (a,b)]
        far=[t["id"] for t in tales if t["tale"]!=p["biome"]]
        key=f"life.{i}"
        body=dict(work=draw("work"+p["biome"],LAND[p["biome"]][:3])+" "+draw("food"+p["biome"],LAND[p["biome"]][3:]),
                  day=draw(p["kind"],DAYS[p["kind"]]),custom=draw("custom",CUSTOMS)+" People like to say: "+draw("saying",SAYINGS),
                  past=draw("past",PAST),worry=draw("worry",WORRIES))
        item=dict(id=key,place=p["id"],who=p["cast"][0],two=p["cast"][1] if len(p["cast"])>1 else None,road=None,news=None)
        if near:
            item["road"]=rng.choice(near)
            body["road"]=draw("road",ROADS)
        if far:
            item["news"]=rng.choice(far)
            body["news"]=draw("news",NEWS)
        record(doc,key,"type.thread","Daily life","home",body,{"origin":"connections-v1"})
        link(doc,key,"targets",p["id"])
        out.append(item)
    return out


LOOKS="What it looks like"

def at(meta,rows,key):
    """Daily life at one place, as (title, text, where it points to), with names as they are now."""
    out=livelihoods.daily(meta,rows,key,ordinary(meta,rows,key))+customs.daily(meta,rows,key)
    seen=scenery.view(meta,key)
    return out+([(LOOKS," ".join(seen),None)] if seen else [])


def page(meta,rows,key,description,told=None):
    """The description and the daily life of one place, without saying anything twice.

    `told` is for a book that is read from front to back: it remembers which place said what, and later places only point there."""
    life=at(meta,rows,key)
    way=livelihoods.of(meta,rows,key)
    if way and way["how"] in description:
        life=[(title,way["cost"] if title==livelihoods.TITLES[0] else text,to) for title,text,to in life]
    if told is None:
        return description,life
    first=lambda what: told.setdefault(what,key)
    label=lambda other: customs.named(rows[other]["label"])
    if way and first(way["how"])!=key:
        description=description.replace(way["how"],f"People get by here in the same way as in {label(told[way['how']])}.")
    people=customs.at(meta,rows,key)
    people=people["other"] if people else None
    out=[]
    for title,text,to in life:
        if title==customs.SKY:
            continue
        if title==customs.OTHERS and people and first(people["name"])!=key:
            text=f"Some of {people['name']} live here, as they do in {label(told[people['name']])}."
        elif first(title+text)!=key:
            continue
        out.append((title,text,to))
    return description,out


def ordinary(meta,rows,key):
    """What a page of daily life says apart from how people survive there."""
    p=next((p for p in meta.get("lore",[]) if p["place"]==key),None)
    if not p:
        return []
    names=dict(who=rows[p["who"]]["label"],two=rows[p["two"]]["label"] if p["two"] else "The next-door neighbor")
    if p["road"]:
        names["other"]=rows[p["road"]]["label"]
    if p["news"]:
        short=payload(rows[p["news"]])["short"]
        names.update(News=short,news=short[0].lower()+short[1:])
    body=payload(rows[p["id"]])
    return [(TITLES[k],tidy(body[k].format(**names)),p[k] if k in ("road","news") else None) for k in TITLES if k in body]
