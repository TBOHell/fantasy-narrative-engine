"""What happens at each independent discovery, and the smaller places around it.

Every discovery has someone who wants something, a truth that is kept back, two ways it could
end and the sort of character it would test. Two smaller places nearby each hold a story of
their own that throws a different light on the first.
"""
from math import cos,hypot,pi,sin
import nook_ends
import terrain
from composer import link,record
from semantics import payload

FIELDS=("ask","truth","either","other","grows")
NOOK=("kind","name","story","truth","choice")


def tell(ask,truth,either,other,grows,*nooks):
    return dict(zip(FIELDS,(ask,truth,either,other,grows)),nooks=[dict(zip(NOOK,n)) for n in nooks])


TALES={
# Desert
"The Dune Mother":tell(
 "A well digger has followed the dry wells here with a barrel of black powder and no wish to use it.",
 "She drinks only at night and only from wells that people have already abandoned. The living wells failed because the settlements dug them too close together.",
 "Light the powder. The wells will still be dry in the morning, and there will be nobody left to blame.",
 "Lead her to the deep water under the old riverbed, which means telling every town where it is.",
 "Someone who needs their trouble to have a face.",
 ("den","The Cooling Shelf","Forty eggs stand in a row, half sunk in wet sand. Somebody has been turning them by hand.","The digger’s own daughter comes each dusk. She has named eleven of them.","Tell her father, or take the next row."),
 ("camp","The Water Thief’s Camp","A tent, a cup and nine full skins of water, with a note that says: for whoever she misses.","The thief steals from the creature and leaves the skins at dry farms. He is badly burned and calls it a cooking accident.","Dress the burns, or ask him to show you the way in.")),
"The Stolen River":tell(
 "The foreman wants somebody to read a letter aloud. She has guessed what it says and cannot stand to be alone with it.",
 "The letter orders her to seal the channel for good and pay off the crew. She was told that the water was for a hospital.",
 "Open the sluice tonight. The river goes home, and forty workers go unpaid in a desert.",
 "Keep the water running and take the pay sheet to the council, where one of the listeners sealed it.",
 "Someone who did honest work for a dishonest reason.",
 ("mine","The Bricklayer’s Mark","One brick in every hundred has a tiny fish pressed into it.","The bricklayer laid those without mortar. Pull them, and the whole channel can be undone in an hour.","Learn where the fish are, and decide who else should know."),
 ("garden","The Leak","Where the channel weeps, a strip of green a yard wide has come up. A goat stands guard over it.","A family driven out by the drought lives on this strip. Mending the leak or freeing the river would end it.","Ask them before you do either.")),
"The Glass Footprints":tell(
 "A glazier is cutting the footprints out one by one to sell, and has started to hear thunder on clear days.",
 "The walker comes back along its own trail to find the way home. Each print that is taken leaves it a little more lost.",
 "Put the prints back. Three have been sold, and one is now a very expensive fruit bowl.",
 "Lay a new trail of glass that leads somewhere kinder, and hope that it is trusted.",
 "Someone who has sold a thing they did not understand.",
 ("trade","The Glazier’s Sand Table","Offcuts of storm glass are laid out by color. The darkest hums when it is held.","It hums louder toward the west, where the walker is. The glazier has been sleeping with it under the pillow and dreaming of rain.","Buy it as a compass, or talk the glazier into following it."),
 ("ruin","The First Print","The oldest footprint is far smaller than the rest. A child could stand in it.","It was struck by its first bolt here, as an infant, and has been walking in storms ever since because they are the only thing that recognizes it.","Leave something for a child in the hollow.")),
"The Listening Skull":tell(
 "A widower has asked it the same question every day for a month. Today the jaw moved, and he ran before he heard the answer.",
 "It answers each question with the truth, very slowly. It is still working through questions that were asked four hundred years ago.",
 "Stay and hear the widower’s answer for him. Then you are the one who knows.",
 "Sit with him until he can work out why he ran.",
 "Someone who asks questions and leaves before the reply.",
 ("camp","The Queue","Nine people wait in the shade with numbers scratched on shells. The last has been here since winter.","Most of them have stopped wanting an answer. They have a card game now, and a cook.","Take a number, or deal yourself in."),
 ("cave","Behind the Eye","A ladder leads up inside the skull to a dry round room with a chair.","Whoever sits here hears every question ever whispered. A clerk once tried to answer them all by letter. The last letter is unfinished, and is an apology.","Finish it, and choose one question to answer.")),
"The Buried Orchard":tell(
 "The old date grower lies on her stomach to pick the dates. She wants help digging, and will not say what for.",
 "Her family’s house is under the orchard. She was the child who left the gate open on the night the dune came, and she has believed for seventy years that this mattered.",
 "Dig down to the gate. It is shut. It was always shut.",
 "Pick dates with her until dark, and let the sand keep the house.",
 "Someone who has carried the blame for the weather.",
 ("garden","The Forty-First Palm","One young tree stands clear of the sand, wrapped in sacking against the wind.","The date grower planted it for whoever comes next. Nobody has, so she waters it with her own ration.","Take a cutting with you, and promise only what you mean."),
 ("ruin","The Chimney Pot","A clay pot sticks up from the dune. Drop a stone, and it takes a long time to land on something soft.","The house below is whole. A bed is made up, and there is a plate for someone who was late home.","Climb down for the plate, or seal the pot against the sand.")),
"The Sand Choir":tell(
 "The choirmaster has brought six singers across a desert for one perfect chord and has just quarreled with the seventh.",
 "The seventh voice is his brother, who can no longer sing in tune since an illness. The choirmaster has not told the others why it sounds wrong.",
 "Take the seventh place yourself. The chord is perfect, and the brother hears it from the tents.",
 "Slide down all together, eight of you, and get it wrong.",
 "Someone who loves a thing more than the people they do it with.",
 ("camp","The Tuning Tent","A tuning fork hangs from a thread. Under it somebody has filled a page with tally marks.","The brother has been practicing by night. He has found one note that he can always hit. It is the note that the dune already hums.","Tell the choirmaster, or wait and let him hear it."),
 ("shrine","The Quiet Side","On the far slope the sand makes no sound at all. People have left shoes here.","It is where singers come when they have lost somebody. They walk instead of sliding, so as not to wake the note.","Walk it once, without speaking.")),
# Forest
"The Antlered Regent":tell(
 "The clerk of the court is a woman as gray as a badger. She needs a human to fill the empty seat before the trees reach the river.",
 "The seat is not for the accused. It is for a witness. The forest wants to know whether anybody remembers the promise that was made when the first field was cleared.",
 "Take the seat and speak for the villages. You will be asked what they gave back.",
 "Find the oldest farmer in the district, who knows the promise as a nursery rhyme.",
 "Someone who has inherited a debt and would rather not read it.",
 ("ruin","The First Stump","The oldest cut in the forest is as wide as a threshing floor. Its rings have been counted and marked in chalk.","At the outermost ring a line is carved: one for one, and we will plant the rest. Nobody did.","Copy the words out for the court, or plant something first."),
 ("camp","The Jury’s Clearing","Twelve animals wait here without hunting one another. A fox is asleep against a hare.","The truce lasts only as long as the trial. Several of the jury are in no hurry for a verdict.","Give your evidence slowly, or tell the hare to be ready.")),
"The Seed Vandals":tell(
 "A girl is paid by the tray to grow willow and has begun to recognize the farms on the map.",
 "One of those farms belongs to her aunt. The man who pays her has known this from the start, and chose her for it.",
 "Salt the trays. The border stays, and the girl loses the only wage in her house.",
 "Plant the last row wrong on purpose, so that the new border gives away the whole scheme.",
 "Someone who has just seen where their work is going.",
 ("trade","The Surveyor’s Cart","The cart is full of boundary stones, freshly carved and rubbed with yogurt to look old.","The surveyor is ashamed of the lettering. He has signed every one on the underside, half hoping to be caught.","Turn one over in public, or offer him an honest commission."),
 ("garden","The Tray Nobody Ordered","One tray in the corner holds oak instead of willow. Oak will not be of use to anybody for eighty years.","The girl planted it on her first day. She wanted to have grown one thing that was not a lie.","Find it a hillside, and help her carry it.")),
"The Moth Parliament":tell(
 "A retired judge has been taking the minutes and is sure that the gray moth is right.",
 "They vote each night on whether to fly to the lamp in the village. The gray moth always votes no. It has seen the lamp.",
 "Put out the lamp. The moths are safe, and the village midwife works in the dark.",
 "Hang a shade on it, and explain to the midwife why you are up a ladder.",
 "Someone who is right and has never been listened to.",
 ("watch","The Lamp in the Window","A single lamp burns all night at the edge of the trees. The sill is brown with wings.","The midwife sweeps the wings into a box and cannot throw them away. She has eleven boxes.","Bury them with her, or bring her to a sitting."),
 ("garden","The Caterpillar Bench","Leaves have been laid out in rows on a low branch, each with one neat bite.","It is a school. The young are being taught to vote on what to eat. They have not agreed on anything yet and are extremely thin.","Break the tie.")),
"The Tree That Came Back":tell(
 "The woodcutter wants his axe out of it. He will not touch the handle himself.",
 "He felled it in a rage on the day his son left home. The tree stood up again on the day the son wrote back. The woodcutter has not opened the letter.",
 "Pull out the axe. The tree falls for good, and so does the matter.",
 "Read him the letter with your back against the trunk.",
 "Someone who has destroyed a thing that was willing to forgive them.",
 ("camp","The Woodcutter’s Pile","The logs are stacked by year. One year is missing, and there is a gap exactly the size of it.","He burned nothing that winter. He sat in the cold house so that he would not hear anyone say it was warm without the boy.","Fill the gap with him, a cord at a time."),
 ("den","The Lodger","An owl has nested in the cut between trunk and stump, in a space no thicker than a hand.","The owl is what holds the balance. If it leaves, the tree will come down. It is a light sleeper and very fond of the woodcutter.","Keep your voice down, or move the nest and take the chance.")),
"The Swing":tell(
 "A girl of eleven says that nobody has ever used it. She is standing on the flat patch of grass.",
 "Her brother hung it from the top branch on a dare and fell coming down. He is alive, and walks with a stick. They each believe that the other cannot bear to look at it.",
 "Cut the rope. It is safer, and both of them will be polite about it.",
 "Push the girl on it, high enough to be seen from the house.",
 "Someone who avoids a place for another person’s sake.",
 ("camp","The Lookout Platform","Planks nailed high in the next tree make a floor for two. There are two mugs on it, one full of rain.","The brother climbs up here at night, bad leg and all, to prove that he still can. He has not told anybody because it hurts.","Bring a third mug, or bring a better ladder."),
 ("shrine","The Knot","A length of the same rope is tied around a root, in a knot that takes two people to undo.","They tied it together on the morning before the fall. Each has been here alone and tried to undo it with one pair of hands.","Leave a note for both, with the same hour on it.")),
"The Woodpecker’s Bank":tell(
 "A debt collector has found his late mother’s wedding coin in the trunk and cannot make himself take it.",
 "She put it there herself. The poor of the village keep their savings here because no collector would ever think to look. He has emptied most of those houses.",
 "Take the coin. It is his. By evening everyone will have moved their money, and nobody will say why.",
 "Leave it, and add the first honest deposit that he has ever made.",
 "Someone who has been feared for so long that they mistook it for respect.",
 ("trade","The Exchange Stump","Acorns are set out in piles beside a chalk mark. A squirrel is guarding the largest pile.","Children run a small market here with acorns for money. It has fair weights and no interest, and it has just survived a panic.","Open an account."),
 ("ruin","The Hollow Ledger","Inside a fallen log is a list of names, with sums so small that they are almost jokes.","The names that are crossed out did not withdraw their money. The others shared it out for the burials.","Pay in something under a crossed-out name.")),
# Peaks
"The Echo Drake":tell(
 "A mountain guide has come for the last climbing party. She taught them the song that they were singing when they went in.",
 "The drake gathers sound because it is deaf. It feels voices in its throat, and the two parties are the first company it has had in a hundred years.",
 "Make it cough. Everyone is freed, and every sound since autumn comes down the valley at once.",
 "Teach it to feel a drum through the rock, so that it can have music without keeping the musicians.",
 "Someone who holds on to people because silence frightens them.",
 ("camp","The Silent Camp","A tent stands with its flap beating in the wind and makes no noise at all. A kettle boils without a whistle.","One climber, who was too shy to sing, was left behind here. She has been writing to the others on slates and holding them up to the drake’s side.","Carry her next slate, or persuade her to sing."),
 ("shrine","The First Sound","At the back of a ledge is a hollow where one small sound is kept: a child saying good night.","The drake does not swallow this one. It comes here and lays its throat on the stone. It never learned what the words mean.","Tell it.")),
"The Hanging Village":tell(
 "One climber voted to let visitors go. He would like you to be gone before there is a third vote.",
 "The silver is real, and there is enough of it for perhaps four people. Seventeen live here. Everybody has worked out this sum, and nobody has said it.",
 "Say the number aloud at supper, and stand well back.",
 "Take that climber down tonight. The others will have one vote fewer on your side.",
 "Someone who has watched friends turn into partners.",
 ("mine","The Second Seam","A short tunnel is boarded over with a sign that says NOTHING HERE in fresh paint.","The cook found a bigger seam and hid it, because on the day it was found they would have stopped being kind to one another.","Keep the cook’s secret, or test the idea."),
 ("watch","The Signal Fire","A beacon has been built, stacked and soaked with oil. It has never been lit. There are seventeen unused matches in a tin.","Each of them was given one match in the first week. Not one has been struck, and not one has been thrown away.","Ask for a match.")),
"The Giant’s Thimble":tell(
 "A seamstress heard the tapping from the road and has been tapping back for two days. She thinks it is counting stitches.",
 "The one inside is a tailor no bigger than a hand, who crawled in for shelter and has been hemming the dark to pass the time. The giant is looking for both of them.",
 "Lift the cup. The tailor runs, and has to explain a very odd coat to somebody very large.",
 "Leave the cup where it is, and call the giant.",
 "Someone who is waiting politely to be rescued.",
 ("den","The Pin Cushion","A mound of moss bristles with iron spikes as long as spears. They are arranged by length.","Shepherds have been pulling them out for years to make fence posts. The giant puts them back at night and thinks that they are its own bad memory.","Return the fence, or own up."),
 ("trade","The Button Bridge","A disc of horn with four holes lies across a stream. The village tolls people to cross it.","The giant’s coat has been open to the wind for sixty winters.","Buy the village a proper bridge.")),
"The Upward Avalanche":tell(
 "A shepherd wants to ride it to the summit. Her wife went up in an ordinary storm and did not come down.",
 "The mountain is putting back everything that it ever let fall. It returns the snow each dawn. It is slower with people because it is afraid of getting them wrong.",
 "Go up with her. There is someone at the summit, and she has snow in her voice.",
 "Hold the shepherd’s rope and let her look only once.",
 "Someone who would take back a loss at any price.",
 ("ruin","The Returned House","A hut stands on the slope with its door on the wrong side. It was swept away nineteen years ago.","The mountain rebuilt it from memory. The family portrait has the right number of people and none of the right faces.","Move in, or gently take the portrait down."),
 ("shrine","The Lost Glove Wall","Hundreds of single gloves have been set out on a ledge, neatly, in pairs that do not match.","They are the mountain’s idea of an apology.","Take one that fits, and leave its partner.")),
"The Last Bench":tell(
 "A stranger with a broom will let you sit but asks you to keep to the left side.",
 "He and his husband carved it for two. The husband has not died. He has forgotten their marriage, and lives happily at the foot of the mountain with a view of the ridge.",
 "Bring the husband up. He will admire the bench and ask who made it.",
 "Sit on the left side for an hour, and ask the man with the broom about the carving.",
 "Someone who goes on loving where it cannot be returned.",
 ("watch","The Spyglass Post","A small brass glass on a stand is fixed so that it points at one garden far below.","The man in the garden waves at the ridge every noon. He does not know why. He says that it seems rude not to.","Wave back, or make the man with the broom do it."),
 ("camp","The Broom Shed","Eleven worn-out brooms stand in a row, with a year cut into each handle. The twelfth is new.","A neighbor has been leaving the new broom each spring. She has never mentioned it, because then he would feel obliged to stop.","Leave next year’s.")),
"Seven Flutes":tell(
 "A musician plays six of the holes and has no way to reach the seventh. She will pay for a hand.",
 "The tune was written by seven sisters. The musician is the youngest and the last. She has not told anybody that it is the first time she has played it alone.",
 "Cover the seventh hole. For three minutes it is exactly as it used to be, and then it is over.",
 "Teach the tune to six children from the valley, who will play it far too fast.",
 "Someone who is the last to remember how a thing was done.",
 ("cave","The Windpipe","The wind that feeds the shelf comes through this crack. Someone has fitted a small wooden door to it.","The sisters shut it when one of them was ill, so that she could sleep. It has been left open since the fifth funeral.","Close it for one night, and let the last sister sleep."),
 ("camp","The Eldest’s Hut","The music is written on the wall in charcoal, all seven parts. One part has been crossed out and done again many times.","It is the youngest sister’s part. The eldest kept making it easier and never told her. The youngest has always thought that she was the best of them.","Copy out the original part, or leave the wall alone.")),
# Isles
"The Tidekeeper":tell(
 "A ship’s captain has a hold full of people who used to live on the drowned streets, and wants to know if they can go home.",
 "It lost count because it stopped to listen. The stolen bell rang the hours for it, and it had never been told that they were hours. It thought that somebody was saying hello.",
 "Give it the true count and send the tide in on time, over the old streets.",
 "Steal a bell of equal tone from somewhere, and ring it in person.",
 "Someone who is too proud to admit that they have lost their place.",
 ("mill","The Spare Spindle","A second, smaller spindle turns here with one strand on it. Somebody has been winding it backward.","A young crab is practicing. It has caused three small floods and is hiding from its parent.","Own up on its behalf, or help it to unpick the knot."),
 ("ruin","The Dry Street","Families have come back to sweep the mud from their old front rooms. One of them has hung curtains.","They have been told that the sea will return. They heard, and went on hanging the curtains.","Tell them the hour, or hold the ladder.")),
"The Breakwater Gang":tell(
 "The diver wants out. She has found a cradle in the drowned town and cannot stop thinking about whose it was.",
 "The gang are the town’s own grandchildren. They have been told that they are robbing strangers. Only their leader knows, and she tells herself that it is an inheritance.",
 "Show them the names on the doorposts. Half of them will stop, and the other half will ask for more.",
 "Break the line of hulks before the storm does. The town goes under again, with everything that is still in it.",
 "Someone who is spending what an earlier generation lost.",
 ("trade","The Sorting Raft","Spoons, shoes and doorknobs are laid out in pens. One pen is marked NOT FOR SALE and is nearly full.","Every diver has put something in it, and each thinks that they are the only one.","Point that out, or add to the pen."),
 ("watch","The Storm Glass","The glass on the last hulk has been falling for two days. Someone has turned it to face the wall.","The lookout is fourteen and was told not to worry people. She has packed her own bag.","Turn it round in front of everybody.")),
"The Selkie’s Laundry":tell(
 "A fisherman tried on a coat for a joke. It fitted. He has been standing on the rock ever since, very quiet, looking at the water.",
 "It is his. His mother hung it here the day she chose to stay on land with him, and she never told him that there was a choice.",
 "Hang it back up. He will pretend that it was a joke, every day, for the rest of his life.",
 "Send him in for one tide, and go and sit with his mother.",
 "Someone who has always felt slightly wrong where they are.",
 ("camp","The Mending Stool","Needles of fishbone and a basket of patches sit by a stool worn to somebody’s shape.","Humans tear the coats when they try them on. The mender sews a hair of the culprit into each patch, and knows all their names.","Offer to thread the needles, and do not ask to see the names."),
 ("shrine","The Peg With No Coat","One peg on the line is polished and always empty. The others do not mention it.","A husband burned her coat, for fear that she would leave. Its owner still comes on washing days and holds the other end of the sheets.","Take the other end for her.")),
"The Bottle Reef":tell(
 "A woman has read four hundred replies and is looking for the one addressed to her. She wrote when she was nine.",
 "The sea answers every message, but it does not know how to deliver. Hers is here. It took thirty years because she had asked a difficult question.",
 "Break bottles until you find it. Every one that you break was for somebody.",
 "Start a post. It is a lifetime of work, and hers will turn up when it turns up.",
 "Someone who stopped expecting an answer.",
 ("trade","The Stopper Carver","An old man carves corks into animals and will not say who buys them.","The sea does. It pays in warm days. He is saving them up for a wedding.","Order a cork, and ask to be invited."),
 ("shrine","The Unanswered","Seven bottles stand apart in a rock pool, still sealed, with nothing written back.","They are the ones that asked for someone to be punished. The sea has kept them because it did not think that they should be thrown in again.","Leave them, or read one and decide for yourself.")),
"The Patient Boat":tell(
 "A girl in the boat shed says that the cat belongs to her father. Her father has been missing for six days.",
 "He is not lost. He rows out each high tide to a rock where nobody can find him, because he has had bad news from the doctor. The cat goes too. It is tired of keeping the secret.",
 "Row out and tell him that she knows. He came here to have a few days in which she did not.",
 "Leave a second pair of oars in the boat, and a coat in the girl’s size.",
 "Someone who hides bad news as a kindness.",
 ("camp","The Rock With a Chair","A kitchen chair stands on a rock in the middle of the sound, lashed down with good knots.","From here the house can be seen. He counts the times that she comes to the window. It is a high number.","Tell him, or tell her to put a lamp in it."),
 ("den","The Cat’s Other House","A box in the boat shed has a blanket, a fish head and a name painted on it that is not the cat’s.","Three households each believe that this cat is theirs. Since the missing man vanished it has been visiting all of them, and staying longest where people are crying.","Follow it for a day.")),
"The Whale Arch":tell(
 "A sailor wants to carve her initials and is too short. She has refused three offers to be lifted.",
 "Her mother’s initials are the highest. The whole port thinks that she was the tallest woman who ever sailed. She stood on a barrel. The marks of the barrel are still there, if you kneel.",
 "Show her the marks. A legend gets shorter, and rather easier to live with.",
 "Bring a barrel and say nothing about where you had the idea.",
 "Someone who is measured against a parent.",
 ("ruin","The Keeper’s Tally","A post beside the arch has a notch for each boat that went out, and a cross for each that came back.","The numbers match. The keeper was a poor counter and a kind one, and added crosses at night.","Correct it, or put away your knife."),
 ("garden","The Rib Beds","Cabbages grow between the whale’s ribs, sheltered from the wind. They are the best on the coast.","A quarrel over the beds has divided two families since spring. The whale washed up on the exact line between their plots.","Measure it once more, and find a foot of whale that belongs to nobody.")),
# City
"The Landlord":tell(
 "One tenant has one song left to pay and has found that she cannot remember any but her daughter’s.",
 "Nobody is a prisoner. The doors open at a push. The tenants were missing long before they came: overlooked, owed, or not waited for. The street only noticed them first.",
 "Lead them out. Some have nowhere to be led to, and the street will be empty and know it.",
 "Pay a song of your own, and bring the people who ought to have been looking.",
 "Someone who could go missing without its being noticed.",
 ("trade","The Lost Post Shelf","In the hall are pigeonholes stuffed with letters that were sent to the tenants’ old addresses.","The street has been collecting them. It is ashamed to hand them out because one or two might make somebody leave.","Deliver them all, or ask it to choose one."),
 ("garden","Number Forty","The last house has its lamps lit, a fire laid and your name on the bell.","It is not a trap. The street makes a guess at everyone who walks through. It guessed that you were tired.","Sit down for five minutes, or take your name off the bell.")),
"The Paper Ward":tell(
 "The witness wants to testify. He has been told, very pleasantly, that he would not like it.",
 "He is not being hidden from the accused. He is being hidden by the accused, who is his sister. She is trying to keep him alive.",
 "Take him to the court. He will tell the truth, and it will put her in prison.",
 "Help him to write it all down and choose the day on which it is opened.",
 "Someone whose honesty would cost a person who protected them.",
 ("ruin","The Painted Front","The handsomest house on the street is one brick deep. Behind it a man has pitched a tent.","He is the painter. He was promised a flat in it. He has gone on improving the windows, and there is now a painted woman who seems to be waiting for him.","Find him a room with a real window."),
 ("trade","The Second Witness","A desk holds two hundred leases and a rubber stamp of a dead man’s signature.","The clerk who uses the stamp was the dead man’s friend. She leaves a flower on his grave each time and has begun to run out of money for flowers.","Take the stamp, or give her a reason to lose it.")),
"The Gargoyle’s Complaint":tell(
 "The junior clerk has been told to serve the reply. It says no. He has climbed four hundred steps, and has not yet mentioned it.",
 "It does not mind the pigeons. It was carved to frighten people and has not spoken to anybody since. A petition must by law be answered in person.",
 "Read out the refusal. It will bow, and file the forty-first in the morning.",
 "Approve it, and have the junior clerk appointed inspector of pigeons, with weekly visits.",
 "Someone who complains because they do not know how to ask.",
 ("den","The Defendant’s Nest","One fat pigeon is nesting in the crook of the gargoyle’s arm. The arm has not moved in three weeks.","It has written the nest into petition thirty-eight as an outrage. It has also turned its face, so as to keep off the rain.","Leave that out of the report."),
 ("watch","The Blank Plinth","The next plinth along is empty. The clamps have been opened from the inside.","The gargoyle that sat there climbed down one night to see the street. It writes. The letters are kept behind a loose slate.","Read one, or post the answer.")),
"The Borrowed Door":tell(
 "A lady in an expensive coat keeps opening it and closing it. She slept at home last night, and that is not the room it shows.",
 "It shows the room in which you last slept well. Hers is a dormitory above a laundry, forty years ago, with five other girls in it.",
 "Step through. It is a storeroom now, and somebody will want to know what you are doing there.",
 "Ask her for the names of the five. Two still live within a mile.",
 "Someone who has everything that they once wished for.",
 ("camp","The Bench Opposite","People sit here to watch other people open the door. An old man sells nuts.","He has never opened it himself. He is afraid that it will show the bench.","Open it for him while he looks away, and tell him what you like."),
 ("ruin","The Empty Frame","Three streets off, a house has been without a front door for years. Everyone who lives in it sleeps soundly.","It is where the door came from. The family gave it up on purpose, so that a missing son could never find it locked.","Bring the door home, or bring them word of him.")),
"The Pigeon Post Office":tell(
 "The keeper has a message that the old bird refuses to give up. It has carried the same one for three years.",
 "The message is from the fire watch. It says: get out now. It was sent on the night of the fire, and the bird was late. It has been trying to be early ever since.",
 "Take the message from it. It will have nothing to carry, and will not know that it has been forgiven.",
 "Stand at the burned house, take delivery and thank it.",
 "Someone who arrived too late, once.",
 ("ruin","The Burned House","The hearth still stands. Somebody has put a perch on it, and a dish of corn.","The family got out. A neighbor had smelled the smoke. They moved two streets away and come here to feed the bird, because it looks so worried.","Bring the bird and the family together, in daylight."),
 ("trade","The Dead Letter Loft","Rolled messages fill a hundred small drawers. Each has the name of the bird that did not arrive.","The keeper reads one aloud to the others every evening. The recipients are long gone. He says that it is for the birds.","Read tonight’s.")),
"The Smallest Park":tell(
 "Four people with four keys are standing at the four locks. It is the first time that they have all come at once, and it is raining.",
 "The tree is dying. Each has crept in at night to water it and has seen that somebody else has been doing it too. It has been drowned by four secret kindnesses.",
 "Have three of them stop. You will have to say which three.",
 "Get them under the tree, out of the rain, with one watering can.",
 "Someone who does good in secret so that nobody will ask them to talk.",
 ("shrine","The Bench Plate","A brass plate names the person to whom the bench is dedicated. The name has been scratched out in four different hands.","They all loved the same friend, who made each of them promise to look after the others. The scratches are from the week of the funeral.","Have it cut again, and ask all four for the spelling."),
 ("gate","The Fifth Lock","Under the ivy is a fifth keyhole. None of the four keys fits.","It belonged to the friend. The key was sent to the youngest of the grandchildren with a note: when they are being ridiculous.","Find the child.")),
# Tundra
"The Ice Shepherd":tell(
 "An ice merchant sold that block. She has the straw, the receipt and the buyer’s address, and she would like to be told that ice does not cry.",
 "The calf was not stolen. It wandered down to the settlements because it had never seen a lit window. It would like to stay a little longer.",
 "Return it tonight, before the herd comes to look. It will cry the whole way.",
 "Bring the giant to see the window. Move everybody out of the street first.",
 "Someone who took what they found, and called it work.",
 ("den","The Whistling Post","A post of ice is carved with finger holes too large for any hand. The wind plays four notes on it.","The four notes are the calves’ names. The herder set the post up in case one ever got lost and needed to hear them.","Learn the fourth name before you go to the cellar."),
 ("trade","The Ice Merchant’s Store","Blocks are stacked in sawdust to the roof. One space is empty, and the sawdust around it is wet.","She has been sleeping here since she sold it, to make sure that none of the others say anything.","Check the blocks with her, one by one, with an ear to each.")),
"The Frozen Dam":tell(
 "A blaster drilled the holes and has not filled them. He was hired to do it on the first warm day.",
 "He was told that it would let the lake out safely. He has done the sums again. It would, for every town but one, and that town was not mentioned to him.",
 "Fill the holes with water and let them freeze. The lake will still melt, a little later, with no plan at all.",
 "Take his sums to the town that was left out, and ask them to help choose where the water goes.",
 "Someone who followed instructions and has started to check them.",
 ("camp","The Powder Sledge","Eight kegs sit under a tarpaulin, well away from the stove. One has been opened and is full of flour.","The blaster’s apprentice has been swapping them at night. She thinks that he does not know. He has been carrying the flour kegs with great care.","Let them each know about the other."),
 ("watch","The Melt Stake","A tall stake at the lake’s edge is marked in red. The water is two fingers under the top mark.","Someone has been pulling it out and setting it higher. He is the mayor of the town downhill, and he cannot sleep.","Put it back at the true height, with him holding the hammer.")),
"The Snow Bride’s Table":tell(
 "A trapper has counted the places. There are eleven name cards, and one is blank. She is very hungry.",
 "The bride froze on the way to her own wedding, and eleven guests died looking for her. She is not setting a trap. She is saying thank you, and has never known the name of the twelfth, who turned back.",
 "Sit in the blank place. It is warm, and by morning you have a name in a list of the dead.",
 "Find out who turned back. He is ninety, and has not been to a wedding since.",
 "Someone who survived by doing the sensible thing.",
 ("camp","The Eleven Lanterns","Eleven lanterns stand in a line that curves back on itself. The last few are close together.","The searchers were an hour from shelter and walking in a circle. The bride lay inside it.","Light them all. She may like to see how near they came."),
 ("shrine","The Sledge With Ribbons","A sledge lies on its side, still tied with white ribbon. The knots are fresh.","The old man who turned back ties them each winter and goes home without looking at the lights across the ice.","Wait for him here, and walk with him as far as he will go.")),
"The Polite Bear":tell(
 "The postman bows to it twice a day and has begun to think that he is late for something.",
 "It once let a man past who did not bow. He went out onto thin ice. Since then it has stopped everybody, to see whether they are the kind who will look down.",
 "Bow and walk on. That is all it wants, and it will never be more than a story to you.",
 "Ask it about the ice. It will walk the whole safe line in front of you, very slowly.",
 "Someone who thinks that manners are a waste of time.",
 ("ruin","The Hole in the Ice","A post with a red rag marks a place where the ice is a different color. A hat hangs on the post.","The bear dived for him three times. The scratches on the edge of the hole are from the inside, and they are a bear’s.","Take the hat to his family, and tell them about the scratches."),
 ("camp","The School of Bowing","Children from the winter camp practice on a snowman with one arm up. They mark each other out of ten.","One boy refuses. It was his father’s hat.","Do not make him bow. Ask him to hold the bear’s gaze instead.")),
"The Kettle Lake":tell(
 "An old fisherman has carved a new chair and cannot decide whose name to paint on it.",
 "Each chair is for a person who will not be coming back. The old fisherman has started to forget things. The new chair is his own.",
 "Paint his name on it for him, neatly, and fish until it dries.",
 "Hide the paint. He will find it, but you will have had another week.",
 "Someone who has put off a conversation until it is nearly too late.",
 ("trade","The Bait Box","A tin box holds hooks, a folded sum of money and a note: borrow it, and say so.","It has been borrowed from and paid back for forty years. The sum has grown. Nobody has ever written down who was short.","Borrow a little, and see how it feels."),
 ("camp","The Talking Hut","A hut on runners has room for two and one hole in the floor. The rule on the door is that you may speak only to the fish.","It is where the fishermen say the things that they cannot say to each other. The walls are thin. Everyone knows.","Go in with a line, or sit outside and listen for the old fisherman.")),
"The Ship in the Ice":tell(
 "The captain’s granddaughter has come to claim the hull. The herders have offered her a towel.",
 "The crew did not abandon ship. They were taken in by the herders, married and stayed. Half of the people in the bathhouse are her cousins.",
 "Press the claim. The papers are good, and the stove goes out.",
 "Take the towel.",
 "Someone who came for what was owed and was offered something else.",
 ("ruin","The Captain’s Cabin","One door is kept locked. Inside, a table is laid with a chart, and the ink on it is only a few years old.","The captain never gave up. He worked at a way out of the ice until he died. The last course he drew leads twenty yards, to his neighbor’s tent.","Give the granddaughter the chart."),
 ("den","The Figurehead","The carved woman from the bow stands out on the snow alone, wrapped in reindeer hide.","The herders thought that it was unkind to leave her facing the wind. Children bring her the first milk.","Turn her to face the ship, or the camp.")),
# Ash
"The Cinder Child":tell(
 "The schoolteacher has walked up with a slate. She thinks that the drawing is a map for an attack and that somebody ought to ask.",
 "It is drawing the town because it saw children playing there. It falls to earth wherever it is happiest. It has not understood what that does to a town.",
 "Teach it a wrong name for the place, so that it falls somewhere else, and is alone there.",
 "Teach it to visit slowly, on foot, with a bucket on either side.",
 "Someone who has hurt people by loving them too suddenly.",
 ("ruin","The Last Playground","A ring of glazed stones marks where a hamlet stood. A melted swing chain hangs from nothing.","It came here first. Everyone had left a day before because the well turned warm. The child waited a week for them to come back.","Tell it that they lived."),
 ("trade","The Slate Lesson","The schoolteacher has set out chalk, a stool and a wet blanket. On the slate is an alphabet, scorched at the edges.","It has learned four letters. They are enough to write one of the names in the town. It is the teacher’s.","Teach the fifth letter, and choose carefully.")),
"The Powder Works":tell(
 "The bookkeeper writes the fires down a day early. He would like someone to steal the ledger.",
 "The smugglers think that he works out where the next vent will wake. He does not. He is told, by letter, by the company that sells the new roofs.",
 "Steal it. The works close, and the letters go to a new bookkeeper.",
 "Write tomorrow’s fire in for the company’s own warehouse, and watch who runs.",
 "Someone who has kept a careful record of a wrong and done nothing else.",
 ("mine","The Second Vent","A pipe has been hammered into a crack and stopped with clay. The clay is warm, and has thumbprints in it.","A smuggler plugs it each night. It leads under her sister’s house, and she has told nobody.","Hold the clay while she fetches more, and talk."),
 ("camp","The Roof Seller’s Cart","A cheerful young man sells tin roofs at a fair price from a cart. He has had a very good year.","He does not know why. He thinks that he is good at it, and has just rented a second cart on the strength of it.","Show him a page of the ledger, or buy a roof.")),
"The Forge With No Smith":tell(
 "A farmer left a broken hinge. It came back mended, with a small flower worked into it. She wants to know whom to thank.",
 "The smith died with one order unfinished and has forgotten which. The hammer is working its way through everything in the district to find it.",
 "Find the order in the old book. It is for a cradle hook. The forge will go cold when it is done.",
 "Keep on leaving things that need mending.",
 "Someone who cannot stop working and has forgotten why they began.",
 ("trade","The Mended Shelf","Finished work waits here, tagged with neat blank labels. There is a spoon with a better balance than any in the world.","People have started to leave things that are not broken, to have them improved. The hammer returns those untouched, a little warm.","Take back what is yours, and leave the thing that you have been ashamed to have fixed."),
 ("ruin","The Smith’s House","A house has a bed made up, a coat on a nail and an empty cradle hanging by one hook.","The second hook was for his own child. She was brought up by a neighbor, and she is the farmer’s mother.","Bring the farmer here before you take her to the book.")),
"The Phoenix Midden":tell(
 "A hatter sits on the warm egg in shifts with his wife. They cannot have children, and have not mentioned this to the egg.",
 "A phoenix has no parents. What comes out will be the same bird that has always been here. It remembers every shell, and it has never before been kept warm by anybody.",
 "Tell them now, while they can still walk away.",
 "Say nothing, and be there when it opens its eyes and is surprised.",
 "Someone who believes that they were always alone.",
 ("camp","The Hatter’s Tent","Inside are two cots, one pot and eleven tiny hats in different sizes.","They made the hats to pass the time, and then could not decide how large its head would be.","Offer an opinion on the hats. It is what they need."),
 ("shrine","The Oldest Shell","At the bottom of the heap is a shell gone to stone. Something is scratched on the inside.","The marks are a count of birds, each one crossed out. The latest shell has no marks at all, as though it had given up counting, or had forgiven itself.","Scratch in one more, or leave the wall clean.")),
"The Sunken Bath":tell(
 "An elderly bather has come every other evening for thirty years. Tonight somebody else’s towel is on the hook.",
 "The rose oil is hers. She leaves it for a friend she made here once, who said that she would come back. The towel belongs to that woman’s son.",
 "Tell her what the son has come to say. She will want to be dressed for it.",
 "Let the son and the old bather share the water in silence until one of them asks.",
 "Someone who has waited so long that waiting became the point.",
 ("garden","The Steam Garden","Roses grow in the warm cracks all winter. The bushes are pruned in two different styles.","One bather cuts one half. The other woman cut the rest, on different days, for years. Each thought that the other must know.","Show the living bather the difference before you clip anything."),
 ("ruin","The Changing Room","Names are scratched beside the pegs, with dates. Two of the names always have dates one day apart.","They kept missing each other. The caretaker saw it, and thought that it was not his place to say.","Find the caretaker. He has a letter, too.")),
"The Ash Orchard":tell(
 "A botanist wants the flowering branch for a cutting and has been stopped four times by people too polite to say why.",
 "The branch flowers on the date of the eruption. Those who were saved had come up to see the blossom. Everyone who stayed in the village to work was lost.",
 "Take the cutting. It roots easily and will flower on that day wherever it is planted.",
 "Come back on the day, stand with the others and ask then.",
 "Someone who was spared because they were idle.",
 ("ruin","The Village Under","A chimney and the tip of a bell tower show above the ash. A path has been kept swept to nowhere.","The path follows the old main street exactly. The sweepers still step around the corner of the bakery.","Walk it as they do. You will be told whose doors you are passing."),
 ("camp","The Picnic Stones","Flat stones are set out for a meal under the dead trees. There are cups for many more than ever come.","The survivors’ grandchildren have begun to treat it as a party. The old people pretend to be shocked, and bring more cake each year.","Bring cake.")),
# Fungi
"The Dreaming Cap":tell(
 "A doctor can wake one sleeper at a time and has woken two. Both asked to be put back.",
 "The warning is for the sleepers. The fungus is dying, and it does not know how to let go of a hundred people without hurting them.",
 "Wake them all now, quickly. Most will be well. The doctor says most very clearly.",
 "Lend it the last few words that it needs. You would have to lie down.",
 "Someone who is needed by a thing that is killing them.",
 ("camp","The Waiting Room","The families have built benches around a stove. Knitting lies about in very long pieces.","Two of the families have become close. When the sleepers wake, there will be some explaining to do.","Help them to rehearse it."),
 ("garden","The Word Bed","Small caps grow in rows, and each one mutters a single word. Many of the words are for food.","The words are everything that the sleepers have said. One cap, off by itself, says a name over and over. No sleeper has it. It is what the fungus calls itself.","Learn the name, and use it.")),
"The Sleep Trade":tell(
 "The brewer takes a spoonful himself every night. He has begun to have bad dreams, and can tell from the lit windows at night which streets are drinking it.",
 "He truly thought that it was helping. The buyer for the garrison knows precisely what it does, and wants an army that is afraid to sleep.",
 "Pour the order away. The brewer owes for the barrels and will be found.",
 "Send plain water with the same label. It will be weeks before anyone admits to sleeping well.",
 "Someone whose cure has been doing harm.",
 ("trade","The Tasting Bench","Small cups stand beside a ledger of customers’ comments. The early ones say thank you.","The later comments are in one hand. The brewer has been writing them himself. They are what he thinks people would say if they came back.","Read him his own words, or go and ask a real customer."),
 ("camp","The Night Walkers","A group of people walk in circles around a fire, holding one another by the sleeve.","They have sworn to stay awake until the dreams stop. On the sixth night one of them began to tell jokes. It is the only thing that has worked.","Take a sleeve, and know a joke.")),
"The Ring Dance":tell(
 "Pip, a hat maker’s apprentice, has made one more hat than there are mushrooms and wants to see who comes for it.",
 "The dancers are one short. They move a place to the left each night so that no one has to stand beside the gap for long.",
 "Put down the hat. Somebody will come for it, and it may well be the person who made it.",
 "Dance one round in the gap, and be out before the music repeats.",
 "Someone who is looking for a place that is exactly their size.",
 ("trade","The Hat Rack","On a fallen branch, hats of moss, bark and petal hang on thorns. One is clearly a thimble.","They are the cast-offs. Under the thimble is a scrap in tiny letters: too heavy, but we liked the thought.","Try again, with something lighter."),
 ("den","The Missing Dancer","A mushroom grows alone behind a root, well away from the ring. It wears no hat.","It left after a quarrel over which way was left. It has been practicing the steps to the right.","Carry a message, or persuade the whole ring to try it once.")),
"The Confessor":tell(
 "A magistrate came to destroy it. He has been here for three days, because it will not stop repeating what he told it by accident.",
 "It keeps only the last secret. All that anyone needs to do is tell it something kinder. Nobody has ever thought of confessing a good deed.",
 "Tell it your own worst thing, and set the magistrate free.",
 "Make the magistrate think of one good thing that he has hidden. It may take a fourth day.",
 "Someone who is sure that they are the worst person in the room.",
 ("camp","The Queue of One","A stool, a blanket and a rope mark out the line. A neat old woman has been first for a week and keeps letting others go ahead.","She wants to be sure that hers will be covered quickly. It is that she was happy when her husband died.","Go straight after her."),
 ("ruin","The Scraped Trunk","A nearby tree has been scoured to bare wood with a knife. Something pale is growing back.","A blackmailer once collected secrets here, until the fungus began repeating his. He scraped away the wrong one.","Listen to the new growth before you decide to pull it off.")),
"The Puffball Field":tell(
 "The toll keeper is seven and has two hundred buttons. She needs only one more of a particular kind.",
 "The buttons are to replace the ones on her mother’s good coat, which were sold in the winter. The coat has a buyer coming too.",
 "Give her the button from your own coat. You will be cold on that side.",
 "Buy the coat, and ask the toll keeper’s mother to look after it for you for some years.",
 "Someone who would rather give advice than help.",
 ("trade","The Rival Path","Ten paces away, a second path of planks has opened. It charges two pebbles and is wider.","The toll keeper’s brother runs it at a loss. He sends her every customer who looks as though they have good buttons.","Walk one path in each direction."),
 ("garden","The Last White Ring","One circle of puffballs is untouched, big as pumpkins. A sign says NOT YET in chalk.","The children are saving them for the last day of summer, when they mean to stamp on all of them at once. Two of the children are moving away.","Be here on the day, or help them to hold it early.")),
"The Red Shelf":tell(
 "A forager labeled it. She has just seen the mistake, and somebody has already taken a cutting from that bracket.",
 "It was no mistake. Her husband has always checked her labels behind her back and told her so at supper. She wanted to know if he still did. He does not. He trusts her now.",
 "Run. The house is three miles off, and the pot goes on at dusk.",
 "Run with her, and on the way get her to say why.",
 "Someone who tests people instead of asking them.",
 ("camp","The Supper Pot","A pot hangs over a fire that has been laid and not yet lit. Two bowls have been set out, and a clean spoon.","He had seen the wrong label. He took the bracket so that nobody else would, and it is buried behind the shed.","Let the forager find the bowls, and make yourself scarce."),
 ("trade","The Label Maker’s Box","Hundreds of blank tags are threaded on a string. On the back of each is a small drawing of a bird.","He paints them for her in secret. She has never turned one over.","Hang one the wrong way round.")),
# Marsh
"The Reed King":tell(
 "An old woman has packed a bag. She is seventy, is tired of the town, and has volunteered. The council is relieved, and has told nobody.",
 "The word on the oak is neighbor. It was never meant to be a sacrifice. It wanted somebody to move in next door, and three times the founders sent a prisoner, who ran.",
 "Walk out with the old woman and carry the bag. She has brought her own chair.",
 "Bring the council, and have them say to its face what they thought it would do to her.",
 "Someone who expects the worst of whoever is waiting for them.",
 ("ruin","The House Next Door","A small, good house stands on stilts beside the deep water. The roof is new, and the garden has been weeded by something with very large hands.","It has rebuilt the house every spring for three hundred years. The door is a little too small, because it has only seen people from a distance.","Leave a gift on the step, as a neighbor would."),
 ("shrine","The Prisoners’ Post","Two sets of cut ropes hang from a stake at the edge of the reeds. A third is still tied, in a neat bow.","The third prisoner stayed for one evening. They talked. The town came back at dawn and moved her, for her own safety.","Look for her name in the town’s records.")),
"The Sunken Ledger House":tell(
 "A clerk reads out the names for the gang. Tonight’s list has his mother on it.",
 "The gang’s leader is a tax officer. These debts were all forgiven after the flood, and the notice went down with the building. The clerk has seen it.",
 "Dive for the notice. It is in the third drawer, and the reeds have grown through the floor.",
 "Have the clerk read out the leader’s own name, loudly, in the dark.",
 "Someone who reads out orders and tells themselves that it is only reading.",
 ("camp","The Debtors’ Raft","Nine people hide on a raft of barrels, with a goat and a clock.","They have paid twice, and are sure that they are in the wrong. One has been keeping careful accounts of what they owe one another.","Tell them, and be ready for how angry they will be."),
 ("ruin","The Upper Window","Only the attic is above water. A lamp shines there on some evenings.","The old head clerk moved up a floor when the water came in. She has been stamping everything FORGIVEN ever since, and nobody has collected the post.","Take the sacks to town.")),
"Witch’s Bog":tell(
 "The visitor who left a summer is back. She does not remember what it was that she wanted to forget, and now she wants that more than anything.",
 "The witch never opens the bottles. She has no ordinary afternoons of her own and keeps them only to look at. She would have given the remedies for nothing.",
 "Uncork it. The visitor will have her summer, and the reason why she sold it.",
 "Trade an afternoon of your own, so that the visitor can hold something lighter first.",
 "Someone who would like to cut out one year of their life.",
 ("trade","The Bottle Shelf","Rows of green glass stand on the roots outside, each full of a different light. One is labeled in a child’s hand.","It is a dull wet Tuesday. The child sold it to save a dog, and the dog is asleep under the shelf.","Ask the child, who is grown now, whether they would like it back."),
 ("den","Where the Hut Sleeps","The mud is pressed into a deep round hollow, lined with reeds and one enormous sock.","The hut has a cold foot. The witch has been knitting the other sock for a year out of whatever people leave.","Give it some wool, and stand clear.")),
"The Cursed Fen":tell(
 "A constable follows the prints to learn who drowned here. He has not yet noticed that they are his own size.",
 "They are his. He came through last winter carrying somebody out of the mud, took a fever and forgot it. The last prints show the face of the person that he saved.",
 "Let him look. He will want to know why nobody thanked him.",
 "Find the one he saved first. She has been too ashamed to say what she was doing in the fen.",
 "Someone who has forgotten a brave thing that they did.",
 ("camp","The Hurdle Path","Woven hurdles are laid over the worst of the mud. There is a new one each week.","The woman he saved is laying them. She works before dawn so as not to be asked about it.","Carry a hurdle."),
 ("ruin","The Deep Print","One footprint is as large as a cart. The water in it shows the sky from very high up.","What made it was looking for a place to lie down where nobody would be hurt when it fell. It chose well.","Follow the direction of the toes, or let it be.")),
"The Reed Maze":tell(
 "A boatman claims that the leaf boats are his. He is no good at making them, and he goes red when asked for one.",
 "His daughter makes them. She does not speak, and he is afraid that people will come to stare. She follows lost travelers and sets each boat down just ahead of them.",
 "Thank him, and let him keep the credit that he hates.",
 "Leave a boat of your own, with a question in it.",
 "Someone who speaks for a person who could speak for themselves.",
 ("den","The Boat Yard","On a flat stone lie rows of leaf boats in every stage, and a very small dry dock.","There is a boat for each person that she has led out, with a mark on the sail. She remembers what each of them hummed.","Hum something."),
 ("watch","The Wrong Turning","One channel ends in a wall of reeds with a bench built into it. A lantern hangs over the bench.","She leads people here first if they are crying.","Sit down. There will be a boat when you are ready.")),
"The Heron Court":tell(
 "A lawyer stopped to watch and has been taking notes. She has not won a case in two years.",
 "The herons stand there because it is the only warm spring in the marsh. The frog was there first. It puffs up so large that none of them can swallow it, and the last one to try is still coughing.",
 "Chase the herons off. They will be back by dusk, and cold, and the frog will have lost its audience.",
 "Learn what the frog knows: it never moves first, and never looks as small as it is.",
 "Someone who talks when they ought to listen.",
 ("camp","The Lawyer’s Umbrella","A folding stool, a flask and forty pages of notes sit under a large black umbrella.","The notes began as a joke. On page eleven she wrote down the case she lost, and what she should have asked the witness.","Ask her where the witness lives."),
 ("den","The Frog’s Pool","The pool is very small and rather grand. Everything in it has been arranged to look deeper than it is.","Its heart can be seen beating from the bank. It holds quite still until the last heron looks away.","Look away first.")),
# Salt
"The Salt Bride":tell(
 "A dressmaker presses the wedding clothes. She was paid in advance, sixty years ago, and is too old to go on.",
 "The sea did not leave her. It was drained away by the settlements’ salt works and has been trying to get back ever since. Both of them think that they were jilted.",
 "Carry her to the shore yourselves. She weighs what a person weighs, and it must not rain.",
 "Cut the old dyke and let the sea come to her. All of the guests live downhill.",
 "Someone who has believed for years that they were left.",
 ("ruin","The Dry Harbor","Stone quays stand over cracked white ground. A boat is still tied up, with plenty of slack left for the tide.","The harbor master sold the sea by the acre. In his desk is a letter, stained with salt water, that he did not know how to deliver.","It is addressed to her. Deliver it."),
 ("trade","The Guest List","A long table is covered with place cards, freshly written. Beside your name is a note about what you like to eat.","The dressmaker writes them. She has been hoping that if enough people come, someone will take over the ironing.","Learn to iron silk.")),
"The Pump House":tell(
 "An engineer keeps the windmill oiled. He bought one of the harbor plots himself, for his children.",
 "There will be no harbor. The brine will crack the ground and drain away, and the sellers know it. They are selling the same plots a second time.",
 "Stop the sails. The engineer is ruined today and not in the spring.",
 "Give the deeds to all of the buyers in one room, and lock the door from the outside.",
 "Someone who has put everything into a promise and will not have it questioned.",
 ("trade","The Harbor Office","A smart hut in the middle of the flats has a model of the new town under glass. A small painted family stands on the quay.","The model was made by an honest man who believed in it. He has moved in and lives behind the partition.","Ask him to build it to scale, water included."),
 ("ruin","The First Crack","A split in the ground runs out from the pump, narrow enough to step across. A child has put a doll’s bridge over it.","It was a hair’s width in the autumn. The child is the engineer’s, and has been measuring it with her shoe.","Have her show him her sums.")),
"The Standing Shadows":tell(
 "A surveyor has counted six for a week. This morning there were seven, and she has been careful not to look behind her.",
 "They belong to a party that walked across without water. The shadows kept going. They sit down after a mile because that is where the guide said there would be a well. There was, forty yards off.",
 "Sit down with them. It is a great relief to them, and rather hard to get up again.",
 "Dig out the well, and pour the first cup onto the ground.",
 "Someone who gave up just short of the end.",
 ("ruin","The Covered Well","A ring of stones lies under a crust of salt. A shovel would find water within the hour.","The guide had it right. He died believing that he had led them wrong. His is the shadow that stands a little apart.","Say so, aloud, at noon."),
 ("camp","The Seventh Place","Six hollows are worn in the ground in a half circle. Next to them is a fresh one that nobody has sat in yet.","The seventh is the surveyor’s, and it is an invitation, not a threat. She has been lonely enough to consider it.","Take her back to town for supper first.")),
"The Borrowed Moon":tell(
 "A night watchman carried the pail home, and now his street has a moon of its own. The neighbors want it moved.",
 "It is not a reflection. It is a small moon that never learned to rise. It follows whoever looks at it as if it were the real one.",
 "Pour it back into the pool. It will shine up at the next visitor, a little less brightly.",
 "Take it to the highest roof and let it try.",
 "Someone who was told that they were only a copy.",
 ("camp","The Moon Bather’s Tent","A woman lies beside the pool every night with her eyes shut and her sleeves rolled up.","She has not slept in the dark since a mine fell in. This is the first light that she has found that does not need oil.","Do not pour the moon anywhere until you have met her."),
 ("watch","The Tide Mark","A thin wet line runs around the basin, a hand higher than the brine. It moves.","It is trying to make a tide. So far it has moved one spoonful. It has been at this for a very long time.","Applaud.")),
"The Compass Grave":tell(
 "A mapmaker has stood on the empty spot. Her own compass spun and then broke, and she laughed for the first time in months.",
 "There is iron under the crust: a buried sledge with an expedition’s last cache. Each lost traveler left a compass here as a warning, and made it stronger.",
 "Dig up the sledge. The needles all swing free, and the oldest landmark on the flats is gone.",
 "Leave yours on the heap, and walk home by the stars with the mapmaker.",
 "Someone who always needs to be told the way.",
 ("ruin","The Buried Sledge","A runner of black iron shows through the salt. Beside it is a mitten.","The cache is full. They got this far and hid their food for the return trip, sure that they would need it later.","Mark it on the map, or eat a tin in their honor."),
 ("camp","The Mapmaker’s Blank Sheet","A large map is pinned out on a board. The edges are beautiful, and the middle is empty.","Her wife went into the middle. The mapmaker can draw everything except the place where the search was called off.","Walk it with her, and hold the other end of the chain.")),
"The White Steps":tell(
 "A bathhouse owner wants to pipe the spring to town. He has a permit, a fine plan and a cough.",
 "The water does nothing for a cough. What helps is the climb, slowly, every day, with company. The owner’s doctor told him this, and he took it as an insult.",
 "Let him build. The steps will dry out in a year, and the cough will not.",
 "Carry his plans up for him, one pool a day.",
 "Someone who would sooner buy a cure than change.",
 ("garden","The Crack Flowers","A strip of tiny blue flowers has been fenced off with string at the height of an ankle.","An old couple come to count them. They lost count once, in the year that they nearly parted, and each of them blames the string.","Count with them, and disagree by one."),
 ("shrine","The Coin Pool","The third pool is lined with coins, each slowly turning into a white pebble.","The wishes are not a secret. The attendant writes down any that she overhears, and does the small ones herself.","Wish for something small, clearly.")),
# Steppe
"The Wind Mare":tell(
 "The child is six and is not at all frightened. Her grandmother is.",
 "The rider did come back. He was a great-grandfather when he managed it, blind, and he called the wrong name. He is buried within sight of the herd. The child has his birthmark.",
 "Let the child ride. She will come back, because she has said that she will, and nobody else has believed it.",
 "Take the mare to the grave, with the thousand horses behind her.",
 "Someone who has broken a promise and stayed away out of shame.",
 ("shrine","The Rider’s Mound","A low mound has a bridle laid on it. The bridle has never rusted.","He asked to be buried facing the grass. The family thought that he was sorry for a horse, and were kind about it.","Have the grandmother tell the story properly this time."),
 ("camp","The Empty Corrals","Camp after camp has open gates and no horses. A row of saddles hangs on a rail.","Most of the stolen horses pushed the gates open themselves. The owners have started to admit it to one another.","Ask which of the horses ever came back, and why.")),
"The Ghost Drovers":tell(
 "A brander has a hot iron and a conscience. The crest that he has been told to use is his old regiment’s.",
 "There is no army yet. A general who was dismissed is collecting horses so that somebody will have to give him one. The brander once followed him gladly.",
 "Drive off the herd at night. The general will be left with brush, dust and fifty very loyal men.",
 "Have the brander ask him, in front of the men, whom they are supposed to fight.",
 "Someone who still salutes a person who let them down.",
 ("watch","The Dust Counter","A girl lies on a rise with a notebook, counting riders by their dust. Her total is far too high.","She has worked out about the brush. She is reporting the false number on purpose, because it has frightened two sides into talking.","Check her sums, and decide whether to correct them."),
 ("camp","The Branding Fire","Irons lean in the coals. One has been bent into a shape that is not a letter in any language.","The brander has been marking the horses with it. It means nothing, and it cannot be altered into a crest.","Hold the next horse.")),
"The Hollow Stag":tell(
 "A hunter had it in her sights and saw her own summer camp through its ribs, with the fire still lit.",
 "The meadow inside is the last place where it was safe. It carries it about. The light is a campfire that somebody left burning, and the stag is keeping it lit for them.",
 "Reach in and put out the fire. It is dangerous, and it has been waiting to be told that it can stop.",
 "Climb through and finish the evening. The hunter remembers how it ended.",
 "Someone who keeps going back to one night.",
 ("camp","The Same Camp, Now","A ring of old fire stones lies in the grass, with a tin cup trodden flat.","They left in the middle of supper after a quarrel. One brother did not come home. Through the stag’s ribs he is still laughing.","Light a fire in the ring, and put the cup beside it."),
 ("den","The Bed of Grass","The grass is flattened in the shape of a large animal. Within the shape it is summer.","It is the only time the stag puts the lantern down. Mice have found out, and have moved in for the winter.","Lie down at the edge, for an hour at most.")),
"The Lying Milestone":tell(
 "A courier has read it every day for a year. It has gone down by one each time, and tomorrow it will say nothing.",
 "It tells each reader how far they are from the thing that they are putting off. The courier has a letter in his bag that he has never delivered. It is his own.",
 "Tell him what the number means, and lose a day’s post.",
 "Read your own number first.",
 "Someone who is always busy on the way to somewhere else.",
 ("ruin","The Honest Milestone","An ordinary stone lies in the ditch. It says seven miles, and it is seven miles.","The road menders threw it away because everybody preferred the other. People stop to argue with a liar.","Set it up again, facing the first."),
 ("camp","The Turning Place","Wheel marks loop off the road beside the stone and go back the way they came. There are a great many of them.","Not everyone who turned back was giving up. A woman who sells tea here says that most of them were crying, and that some were laughing.","Have some tea before you choose.")),
"The Empty Saddle":tell(
 "A cavalry singer has no cavalry left. The pony knows her voice, and she has been hiding from it behind a wagon.",
 "Its rider was her friend. He was thrown on the day she sang the charge too early. The pony has been letting people approach in the hope of hearing the song sung right.",
 "Sing it with her. The pony will lift its head and look for him.",
 "Teach her another song, for walking home.",
 "Someone who made one mistake at the worst possible moment.",
 ("camp","The Singer’s Wagon","The wagon is packed for leaving, with one wheel off. The wheel is not broken.","She takes it off herself each night so that she cannot leave before morning. By morning she has always changed her mind.","Hide the wheel, or put it on."),
 ("shrine","The Song Stones","Stones are set out across the grass at uneven gaps, like notes on a page.","The rider’s comrades laid them out. It is the tune, with a longer rest in the right place. They have never blamed her, and do not know how to say so.","Walk it with the singer, at the proper speed.")),
"The Lark’s Acre":tell(
 "A builder drove in the pegs. He is newly married and has nowhere else to build. He has moved them three times to get around the nests.",
 "The acre was left uncut for his own grandmother, who could not sleep without the larks. The mowers have kept it up for her for thirty years after her death, and no one thought to tell him.",
 "Let him build. The birds will go, and there will be a cradle in the house.",
 "Find him another acre. Every farm here owes his grandmother something.",
 "Someone whose good fortune would need another’s loss.",
 ("camp","The Mowers’ Rest","Scythes hang from a rail under a sheet. A slate has the names of thirty summers’ mowers.","Each summer the newest of them is told the reason for the acre. This year’s newest is married to the man with the pegs. She has been wondering how to say it.","Give her a reason to do it today."),
 ("den","The Lowest Nest","One nest lies a finger’s length from a peg. A flat stone has been propped up to shade it from the sun.","The builder did that. He sat with it through a hailstorm, holding his hat over the eggs.","Mention it to the mowers.")),
# Crystal
"The Glass Cantor":tell(
 "A quarry singer could reach the note. She has worked out what it would do to the houses under the mountain.",
 "The family sealed itself in, so as not to break the towns with its singing. They sing the harmony to ask it to stop. The Cantor thinks that they are calling.",
 "Give it the note. The mountain opens, and so does every window for ten miles.",
 "Teach it to hear the words in the harmony, and stay with it afterward.",
 "Someone who has been shut out for their own good.",
 ("mine","The Thin Wall","At the end of an old gallery the rock is clear as ice and three hands thick. Shapes move behind it.","They can see out. One of them, very small, has been pressed against this spot for a hundred years, watching for a sibling that it never met.","Bring the Cantor here, silent."),
 ("camp","The Tuners’ Village","All of the windows are hung with blankets, and every cup is made of wood.","The villagers moved here on purpose. They come out in the evenings to listen, and sweep up afterward.","Ask them what they would give up to hear all of it.")),
"The Resonance Engine":tell(
 "The foreman is very deaf and very proud of the wire. His crew has been trying to tell him something for a week.",
 "The crew’s children sleep under the slope that is coming loose. The foreman has seen the cracks. He is waiting for somebody else to say that it must stop, so that it will not be he who failed.",
 "Cut the wire. It is under great strain, and it will not matter to it who is standing near.",
 "Write it down, sign it first and pass him the pen.",
 "Someone who wants to be forced to do the right thing.",
 ("camp","The Sleeping Shed","Cots stand in rows, with a jar of water on each windowsill. The rings in the water never quite settle.","The oldest child set out the jars. She moves the cots an inch each night, all twenty, toward the door.","Move them all at once."),
 ("trade","The Second Wire","A drum as tall as a house holds the new wire. The bill is nailed to it, stamped PAID.","It was paid for out of the crew’s injury fund. The treasurer nailed it up where people would see it, and then lost his nerve and hung a coat over it.","Take down the coat.")),
"Glass Orchard":tell(
 "The orchard keeper has one ripe pear and two buyers. One owns a drought-stricken valley, and the other a fleet.",
 "The storms are real weather that was taken from somewhere. The rain in the ripe pear is the rain that the valley did not have. The keeper’s grandfather sold it to himself.",
 "Break it over the valley. Thirty years of rain will fall in one afternoon.",
 "Crack it by a hair, as the old one was, and stay to see that it lasts.",
 "Someone who has done well out of an old wrong.",
 ("garden","The Green Patch","A circle of wet grass is no wider than a cart. A family of nine lives around its edge.","They move their tent a yard each day to follow the shade, and have never let the grass be walked on. They have been offered a great deal for it.","Ask how they made one pear last for thirty years."),
 ("ruin","The Smashed Tree","One tree is nothing but splinters. The ground for fifty yards has been swept clean by a wind.","A picker dropped a basket. He was found four miles away, unhurt, and has been terribly careful with cups ever since.","He would know how to carry it. Find him.")),
"The Splinter Twin":tell(
 "A fencer has been training against it. She has never won, since it knows what she is about to do. Today it lowered its sword first.",
 "The reflection is only a moment ahead, but it has seen something. It has started to stand between her and the path.",
 "Walk around it. You will know what it saw in about one moment.",
 "Stand quite still together until it raises its sword again.",
 "Someone who would do better to hesitate.",
 ("ruin","The Fallen Path","The way down from the shard has gone over the edge, quite recently. The dust is still settling.","She would have been on it when it fell. The reflection had no other way to say so.","Go back and bow to it."),
 ("camp","The Mirror Seller’s Rest","A peddler’s pack lies open, full of small mirrors, all of them turned face down.","He chipped a few from the back of the shard. In each one your reflection looks away a moment before you do. He cannot bring himself to sell them to anybody happy.","Buy the lot, and bury them.")),
"The Absent Choir":tell(
 "A quarryman whispers to the cliff on Sundays. The seats are empty, and he says that they were not always.",
 "The choir left when the quarry owner forbade singing at work. They thought that the quarryman, then sixteen, had told on them. He had. He was offered his father’s job back.",
 "Take the last seat, and hear him say so.",
 "Fetch the ones who are still alive, and let the cliff do the talking.",
 "Someone who informed on a friend and has never said it.",
 ("mine","The Humming Gallery","In an old working the pick marks go in groups of four, with a longer one on the first.","They went on singing with their tools. The owner never noticed. The boy who had told on them did, and that time he said nothing.","Show the marks to the others before they meet him."),
 ("camp","The Alto’s House","An old woman keeps a window open toward the cliff in all weathers, and grumbles about the draft.","She has heard every word for forty years. She is waiting for him to stop whispering.","Tell him to speak up.")),
"The Rainbow Kitchen":tell(
 "The cook has eleven eggs, twelve guests and four minutes of light.",
 "She does this once a year for the miners who dug her out. There are twelve of them. She was the thirteenth, and has never told them that she goes without.",
 "Split an egg in front of everybody.",
 "Whisper it to the oldest miner, and watch twelve men lose their appetites at once.",
 "Someone who looks after everybody and lets it be thought easy.",
 ("den","The Hen Ledge","A single hen sits on a ledge that no hen could have reached. She has a very superior view.","She was carried up by the youngest miner, who had counted the eggs last year and could not think how to bring it up.","Look under the hen."),
 ("mine","The Closed Shaft","A shaft has been filled to the top with stone, by hand. Twelve pairs of gloves are laid on it, worn through.","They dug for five days after they had been told to stop. The gloves are left here because none of them could close their hands to put them away.","Leave the gloves as they are, and tell the cook about them.")),
# Anywhere
"The Upside Well":tell(
 "The well keeper has lowered her bucket upward on a kite string. Something has tied a knot in it.",
 "It is one well with two ends. Somebody lives at the other, in a dry sky, and has been drinking what comes. Each of them thought that the well was broken.",
 "Mend it. The water stays here, and the string goes slack.",
 "Send up a cup, and a line about the weather.",
 "Someone who thinks that every loss is a theft.",
 ("camp","The Kite Maker’s Bench","Paper kites hang in a row, each with a small bucket for a tail.","The maker is afraid of heights and has never let one go beyond the roof. The well keeper borrowed the string without asking.","Bring back news of how high it went."),
 ("garden","The Rain Shadow","In one round patch it rains, lightly, out of a clear sky. Someone has put out seedlings.","It is the other keeper, tipping back what they cannot use. They have been aiming for the seedlings and are getting better at it.","Move a pot to the spot that they always miss.")),
"The Sleeper’s Cairn":tell(
 "A young man has not slept for four days, for fear of what will be drawn. He says that it is nothing.",
 "The drawings are done by the last person to dream here, who died in the night and is still curious. They have drawn the young man’s dream each time. It is a house, and they always leave the door open.",
 "Watch over him while he sleeps, and turn the drawing face down.",
 "Sleep first, and show him yours.",
 "Someone who is ashamed of what they want.",
 ("shrine","The Drawing Wall","Flat stones are propped up in rows, each with a sketch. Most are silly. A fish is teaching a class.","One dream turns up on stones from a hundred years apart: strangers, asleep here, all meeting at one long table.","Draw an empty chair at it."),
 ("camp","The Night Nurse’s Fire","A woman tends a small fire and hums. She will watch over anybody for a crust of bread.","She used to do it for a living and lost one. She knows the drawings by heart, and there is one that she looks for and has never found.","Dream of her patient, if you can. She will describe them.")),
"The Bone Nursery":tell(
 "A bone collector came with a sack. One of the parents has mistaken his bald head for an egg and is being very gentle.",
 "The skulls are from creatures that died alone. The drakes hatch whatever is left in them, which is mostly a sneeze or a yawn, and now and then a name.",
 "Pull him out. The nest will be upset, and he will go back to collecting.",
 "Leave him under the wing for the afternoon. He has not been fussed over since he was small.",
 "Someone who is gruff because nobody has been gentle.",
 ("den","The Worm Garden","A bed of rich black earth has been dug over in neat rows by something with claws.","The smallest drake gardens. It is not much good at flying and has been told that this is just as important. It has begun to believe it.","Ask to be shown around."),
 ("shrine","The Named Skulls","A row of skulls on a dry ledge is facing the sunrise. Each has a pebble in front of it.","These are the ones who remembered their names. The drakes cannot read, so the pebbles are all the same, and they are sorry about it.","Write the names. A parent will sneeze them for you.")),
"The Molt":tell(
 "The small creature inside answers the door in a deep voice that it has clearly practiced.",
 "The monster is alive and comes past at each new moon. It knows about the lodger. It sheds on purpose now, nearby, and in larger sizes.",
 "Tell the small creature that it can use its own voice.",
 "Ask the monster in. It will not fit, and it has been hoping.",
 "Someone who hides inside a bigger person’s reputation.",
 ("trade","The Sailcloth Peddler","A peddler sells patches to a customer whom she has seen only as a claw through a slit.","She knows precisely how big it is. She charges it by the size of its voice, and gives the difference back in buttons.","Keep a straight face."),
 ("cave","The Growing Room","Six old skins hang in a row in a dry cleft, from the size of a dog to the size of a barn.","The smallest has been patched too, from the inside, a very long time ago. The monster was a lodger once.","Bring the small creature to see it.")),
"The Blue Kettle":tell(
 "A traveler has stopped here on the way to a sister she has not seen for years. She has been on the way for three days.",
 "The kettle was their mother’s. She hung it where the road divides, so that both girls would hear the same whistle whichever way they went.",
 "Wait for an east wind with her. It is due tomorrow, and it was due yesterday.",
 "Take the kettle down, and carry it to the sister’s door.",
 "Someone who waits for a sign so as not to choose.",
 ("ruin","The House at the Fork","Two front doors open on the two roads, with one hearth between them.","The sisters were to have half each. The wall down the middle was built in an afternoon, and stops a foot short of the hearth.","Sit on the hearth, where you can hear both sides."),
 ("camp","The Other Traveler","A woman is camped just out of sight on the other road. She has a teapot and no way to boil water.","It is the sister. She has been on her way for four days.","Go and borrow the teapot.")),
"Foxglove Hollow":tell(
 "A gambler has not played since he lost his hearts, as he puts it. The foxes have the rest of the pack.",
 "He threw the cards away on the night his partner left. He kept one suit back, and has it in his breast pocket. It is worn to felt.",
 "Give the foxes the last suit. There is a gap in the lining, and winter is coming.",
 "Deal him one hand with what there is, for no stakes.",
 "Someone who jokes about the thing that hurt.",
 ("den","The Cub Outside","One cub sleeps apart from the others on a playing card of its own. It is the joker.","It is not from the same litter. The vixen brought it in during a storm, and the others have been teaching it to pounce, badly.","Leave a second joker."),
 ("trade","The Card Table","A folding table stands under a tree with two chairs, and one is pushed back.","The partner comes here too, on other days. He has been leaving the chair as it was.","Move it by an inch.")),
"The Paper Nest":tell(
 "A widow reads what she can from a safe distance. She burned the diary, and thought that she had burned all of it.",
 "It was her husband’s. She was afraid of one page. The wasps kept that page. It says that he knew, and had not minded.",
 "Smoke out the nest and take it apart. The wasps will die, and the page may tear.",
 "Wait for the first frost, when the nest is empty, and come back together.",
 "Someone who destroyed the answer because they feared it.",
 ("ruin","The Bonfire Ring","A black circle in the grass has a few brass corners in it, and a clasp.","The wind took half of the pages that night. Neighbors found them in their hedges. They have all been wondering whether to say something.","Go from door to door with a basket."),
 ("camp","The Beekeeper’s Veil","A hat with a veil has been left on a branch, with a pair of thick gloves and a pencil.","A neighbor has been climbing up to copy the sentences. He would like her to have them, and does not want to seem to be prying.","Introduce them, with the gloves as an excuse.")),
"The Old Kiln":tell(
 "A potter wants to dig out the bowls and fire them. He says that it is for the museum.",
 "The children lived. They were sent away the same day, when the kiln collapsed and the school was closed. The potter taught them. He has never tried to find out where they went, because he had promised that the bowls would be ready.",
 "Fire them. Some will crack, and then he will know exactly how many.",
 "Leave them unglazed and find one thumb that fits.",
 "Someone who stopped at the first broken promise.",
 ("ruin","The Schoolroom","Pegs line the wall at the height of a child’s shoulder. Under each is a picture where a name should be.","The pictures match the marks on the bases of the bowls. There is a duck, a boot, a sun and what may be a potato.","Ask in the market for somebody who was once a potato."),
 ("garden","The Clay Bank","The bank is cut in clean steps. Somebody has been taking a little fresh clay each month.","One of the children lives a mile away and makes pots. She learned from the best teacher that she ever had, and thinks that he is dead.","Buy a pot, and take it to the old teacher.")),
"The Unfinished Statue":tell(
 "A sculptor oils the tools every month and does not pick them up. The town has asked twice for its hero.",
 "She knew him. He was brave once, on the day they all saw, and unkind on most of the others. She can carve the boots because they are true.",
 "Carve the hero. It is what they paid for, and his daughter will have to walk past it.",
 "Leave the boots, and carve the rest of the day around them.",
 "Someone who knows the truth about a person whom everybody admires.",
 ("camp","The Daughter’s Bench","A woman eats her lunch in sight of the plinth every day. She has never asked when it will be done.","She likes the boots. They are the part that she remembers him taking off when he came home in a good mood.","Tell the sculptor what she said."),
 ("ruin","The Spoiled Blocks","In a gully lie nine blocks of good stone, each with the start of a face.","There are nine different expressions, and she threw all of them away. The sixth looks sorry.","Bring up the sixth, or ask the daughter to look.")),
"The Toll of One Song":tell(
 "A man who cannot sing has been standing at the rope for an hour. He could step over it. He has explained this to himself several times.",
 "A deaf woman put it up. She sits beyond the bend with her hand on the other end of the rope, and feels each song come down it.",
 "Step over it, as nearly everyone does.",
 "Hold the rope while you sing.",
 "Someone who thinks that only good singing counts.",
 ("camp","The Other End","The rope runs on through three iron rings to a chair in the sun. The arm of the chair is worn smooth.","She keeps a list. Beside each day there is a word: shy, drunk, wedding, child, child, sorry.","Ask her what yours was."),
 ("trade","The Bell Repairer","A man has stopped to mend the bell. It is taking him a very long time.","He is a singing teacher who lost his voice, and he has been ringing her a tune each evening. She has written him down as patient.","Tell him that there is a list.")),
"The Hermit’s Ladder":tell(
 "The hermit rents out the ladder and has never been up. A clerk has paid for the next hour and would like to know what she is supposed to see.",
 "There is nothing up there but the view. The hermit was a famous guide and lost his sight. He rents the ladder so that people will come down and tell him about it.",
 "Tell him the truth: it is hazy, and you could not see much.",
 "Go up again, and look properly.",
 "Someone who passes through places without seeing them.",
 ("watch","The Second Rung Club","Several small children are not allowed above the second rung. They have written a report on what can be seen from there.","It is mostly ants. The hermit says that it is the best account he has had in years, and has had it read to him four times.","Contribute a paragraph."),
 ("camp","The Hermit’s Shelf","A shelf in his hut holds one pebble for each description, sorted by some system of his own.","They are sorted by how the person’s voice changed. The three on the end were in tears. He did not ask why.","Choose where yours should go.")),
"The Two Graves":tell(
 "A flower seller puts the flowers on the left one. She has been asked not to, by a man who has never brought any for the right.",
 "The name was shared by two people who never met. One was good and one was not, and the mason lost the note that said which was which. The flower seller chose. So did he.",
 "Look for the mason’s note. It is in his old apron, and one of them will have been wrong for years.",
 "Split the flowers.",
 "Someone who needs to know whom to forgive before they begin.",
 ("trade","The Mason’s Yard","Unclaimed headstones lean against a wall, with spelling mistakes. An apron hangs behind the door.","The mason’s daughter found the note long ago. She read it, thought about it and sewed the pocket shut.","Ask her why, and leave the pocket alone."),
 ("garden","The Flower Bed","The flower seller’s flowers come from this plot. One row is always cut, and one is left to go to seed.","The man who objects does the weeding, on days when she is at market. The row that he leaves is for the right-hand grave. He has never found the nerve.","Cut a stem from it and put it in his hand.")),
}


def body(name):
    """The parts of a discovery's story that are stored with the place."""
    tale=TALES.get(name)
    return {k:tale[k] for k in FIELDS} if tale else {}


def surround(doc,wild,others,settings):
    """Put two smaller places near every discovery, on land and clear of their neighbors."""
    args=settings["seed"],settings["form"],settings["sea"]
    z=terrain.grid(*args)[1]
    used=[(p["x"],p["y"]) for p in wild+others]
    rows={r["record_id"]:r for r in doc["record_snapshot"]}
    out=[]
    for p in wild:
        tale=TALES.get(rows[p["id"]]["label"])
        for k,nook in enumerate(tale["nooks"] if tale else ()):
            best=None
            for ring in (22,28,34,40):
                for step in range(16):
                    turn=pi*(step/8+k)
                    x,y=round(p["x"]+ring*cos(turn)),round(p["y"]+ring*sin(turn))
                    if not (14<x<846 and 14<y<540):
                        continue
                    h=z[round(x/4)+terrain.W*round(y/554*(terrain.H-1))]
                    gap=min(hypot(x-a,y-b) for a,b in used)
                    score=min(gap,19)-ring/20-(60 if h<=0 else 0)
                    if best is None or score>best[0]:
                        best=score,x,y,h
            _,x,y,h=best
            used.append((x,y))
            key=p["id"].replace("wild","nook")+f".{k}"
            record(doc,key,"type.location",nook["name"],"home",{f:nook[f] for f in ("story","truth","choice")},{"origin":"connections-v1"})
            link(doc,key,"scope_anchor",p["id"])
            out.append(dict(id=key,parent=p["id"],kind=nook["kind"],x=x,y=y,elevation=h,nook=True))
    return out


def parts(p,rows):
    """What a visitor sees at once, then what is kept back until asked for."""
    content=payload(rows[p["id"]])
    if p.get("nook"):
        end=nook_ends.ENDS.get(rows[p["id"]]["label"])
        if end:
            return [],[("behind it",end[0]),("one way it could go",f"{end[1]}. {end[2]}"),("another way",f"{end[3]}. {end[4]}")]
        return [],[("behind it",content["truth"]),("a choice",content["choice"])]
    if "ask" not in content:
        return [],[]
    kept=[("a closer look",content["detail"])] if content.get("detail") else []
    return [("who is here",content["ask"])],kept+[("behind it",content["truth"]),("one way it could go",content["either"]),
            ("another way",content["other"]),("who it would test",content["grows"])]
