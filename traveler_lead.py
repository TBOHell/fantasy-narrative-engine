"""A story of the traveler's own: what comes to them because of their errand, and who still knows them from before."""

# (key, choice, what it means)
ROLES=[
    ("lead","Your own","You set out for a reason of your own. Trouble comes to you about it, and people know who you used to be."),
    ("help","Other people’s","You have an errand, but what you find along the way matters more. You choose whose trouble to take on."),
]

# Two scenes before each stage of the errand, in order. Walking away from one is paid for later.
PRESS={
    "letter":[
        dict(
            title="The Salvage List",
            scene="A woman with plaster in her cuffs catches up to you on the road out of {home}. She helped pull down the post house wall. The man selling the salvage has put the envelope on his list, between a bench and six hooks. He wants the thing or its price. She wants you to cross it off in your own hand before he takes the difference out of her pay.",
            choices=[
                ("Sign for the envelope yourself",
                 "The woman folds the list so your name is on the outside. She can collect her pay now. The price of the envelope is still blank. When you ask who fills that in, she points back up the road.",
                 "signed"),
                ("Pay for the envelope in coin",
                 "She counts out the price of two suppers and strikes the envelope off the list. She writes “sold” beside it. You ask her to put “taken for delivery” instead, but she says he only understands the one word.",
                 "bought"),
            ],
            ignored="A carter tells you the woman has lost part of her pay. She tells the crews what you took, and a lift you count on from one of them goes to somebody else.",
            later=dict(
                signed="A copy of the list catches up with you, and there is a figure beside your name now.",
                bought="A man who hears you bought old post offers you a bundle of it and looks hurt when you refuse.")),
        dict(
            title="The Outside Only",
            scene="At a stopping place before {mid}, a peddler holds up a sheet with a drawing of a wall coming down. There is a space under it for the letter. The peddler has heard you have the original and wants to copy the outside. People will pay for a true likeness, she says. She already has three orders and is willing to put your fare to {mid} on the table.",
            choices=[
                ("Let her copy only the date",
                 "She gets the old date down and makes you hold the envelope flat while she checks it. The fare goes back in her purse. She can sell the sheet with a date, she says, but she will have to make up the picture.",
                 "dated"),
                ("Buy her three orders back",
                 "The three pennies stay where they are. She says you have to pay for the drawing too, so you do. She gives you the sheet and a list of the buyers, who are still expecting something for their pennies.",
                 "sheet"),
            ],
            ignored="A few stops on you hear that the sheet shows a broken seal. A driver asks what was inside and, when you say you do not know, takes you for a liar.",
            later=dict(
                dated="You see the old date in a shop window under a drawing of an envelope twice the size of yours.",
                sheet="One of the buyers finds you with her penny in hand and asks when you mean to print the rest.")),
        dict(
            title="A Blank Receipt",
            scene="On the road from {mid}, a carrier asks whether yours is the envelope from behind the bench. There is a space for it in his bag and a line for it in his book. He is taking the bag to {far}. If you will sign it over, he says, you can stop carrying it. The receipt he offers you has a line for your name and none for the person it is meant for.",
            choices=[
                ("Pay him to carry you too",
                 "He shifts a sack and finds you room beside the bag. The envelope stays in your coat. The ride costs what you set aside for a bed at {far}, and he rings his bell at every stop, which gives people time to ask what you are carrying.",
                 "fare"),
                ("Ask him to record your refusal",
                 "He writes “would not entrust” and makes you put your hand to it. He lets you keep the sheet beneath as a copy. You go on foot with the envelope and a piece of paper that makes you sound like the reason it is late.",
                 "refused"),
            ],
            ignored="You hear from someone coming back along the road that the carrier calls at {far} for a letter he never had. A bed there goes to a traveler who arrives while you are still walking.",
            later=dict(
                fare="You find a strand of sack twine caught in your cuff when you reach for the money for a bed.",
                refused="Another carrier reads the copy over your shoulder and charges you in advance for a parcel of your own.")),
        dict(
            title="Before the Crier",
            scene="Outside {far}, a crier stops you with a little bell wrapped in cloth. Word of the old envelope has come ahead of you. Someone is offering a penny to hear it called for in the square. The crier wants you to give the name from the front so he can get it right. He can also tell you which door to try quietly, if you can make the quiet worth his while.",
            choices=[
                ("Pay him to leave it out",
                 "He takes your coin and reads his other notices to you to show where the letter would have gone. There is a long gap between a lost spoon and a room to let. Then he holds out his hand again for the directions.",
                 "quiet"),
                ("Ask him to call for you instead",
                 "He practices calling for the bearer of a letter eleven years late. He has a good voice. You hear it from the next turning and find two people coming toward you already. One says you ought to have come sooner.",
                 "called"),
            ],
            ignored="A few days later a seller repeats the crier’s account of the late letter. The name he uses is yours. You spend the price of a meal moving your things to a room where nobody asks.",
            later=dict(
                quiet="When the little bell sounds again, you find yourself counting the notices until he gets to the room.",
                called="Someone asks you to carry a note and then thinks better of it before you can put out your hand.")),
        dict(
            title="The Second Witness",
            scene="After you put the letter into {other}’s hands, a neighbor comes looking for you with a stool under one arm. She hears there is to be a meeting at {small}. She wants to go as your second witness. She says it is a poor thing to let a stranger be the only one who can say what happened. She has already told the people next door to expect an account.",
            choices=[
                ("Tell her to ask {other} herself",
                 "She puts the stool down and goes straight to the door. You hear the knock from where you stand. When she comes back for the stool, she says she hopes you are proud of making a neighbor ask leave.",
                 "knock"),
                ("Offer to hear her grievance here",
                 "She sits. There is a parcel she once took in for {other} and a broken cup she still has in pieces. By the time she gets to the cup, the walking shoes you put out to be patched are back in your hands with the soles loose.",
                 "stool"),
            ],
            ignored="You hear she has been telling people you asked her to come along. A man offers you company to {small} and says there is no point being particular now that you have asked the neighbors.",
            later=dict(
                knock="The neighbor sets her stool inside the door when she sees you pass and carries on talking from there.",
                stool="You feel a pebble through the loose sole and remember how carefully she sets out the pieces of the cup.")),
        dict(
            title="What You Can Sign",
            scene="A man from {far} waits at the turn for {small}. He has a folded statement for you to sign. It says that you brought an old letter into a good house and will bear whatever comes of it. He has known {other} a long time. He asks you to give him one thing he can take home that does not depend on what anybody decides at the meeting.",
            choices=[
                ("Write down only what you did",
                 "He watches you write that you brought the letter to the person named on it. He takes the page because it is all you give him. At the bottom he writes your lodging beside your name, so anyone who wants more can find you.",
                 "account"),
                ("Take the unsigned statement with you",
                 "He lets it go when you tell him you will carry his actual words. You fold the page and put it where the envelope used to be. He asks you to say who wrote it. He gives you his name and waits while you say it back.",
                 "carried"),
            ],
            ignored="You hear later that he reads the statement aloud with the place for your name empty. A woman who has been keeping your pack under her bench now asks you to take it away.",
            later=dict(
                account="A copy of your single line comes to your door with somebody else’s question written beneath it.",
                carried="The fold in his statement begins to wear through at the spot you used to check for the envelope.")),
    ],
    "sister":[
        dict(
            title="The Held Post",
            scene="The woman who sorts the post at {home} finds you on the road. She has been holding a space for your sister’s letters because they come so regularly. The box is needed for somebody who pays. She wants an address to send anything that comes while you are gone, or enough money to keep the space. She brings the two little slips she puts out when she expects a letter. Both are blank.",
            choices=[
                ("Pay to keep the space",
                 "The woman puts the slips back in her purse and counts out what you owe for the next stretch. You have enough, if you walk to {mid}. She asks how long to hold a letter once it comes. You tell her as long as she can.",
                 "held"),
                ("Give her your direction to {mid}",
                 "She writes down {mid} and asks for the door. You have no door to give her. She puts the name of the settlement in larger letters and says she will ask whoever carries it to look for you. You hear how little that is as you thank her.",
                 "forwarded"),
            ],
            ignored="A traveler from {home} tells you the box has gone to a man with a great many bills. You have to pay for a note back just to ask where the sorter puts a letter now.",
            later=dict(
                held="The easiest seat on a cart goes past you at the price of a little square of empty wood.",
                forwarded="An innkeeper near {mid} asks whether you are the person who expects letters without knowing where you sleep.")),
        dict(
            title="In Her Own Hand",
            scene="A woman who takes bundles into {mid} hears you ask for your sister. She can put a sheet in every bundle if you lend her the last letter as a sample of the hand. People remember hooks and loops, she says. You unfold it far enough to see the line about staying where you are. She has her sacks open and is waiting for something to put in them.",
            choices=[
                ("Copy a line for her yourself",
                 "The woman watches you make the letters and tells you where your hand differs from your sister’s. You take another sheet and do it again. By the time she has something she will use, her sacks are tied and you lose your place on the cart.",
                 "copied"),
                ("Pay her to ask without paper",
                 "She takes payment for each door she is to ask at and makes you listen while she practices. At the third try she still says your sister is missing. You get her to say you are looking for her. She asks whether there is a difference.",
                 "spoken"),
            ],
            ignored="You hear several days later that the bundle woman has asked anyway, using the coat you describe. A shopkeeper has put aside a coat your sister could have worn as a girl, and charges you for holding it.",
            later=dict(
                copied="A bundle comes open in front of you and there is your best effort at your sister’s handwriting among the string.",
                spoken="A person who hears you are looking for your sister asks what they get for telling her where to find you.")),
        dict(
            title="A Place Going Spare",
            scene="A driver stops you beyond {mid} and asks if you are the one {who} was speaking with. There is room on the cart to {far}, next to a sack that can stand upright if you hold it. The driver wants a favor before you climb up. People have begun asking why there is so much coming and going, and the driver wants a plain answer to give at the stops.",
            choices=[
                ("Let the driver say you’re family",
                 "You get the place and keep the sack upright with your knees. At the first stop the driver says you are family. At the second you are family come to fetch somebody home. You correct that part, which gives everyone something to ask about.",
                 "family"),
                ("Turn down the place and walk",
                 "The driver puts the sack where you would sit and uses your place to take on another bundle. You can keep your business to yourself on foot. The cart stops twice within sight, and each time somebody turns to look back at you.",
                 "foot"),
            ],
            ignored="You hear the driver tells people you cannot say what takes you to {far}. At a stop where the cart beats you, the keeper asks for a deposit before bringing you a bowl.",
            later=dict(
                family="Someone in {far} asks if you have room for your sister at home and you hear the driver’s words in it.",
                foot="You find the sack’s seam stamped in the dust where the driver sets it down to take on the other bundle.")),
        dict(
            title="The Spare Bed",
            scene="On the approach to {far}, a woman carrying blankets asks whether you are looking for your sister. She lets beds by the week. She has heard you may need two and has turned somebody away on the strength of it. She wants a deposit now. You have yet to speak to anybody in {far} who can tell you what your sister wants, even if you find her.",
            choices=[
                ("Put money down for both beds",
                 "The woman gives you a slip for two and makes you repeat which house is hers. The deposit takes most of your loose money. She asks what she should say if your sister arrives first. All you can give her is what your sister calls you.",
                 "reserved"),
                ("Pay the woman for one bed",
                 "She puts one blanket back in her bundle and calls to the person she turned away. By the time you reach her door the second bed is taken. There is room enough for you and a peg beside yours that already has a coat on it.",
                 "single"),
            ],
            ignored="A few days later you hear the woman has let both beds. One of the guests repeats a story about somebody’s sister making a fool of the people who wait for her. You know who supplies the story.",
            later=dict(
                reserved="The woman sets a second basin beside yours and asks how much longer she should keep the water clean.",
                single="You shift your own coat over on its peg each time the other guest comes in to hang theirs.")),
        dict(
            title="The Next Turning",
            scene="Once you know to go to {small}, a young carter comes looking for you. You ask how he knows which turning you are taking. He points to the woman who sells bread. She hears directions all day and has started selling them along with the bread. The carter wants you to ride with him and tell the people at the next stop that he is taking you there on your own business.",
            choices=[
                ("Ride along and answer for yourself",
                 "He makes room beside him and drives up to the next stop with you in full view. You say that the business is yours. He gets through without anybody asking what he carries. You hear someone ask your name as the cart pulls away.",
                 "ridden"),
                ("Buy his bread and walk alone",
                 "The carter takes the sale and lets you lift the bread out yourself. You wait for his wheels to go on before taking the turning. The loaf costs what he says the ride would have cost, and you have to carry it in both hands.",
                 "loaf"),
            ],
            ignored="You hear he still offers a ride to anyone looking for the traveler headed to {small}. A woman you trust hears it too and sends word that she has stopped keeping your things at her stall.",
            later=dict(
                ridden="Someone who sees you on the cart asks the carter for news of you while you stand close enough to hear.",
                loaf="A round of flour on the front of your coat gives away what you carry even after the bread is gone.")),
        dict(
            title="Room on the Cart",
            scene="A woman from {far} comes up behind you on the road to {small}. She has heard you are going to see your sister and is taking her cart back the other way. She offers to wait at the turning and bring both of you back. She needs to know whether to give up a paying load to make room. You have two letters in your mind that never came and no answer you can give for your sister.",
            choices=[
                ("Pay her to wait at the turning",
                 "She unloads two sacks and tells the owner to find other wheels. You give her money for the space and ask her to leave it empty unless somebody comes to claim it. She asks for a name to listen for. You give her yours.",
                 "waiting"),
                ("Tell her to take the load",
                 "She calls the owner over and helps him snug the sacks against the side of the cart. By the time you go on, the space is full and she is counting her fee. She tells you where to find her if you have to ask again.",
                 "loaded"),
            ],
            ignored="You hear a few days later that she waited until she lost the load, and then left. The next time you ask for a ride, she charges you for the seat that stands empty too.",
            later=dict(
                waiting="You pass the turning again and see the marks of the wheels where a place was kept for you.",
                loaded="You see the woman unload the last sack and catch yourself looking for somebody in the space behind it.")),
    ],
    "boots":[
        dict(
            title="The Worn Heel",
            scene="A pack mender at the roadside asks you to set your bundle down. One of your friend’s boots has worn through the cloth, right where the heel slopes away. You know that slope. You used to hear it on stairs and know who was coming. The mender puts a thumb through the hole. A little farther and the boot can come out the same way.",
            choices=[
                ("Pay for a leather patch",
                 "The patch goes on smooth side in, so the heel won’t catch. The mender tugs it twice and hands it back. You count what’s left of your money and put the cheese you mean to buy out of your mind.",
                 "patch"),
                ("Cut a strip from your coat",
                 "The mender takes the strip and rolls it tightly around both heels. They stay put when you shoulder the pack. The cut edge of your coat catches against your wrist, and you have to turn the cuff up to keep it from fraying.",
                 "cuff"),
            ],
            ignored="Some days later a carter brings you the boot they found in the road. They keep it till you pay for their trouble. It costs more than the patch.",
            later=dict(
                patch="You reach for cheese at a stall and close your hand on the smooth patch instead.",
                cuff="When you put both elbows on a table, you see how much more of one wrist shows.")),
        dict(
            title="A Tune Owed",
            scene="A woman with a tray of cups comes after you from the bench where you stopped to eat. She saw the tin whistle when you opened your pack. Your friend used to blow it through the wall when she knocked for the price of a bed. She asks you to play what they played. She never could make out the end.",
            choices=[
                ("Play the bit you remember",
                 "The second note comes out sharp. She sets down the tray and hums right over it. She knows more of the tune than you do, it turns out. When she asks for it again, there are three people standing quite close to your pack.",
                 "tune"),
                ("Tell her how your friend died",
                 "She puts the tray down on the bench between you. You get as far as the hand on your sleeve before you have to start a sentence over. She holds still while you do it. When she picks up the tray, she leaves your cup where it is.",
                 "sleeve"),
            ],
            ignored="Some days later you hear that she tells people your friend goes about with a better whistle now. A traveler asks if you know where to find them.",
            later=dict(
                tune="You catch yourself putting your thumb where hers taps the tray when you reach the missing notes.",
                sleeve="She wraps a cup for you to take along and asks whether there is anybody to meet you.")),
        dict(
            title="The Whistle Debt",
            scene="After {mid}, a carter with one glove catches up with you and asks for the whistle. Your friend once promised it for a lift, the carter says, and got out while the cart was still moving. The carter can show you the place. It is back the way you came. A hand goes out and stays there.",
            choices=[
                ("Pay for your friend’s ride",
                 "The hand closes on the fare. The carter bites one coin and gives it back when it proves good. The whistle stays in your pack. You try to remember whether your friend ever mentioned the ride, now that it costs you something.",
                 "fare"),
                ("Offer to walk back with them",
                 "The carter looks at the load and swears. There is no taking it back up that grade. They tell you what your friend called out as they jumped, and you have to put a hand over your mouth. The carter sees the laugh and drives off angry.",
                 "grade"),
            ],
            ignored="Some days later you hear the carter tells people to get their fare from you first. You count it out beside the next cart while the other riders climb in.",
            later=dict(
                fare="The coin the carter bit has a bent rim that catches every time you reach into your purse.",
                grade="The next driver who offers you a lift asks you twice to wait until the wheels stop.")),
        dict(
            title="A Line Kept",
            scene="A keeper of beds on the road to {far} sends someone out to fetch you. Word reaches her that you carry a dead traveler’s things. She keeps a book for people who come looking after the roads go quiet. She wants one line in your hand. The next empty line is under the name of someone who still owes her for a blanket.",
            choices=[
                ("Put your friend in the book",
                 "The keeper turns the ink toward you and waits while you write. The space for the place of death is wide. The space for who was there is very narrow. She reaches for the book before you finish, then takes her hand away.",
                 "entry"),
                ("Leave directions to find you",
                 "A slip goes between the pages with your name and the road you’re taking. The keeper says she’ll send anyone who asks after you. You have to say your friend’s name aloud so she knows which questions are yours to answer.",
                 "slip"),
            ],
            ignored="Some days later you hear the keeper has put down a line from what she hears on the road. You find out she has the wrong name when somebody offers condolences.",
            later=dict(
                entry="A traveler who reads the book stops beside you and asks whether there is room on your bench.",
                slip="A runner finds you with a question already written down, and waits while you decide where to begin.")),
        dict(
            title="The Last Fold",
            scene="{other} comes to find you before you go to {small}. They have one of your friend’s letters open to the bottom, with the rest folded under. Your friend asks there whether an old cut across their thumb still shows. {other} puts a finger on the line. They want to know whether you remember the hand well enough to tell.",
            choices=[
                ("Show where the scar sits",
                 "Their finger comes off the page. You turn your own hand over and trace from the knuckle into the soft part. You remember that hand on your sleeve with such force that you have to loosen your fingers one at a time.",
                 "palm"),
                ("Ask them to read the line aloud",
                 "It takes two tries before you hear your friend in it. You ask for it once more, and {other} reads the words straight through. When they ask their question again, you say you never look closely enough. They fold the letter along its old crease.",
                 "crease"),
            ],
            ignored="Some days later you hear they have started asking people who remember the hand at seventeen. Someone shows you the wrong thumb with great confidence, and you let them finish.",
            later=dict(
                palm="When {other} hands you a cup, they take it by the rim and leave the handle clear.",
                crease="You ask {other} how the letter begins, and they smooth the whole sheet out with both hands.")),
        dict(
            title="A Place Outside",
            scene="On the way to {small}, a man with a stiff knee stops you. He says he and your friend once went a year without speaking over the loan of a coat. He can make the walk, but he cannot stand long. He asks you to give up your seat if there is one. If there is none, he wants you to come out and tell him afterward.",
            choices=[
                ("Give him first claim on your seat",
                 "He takes your arm and tries a few steps beside you. He is heavier on it than he looks. He says he can speak for himself if someone wants to know why he comes. You agree, and he takes his hand off your arm.",
                 "seat"),
                ("Promise to come out afterward",
                 "He sits down on the low wall and gives his knee a rub. Then he tells you what he wants to hear, which is whether anybody says his name. You say you will listen for it. He brushes grit from the place beside him.",
                 "wall"),
            ],
            ignored="Some days later you hear he turned back before the last bend. He told someone he only wanted to return the coat. You never get to ask which of them borrowed it.",
            later=dict(
                seat="When somebody offers you a chair, he looks at you first and keeps both hands on his knees.",
                wall="You catch yourself saving a detail for him and wondering whether it will have to do in place of his name.")),
    ],
    "house":[
        dict(
            title="A Copy Wanted",
            scene="A runner with ink on one cuff asks after you by the name on the sealed paper. Someone is paying for a copy of the list that comes with the house. The runner holds out a clean sheet and says there is enough money for both of you. You ask who pays. The runner looks down at the sheet as if the name might be there.",
            choices=[
                ("Copy only the ban’s wording",
                 "The runner folds the sheet around a line with nobody named in it. You get half the promised money. The runner reads the line once more and says it will do to show there really is a list. Until now that seems to be in doubt.",
                 "wording"),
                ("Pay the runner to leave it blank",
                 "The clean sheet goes back under the runner’s coat. Your coins go with it. The runner says the person who asks can afford to ask again, and gives you back one coin because you are the first to pay for nothing in writing.",
                 "blank"),
            ],
            ignored="Some days later you hear a list is going round anyway. A person who gives you directions sees you take out the real one and asks you to step outside.",
            later=dict(
                wording="Someone repeats the ban to you word for word and asks how much you charge to strike a name.",
                blank="The runner nods to you from across a room and puts both hands flat on the table.")),
        dict(
            title="Money for the Key",
            scene="At a stopping place before {mid}, a buyer finds you by asking who has a key and has never seen the lock. There is a purse on the table. The buyer wants first offer on the house, in writing, and wants it before you talk to whoever draws up the paper. You can count the coins without taking your hands out of your lap.",
            choices=[
                ("Give the buyer one chance to bid",
                 "The buyer writes down an offer and leaves it folded with you. You agree to hear them before you hear any other buyer. They pay enough for your next bed. You feel the fold under your thumb each time you reach for the key.",
                 "bid"),
                ("Buy back the buyer’s reserved seat",
                 "The buyer takes your fare and the price of holding the seat. The driver moves your pack up beside the wheel and asks whether you want to sit facing forward. The purse on the table closes. You can still speak to the writer at {mid} before the buyer gets there.",
                 "seat"),
            ],
            ignored="Some days later you hear the buyer took the last seat and paid for the empty space beside it. You walk far enough to wear through a sock.",
            later=dict(
                bid="Someone asks what you think the house is worth, and you have to stop yourself quoting the offer.",
                seat="When you count out the price of a bed, you remember how much the buyer made on one empty seat.")),
        dict(
            title="Relation to the Dead",
            scene="On the road from {mid}, a person who collects notices for the door at {far} asks you to read one before they carry it on. It says a cousin is coming for the house. Under that is your name, spelled right. There is room to cross out one word. The notice carrier asks what to put in its place.",
            choices=[
                ("Cross out cousin and write stranger",
                 "The carrier puts the notice on a barrel so you can make the letters clear. They ask who should take questions about it. You agree to have them sent to you. You can already hear the first one, and you still don’t know how to answer it in a line.",
                 "stranger"),
                ("Leave cousin on the notice",
                 "The carrier folds the notice and ties it against the rest. You get a receipt which calls you cousin too. The carrier asks how to say your name aloud, so they can get it right when they put the notice up.",
                 "cousin"),
            ],
            ignored="Some days later you hear the notice went up with a blank where your relation ought to be. A person who comes to ask for proof brings a chair to wait in.",
            later=dict(
                stranger="Someone brings you the notice with your own word underlined and asks you to say it aloud.",
                cousin="You hear your name said properly by someone who asks how often you used to visit.")),
        dict(
            title="The Loose Spout",
            scene="A sheet metal worker overtakes you on the way to {far}. The house you were left has a loose spout, they say. They used to put it back for the person who lived there. Now someone has offered to buy the metal off them once it falls. They spread their tools on a wall and ask who is paying to keep it up.",
            choices=[
                ("Pay to fasten the spout outside",
                 "The worker stacks the tools in order of size and puts the smallest ones on top. They give you a bill with a space for further work. It costs enough that you ask how much water can really come down one wall. The worker shows you with both hands.",
                 "spout"),
                ("Ask them to set it aside",
                 "They agree to take it down and leave it where you can find it. You owe the lifting and the putting back, if you ever do put it back. The worker asks you to choose a side of the house to leave it on. You have never seen either side.",
                 "metal"),
            ],
            ignored="Some days later a peddler tells you there is good used metal for sale off the house with your name on it. They ask you what else you mean to strip.",
            later=dict(
                spout="The worker brings you the bent old hook, and you see how many times somebody straightened it before you.",
                metal="You recognize the spout from the bill because its length is the one thing you know about it.")),
        dict(
            title="The Water Tally",
            scene="A bucket carrier finds you after you speak with {other}. They have a tally from the summer the garden was kept alive. Each stroke is a load from the well. They say {other} paid for most of it and the rest was to come from the house. They want you to put that much in writing before somebody rubs the tally clean.",
            choices=[
                ("Pay the balance on the tally",
                 "The carrier counts the coins against the strokes and rubs out every one. You ask which ones are yours. The carrier looks at the board, already clean, and says the water goes in the same place. You leave with a receipt for the whole summer.",
                 "water"),
                ("Copy the tally for a later reckoning",
                 "The carrier watches you copy the last stroke and makes you put your name below it. You get to keep your money for now. They carry the board off under an arm, saying they will find {other} and ask what each of you thinks the other owes.",
                 "tally"),
            ],
            ignored="Some days later you hear the carrier takes the tally round to be read aloud. The next person you ask to bring anything to the house wants payment before lifting it.",
            later=dict(
                water="The carrier holds up an empty bucket when you pass and asks where the next load should go.",
                tally="Your copy grows soft in the pocket with the key, and you go over the strokes before they wear away.")),
        dict(
            title="Who Stands Guard",
            scene="A neighbor comes to the door with a stool and asks to see the eleven names. They have heard that you have a list and think somebody ought to sit outside when you go away. They have already turned one person back on a guess. They ask you to say whether they get that one right. You still have the key in your hand.",
            choices=[
                ("Ask them to turn everyone away",
                 "The stool goes beside the door, close enough for a visitor to read the wear on its seat. The neighbor asks what to say if a friend of yours comes. You tell them everyone means everyone, and hear how much easier that is to say standing up.",
                 "stool"),
                ("Carry the stool back with them",
                 "The neighbor lets you take the heavier end. On the way back they tell you who they turned away. The name is one you know from the list. You have to decide what to say about the mistake, with the neighbor still holding the other end.",
                 "carry"),
            ],
            ignored="Some days later you hear the neighbor named eleven people from memory and got at least one wrong. The person who brings you the story asks what they ever did to you.",
            later=dict(
                stool="You come to the door and the neighbor puts up a hand before they see who you are.",
                carry="The neighbor sits on the stool at their own door and tells you who comes by in your absence.")),
    ],
    "blame":[
        dict(
            title="The Room Bundle",
            scene="A carter with one glove calls your name at a stopping place and lifts a bundle from under the seat. Your old landlord is clearing the last shelf of things you left behind when you lost the room at {home}. The carter wants paying for the weight. A cup sticks out through a tear in the cloth. Its handle is still wrapped in the ribbon from the person you meant to marry.",
            choices=[
                ("Pay to take the bundle",
                 "The carter cuts the rope and counts your coins on the seat. The cup is whole. Under it are two shirts that smell of the cupboard upstairs. You put one on over the shirt you are wearing and count what is left for the road.",
                 "bundle"),
                ("Trade the bundle for the cup",
                 "The carter feels the cloth of both shirts before handing over the cup. The rest goes back under the seat to be sold at the next stop. You keep your fare, and the ribbon comes loose in your hand the first time you lift the cup.",
                 "ribbon"),
            ],
            ignored="Some days later you hear from a drover that your things went for the price of the cart space. The cup went with the shirts. The drover remembers the ribbon better than the cup.",
            later=dict(
                bundle="At the next stop you turn both cuffs back and find the soap marks from your old washstand.",
                ribbon="You wind the ribbon round the handle again, with the knot on the side that used to face the wall.")),
        dict(
            title="The Day Book",
            scene="A person from your old work walks out to meet you with a page folded inside a bread cloth. The strongbox goes down in the day book as a loss against your name. A clean copy is being made, and this is the last chance to put your own words beside the entry. Whatever you write will go back with the person who brings it. Their initials are at the foot of the page.",
            choices=[
                ("Write that you took nothing",
                 "The page goes back into the bread cloth with your denial beside the sum. Your old coworker has to carry it in through the same door they use to ask for their wages. They ask you to watch while they wrap it, so you can see that nothing comes off.",
                 "denial"),
                ("Write only that you dispute the entry",
                 "Your old coworker reads the line twice and lets out a breath. They can take that back as a matter of keeping the book straight. The sum stays beside your name. The only words in your hand say that you disagree with it.",
                 "dispute"),
            ],
            ignored="Some days later a carrier tells you the clean copy is done. Where the old page has room for your words, the new one has a ruled line. The carrier asks why you let it stand.",
            later=dict(
                denial="A scrap comes back in the bread cloth with your own words copied out and nothing about what anybody says.",
                dispute="The next person from your old work asks whether you mean to dispute the sum or the name.")),
        dict(
            title="Paper Goes First",
            scene="{who} catches you on the road out of {mid} with a page in their fist. Someone from {home} is paying for copies of the strongbox entry and asking where you are bound. {who} has bought the first sheet to see what it says. Your name takes up a line of its own. They want to know what to tell the next person who comes asking which road you take.",
            choices=[
                ("Tell them to give out your destination",
                 "{who} says {far} aloud, once, as if the first asking has already come. They tear the copy in half and give you the piece with your name. Anyone who wants to hear your side has a way to find you now. So does anyone who wants to read you the sum.",
                 "destination"),
                ("Ask them to keep the road private",
                 "{who} agrees to give out only the road you come in on. They fold the whole sheet into your hand. You get a little room to make your visit. Anybody from {home} who asks after you hears where you start and has to guess why you stop answering.",
                 "privacy"),
            ],
            ignored="Some days later you hear that {who} sent a questioner back the way you came. The questioner went home saying you take pains to keep out of sight. That part travels faster than the entry.",
            later=dict(
                destination="At a stop on the road someone asks if you are the traveler they are to look for at {far}.",
                privacy="A carrier brings you a note that asks for an answer and gives you nowhere to send one.")),
        dict(
            title="Work On Offer",
            scene="A runner from your old work finds you before you reach {far}. There is a place going, with regular pay and a hook for your coat. You can have it if you let the strongbox entry stand as it is. The offer stays open until the runner takes the return road. They hold out a meal wrapped in cloth. They say the meal is theirs to give.",
            choices=[
                ("Send back a refusal in writing",
                 "The runner waits while you put your name under the refusal. Then they tuck it in the inside fold of their coat as carefully as an acceptance. You eat the meal on the roadside. There is enough salt on it to make you stop for water twice.",
                 "refusal"),
                ("Ask for work on different terms",
                 "The runner reads back your offer to come for the work if the entry stays open to question. They can carry it, they say. They can also tell you what answer to expect. You wrap what is left of their meal for the road and leave them your own clean cloth.",
                 "terms"),
            ],
            ignored="Some days later you hear that the place went to somebody who asked for less pay. You know what the two amounts buy. The smaller one still buys a room.",
            later=dict(
                refusal="A traveler from {home} says they read your refusal aloud at the bench where you used to eat.",
                terms="Your clean cloth comes back around a note that gives the wages again and says nothing about the entry.")),
        dict(
            title="A Share Claimed",
            scene="Near {far}, a woman from {home} catches up with you at a bench and sets down a little account book. Her household put money into the strongbox before it was emptied. She has heard you are here to get the money back. You say that you have none to give her. She opens to a page with a thumb stain on it and asks what she is supposed to tell the people who lend her bread.",
            choices=[
                ("Sign for the sum she claims",
                 "She keeps one finger on the figure while you write that you have seen her claim. The difference between seeing and owing matters to you. She asks you to say it slowly so she can say it just the same at home, and you hear how small it sounds.",
                 "signed"),
                ("Give her money for bread",
                 "She counts the coins and shuts the book on them. The sum in it stays as it is. This much is between the two of you, she says, and she gives you the price of a heel back when she sees you count what remains.",
                 "bread"),
            ],
            ignored="Some days later you hear she sells the good pan she brings out for weddings. From the price she gets, you can work out how much bread she has to ask for.",
            later=dict(
                signed="Your name comes back to you on a copy of her claim, with the little sentence beneath it rubbed pale.",
                bread="A carrier puts the returned coin on your palm and tells you she has bread enough for now.")),
        dict(
            title="The Second Entry",
            scene="On the way to {small}, a runner from {home} lays two papers on a bench. One asks the old workplace to hear anyone who has something to say about the strongbox. The other asks them to call in the loss against you. People are tired of waiting for their money. The runner has room to carry both papers back and asks whether either one goes with words of your own on it.",
            choices=[
                ("Put your name to the hearing",
                 "The runner holds the corner down while you sign. The call for a hearing goes back with your name at its head, where everyone can see whose business it is. The other paper goes too. You watch the runner fold it without a crease through a single name.",
                 "hearing"),
                ("Send back your objection in private",
                 "The runner folds your objection small and puts it inside the paper calling in the loss. The person who opens it has to lift your words to see the sum. The call for a hearing goes in a different pocket. The space at its head stays empty.",
                 "objection"),
            ],
            ignored="Some days later you hear both papers made it back. The one calling in the loss has gone up where you used to hang your coat. Someone has put a little cross beside your name to make it easier to find.",
            later=dict(
                hearing="Someone coming from {home} tells you who reads your name aloud and who stays behind to read it alone.",
                objection="The runner brings word that your objection is folded back into the demand, with its corner left sticking out.")),
    ],
}

# Somebody recognizes the traveler's old work. The last of the four touches what they would rather forget.
KNOWN={
    "letters":[
        dict(
            title="The Wrong Door",
            scene="You turn a scrap on the table so the address faces the person who sets it down. {who} watches your hand. “You used to do that at my door,” they say. They have an unopened letter for somebody who left a rented room owing money. They know which house the person went to. They want you to get a receipt for the letter, and while you are there, ask about the rent.",
            choices=[
                ("Take the letter without the bill",
                 "The door opens when you hold the address where it can be read. The letter goes in and a scrap with a name comes out. {who} takes the scrap from you and leaves the carrier’s penny where it is, under their thumb.",
                 "delivered"),
                ("Ask for the rent in person",
                 "The person at the door hears you out and brings the money in a cup. They take the letter after you count it. When they sign for it, they steady the paper with the cup instead of asking you to hold the corner.",
                 "rent"),
            ],
            later=dict(
                delivered="You see the receipt pinned up beside the unpaid rent, with your name written across the space between them.",
                rent="The next letter you see for that door has a line under the address asking for a different bearer.")),
        dict(
            title="The Reading Chair",
            scene="{who} remembers you from the way you look down at your boots when a seal breaks. They have a letter open on the table and know enough to pick out their own name. They ask you to read it to them. The people at the other end of the bench know it is from {who}’s grown son. They are holding their cups very still.",
            choices=[
                ("Read it behind a shut door",
                 "{who} gets up with the letter and you follow. The people at the bench hear the latch. Inside, you read that the son wants money and gives no figure. When you come out, somebody asks what was so bad you had to shut the door.",
                 "latch"),
                ("Read it low at the bench",
                 "You get as far as the request for money before the cups start coming down. Somebody at the far end offers a sum. {who} folds the letter while you are still reading, and asks the person how much they can spare.",
                 "bench"),
            ],
            later=dict(
                latch="When {who} brings you a reply to check, they leave the door open and keep a finger on the amount.",
                bench="You hear somebody name the sum at another table, where the story has acquired a second son and a debt.")),
        dict(
            title="Posts on the Wall",
            scene="At a wall full of notices you tuck a loose corner back under its peg. {who} knows you by the way you read the address before you touch the paper. You carried their letters for years, they remind you. They want you to sort through the unclaimed post before the keeper clears the wall. One of the letters is for somebody who used to eat at their table and now crosses the street to avoid them.",
            choices=[
                ("Take only that letter to its door",
                 "The keeper lets you take one and starts pulling pegs as soon as your hand is clear. At the door the letter is welcome. The person asks whether {who} chose it for you. When you say yes, they ask you to leave it on the step.",
                 "step"),
                ("Ask the keeper for the whole bundle",
                 "The keeper makes you sign for all of it. You take the bundle from door to door, and people know why you pass even when you have nothing for them. At the door {who} cares about, the person takes the letter and asks what else you know.",
                 "bundle"),
            ],
            later=dict(
                step="Somebody slips a single loose peg into your hand and asks you where the rest of the letters go.",
                bundle="Your name hangs in the empty space on the wall for anybody whose letter you still have.")),
        dict(
            title="The Folded Corner",
            scene="{who} sets a letter on the table with a corner turned down. You know that fold. In your carrying years it meant that the first door had turned you away. You left one like it in a return bag when you could have tried the back stairs. {who} remembers your face at the front door. The letter is from their mother. They got it after her burial. They ask what stopped you taking the stairs.",
            choices=[
                ("Tell them why you walked away",
                 "Your answer sounds small in the room. You had six more doors and a sore heel, and you took the refusal because it let you put the bag down sooner. {who} asks you to say it again with their hand flat on the letter.",
                 "heel"),
                ("Ask to put your account in writing",
                 "{who} brings paper and stays while you write. You put down the stairs and the heel and the six doors. When you finish they ask you to sign it. They fold your account inside their mother’s letter, where your name touches hers.",
                 "record"),
            ],
            later=dict(
                heel="At a door with no answer you hear someone on the stairs and stand there until the footsteps reach you.",
                record="The next time you sign for a letter, there is a little space before the first stroke of your name.")),
    ],
    "healer":[
        dict(
            title="Ask the One Sitting",
            scene="You ask the person on the bench how they feel. The person standing beside them answers. You wait and ask the one sitting down again. {who} sees you do it and says you must have looked after sick people. They have brought their parent to ask about a fall. The parent keeps one hand wrapped in a napkin and wants to go home.",
            choices=[
                ("Ask the parent what help they want",
                 "The parent asks for a walk home beside somebody who lets them set the pace. You go. They keep the napkin closed until you reach the door, then ask you to wait while they send for someone they trust. You stand there long enough to miss the hot food.",
                 "pace"),
                ("Ask them to find someone local",
                 "{who} goes to fetch the person who usually comes when people call. The parent says they could have asked for that much themselves. You wait with them, under instructions to keep your hands to yourself. At last they ask you to hold the napkin while they shift on the bench.",
                 "bench"),
            ],
            later=dict(
                pace="The parent walks past you at their own speed and opens the hand far enough to wave.",
                bench="{who} makes a place beside you and waits for their parent to say whether they want it.")),
        dict(
            title="The Fold Inside",
            scene="You fold a clean cloth with the washed part inside, as you do when you keep a stack ready by a bed. {who} sees and says their brother is sick and they have to get back to him. They want somebody else to sit there while they eat a meal with both hands. They have already bought the meal. It is getting cold.",
            choices=[
                ("Sit with their brother through supper",
                 "The brother asks you to move the chair where he can see the door. He counts the sounds from outside until {who} comes back. You answer when he asks whether you are the sort of person people send for at the end. You say his sibling sent you so they can eat.",
                 "chair"),
                ("Bring the meal to his room",
                 "There is room for a plate by the bed if you move the cup. {who} eats there while you hold it steady. Their brother asks for a bite and gets one. They are still listening for his breath between mouthfuls when you take away the plate.",
                 "plate"),
            ],
            later=dict(
                chair="The brother asks for the chair to stay where you put it, even when nobody is sitting there.",
                plate="{who} brings you something you can eat with one hand and waits until you take a bite.")),
        dict(
            title="Fit for Work",
            scene="{who} sets a pay book down by your bowl. They recognize you from a house where you once went every day to see somebody through a fever. Now they want you to write that they are well enough to go back to work. They keep leaning on the table with both hands. The person who pays them is waiting by the door.",
            choices=[
                ("Ask the payer for lighter work",
                 "The payer offers a stool and half the wage for work that can be done sitting down. {who} asks you to stay while they bargain it up. When you get your bowl back, the fat has set in a thin skin across the top.",
                 "stool"),
                ("Write down only what you see",
                 "The payer reads that {who} needs both hands on the table to stand. The book shuts. {who} asks to have it back, and the payer makes them come to the door for it. They take one step and look at you. You bring the book the rest of the way.",
                 "book"),
            ],
            later=dict(
                stool="{who} shows you the stool and tells you how much more they get by asking a second time.",
                book="When {who} puts both hands on a table again, you see them look to see who is watching.")),
        dict(
            title="The Time You Give",
            scene="{who} knows your face from the street where you look after the sick. They ask if you remember the night they came for you and you told them it could wait. You remember how quickly they believed you. Someone they live with is ill now. They have sent for help twice and want you to sit with them until somebody comes.",
            choices=[
                ("Sit beside them and hear it",
                 "The chair is hard and {who} sits on the edge of theirs. They tell you how often they repeated your words to the person waiting in the bed. You say you remember saying them. When footsteps stop at the door, {who} asks you to stay while they open it.",
                 "stay"),
                ("Go with them to fetch help",
                 "A neighbor takes the chair while you both go. At the next door {who} has to knock twice. You say how long they have been asking, and that you come as company. On the way back they tell you that last time they walked home alone.",
                 "knock"),
            ],
            later=dict(
                stay="When {who} tells someone you sat with them, they say how long you stayed and leave your old work out of it.",
                knock="You hear {who} ask someone else to go along on a call, as if that is a thing one can ask.")),
    ],
    "soldier":[
        dict(
            title="Chair By The Door",
            scene="You turn your chair so you can see the door. {who} watches you do it. “My brother takes every meal like that,” they say. “He keeps his boots on too.” Their brother is coming to eat, and the rest of the family has already laid the table with his chair at the far end. {who} asks whether you would show them where to put it.",
            choices=[
                ("Give his chair your place",
                 "The family has to move their bowls to make the new place fit. {who} puts yours at the far end. When their brother comes in, he sits without looking for somewhere else. You see people arrive by the way he lifts his eyes.",
                 "places"),
                ("Ask him where he wants to sit",
                 "He points to the end of the bench by the door. Two people get up, and one asks what is wrong with the chair they put out for him. He says he can see better here. {who} carries his bowl over through the silence.",
                 "bench"),
            ],
            later=dict(
                places="When {who} lays out the bowls again, they leave the chair by the door and set yours beside it.",
                bench="Next time his family sets out the bowls first and waits for him to choose where the chair goes.")),
        dict(
            title="The Unpaid Month",
            scene="{who} turns over your boot while you are shaking a stone out of it. They know the little stamp inside the heel. Their sibling drew boots from the same stores, then came home with a month of pay owing. {who} has a receipt for the boots and a notice that calls it proof that everything is paid. They ask what you would put on the back.",
            choices=[
                ("Write what the receipt actually covers",
                 "The words fit in the blank below the stamp. {who} asks you to sign, and you do. Their sibling can take the paper back with somebody else’s name on it now. You remember how quickly the pay table can find a name when there is a complaint.",
                 "receipt"),
                ("Lend them your boot as proof",
                 "{who} puts the boot and the receipt side by side. The stamp is clear on both. They wrap the boot to take along with the paper and give you a loose shoe to wear while it is gone. The shoe comes off whenever you hurry.",
                 "boot"),
            ],
            later=dict(
                receipt="A reply comes addressed to you and asks for dates from a month you still count by meals missed.",
                boot="Your boot comes back with the heel wiped clean and a square of paper tucked under the tongue.")),
        dict(
            title="The Watch List",
            scene="{who} hears you ask who is on watch when a storeroom key goes missing. “You say that like you expect an answer,” they say. “You’re a soldier, then.” They hand you the list. The youngest watcher has a blank beside their name. Two older people are already asking to take the cost of a new lock out of that watcher’s pay.",
            choices=[
                ("Ask who draws up the watch",
                 "The person with the pencil admits leaving the end of the watch blank because nobody agrees to take it. The deduction stops there. The same person is your host for the meal, and you eat with the pencil lying between your two plates.",
                 "pencil"),
                ("Put your pay beside the watcher’s",
                 "{who} counts out what a new lock costs and pushes the watcher’s share back. The youngest watcher gets to leave with their wages. The blank stays on the list, and the older two ask if you will be here to pay the next time.",
                 "wages"),
            ],
            later=dict(
                pencil="The next list has both ends of every watch filled in, and your host asks somebody else to read it.",
                wages="The youngest watcher brings you a little of the money back and says the key turned up under a sack.")),
        dict(
            title="The Shut Gate",
            scene="{who} knows you by your voice. They heard it through a shut yard gate years ago, when their family came looking for shelter and you had orders to turn people away. “You said ‘go on’ twice,” they tell you. “The second time you said it softer.” They have a child with them now. They ask you to tell the child whose hand is on the gate.",
            choices=[
                ("Tell the child it is yours",
                 "The child looks down at your hand. {who} waits until you have said who gave the order as well. Then they ask you to go through the part where you shut the gate again, because the child has a question and you are going too fast.",
                 "hand"),
                ("Ask to answer without the child",
                 "{who} sends the child to fetch a cup and gives you until it comes back. You tell them what you did at the gate and what you heard on the other side. When the child returns, {who} takes the cup and says they will tell it themselves.",
                 "cup"),
            ],
            later=dict(
                hand="When you hold a door for the child later, they ask if it is the same hand.",
                cup="{who} tells you the child asks about your voice after hearing the story, and they have to do it twice.")),
    ],
    "mender":[
        dict(
            title="The Low Hinge",
            scene="You lift the door by its handle before you pull it shut. {who} sees you do it and brings you back by the sleeve. “You’ve hung a door or two.” They carry bowls through this one with both hands. There’s a split under the lower hinge. The owner says the door was sound before {who} came to work here and means to take the repair out of their pay.",
            choices=[
                ("Cut a plug from your spoon",
                 "The split takes a plug, and the hinge screws bite again. {who} goes through with two full bowls and comes back empty handed. The owner puts away the bill for a new door. You put what’s left of your spoon in your pocket. It still has a bowl and just enough handle to get hot.",
                 "plug"),
                ("Show the owner the old split",
                 "The owner bends low enough to see the layers of paint inside the split. They agree to pay for the work and tell {who} to carry the bowls round the long way until it’s done. You get your meal on a plate that’s cold on the bottom. {who} sits down to rub their feet.",
                 "paint"),
            ],
            later=dict(
                plug="At another table you fish your spoon out of your bowl by the one dry corner.",
                paint="{who} sends word that they get their full pay and can now carry three bowls by the long way.")),
        dict(
            title="The Spare Tooth",
            scene="You are halfway through a cup when the clock strikes once and stops. You keep your head tilted for the sound of the next tooth catching. {who} sets the clock key beside your cup. “That’s how the last clock mender listened.” They take in washing and use the clock to tell people when to come back. Two customers have already come for shirts that are still wet.",
            choices=[
                ("Make a tooth for the wheel",
                 "The wheel turns on a bit of brass cut from your pack buckle. You let it run through the bad spot twice before you put the back on. {who} pays you in small coins from a dish of shirt buttons. You thread the pack strap back through itself and pull until it holds.",
                 "tooth"),
                ("Show them where it catches",
                 "The wheel stops under their finger exactly where you say it will. {who} wraps the clock for a repair and asks you to take word to the customers while they finish the shirts. You spend the time you meant to spend resting saying the word “wet” to people who have already put their coats on.",
                 "rounds"),
            ],
            later=dict(
                tooth="You set your pack down to eat and find that the strap has pulled itself into a knot.",
                rounds="{who} sends you a clean cloth with the news that the customers now come when the washing is hanging out front.")),
        dict(
            title="The Good Handle",
            scene="{who} watches you turn a pot over and rub a black line under its rim. “You know a repair when you see one.” They set a second pot beside it. A dealer wants the sound one in exchange for a sack of meal. The other is the pot {who} means to keep. You can see where its handle has been fastened through metal thin enough to bend under your thumb.",
            choices=[
                ("Offer your pot for the meal",
                 "The dealer takes your pot after a good look at the bottom. {who} keeps the sound one and puts the meal on to cook in it. Your own pot goes away with the lid tied on as you always tie it. {who} gives you a bowlful and asks what you’ll cook in on the road.",
                 "trade"),
                ("Take the loose handle off",
                 "The handle comes away with a piece of the wall still on it. {who} looks through the hole and tells the dealer to go. They keep the pot they can cook in and go round with a cup to borrow meal. You give them what you can spare, and they ask you to wait until they have enough to put on.",
                 "hole"),
            ],
            later=dict(
                trade="When you buy a pot again, the lid rattles against the rim all the way out of the settlement.",
                hole="{who} sends back your cup with the loose handle inside and asks if you can use the metal.")),
        dict(
            title="Where It Rubs",
            scene="{who} lays a wooden leg across your knees. They see where your thumb goes, straight to the rim of the socket. “You’ve had one of these on your bench.” You have. Only one. It came back with blood on the leather and the person sent a neighbor to collect it. {who} can stand on this one long enough to work, they say. They ask if you can stop it hurting.",
            choices=[
                ("Ask them to show you standing",
                 "A red place shows above the sock as soon as they put weight on the leg. The leather has folded there. You unpick the seam and tell {who} about the blood on the one you did before. They sit while you sew. There’s work waiting for them, and they keep looking at it.",
                 "seam"),
                ("Walk with them to the fitter",
                 "{who} asks for your arm and comes with you. The fitter says the socket needs looking at with the leg on, and {who} asks you to stay while that happens. You pay for the fitting. At the door they ask what happened to the person whose leg you mended, and you have to say you don’t know.",
                 "fitting"),
            ],
            later=dict(
                seam="{who} sends word that they can stand through the work now, and that they still check the sock.",
                fitting="You find the fitter’s folded bill among your coins and remember how little weight {who} put on your arm.")),
    ],
    "clerk":[
        dict(
            title="The Carry Mark",
            scene="You put a dot above a column on the back of your bill so you’ll know where to carry the sum. {who} spots it as they take the plate away. “You do that for a living?” They bring out a row of bread chits tied with string. The baker wants paying for one loaf twice. {who} has both chits, and their own mark is on both.",
            choices=[
                ("Lay out the chits by date",
                 "The two chits land side by side. One is the order and the other is the promise to pay, written when the loaf comes. The baker sees it when you point to the fold where the order goes round the coins. {who} pays once. The baker sets three more bundles in front of you while your drink goes flat.",
                 "dates"),
                ("Pay the charge for one loaf",
                 "The baker takes your coin on account and gives {who} back both chits. {who} puts them in their apron and says they’ll get the next loaf somewhere else. They slip a heel of bread beside your plate. It takes them two tries to get it there without you seeing.",
                 "heel"),
            ],
            later=dict(
                dates="The baker sends a loaf for your trouble with one chit tucked under the string where you can see it.",
                heel="When you count out your money for bread again, your thumb goes back over the same coins twice.")),
        dict(
            title="Money for a Seat",
            scene="You set the small coins in rows before you pay for a seat on a cart. {who} sees you turn a clipped one edge up. They have been doing the same thing behind the counter. The carter pays them to take fares and makes them cover any bad coin. Someone has paid with two that won’t pass. {who} wants you to count the money before the carter comes to take it.",
            choices=[
                ("Count the fares with the carter",
                 "The carter lets you weigh the two coins against sound ones and takes them at what they weigh. {who} makes up the difference. The carter asks you to account for the whole purse now that you’ve started. By the time it’s tied again, the person who was going to share your seat has found a ride.",
                 "weight"),
                ("Swap in two of your coins",
                 "The carter thumbs through a purse of full coins and asks {who} to take fares again next time. The clipped ones sit in your palm. {who} reaches for the purse, then remembers whose money it is. They carry your pack to the cart and stand there until all the seats are taken.",
                 "silver"),
            ],
            later=dict(
                weight="You hear that the carter now brings a little balance and charges people for the time it takes to use it.",
                silver="A seller tips the clipped coins back into your hand, and you put half your purchase back on the board.")),
        dict(
            title="Paid in Full",
            scene="{who} watches you turn a wage sheet toward the person who has to put a mark on it. “You’ve sat on the ink side of that table.” They bring you their own sheet. The figures are right as far as either of you can see. The words at the bottom say the worker has been paid in full. The money is still in a closed drawer.",
            choices=[
                ("Read the last line aloud",
                 "The next worker pulls their hand back from the ink. The person at the table opens the drawer and counts the coins out where everyone can see them. {who} gets the whole sum before they make their mark. When you ask to buy a place on the next job cart, the person with the drawer says every place is taken.",
                 "aloud"),
                ("Write down what changes hands",
                 "{who} holds off making their mark until the coins come out. You write the amount on a scrap as they count it into their palm, and both of you sign. Their sheet says they’re paid. Your scrap says they’re owed two coins. They fold it very small and ask you to come with them when they use it.",
                 "copy"),
            ],
            later=dict(
                aloud="You pass the pay table again and see every worker count the money before the ink comes out.",
                copy="{who} brings you the scrap with a crease worn through the sum and one of the missing coins wrapped inside.")),
        dict(
            title="The Right Sum",
            scene="{who} sees you run a finger down the debts before you look at the total. “You used to keep books.” They’ve been keeping this one for a dealer who sells meal on credit. A payment is entered beside one household, and the same amount turns up as a new debt beside another. The columns agree. So did the columns in the room without a window, just before you asked.",
            choices=[
                ("Ask the dealer about both entries",
                 "The dealer puts one hand on the book. You keep yours on the page and ask who took the meal. The two households are called in, and the new debt is struck through in front of them. When they go, the dealer holds out a hand for the book key. {who} has to get it off a string around their neck.",
                 "crossed"),
                ("Take the wrong charge to the household",
                 "The person who opens the door comes out holding the tin where they keep the money for meal. You show them the figures. They set aside what they would have paid and ask you to sit with them when the dealer comes round. They offer you a bowl from the same sack they’re about to have to explain.",
                 "tin"),
            ],
            later=dict(
                crossed="{who} shows you the pale line where the key string used to lie and asks how you found work afterward.",
                tin="You hear the household keeps its money, though someone has to carry their meal from a seller farther away.")),
    ],
    "player":[
        dict(
            title="One Bench Apart",
            scene="{who} catches you watching the two ends of a bench instead of the people talking in the middle. They remember you doing that over a tune at a wedding. Their two siblings sit at those ends now. Each wants a song you used to play for their mother. Each asks {who} to wait until the other goes out before asking you.",
            choices=[
                ("Play their mother’s tune while both sit",
                 "The first few notes get both heads up. One sibling stays to hear the end. The other walks out slowly enough to hear most of it through the door. {who} brings both cups away and sets the untouched one beside your hand.",
                 "together"),
                ("Play for each sibling in turn",
                 "The first listens from the bench and the second listens standing up. The people in between get the tune twice and take to humming it. By the end your fingers will only give you the slow part. The second sibling hears it that way.",
                 "turns"),
            ],
            later=dict(
                together="{who} brings you the untouched cup washed clean and says both siblings ask separately who pays for the song.",
                turns="One sibling asks why you played it slower the second time, and you find they can hum that part.")),
        dict(
            title="Money Under Plates",
            scene="You set the payment for a tune under your plate without counting it. {who} laughs. They remember you doing the same thing at a wedding so that the family could not ask for change while you played. Now their child is due a first wedding fee, and the family wants to pay in supper. {who} asks you to come along when they count the plates.",
            choices=[
                ("Name your old fee at the table",
                 "The family finds a few coins when you say the figure, then decides the child can play fewer tunes. The child wraps the money in a napkin and sits down beside you. There is a place for the two of you at supper if you pay for it.",
                 "fee"),
                ("Offer your tune for their supper",
                 "The family puts down another plate and keeps the child on for the full set. Your tune buys the meal, and {who} eats standing beside you while you play. Their child has a warm supper and still has to ask what the rest of the work is worth.",
                 "supper"),
            ],
            later=dict(
                fee="The child brings the folded napkin back to {who} and starts keeping a coin in it for supper.",
                supper="At the next wedding the child asks what a plate buys, with both hands flat on the table.")),
        dict(
            title="The Other Verse",
            scene="{who} knows your face from a wedding where you kept a tune going while two tables argued over the words. Now they are teaching a child one of those songs. One side of the family sings a verse about going away. The other leaves it out. The child is due to sing before both sides and wants to know which version you would teach.",
            choices=[
                ("Teach the verse about going away",
                 "The child takes longest over the smallest words. {who} joins in under their breath, then names the relative who always leaves the verse out. You can hear that person talking in the next room. The child asks you to go through it once more, just as loudly.",
                 "verse"),
                ("Teach the tune without any words",
                 "The child can carry it by the third try. {who} puts the sheet of words away. When a relative starts to supply the first line, the child stops singing and looks straight at you. You take up the tune yourself, and the relative waits for you to finish.",
                 "humming"),
            ],
            later=dict(
                verse="You hear the child sing the extra verse later, and one grown voice comes in a word behind.",
                humming="{who} tells you the child keeps humming at the table until somebody starts the verse everybody remembers.")),
        dict(
            title="The Quick Part",
            scene="{who} puts two fingers on the table and taps the place in a wedding tune where your hand always catches now. They remember when it first happened. They were the one who called for the tune again, thinking you were having them on. Their child wants to learn that quick part for a wedding. {who} asks you to play it once at the speed they remember.",
            choices=[
                ("Play the quick part at your speed",
                 "The first few notes come out clean. Then your hand catches, right where {who} taps. The child reaches for the next note and finds it alone. {who} takes their hand off the table. You start the part again slowly enough for the child to come in with you.",
                 "slow"),
                ("Teach the quick part by singing",
                 "Your voice gets through the quick part, and the child’s fingers follow it. {who} asks when they get to hear your hands do it. You tell them what happens every time you try. They look down at their own fingers and ask you to sing it again.",
                 "voice"),
            ],
            later=dict(
                slow="You hear the child leave a gap in the quick part that is just long enough for your hand.",
                voice="The child brings the quick part back to you on their fingers and waits while you sing it with them.")),
    ],
}
