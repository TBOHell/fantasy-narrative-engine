"""Small scenes that leave somebody worse off. See meetings.py and moods.py."""
from meetings_form import S

SCENES = [
# Parting for good. Two sisters lose their home together.
S("Two Pegs in the Wall", "town",
  "Two old sisters at {p} are taking their coats off the same peg. The landlord has sold their house, and each has a child with room for one.",
  "One sister could go with the other if she gave up her place with her son. He has spent a year making a room she can reach without stairs.",
  ("Pay for one more night at the inn", "They take the room. The son has to go home without her because his own child is ill. In the morning she pays for a seat on the next cart."),
  ("Carry their bags to the two carts", "Both children get their mothers home before dark. The younger sister comes back for a word with the older one and finds that her cart has gone."),
  "They live out their lives in two houses too far apart for either to make the trip."),

# Parting for good. A smith loses the friend who kept the shop open.
S("The Space in the Cart", "road",
  "A smith at {p} has put a chest of tools in a tinker’s cart. The tinker sets it back on the ground. They are old friends, but the tinker has sold the cart and is leaving with a sister.",
  "The tinker paid the smith’s rent for two years. The smith has work at last and thought they could go on together. The sister has a bed for the tinker and no use for a forge.",
  ("Lift the chest onto the cart again", "The sister offers the smith a ride as far as the fork. The smith would lose a day’s work walking back. The chest comes down again."),
  ("Carry the chest back to the forge", "The smith gets back in time to take an order. By the time the customer leaves, there is nobody at the roadside."),
  "The smith sends one letter to the sister’s house. The tinker returns it with the seal whole."),

# Parting for good. Two sweethearts give up a life on the water together.
S("The Float Line", "out",
  "Two fishers at {p} are untying the floats from a net. One has sold their boat to pay for a place inland for their child, who has been ill. The other still has a right to fish here.",
  "They meant to marry after the next good catch. The sale will pay for a room near the child’s aunt. The fisher who means to stay sends half each catch to a parent who can no longer work.",
  ("Take the inland fisher’s bundle to the road", "The fisher follows you and catches the cart with the child on it. The other fisher is still at the water with a float in each hand."),
  ("Help the two fishers divide the gear", "The inland fisher takes a share they can sell. The cart goes on with the child and the aunt before the last knot comes loose."),
  "The fisher who stays takes a new mate on the water. The one who left never comes down to the landing again."),

# Parting for good. A watch keeper and their closest friend end years of visits.
S("A Bench for One", "watch",
  "An old watch keeper at {p} has poured two cups of tea. Their friend has come to say that the keeper can no longer see well enough to be left alone on the tower.",
  "The last lamp went out while the keeper thought it was still lit. The friend put it right and said nothing that night. Today the warden asks you both for an account.",
  ("Tell the warden who lit the lamp", "The keeper stands close enough to hear every word. The warden gives the keeper’s room to a new hand and sends a cart for their things."),
  ("Ask the warden for a test at dusk", "The keeper gets one more watch with a hand beside them. They miss the far light and hear the friend call it out. They put down the key themselves."),
  "The keeper goes to live with a niece and sends word that the friend is never to call."),

# Parting for good. Two weavers lose their marriage and split the work they shared.
S("The Spare Shutter", "trade",
  "A weaver at {p} takes a shutter off the shop while their spouse holds the ladder. The rent has gone up. One wants to take work across the hills and the other means to stay.",
  "The spouse who stays looks after a child from an earlier marriage. The one who leaves has passed up three jobs already. A buyer will take the looms together or buy just the sound one for less.",
  ("Bring the buyer in to see both looms", "The sale pays what they owe. The weaver who stays has to ask for work at a bench they used to own."),
  ("Show the buyer only the sound loom", "The buyer takes it. The one who leaves gives up their share of the sale to clear the shop rent and goes away with the clothes they stand in."),
  "They sign the papers to end the marriage in two towns. They never sit at a loom together again."),

# Parting for good. A gardener cuts ties with the cousin who sold their lease.
S("The Bent Dibble", "garden",
  "A young gardener at {p} is pulling up stakes before the new tenant comes. Their cousin sold the lease to pay for their father’s care and told the gardener after the sale.",
  "The gardener has worked the beds since childhood. The cousin knew they would have asked for another month. The father had already spent a night on the floor waiting for help.",
  ("Help dig up the plants before noon", "The gardener saves two baskets of roots. The cousin comes to carry one and is sent away. The new tenant charges for the holes left in the beds."),
  ("Ask the new tenant to buy the plants", "The tenant offers enough for a week of care. The gardener takes it to the father and leaves before the cousin gets there."),
  "The cousins see each other at the father’s burial. After that they take turns visiting the grave."),

# Parting for good. Two drovers end their life together over where to raise a child.
S("Two Ways Through the Gate", "gate",
  "At {p}, two drovers are cutting the cords that tie their packs together. One has a child who needs a place to stay through the cold months. The other has a herd due over the pass.",
  "The child was born on the road and has begun to beg to stay in one house. The herd belongs to six families who have already spent the money they expect for it. The drovers have been sweethearts since they could lift a pail.",
  ("Help the parent take the child inside", "The parent rents a room with the money set aside for feed. The other drover takes the herd out and leaves a good coat to pay for oats."),
  ("Walk with the herd to the fork", "The drover gets the first mile done with your help. At the fork the parent takes the child and turns back. They reach the gate after the rooms are let."),
  "In spring the drover comes for the rest of their things. The parent hands the pack out through the door."),

# Parting for good. A carver loses the apprentice they raised.
S("The Second Hook", "shrine",
  "A carver at {p} has hung an apprentice’s coat beside their own. The apprentice is wearing a thin shirt and asks you for a ride out. The carver has turned down a place the apprentice was offered elsewhere.",
  "The carver took the apprentice in as a child and now needs their hands to finish the shrine doors. The apprentice has spent six years cutting other people’s work and wants to make a door of their own.",
  ("Take the apprentice to the waiting cart", "They ask you to stop while they fetch the coat. The carver holds it out and asks them to stay till the doors are hung. They leave in the thin shirt."),
  ("Ask the master to release the apprentice aloud", "The carver does it before the shrine keeper. Then they ask for the cost of the last winter’s keep. The apprentice pays with the money saved for a set of tools."),
  "The doors go up with the help of a hired hand. The apprentice never comes back to see them."),

# Becoming harder. A baker stops feeding the people who owe them.
S("The Slate by the Oven", "town",
  "A baker at {p} is asking a child to bring back a loaf. The child’s parent has put bread on the slate for a month, and the flour seller wants cash today.",
  "The parent used to light the ovens when the baker’s wrist was bad. The baker has a child of their own who has started to ask why there is no bread at home.",
  ("Pay for the loaf the child took", "The baker lets the child keep it. Then they rub out the old prices on the slate and write what a loaf must fetch if a stranger is paying."),
  ("Ask the parent to come and settle", "The parent brings the only two coins in the house. They ask the child to put the loaf back. The baker takes both the coins and the loaf."),
  "The baker keeps the slate for a list of people to turn away. Once a loaf is too hard to sell, it goes in the stove."),

# Becoming harder. An innkeeper begins to sell word of where people sleep.
S("A Place by the Fire", "road",
  "An innkeeper at {p} has asked a washer to leave by the back door. A clerk from the mill is at the front asking where the washer sleeps. The innkeeper owes the mill for the winter’s flour.",
  "The washer left the mill owing for a bed they could barely sleep in. They used to share a room with the innkeeper. The clerk can wait until morning for the washer or call in the inn’s debt tonight.",
  ("Pay for the washer’s bed in advance", "The keeper takes the coin. The clerk asks about the washer again, and the keeper says which room you paid for."),
  ("Walk the washer out through the yard", "The washer gets away. The clerk begins to count chairs for the debt. The keeper stops the count by naming the farm where the washer works."),
  "By winter the mill pays the keeper for a list of the people who sleep there."),

# Becoming harder. A foreman makes the youngest hands bear what once fell on them.
S("The Night List", "mine",
  "A young foreman at {p} has left a blank beside the night shift. Their oldest friend wants it left blank. The roof has been shedding bits of stone, and the owner will dock the crew’s pay if the shift is missed.",
  "The foreman grew up on that pay. A hand just taken on has two children and will say yes to any shift. The friend once took a bad shift in the foreman’s place.",
  ("Ask the crew to bear the lost pay", "Three hands agree. Two say they will have to borrow for bread. The foreman fills the blank with the new hand’s name before the rest can speak."),
  ("Take the loose stone to the owner", "The owner closes that part of the mine for a day. The foreman sends the new hand to clear the loose stone before the props come down from the yard."),
  "The foreman starts to ask new hands how much they owe for rent before setting the shifts."),

# Becoming harder. A keeper turns a favor for a friend into a charge on everyone.
S("The Dry Shelf", "cave",
  "A keeper at {p} is moving a peddler’s wet pack off a shelf. The shelf stays dry when the floor floods. The keeper has begun to ask for coin for it, and the peddler has none.",
  "The peddler gave the keeper a dry bed years ago. Last spring the keeper lost a whole stock of salt to the flood while other people’s goods sat on the shelf.",
  ("Pay to put the pack back up", "The keeper puts it up and marks what you paid on the wall. The peddler asks for the same price next time. The keeper says it will cost more in rain."),
  ("Carry the pack to the higher road", "The peddler goes with you and misses the buyers sheltering below. The keeper sees two more packs by the fire and goes to ask what their owners can pay."),
  "By the next storm the keeper charges people who come in with nothing to set down."),

# Becoming harder. A miller starts taking more from people with fewer choices.
S("An Extra Measure", "mill",
  "A miller at {p} keeps dipping a cup into a neighbor’s sack. The wheel needs a new pin. The neighbor is short of grain and says that the last scoop was the usual fee.",
  "The neighbor lent the miller a cart when the old pin broke. The miller has gone from door to door for help with the new one. The farms with carts say they can take their grain elsewhere.",
  ("Pay the miller for the extra grain", "The neighbor takes a full sack home. The miller puts the coin by the cup and asks the next person in line for the same sum."),
  ("Ask the people in line to split the cost", "The farms with carts leave. The miller bars the door after them and weighs out a higher fee for the people who came on foot."),
  "The miller soon keeps two cups. The larger one is for people who have carried their grain on their backs."),

# Becoming harder. A camp cook withdraws trust from the children they used to look after.
S("The Small Blanket", "camp",
  "A camp cook at {p} is shaking out a child’s blanket to look for a spoon. Stock has gone missing all week, and the cook’s pay has been held back.",
  "The cook used to let the children serve themselves after the shift. Their parents could come back late and know a bowl would be set by. One of the grown hands has been selling stock on the road.",
  ("Ask the grown hands to empty their bags", "Two do it. The others say you have no right. The cook takes the bowls off the low shelf and asks the children to come back with their parents."),
  ("Put down the price of the missing stock", "The cook takes the money to the steward and gets paid. That night the cook sets a watch on the pots and turns away a child who comes for a bowl."),
  "By the next move the cook has put a lock on the food chest. The children wait for their parents even when supper goes cold."),

# Becoming harder. A stall holder uses an old friend’s debt to keep them at work.
S("The Empty Stall", "trade",
  "A cheesemonger at {p} has put a stool outside an empty stall. They want their old friend to sit there and sell for them. The friend asks when they will be paid for the last market.",
  "The cheesemonger lent the friend burial money. Since the price of milk went up, they have begun to count each day at the stall against the loan. The friend needs coin for rent.",
  ("Read the sums aloud to both friends", "The friend sees how little has come off the debt. The cheesemonger adds the price of the meals they have shared at the stall."),
  ("Pay the friend for the last market", "The friend goes straight to the landlord. The cheesemonger says that anyone who works out a debt at the stall must now leave a coat there until closing."),
  "The cheesemonger begins to lend burial money to people who have a strong pair of hands."),

# Becoming harder. A porter stops using their own place to shield others.
S("The Warm Side of the Wall", "gate",
  "A night porter at {p} is putting out a candle. An old friend and two children are outside. The porter let them sleep inside last week and lost a night’s pay for it.",
  "The friend kept the porter’s place in the bread line for a whole winter. The porter now has a room that goes with the job. The warden says the next person found inside will cost them the room.",
  ("Give the friend your cloak outside the gate", "The friend wraps both children in it. The porter sees them sit down to wait and calls the warden to clear the step before the rain starts."),
  ("Ask the warden for one night inside", "The warden lets the children in and makes the friend stay out. The porter writes down the friend’s trade in case the warden wants to take the cost from their pay."),
  "The porter starts keeping a list of the people who ask to come in. The warden uses it to turn them away before dark."),

# Disappointment. A printer learns that a parent meant to leave the shop to somebody else.
S("The Cut Stencil", "town",
  "A printer at {p} is scraping their own name off a board. They have kept the shop open through their father’s illness. His will gives the press to an older child who left years ago.",
  "He made the will when the older child paid for the press. The printer who stayed thought that all those years at the bench had changed what he meant to do.",
  ("Take the printer’s wage book to the heir", "The heir pays the weeks that can be proved and asks when the press will be free. Most of the printer’s work was done before anybody kept a book."),
  ("Ask the heir to sell them the press", "The heir names the price they paid. The printer counts up what they have and has to ask for their deposit back."),
  "The press goes north on a cart. The printer has the board cut down for a shelf."),

# Disappointment. A grown child learns that a missing parent chose to stay away.
S("A Path to the Door", "ruin",
  "A mason at {p} is clearing a path to the door of a fallen house. Their mother left when they were small. A letter has come saying that she lives within a day’s walk and will see them once.",
  "The mason’s father said she could never find the way home through the floods. The letters she sent him came by the dry road. He kept them and never showed the child.",
  ("Walk with the mason to the meeting", "The mother knows which child this is by the way they stand. She says that she could have come and that each year made it harder. When the hour is up, she asks for the room back."),
  ("Carry the mason’s question to the mother", "She writes that she knew where the child was and had work and a bed elsewhere. She leaves before the mason can go there in person."),
  "The mason stops clearing the path. The heap of stones stays by the door."),

# Disappointment. A potter finds out how little their place at the bench was worth.
S("The Unfired Bowl", "trade",
  "A young potter at {p} is holding a bowl that has dried white. The master promised to fire it for their last test, but the kiln has been full of paid work for weeks. The buyers come to see the tests today.",
  "The master has three people to pay and has sold every bit of space in the kiln. The potter turned down a place making tiles because the master said there was time.",
  ("Show the buyers the bowl as it is", "One buyer likes the rim and asks to see it hold water. The potter sets it back on the board. The buyer orders from a bench with fired work."),
  ("Ask the master to clear a kiln shelf", "The master offers a shelf if the potter will pay what the space brings in. The potter puts down the money. The buyers leave before the kiln is cool."),
  "The potter goes to ask about the tiles. The place has been filled."),

# Disappointment. A child learns what the town wants to remember about a parent.
S("The First Speech", "shrine",
  "A child at {p} has a stool ready for a speech about their dead mother. The shrine keeper says they may speak about her work in the flood, but must leave out the part about why she lost her boat.",
  "She took people across after the ferryman shut the landing. The town paid for this stone. Several of the people who paid own houses that were dry and turned people away that night.",
  ("Set the stool down beside the stone", "The child reads the whole speech. The keeper asks for the bell while the child is still speaking. Those at the back can only hear the bell."),
  ("Read the speech with the child outside", "A few people come to listen. A woman who rode in the boat stays to the end and asks the child to keep her name out of it."),
  "The stone gives the year of the flood and the names of the people who paid for it."),

# Disappointment. A rope maker learns their old crew has moved on without them.
S("The Stiff Glove", "road",
  "A rope maker at {p} pulls on a stiff glove to show you that they can work again. Their old crew is about to pass this way. The crew took on another hand while the rope maker was ill.",
  "The crew used to leave a share of the pay at the rope maker’s door. That stopped in spring. The rope maker has been telling the family that it stopped because the crew knew they would soon be back.",
  ("Ask the crew to stop and hear them", "The crew stops. The new hand holds the cart while the rope maker makes a good knot. The crew leader says they have already paid the new hand through the season."),
  ("Carry a sample to the crew leader", "The leader buys it at the old rate. The rope maker sees the leader give it to the new hand to copy, then hears the cart start up."),
  "At home the rope maker hangs the glove beside the door and tells the family to take the extra bowl off the table."),

# Disappointment. A school child learns why they were praised and passed over.
S("The Sanded Board", "town",
  "A child at {p} has brought a writing board to the clerk’s door. The clerk said there might be a place there for the best hand in the class. The place went this morning to a cousin of the clerk.",
  "The teacher held up this child’s work each week. The clerk’s cousin can write well enough and has a family that can keep them through a year with no pay. The child’s family had counted on wages.",
  ("Ask the clerk to compare the two hands", "The clerk says the child’s work is better. The cousin still sits at the new desk. The child asks to have the board back."),
  ("Take the child to ask about the pay", "The clerk names what there will be after the first year. The child works out how much bread a year costs and stops asking when they can start."),
  "When the teacher asks for a good hand to copy a letter, the child keeps both hands under the bench."),

# Disappointment. A lamp maker finds that the friend they waited for has built a life elsewhere.
S("The Short Wick", "watch",
  "A lamp maker at {p} has put two lights in the tower window. Their old friend is bringing a crew past at dusk. The friend once left a boat in midstream to come back for them. Now the lamp maker cannot get an answer to a letter.",
  "They planned to buy a shop together. The friend has since bought a share in a boat with a spouse. The lamp maker has had the shop money wrapped in cloth for nine years.",
  ("Signal for the boat to pull in", "The friend comes ashore and tells the crew to wait. When the lamp maker brings out the money, the friend folds the cloth over it and says somebody aboard is waiting for them."),
  ("Send the shop papers down to the boat", "The friend sends the papers back with money for the trip. There is a short note asking the lamp maker to stop paying for the shop to be held."),
  "The landlord lets the shop to a seller of lamp oil. The lamp maker has to pass the window to buy wicks."),

# Disappointment. A tile maker learns that the town never meant to buy their work.
S("The Good Clay", "wild",
  "A tile maker at {p} is breaking open a sample tile. The town told them to find clay for a new bath roof. After a year of trial fires, they have heard that the tiles are coming by cart from elsewhere.",
  "The new tiles come with a loan for the rest of the roof. The council asked for samples because it wanted the price to come down. The tile maker’s aunt sold a cow to pay for the wood for the fires.",
  ("Lay the best tiles before the council", "The council weighs one against a tile from the cart. The tile maker’s is lighter and holds as much water. The clerk says the loan has already paid for the beams."),
  ("Ask the cart boss to buy the stock", "The boss buys enough to fill two gaps in the load. The sum will pay for the ride home. The aunt asks whether they should take it."),
  "The aunt counts what is left of the cow money. The tile maker leaves the samples where they dried."),

# Holding firm. A carpenter makes a crew wait for safe steps and loses their own place on it.
S("The Low Rung", "mine",
  "A carpenter at {p} sits on the first rung of a new ladder. The wood is split at the top. The foreman wants one more shift out of it before the good wood comes.",
  "The foreman has already sent two crews home without pay this month. The carpenter’s grown child is on this shift and asks them to move so the crew can earn enough for rent.",
  ("Show the split to the waiting crew", "The first hand up sets down a lamp. Then the rest do. The foreman sends for a sound ladder and tells the carpenter to leave the tools by the door."),
  ("Ask the foreman to pay for the wait", "The foreman offers the carpenter a full day’s pay to get off the rung. The carpenter stays. The crew waits on the ground until wood comes and loses half a shift."),
  "The crew tests the ladders before they go down now. The carpenter’s child pays the rent alone."),

# Holding firm. A ditch keeper makes the upper farms share water and loses a home among them.
S("A Mark for the Water", "out",
  "A ditch keeper at {p} has set a peg in the bank. The upper farms want them to lift the board past it. The lower farms have seed in the ground and have had no water for three days.",
  "The ditch keeper lives in a room on an upper farm. The farm fed them when they were a child. Its own young trees will dry out if the board stays where it is.",
  ("Call both sets of growers to the peg", "The keeper makes them watch how much goes down when the board stays low. Two upper growers agree to share the turns. The keeper’s landlord asks for the room back."),
  ("Help the keeper hold the board in place", "The upper growers fetch a lever. When they see that the keeper means to stay by the board all night, one goes home and the others put down the lever."),
  "The upper farms begin to take turns. The keeper carries their bed down to an empty shed below the ditch."),

# Holding firm. A grain seller makes the market use one weight and loses a supplier.
S("The Wrong Weight Stone", "trade",
  "A grain seller at {p} holds a stone above an empty scale. The market has asked them to use the old stones for one last day. The stones make a poor buyer’s sack come out light.",
  "The seller’s brother brings the grain. He has paid the same high toll as the other carts and says a full sack at this price will cost him the hire of his horse.",
  ("Weigh a sack with both sets of stones", "The buyers see the gap. Two sellers fetch true stones to keep their lines. The brother takes his cart home before the sack is tied."),
  ("Ask the buyers to pay for full sacks", "Some pay more and some leave. The seller makes every sack full. By midday the next stall is using the same stone. The brother asks the seller to find another cart."),
  "The market sets out a true weight stone. The two of them have their grain sent by different roads."),

# Holding firm. A joiner gets a dead hand’s name put up and loses the work they shared.
S("The Name on the Beam", "shrine",
  "A joiner at {p} has covered a beam with a cloth. The shrine keeper wants to show the names cut on it. The joiner’s old mate made the joints but died owing the shrine for meals, and the keeper left the name off.",
  "The keeper kept the mate fed through a lean year. The joiner knows how much was owed. They also know whose hands kept the roof up.",
  ("Ask the keeper to read the wage book", "The book shows the meals and the days at work. The keeper lets the joiner cut the name, then says there will be no more work until the meal debt is paid."),
  ("Hold the cloth while the joiner cuts", "People waiting for the doors to open see the new name. They ask who it was. The keeper leaves the name there and takes the shop key from the joiner."),
  "The keeper reads the mate’s name at each count of the work. Another joiner comes to mend the roof."),

# Holding firm. A plow hand gets a strip left for common use and loses the family lease.
S("The Lower Furrow", "wild",
  "A plow hand at {p} has turned the team at a line of stones. The landowner wants the grass below the stones plowed. People without fields cut their hay there.",
  "The owner’s own hay is short this year. The plow hand’s family rents the good field from the owner and has been told they can keep it if they break the grass.",
  ("Bring the hay cutters to the stones", "They say what each house takes from the strip. The owner agrees to leave it if they help bring in hay from farther away. The plow hand is told to give up the good field."),
  ("Help turn the team back into the field", "The next hand sees where the plow stopped and stops there too. The owner lets the strip stand rather than fetch a team from another village. The family’s lease goes to that village all the same."),
  "The hay is cut in shares that summer. The plow hand’s family cuts its share from the common strip."),

# Holding firm. A kiln hand gets the crew a day’s pay and loses their own bench.
S("The Cold Kiln", "town",
  "A kiln hand at {p} has let the fire go out. The owner wants the crew to pay for a spoiled load. The kiln hand says that the pots went in wet because the owner called for them early.",
  "The owner promised the load to a buyer who had already paid. The kiln hand has a bench of their own and could keep it by saying who carried the wet pots in.",
  ("Bring the wettest pot to the owner", "The owner sends for a new hand to light the fire. The new hand sees the pot and asks who will pay if the next load cracks. The owner pays the crew for the day and sends the kiln hand home."),
  ("Read the order to fire aloud", "The crew hears the owner’s mark read with the order. Two hands put their wood down. The owner pays the lost day’s wages and takes the kiln hand’s bench for the next load."),
  "The owner waits for pots to dry now. The kiln hand hires out by the day at other people’s fires."),

# Holding firm. A clerk wins a widow a vote and loses the post that fed their household.
S("A Place on the Roll", "gate",
  "A clerk at {p} has left a widow’s name on the roll for the town vote. The warden has asked for it to come off because the rent is still in the dead spouse’s name. The widow has paid it all year.",
  "The warden fears that two houses with a claim to the same land will both ask for a vote. The clerk’s brother keeps the rent book and never made the change.",
  ("Lay the widow’s receipts beside the roll", "The people waiting to vote ask to see the dates. The warden lets the widow put in a stone. At the end of the count the warden takes the roll from the clerk."),
  ("Ask the widow to name what she paid", "She names every sum. The clerk’s brother backs her in front of the line. The warden lets her vote and has the brother take over the count."),
  "The next roll lists the people who paid the rent. The clerk’s household goes without the winter fee."),

# Holding firm. A stable hand gets a horse rested and loses a trade learned from a parent.
S("The Spare Halter", "camp",
  "A stable hand at {p} has taken a lame horse out of the team. The carter wants it put back. There is flour on the cart for a camp that has been short of bread for two days.",
  "The carter is the stable hand’s father. He has taught them the road since they could walk. He means to sell the team if the camp takes away the flour run.",
  ("Ask the waiting camp to send spare hands", "Four people come with a small cart. They take the flour in two loads. The carter keeps the run and tells his child that somebody else will harness the team from now on."),
  ("Help the stable hand unload the flour", "Two other carters see the horse stand on three feet and offer to take a few sacks each. The flour goes on. The father takes the spare halter out of his child’s hands."),
  "The camp puts a spare horse on the run. The stable hand watches their father teach a new hand to put on the collar."),
]
