"""Long stories and events that do not come out well.

Somebody good gets worse, two friends part for good, a win turns out to be a loss. They are sad but
human: nobody is evil, and nobody is saved at the last moment. How often they come up depends on
the outlook of the world. See moods.py.
"""
from story_form import E,S

SAGAS=[
# Corruption. {who} goes from lending bread to taking a debtor’s bed.
S("The Chalk Beside the Name",
 "{who} used to give away the last loaf at {a}. Now they ask who will pay for it.",
 ("town","trade sub","road out","trade sub"),
 dict(
  start=("a","The spring flour has spoiled at {a}. {who}, the baker, is buying sound flour a sack at a time. They used to give away the bread left at dusk. Now there is no bread left at dusk, and they have begun to sell it on trust.",
   ("Carry the next sack in for {who}","sack"),("Stand in the bread line with {other}","line")),
  sack=("b","At {b} the flour seller gives {who} one more sack on the strength of the bread debts. The seller has a mill hand to pay. When {who} says that some of the debts were meant as gifts, the seller puts a hand back on the sack.",
   ("Put down a coin toward the flour","round"),("Ask the seller to leave half the sack","round")),
  line=("b","{other} takes you to {b}, where the baker writes down what each family owes. {other} took a loaf when their child was ill. {who} said to pay when they could. Today there is a chalk mark by their name. People with a mark get no more bread.",
   ("Give {other} your place in the line","round"),("Ask {who} to rub out the mark","round")),
  round=("c","On the baker’s round at {c}, {who} takes a pot from a family that cannot pay. The flour seller will take pots in place of coin. {who} used to bring this family soup in that pot. They tell you which handle is loose.",
   ("Carry the pot to the flour seller","pledge"),("Buy the pot and give it back","pledge")),
  pledge=("d","The baker comes to {d} with a clerk. {other} owes for five loaves now. The clerk says a bed will cover the debt. {who} points out that the bed has a good frame. They helped {other} mend it last winter. There are three more names on the clerk’s sheet.",
   ("Pay what {other} owes for the bread","PAID"),("Take the clerk’s sheet to the council","HEARD"))),
 dict(PAID=("Five loaves paid for","{other} keeps the bed. The next morning {who} asks the clerk to write down what each family owns before they are given bread. A child comes for a loaf. {who} asks what sort of bed they sleep in."),
  HEARD=("The baker’s account","The council takes a day to hear you. By then the bed has been sold. The council asks {who} to keep baking and puts the clerk in charge of the debts. {other} sees the bed through a window on the way to work."),
  FLOUR=("The new price","The flour seller takes your pledge and clears the book. {who} starts it again the same evening. A loaf costs less if the buyer can name a neighbor with goods to pledge. By dusk there are more names in the book than loaves on the shelf.")),
 "pledge",("pledge","Pledge your credit for the whole bread debt","FLOUR")),

# Estrangement. {who} and {other} lose the yard they built and end their friendship.
S("Two Keys to the Yard",
 "{who} and {other} have worked in one yard for twenty years. Each has asked you for the other’s key.",
 ("town","trade sub","road out","any"),
 dict(
  start=("a","At {a}, {who} and {other} make wheels in a yard they once dug out of a bank together. While {who} was away, {other} put the yard up against a loan to pay the hands through a lean winter. The loan has come due. Each friend asks you to get the key from the other.",
   ("Ask {other} to show you the loan","loan"),("Ask {who} to show you the yard","yard")),
  loan=("b","At {b}, {other} shows you the loan and the pay book. Every coin went to the hands. One of them had come to work with a heel of bread for the whole day. {other} says they knew what {who} would say about the loan. That was why they signed alone.",
   ("Bring the pay book to the clerk","clerk"),("Ask the hands to come and speak","clerk")),
  yard=("b","{who} shows you the stack of wood at {b}. It took both friends six years to pay for the yard. {who} meant to sell the wood to meet the winter pay. {other} knew the wood would hardly fetch a thing until spring.",
   ("Ask a buyer what the wood is worth","clerk"),("Bring the deed to the yard clerk","clerk")),
  clerk=("c","The clerk at {c} has found a buyer for the yard who can pay today. {who} agrees to sell. They cannot keep the yard and pay the loan out of half its worth. {other} has found work a long way off and says that after the sale they want no letters. {who} takes a moment and says the same.",
   ("Walk with {who} to the sale","sale"),("Help {other} pack for the road","sale")),
  sale=("d","At {d}, the buyer counts out enough to pay the loan, with a little left. {who} wants the rest split in two, so they can each buy tools. {other} is willing to give up their own share. They ask {who} to put in the other half, so the hands can take a week’s pay while they look for work. The clerk asks you to read out one of the two terms before they sign.",
   ("Read out the shares for both friends","HALVES"),("Read out the extra week of pay","WAGES"))),
 dict(HALVES=("Two shares","The clerk counts two piles. One of the hands asks when there will be work again. Neither friend answers. Years later a carter brings word of {other} to {who}. {who} asks the carter to leave the name out next time."),
  WAGES=("One week’s pay","The hands get their week. {who} sells their own tools to pay for a room and goes to work for another wheelwright. When a letter meant for {other} comes to the old yard, {who} gives it back to the carrier. They know where to send it and leave the line blank."),
  BENCH=("A bench apiece","The buyer takes the yard and lets both friends keep a bench there until winter. {other} leaves before the first day’s work. {who} works at the same bench for the rest of their life. They never pass on the address {other} left with the clerk.")),
 "sale",("sale","Ask the buyer to lend both friends a bench","BENCH")),

# Disillusionment. {who} learns what the house did in the name of the vow they kept.
S("The Names Under the Wax",
 "The keeper at {a} has found their own name in a book of people who were given beds there.",
 ("town","shrine sub","road out","any"),
 dict(
  start=("a","For forty years {who} has kept the house at {a} where travelers sleep. A board over the door says that nobody slept outside while there was a free bed. {who} was born on the road and took the vow as soon as they were old enough. The old bed book says they slept there as a child. They remember a ditch.",
   ("Take the book to the old clerk","clerk"),("Look for the ditch with {who}","ditch")),
  clerk=("b","At {b}, {other}, who kept the old bed book, shows you little dots cut into the wax on the back cover. There is one for each empty bed that was kept for a guest who could pay. {other} says the house would have shut without those guests. The names on the facing page are the people sent away.",
   ("Ask {other} to bring the book","chest"),("Copy the marks and leave the book","chest")),
  ditch=("b","Below {b}, {who} finds the dry bank where their parent wrapped them in a coat. {other}, the old clerk, comes down after you. They remember that coat. They told the parent to strip some dry grass for a bed. There were six empty beds in the house.",
   ("Ask {other} to show you the accounts","chest"),("Sit with {who} until they can walk","chest")),
  chest=("c","{other} opens the house chest at {c}. The rule about saving beds is in the very first set of accounts. {who} reads it twice. Under it are orders to write down the people turned away as if they had stayed. Gifts to the house were paid by the number of names.",
   ("Carry the accounts to the public hearing","hearing"),("Ask the clerk to tell the keepers first","hearing")),
  hearing=("d","At {d}, the keepers ask {who} to renew the vow before the people who pay for the beds. There are twelve guests in the house tonight. {who} will give up the keys either way. They ask you whether to lay the accounts open now or hand them to the next keeper when the guests have gone.",
   ("Lay the old accounts on the table","OPEN"),("Wrap the accounts for the next keeper","WRAPPED"))),
 dict(OPEN=("Six empty beds","The gifts stop and the house closes before spring. {who} is asked to read out the names of those turned away. Halfway down the first page they reach their own. They finish the page and put the book down."),
  WRAPPED=("The book upstairs","The guests keep their beds. The next keeper puts the accounts in the chest and nails the old vow back over the door. {who} takes a room where they can see the sign from their bed. They ask the landlord to move the bed to the other wall."),
  COPY=("One name in every hand","The gifts pay for the beds until the end of the season. By then every house in the street has a copy of the account from the night {who} was turned away. People start asking {who} to tell them about the ditch. They begin crossing the street when they see somebody waiting.")),
 "hearing",("hearing","Pay the copyists to set down one night’s account","COPY")),

# Reversal. {who} saves the low street and loses the mill that fed it.
S("The River in the Road",
 "The water at {a} is up to the bread bench, and {who} has found somewhere for it to go.",
 ("town","road out","out","mill sub"),
 dict(
  start=("a","The low street at {a} is filling with water. {who}, the miller, says there is a way to let the river into its old bed. There are no houses in that bed now. There is a road, and the last cart from the low street is still on it.",
   ("Go down the road for the cart","cart"),("Ask the mill hands to clear the old bed","hands")),
  cart=("b","At {b}, the carter has stopped to pick up two people who cannot walk far in the water. The cart will be slow on the rise. From here you can see the river coming through the shutters of the first house.",
   ("Push the loaded cart up the rise","bank"),("Carry one passenger up on your back","bank")),
  hands=("b","At {b}, the mill hands are pulling fence rails out of the old bed so the cart can turn up the bank. They ask you to take an end. The gap is wide enough for the horse, and one wheel is still caught.",
   ("Lift the wheel over the last rail","bank"),("Unload the sacks to free the wheel","bank")),
  bank=("c","The last cart is on high ground at {c}. The water is still rising in the low street. {who} is ready to let the river into the old bed. {other} wants someone to fetch the people still trying to lift their goods above the water. There is time to shout from the bank or go down to the nearest doors.",
   ("Call the people up from the bank","mill"),("Go to the doors with {other}","mill")),
  mill=("d","By the time you reach {d}, the water has gone out of the low street. People are back at their doors. Then the mill wall settles and the wheel stops. The river has cut away the ground beneath it. {who} has one dry cart and time for one load. {other} wants it for the dry flour. {who} wants it for the stones, which cost half a life’s wages.",
   ("Load the dry flour onto the cart","FLOUR"),("Help the mill hands load the stones","STONES"))),
 dict(FLOUR=("Flour for a fortnight","The low street eats from the sacks. The stones go down with the floor. When the flour runs out, {who} joins the line for a loaf brought in by cart. It costs twice what they used to charge."),
  STONES=("Stones without a mill","The sacks are wet by morning. The stones lie on blocks while {who} asks for a loan to build on higher ground. By winter the mill hands have taken work elsewhere. {who} sells one stone for less than the cost of moving it."),
  BOATS=("The cost of two loads","The boat crews get the flour and the stones out. The new bed takes the road and the mill yard with it. {who} sells the stones to pay the crews. The buyer sends the old mill hands to fetch them.")),
 "bank",("mill","Hire the boat crews to take both loads","BOATS")),

# Four claims on one crew. One set of neighbors gets the work and three bear the wait.
S("One Crew Before Frost",
 "Four sets of neighbors at {a} have paid for the same crew, and each wants the first week.",
 ("town","mill road out","sub","any"),
 dict(
  start=("a","After the floods, four sets of neighbors at {a} put their money together to hire a crew. The crew can finish one job before the ground freezes. {who} took the money and promised that each set would have a say. Now each wants the other three struck off the list.",
   ("Carry the mill tally to the bank houses","water"),("Carry the roof bill to the road keepers","roof")),
  water=("b","At {b} the miller lays out the tally. The mill can grind the winter grain if the crew mends its race. {other} lives below the bank and shows you water under the bed. The bank will take the whole week too. The miller says the bank houses can be emptied. {other} asks where the miller thinks the people will go.",
   ("Take the miller’s tally to the hearing","grain"),("Take {other} to speak at the hearing","grain")),
  roof=("b","At {b} the schoolkeeper shows you the bill for a roof. The room took in whole families during the flood and now there is nowhere dry to lay a bed. The road keepers say the crew must mend the cut in the road instead. Their carts earn the money for bread, and they have walked their loads through mud for a month.",
   ("Take the schoolkeeper’s bill to the hearing","shelter"),("Take the road keepers to the hearing","shelter")),
  grain=("c","{who} hears all four claims at {c}. The mill needs its race, the bank houses need their bank, the school needs its roof, and the carters need their road. The miller and {other} both refuse to pay for the roof or the road. The schoolkeeper and the carters each say they will take back their share if any other work comes first. {who} asks you to help choose which of the two water claims goes to the crew.",
   ("Ask the crew to mend the bank","BANK"),("Ask the crew to mend the mill race","MILL")),
  shelter=("d","{who} hears all four claims at {d}. The schoolkeeper says a dry room would take in the people below the bank. The carters say an open road would let them bring in flour. Neither will give way to the other or put money into the bank or the mill. The miller and {other} each threaten to take their share back if any other work comes first. {who} asks you to help choose which of the two claims for a way through winter goes to the crew.",
   ("Ask the crew to roof the school","ROOF"),("Ask the crew to mend the road","ROAD"))),
 dict(
  BANK=("The Bank Holds","{who} spends the whole purse on the bank before anyone can take back a share. {other} keeps the house. The miller sells the grain cheap to pay for flour from up the river. When the bill comes, one of the names on it is {other}’s."),
  MILL=("The Mill Goes First","{who} gives the crew the purse and the mill starts up again. The bank houses are emptied before the next rise. {other} pays for a bed in a room with five other people. The miller still has the spare key to {other}’s house."),
  ROOF=("The Road Stays Shut","{who} pays for the roof. By frost there are beds in the school, and the books are in a chest. The carters sell two horses to buy food. One of the buyers used to pay them to bring in coal."),
  ROAD=("The Roof Comes Off","{who} pays for the road. The first carts in bring flour and carry out the school benches, which the schoolkeeper sells to pay for dry rooms. The landlord charges by the bed. Some families have to send their children to sleep in other houses."),
  DAYS=("Pay for the Lost Days","The neighbors agree to have the crew spend two days on each water job. The mill race and the bank both need more work than that. The ground freezes with the bank dug open. {who} pays the crew for the days worked, and {other} pays a carter to take the bed away.")),
 "grain",("grain","Ask the crew to split the week between both water jobs","DAYS")),

# A clerk holds firm and loses a desk. The people who used to copy the roll start to question it.
S("Thirty Names Short",
 "The clerk at {a} has left the winter bread roll unsigned.",
 ("town","trade sub","out","any"),
 dict(
  start=("a","{who} writes the bread roll at {a}. A new rule strikes off anyone who missed the last count. The count was held while the river was up, and people on the far bank could not come. {who} has left the roll unsigned. The bakers will hand out bread on the old roll for one more day.",
   ("Take the old roll to the bakers","bread"),("Take the new rule to the far bank","bank")),
  bread=("b","The bakers at {b} show you what is left in the bins. {other}, who keeps the town purse, says the new roll was meant to stop people drawing bread under the names of kin who have moved away. It has done that. It has also cut out thirty people who still live here. There is flour for them if every loaf is baked smaller.",
   ("Bring a smaller loaf to the clerk","copy"),("Copy the flour count for the hearing","copy")),
  bank=("b","At {b} people from the far bank are drying the slips that used to get them bread. One has traded a good pot for a sack of oats. Another says the town can keep its bread and asks you to leave their name alone. {who} has asked them all to come to the hearing, but some will have to leave work to go.",
   ("Walk with the people who can come","copy"),("Write down who will lose a day’s pay","copy")),
  copy=("c","At {c} {other} offers to put three of the missing names back if {who} signs. {who} trained the two copyists standing by the desk. They watch {who} set the pen down. One copyist has a parent on the far bank. The other has three children and buys bread on the roll.",
   ("Carry the unsigned roll to the hearing","hearing"),("Ask the copyists to bring both rolls","hearing")),
  hearing=("d","At {d} {other} says there will be a new clerk in the morning. {who} says the two rolls should stay on the table long enough for the town to see who has been struck off. The people from the far bank can speak for themselves if they are called. Some have told you that their employers must hear nothing about their taking bread.",
   ("Call the missing households up to speak","HEARD"),("Ask for smaller loaves at the hearing","LOAVES"))),
 dict(
  HEARD=("The Unsigned Roll","The council hears the households and keeps the new rule. One person who speaks loses a place in a yard that will not hire people on the roll. Both copyists refuse to strike through the missing names in the old book. The new clerk does it. {who} is sent a sack of papers to sort at home, at half the old pay."),
  LOAVES=("The Narrow Desk","The council puts the names back and cuts every loaf. {who} loses the desk. When the new clerk comes, both copyists ask to see how the bread is counted before they will write down a name. The copyist with three children is the first to bring a loaf in to be weighed."),
  PAY=("A Wage Held Back","The bakers agree to keep the old roll for another week if someone pays for the extra flour. {who} and the two copyists pledge a week’s pay. The new clerk will not put the bread on the town bill. At the end of the week, the bakers take the old roll off the wall and ask for their money.")),
 "hearing",("hearing","Ask the bakers to keep the old roll for a week","PAY")),

# A debt comes due. Revenge can cost a potter the kiln and teach the person who lost a home to use the same excuse.
S("The Price of the Kiln",
 "{who} has found the letter that could make {other} pay for a house sold years ago.",
 ("town","trade sub","road out","any"),
 dict(
  start=("a","{who} asks you to read a letter at {a}. Years ago {other} borrowed money for the kiln on the strength of both their names. When the debt came due, {other} said both had agreed to it. The court sold {who}’s house. The letter is in {other}’s hand and starts, “I know you told me to leave your name off.”",
   ("Take the letter to the kiln","kiln"),("Take the letter to the old lender","lender")),
  kiln=("b","There are six people at work at {b}, and only {other} owns a share in the kiln. The rest are paid when a firing sells. {other} reads the letter and says the loan bought wood and paid the crew through a bad winter. One of the workers asks whether there will be work here next week. {other} says to ask {who}.",
   ("Ask the workers what they are owed","house"),("Ask {other} why they kept the letter","house")),
  lender=("b","The old lender at {b} remembers {other} asking for enough to keep six people at work through winter. They remember the sale of the house as well. {who} asked for a day to take the shelves down, and the buyer said the shelves went with the house. The lender offers to say in court that they never spoke to {who}.",
   ("Ask the lender to come to court","house"),("Ask to see the bill of sale","house")),
  house=("c","{who} takes you past the old house on the way to {c}. A stranger is shaking a cloth from the upper window. {who} used to do that while {other} swept the step. They shared the house before the kiln did well. {other} has offered a share of every firing until the house is paid for. A court order would let {who} sell the kiln at once.",
   ("Ask {who} to hear the terms","court"),("Bring the old letter straight to court","court")),
  court=("d","At {d} {other} admits signing for both names. The court will record the debt and let {who} choose how to collect. The kiln would fetch the price of the house, but the buyer can turn out the crew. The offer of a share of each firing could take years. {who} asks you to read one of the two orders aloud.",
   ("Read the order to sell the kiln","SOLD"),("Read the order to take a share of each firing","SHARE"))),
 dict(
  SOLD=("No Smoke by Noon","The buyer shuts the kiln and sells the bricks. {other} leaves before the cart has come for the last load. One of the workers asks {who} for the wages still due. {who} says the money from the sale was promised elsewhere. A second worker comes the next day. {who} has already put the purse away."),
  SHARE=("The Debt in Full","{other} pays after every firing, even the one that comes out cracked. Years later, when the last coin is due, {who} waits by the door. One of the workers brings it. {other} has paid them a penny to come in their place."),
  CREW=("A Share of the Fine","The crew put their savings together and buy the claim for less than the house cost. They take over the kiln and ask {other} to go. {who} comes by in winter to ask for work. The crew have just enough for their own hands.")),
 "court",("court","Ask the crew to buy the claim together","CREW")),

# A love begins over a missed meal. Two people can wait at a cost or part while they can still say why.
S("Two Cups at the Weighhouse",
 "The keeper of the scales at {a} has started bringing two cups to work.",
 ("town","trade sub","road out","road camp out"),
 dict(
  start=("a","{who} keeps the scales at {a}. {other} has brought in the last load and missed the meal at the cart yard. {who} pours tea into the spare cup. When {other} takes it, their hands touch, and {who} forgets to tell them what the load weighs. The yard is shutting and {other} still needs to be paid.",
   ("Carry the weight slip to the yard","slip"),("Bring the yard clerk to the scales","scales")),
  slip=("b","The clerk pays {other} at {b}. {who} is there with both cups and asks whether {other} would come back when there is no load to weigh. {other} says yes before asking when. The clerk tells them a road crew is hiring for a year. {other} has been trying to get on that crew since they were old enough to draw pay.",
   ("Take the cups so they can walk","walk"),("Fetch the notice about the road work","walk")),
  scales=("b","After the clerk pays out at {b}, {other} helps {who} stack the weights. “I stayed to see you,” says {other}. “I could have weighed the load this morning.” {who} asks them to come for supper. {other} has an offer of a year’s work on the road crew and has to give an answer when the crew leaves.",
   ("Offer to finish stacking the weights","walk"),("Ask when the road crew sets out","walk")),
  walk=("c","By the time you meet them at {c}, {other} has eaten at {who}’s table for three weeks. {who}’s father can still lay three places, but needs help to stand up after the meal. {other} asks {who} to come with the crew. {who} says they cannot leave their father. They walk as far as the next bend with their hands joined.",
   ("Find out when the crew comes back","cart"),("Ask the yard about work close by","cart")),
  cart=("d","At {d} the road crew is loading its cart. The yard can give {other} six months of work close to {a}, unloading sacks. After that the yard has no work to offer. If {other} stays, the crew will give the place away. {who} says they want {other} to stay, and cannot say how long it will be before they can leave. {other} asks you to carry their answer to one foreman or the other.",
   ("Tell the yard foreman they will stay","STAY"),("Tell the road foreman they will go","PART"))),
 dict(
  STAY=("The Half Year","{other} works at the yard until the sacks stop coming. In the last week {who} hears them ask a carter what the road crew pays. That evening {who} starts to set out three cups, then puts one back. {other} said they would be late and has stopped saying when they will be home."),
  PART=("The Separate Keys","{other} takes the road post. Before they climb up, they tell {who} they would spend the whole year waiting for a word to come home, and ask {who} to send no such word. {who} says they had meant to ask the same. Each gives back the key to the other’s room. {who} goes to open the weighhouse before the cart is out of sight."),
  CART=("The Late Cart","The carter takes {other} on for less pay than either foreman offered. At first there is time for supper at {a} every second run. Then the carter loses a horse and changes the road. The next time {other} pays for a ride back, they get in after {who} has left for work. The gate is bolted from the yard side.")),
 "cart",("cart","Ask the local carter to take them on","CART")),
]

EVENTS=[
# Real loss. The hearth keeper loses the old house or the means to work in the new one.
E("The Line Above the Hearth",
 ("town", "The hearth keeper at {a} has been told to leave the old bakehouse. The river has taken the ground under one wall. The keeper wants another day to lift the hearthstones."),
 ("road", "A carter at {b} has one cart going out before the low road floods. The hearth keeper wants room for a load of stone. The iron bake doors weigh just as much."),
 ("out", "The mason at {c} has a dry shed ready for the hearth keeper. The new hearth can be made from any sound stone. The bake doors would take a season’s pay to make again."),
 "The keeper’s family baked at {a} for three lives. The stone above the hearth has a line for every child who grew tall enough to reach it. The keeper can save the stones or the doors on the last cart.",
 "Load the marked stones onto the cart. The old wall falls that night and takes the iron doors with it. The keeper brings the stones to the shed and takes a job carrying flour for another baker.",
 "Load the iron doors onto the cart. The keeper has bread to sell again before the month is out. The hearth goes into the river with the wall. The keeper had meant to show a grandchild which line was theirs.",
 "At {a}, the end of the bread queue once stood where the bank now drops away."),

# Real loss. A grower loses the orchard or the winter crop that pays the rent.
E("Six Pear Trees",
 ("town", "A pear grower at {a} wants the ditch ward to send the last of the pond water to six old trees. The ward has set it aside for the beans that feed the grower’s house."),
 ("out", "The ditch ward at {b} has two dry cuts to fill and water for one. One goes to a stand of pears. The other goes to the bean ground. Both plots belong to the same grower."),
 ("any", "The grower’s grown child at {c} is shelling the few beans that filled before the dry spell. They say the pears have seen worse. They were too young to remember the year the well went dry."),
 "The pears have a thin leaf and a sweet fruit that nobody here grows now. The grower’s parent set the trees. The beans are for the house and for the rent, which the grower pays in food.",
 "Send the last water down to the pear trees. The trees hold their leaves. When the beans fail, the grower sells the cow to pay the rent. The child takes the milk pail down from its hook.",
 "Send the last water down to the bean ground. There are enough beans to fill the rent sacks. All six trees die before the next rain. The grower cuts one twig from each and finds dry wood in every cut.",
 "The ditch ward at {b} has to dig the pond deeper. The old low mark is a spade’s length up the bank."),

# Real loss. A bell founder loses the family mold or the bench earned by years of work.
E("The Little Bell Mold",
 ("town", "At {a}, an old bell founder has died owing for the last load of tin. The founder’s pupil needs the bench to keep taking work. A buyer has come to look at the small bell mold."),
 ("trade sub", "A buyer at {b} wants one piece from a dead bell founder’s shop. They will pay the full debt for the little mold. The founder’s pupil has asked them to buy the bench instead."),
 ("any", "The tin seller at {c} is short of coin for the next load. The dead founder’s pupil has asked for time to pay, but the tin seller has a cart bill due at dusk."),
 "The founder made the mold for the pupil’s first bell. Selling it will clear the debt and leave the pupil with the shop bench. The tin seller can also clear the debt by taking the bench and selling it to a joiner who has cash in hand.",
 "Put the little mold into the buyer’s hands. The tin seller stamps the bill paid. The buyer casts one bell and breaks the soft mold to get it out. The pupil hears the bell once as it goes by on a cart.",
 "Give the tin seller the shop bench. The joiner takes it that night. The pupil wraps the mold in wool and goes back to day work at the yard. There is no bench there the pupil may use.",
 "The tin seller at {c} now asks for half the price before a load is sent."),

# Real loss. Two kin lose the last piece of a home or their right to go back to it.
E("The Slate from the Roof",
 ("town", "The clerk at {a} is taking the deeds of houses lost to a slide. Two kin still hold theirs. One wants the town’s last room. The other wants to keep the right to go back."),
 ("road", "A mule keeper at {b} has been asked to fetch a painted slate from a house lost in the slide. The mule will go as far as the foot of the hill. The rest is a long climb on foot."),
 ("out", "A stone ward at {c} has marked a house for pulling down. The roof has slid onto the path below. Someone who lived there has asked for time to take one slate from it."),
 "The slate has the two kin’s heights on it from when they were small. At noon the clerk will take the deed in trade for the last room, if both kin come to sign. The ward must clear the path at the same hour.",
 "Walk both kin down to the clerk. They give up the deed and take the room. The ward breaks the slate with the rest of the roof and uses the chips to fill a rut.",
 "Lead both kin up to fetch the slate. They reach it before the ward starts. The room goes to the next house on the list. The kin keep the deed, but the rest of the house comes down and they go to live in two sheds a mile apart.",
 "The first rain leaves a long strip of bare clay above {c}."),

# Open. A parent loses a place to wait or the one chance to follow a poor lead.
E("A Place on the Up Cart",
 ("town", "A rope maker at {a} has had no word from a grown child since the quarry shut. A carter has seen someone like them on the upper road. The rope maker has to take a new room here by dusk or give it up."),
 ("road", "A carter at {b} has room for one more on the up cart. A rope maker wants to look for a child who used to work at the quarry. All the carter saw was a coat like theirs."),
 ("out", "The quarry gate at {c} is shut. The gate keeper says the crew went away in small lots. A rope maker has been here twice to ask which lot took the upper road."),
 "The child left home after a hard word and wrote twice from the quarry. The rope maker’s old room is let from tomorrow. The new one is in the same yard, where the child would know to ask. Its keeper needs a tenant who can move in today.",
 "Carry the rope maker’s bag to the up cart. At the far end three people recall the coat. Each points down a different road. Back at {a}, the key to the new room goes to the next tenant.",
 "Carry the rope maker’s chest into the new room. The up cart leaves with its last place filled. The carter takes a coast run next, and the rope maker has no other ride up before the pass shuts.",
 "A letter for the rope maker can still be left at the quarry gate at {c}. The gate keeper comes there once a month."),

# Open. A ford keeper loses the post or the faith of people who used to trust it.
E("The Board at the Ford",
 ("town", "The ward at {a} wants the ford board put back up. Two drovers have asked for their toll back. The keeper took it before the rise and has kept the ford shut since."),
 ("road", "The ford keeper at {b} has laid the board face down. A weighted line found less bed under the middle of the ford than it did before the rise. The next line came up caught in an old branch."),
 ("out", "A shepherd at {c} crossed the ford before first light and says it held. The ford keeper asks where they stepped. The shepherd followed a beast and could not find the same line again."),
 "The ward says the keeper must hang the board or give up the post. People have always taken the board to mean that the ford has been proved. The river is still too brown to see what the first line found.",
 "Take the ford key back to the ward. The keeper will not hang the board. Two drovers who asked for their toll back come to stand with them. The ward leaves the board down for now and fills the keeper’s post that night.",
 "Hang the board with its blank face showing. The ward lets the keeper stay. At the bank the keeper tells each party what the line found. The drovers turn their beasts round, and start asking the shepherd for word of the ford.",
 "Two poles at {b} still mark the old line across. From the bank you can see where one has come loose."),

# Open. A kiln keeper loses the next firing or a sister’s chance to come back to a place of her own.
E("The Spare Bed at the Kiln",
 ("town", "A tile maker at {a} wants work and a bed. The kiln keeper has plenty of clay ready, but the only bed is still kept for a sister who left before the last thaw."),
 ("sub", "At {b}, the kiln keeper turns the spare mattress each morning. The keeper needs a second pair of hands for the tile order. The only worker who has come asks for a place to sleep through the cold months."),
 ("road", "The driver at {c} has brought back a letter for the kiln keeper’s sister. The driver asked at every yard where she used to work. Two had shut and a third had changed hands."),
 "The sister left because every offer of a bed used to come with a day’s work owed. This time the kiln keeper promised her a bed of her own. She said she would think about it. The tile maker can stay the whole cold season if they take the bed today.",
 "Carry the tile maker’s chest to the spare bed. They stay and the order goes out. The kiln keeper leaves word at {c} that the sister must write first if she means to come. She has never sent word before a visit.",
 "Show the tile maker to the next cart. They take a place on it. The buyer gives the tile order to a yard downriver. The kiln keeper strips the bed to air the sheet, then puts it back.",
 "The driver at {c} asks the kiln keeper each time before taking any more letters up the road."),

# Open. A tally keeper loses the right to a fair hearing or the last bit of proof that might clear a friend.
E("The Empty Tally Hook",
 ("town", "The pay clerk at {a} has held back a ditch crew’s last wages because a tally stick is gone. The keeper of the sticks says it was on its hook when they shut the shed."),
 ("road", "A ditch hand at {b} has a bit of notched wood that came out of the mud. They would take it to the pay clerk, but the clerk has already called them in once for a theft they did not do."),
 ("out", "The ditch boss at {c} can pay the crew out of the next job’s purse. The pay clerk will let that count as a loan only if the whole crew gives up its claim on the missing tally."),
 "The keeper and the ditch hand have worked together for years. The scrap can only be matched to the clerk’s half of the tally in a hearing. Anyone who brings it must say who found it. The crew needs the loan today if the wages are to go to a hearing unpaid.",
 "Take the scrap to the hearing. Its end fits, but the wood where the knot should be has split off. The clerk holds the wages and strikes the ditch hand from the next crew while the claim is heard.",
 "Take the crew’s marks to the ditch boss. The boss pays out the loan, which the crew now owes in full. The clerk burns the old halves as settled claims. There is nothing left to fit the scrap against.",
 "The tally keeper leaves the old hook bare when the sticks for the next crew go up."),

# Bond breaks. Two millers part for good, and one loses the mill or the other loses the right to work it.
E("Two Shares of the Wheel",
 ("town", "Two millers at {a} have brought their lease to the clerk. One wants to sell the mill while the wheel still turns. The other wants to run it alone and pay for the bad axle out of the toll."),
 ("mill sub", "The mill at {b} stops each time the worn axle shifts. One miller sets it back and starts again. The other has stopped taking sacks, afraid there will be no flour to give back."),
 ("road", "At {c}, a grain buyer waits for word from two millers. The buyer will take the whole lease today. They have their own miller and need an answer before they buy grain for another mill."),
 "The two millers took the lease the year they set up house together. One has put aside enough to live on until the next harvest. The other has agreed to take a share of that money or the mill, and says that either way they mean to live apart.",
 "Carry both marks to the grain buyer. The sale goes through. The buyer’s miller takes the key and asks the old millers to leave. They count their shares on the sill and go to separate houses for good.",
 "Carry the sole lease to the mill. The miller who stays signs it and takes on the cost of the axle. The other takes the small cash share and leaves town. Years later, when the mill is sold, the clerk sends word to one house only.",
 "The flour sacks from {b} once bore two small marks joined by a stroke."),

# Bond breaks. Two friends part over a spare key, and one loses a room or the other loses work.
E("The Second Door Key",
 ("town", "A washer at {a} has let a family sleep in the wash room since their rent went up. The other washer wants them out before the linen buyer comes. They could lose the work if the cloth smells of cook fire."),
 ("sub", "At {b}, a family rolls up its bedding before the washing starts. The two washers lent them the room for three nights. It has been three weeks, and one washer has asked for the key back."),
 ("road", "A linen buyer at {c} needs a wash room for the cloth from three inns. Two old friends do the work now. The buyer has seen smoke at their wash room and wants to see where the cloth is kept."),
 "The washers saved for that room together, a coin at a time. One took in the family and will give up their share if the family is put out. The other lives on the inn work and has a place in a different yard if the buyer moves the order.",
 "Take back the key and help the family pack. The buyer leaves the inn linen at the wash room. The washer who took the family in turns over their share and moves away with them. The old friends never speak again.",
 "Leave the key with the family through the visit. The buyer sends the cloth to the other yard and takes one washer on there. That washer sells their share of the wash room. The old friends spend the rest of their lives in the same town and pass in silence.",
 "The second key used to hang from a nail above the wash room door at {b}."),

# Bond breaks. Two kin part, and one loses a strip of land or the other loses the way to the well.
E("The Witness at the Hedge",
 ("town", "Two kin at {a} have asked the clerk to split a field they once worked together. The hedge cuts one plot off from the well. Each remembers a different line being agreed."),
 ("out", "A grower at {b} has set a gate in the hedge so the other grower can get to the well. One says it is a gate by right. The other says it is a favor, and has brought a lock."),
 ("any", "A hedge layer at {c} remembers putting in the first gate. Both kin paid for it. One brought coin and the other brought meals. Nobody said whose gate it was."),
 "The grower on the dry side did most of the work when their parent was ill. The grower with the well paid most of the bills. The clerk can set the line by the deed or put a strip with the gate into the dry plot if the hedge layer will speak to the old shared use.",
 "Bring the hedge layer to speak for the shared gate. The clerk gives the dry plot the strip. The grower who loses it has to sell a cow for want of grass. They shut their door to their kin and never open it to them again.",
 "Lay the old deed before the clerk. The clerk sets the line at the hedge. The grower on the dry side sells the plot, since they cannot water it. They leave the district and send back every letter from their kin unopened.",
 "At {b}, the clerk’s new post stands in a hedge the two kin planted when they were young."),

# Bond breaks. Two potters part for good, and one loses the last sale or the other loses the right to their own work.
E("The Last Joint Order",
 ("town", "Two potters at {a} have one last order under their joint mark. One says the new stamp should go on it. The other has already promised the buyer the old mark."),
 ("sub", "A potter at {b} has set the first bowls of a large order out to dry. The other potter has left the new stamp on the shelf. They have agreed to part after this firing and still dispute whose mark goes on the bowls."),
 ("road", "A buyer at {c} has paid for bowls with the old studio mark. The potter who took the order says the bowls are ready to stamp. The other has sent word asking the buyer to see the new mark first."),
 "One potter shaped every bowl after the other’s hand went stiff. The other found the buyer and paid for the clay. The buyer can refuse a new mark, and the two potters have saved only enough fuel for this firing.",
 "Press the new mark into the bowls. The buyer refuses the load. The potter who bought the clay sells their wheel to repay the advance and leaves without a word. They never see each other again.",
 "Press the old mark into the bowls. The buyer pays and orders more from the potter who took the first order, thinking they made the bowls. The potter who shaped them leaves for good and finds their work sold under the old mark for years.",
 "The next load of clay at {b} goes on a bill with room for one mark."),

# Help backfires. A baker loses a lease or the trust that kept bread on a family’s table.
E("The Flour on Credit",
 ("town", "A baker at {a} is short of flour because half the street buys bread on tick. The miller wants a name behind the next sack. The baker has already pledged the ovens."),
 ("mill sub", "The miller at {b} has flour set aside for a baker. The baker’s book says more is owed for bread than the flour costs. Most of the names in it belong to people waiting for work."),
 ("road", "A road foreman at {c} is hiring for a short job. A baker has asked whether a shift’s pay can go straight to settle what workers owe for bread. The foreman wants a list of names."),
 "The baker began the book when the mill flooded and has never shown it to a boss. A sack on the traveler’s word would buy a few days. The foreman can pay enough of the old bills now if the workers agree to give up their first shift’s pay.",
 "Put your name down for a sack. The baker takes it and sells bread on tick for three more days. The hired work starts late. By the time anyone is paid, the baker owes enough to lose the ovens and the lease with them.",
 "Take the bread book to the foreman. Several workers sign over their first pay and the baker keeps the shop. The foreman passes over the family with the largest debt, thinking they will ask for an advance. The baker starts to send bread to their door. They send it back.",
 "The foreman at {c} keeps the names on a sheet beside the list of hands."),

# Help backfires. Wool workers lose their stock or the wages they meant to save.
E("A Dry Room for Wool",
 ("town", "The wool sorters at {a} need dry floor space before the next rain. Their roof leaks, and the room they were promised has just been let to a dyer."),
 ("road", "A wool buyer at {b} will take clean wool now at half the autumn price. The sorters asked for another day to find a dry room. The buyer’s cart goes out at dusk."),
 ("sub", "The lime burner at {c} has a spare shed with a sound roof. The floor looks dry along the walls. The burner says the wool sorters can use it until their roof is mended."),
 "The sorters own the wool between them and have had no pay since they bought it. A sale now will cover what they spent. The shed has been shut all summer. In hard rain, water comes up through a crack in the middle of the floor.",
 "Carry the wool into the lime shed. You stack it clear of the walls. The rain comes in under the middle of the stack and sits there all night. The buyer cuts one bale open, smells it, and leaves the whole lot where it lies.",
 "Load the bales onto the buyer’s cart. The buyer pays what they offered, then sells the wool for twice as much when a weaver comes looking for stock. The sorters pay for the lot they bought and take home nothing for six weeks’ work.",
 "The wool sorters at {a} hang the roof bill where they used to pin the list of shares."),

# Help backfires. A bench maker loses the shop or an apprentice loses faith in their teacher.
E("The Bench by the Stove",
 ("town", "A bench maker at {a} has let an apprentice do the fine work since their own sight grew dim. A buyer has brought back a bench that rocks and wants to know whose work it is."),
 ("sub", "At {b}, an apprentice has put a thin slip under one leg of a new bench. The floor in the shop dips. The buyer says it rocks on a flat floor too, and has brought it back for a refund."),
 ("road", "A buyer at {c} is holding back pay for a set of benches until one bad bench is put right. They took the order on the old maker’s word. They now want to meet the hand that did the work."),
 "The apprentice has done sound work all year. The maker trimmed the leg after the apprentice went home, sure they could still judge it by touch. The buyer will pay for the set if the old maker stands behind it and replaces the bench at once.",
 "Show the buyer where the maker trimmed the leg. The apprentice hears the maker say it was their cut. The buyer takes the rest of the order away. The maker has no way to pay for the wood and gives up the shop.",
 "Bring a sound bench from the shop to the buyer. The buyer pays for the set. The maker asks the apprentice to put their own mark on the bad bench before it is sold cheap. The apprentice sets the stamp by the stove and walks out of the trade.",
 "At {b}, the dip in the floor is deep enough to hold a curl of wood."),

# Help backfires. A coat keeper loses the winter chest or a family loses its share of the next gifts.
E("The Coat with Two Marks",
 ("town", "The keeper of the winter chest at {a} has been asked to take back a good coat. A giver saw it on a child whose house is thought to have money. The keeper says that child was cold as any other."),
 ("road", "A grown child at {b} is taking a coat back to the winter chest. One mark in the lining is their family’s. A new mark was sewn over it so the coat could be given out without a name."),
 ("sub", "At {c}, a parent has brought a pawn slip to the keeper of the winter chest. They sold a coat to buy fuel. The keeper bought it back and gave it to their child, who has found the old mark in the lining."),
 "The keeper puts a new mark over every old one so people can take what they need in peace. The givers will keep filling the chest if they can see who took each gift. The keeper has promised every house that its name will stay out of the book.",
 "Read the pawn slip aloud to the givers. They agree the child needed the coat and keep filling the chest. Word goes round about the fuel debt. The parent crosses out the whole house’s mark on the list for the next gifts.",
 "Hand the givers the book with its names left blank. The keeper takes it back when they ask again and shuts the lid. The givers take their next lot of coats elsewhere. By the first frost the chest holds one thin shirt.",
 "The old marks on the coat can be seen now where the lining has come loose."),
]
