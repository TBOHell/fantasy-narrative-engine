"""What grows out of finished stories. None of these is placed in advance: each needs two or more
things to have happened, to people or places that turn out to be connected.
The rule `heard` is the exception: it needs only one small thing, which another town has heard about.

{who} {other} are people, {a} is where the newest thing happened and {b} another place that matters.
{new} and {old} are the titles of the two stories that met, {side} a faction, {said} what was left behind.
"""
from story_form import G
import voices

RULES={
# The same person took part in both.
"again":[
 G("A Habit of Being There","{who} helped in “{old}”, and then in “{new}”. Now people at {a} knock on {who}’s door with every small problem, day and night, and {who} is worn out.",
  ("Tell {who} to say no sometimes","{who} says no to the next person who knocks. Nothing terrible happens, and {who} sleeps until noon."),
  ("Tell {who} to charge for the help","{who} hangs up a sign with hours and prices. Half of the problems turn out not to be worth the money.")),
 G("What {who} Has Not Said","Two stories about {who} are going round {a}. In the one about “{old}” they are a coward, and in the one about “{new}” they are a hero. {who} has heard both, and says nothing.",
  ("Ask {who} which story is true","“Both,” says {who}. “I ran away the first time. That is why I stayed the second time.” They look glad that somebody asked."),
  ("Tell {who} that you believe the good one","{who} laughs for the first time since “{old}”, and buys you supper.")),
 G("The Third Time","{who} went through “{old}” and then “{new}”, and believes that bad things come in threes. They have packed a bag and sit beside the door, waiting for the third.",
  ("Sit and wait with {who}","You play cards until morning. Nothing happens. {who} decides that losing every game was the third bad thing, and goes to bed."),
  ("Help {who} to unpack the bag","At the bottom is a farewell letter to the neighbors. {who} lets you burn it.")),
 G("A Room Full of Souvenirs","{who} has kept one thing from “{old}” and one from “{new}”, and shows them on a shelf at home. Strangers have begun to come in and look, even at mealtimes.",
  ("Help {who} to run it as a small museum","You write labels and set opening hours. The visitors pay a coin each, and {who} eats in peace."),
  ("Suggest giving both things back","{who} returns them to their owners. It takes a month, because at every house they are asked to stay for a meal."))],
# Rivals who have each been through something.
"rival":[
 G("Keeping Score","{who} and {other} are rivals. {who} is being praised for “{new}”, while “{old}” went badly for {other}. {other} asks you whether {who} really did as well as people say.",
  ("Say that {who} did very well","{other} is quiet for a while, and then sends {who} a bottle of wine. {who} has it checked for poison, and drinks it."),
  ("Say that {who} was only lucky","{other} cheers up and repeats it all over town. {who} hears of it, and is not on speaking terms with you for a week.")),
 G("The Same Side of the Table","There is still a mess to clear up at {a} after “{new}”. Only {who} and {other} know how to do it, and they are rivals who refuse to work together.",
  ("Put them in one room and shut the door","They shout for an hour. When you open the door they have a plan, and by the end of the week the mess is gone."),
  ("Ask each of them alone what to do","Both give you the same answer. You have it carried out, and tell each of them that it was their idea.")),
 G("A Rival’s Reference","People at {a} do not believe what {who} says they did in “{new}”. The only witness is {other}, who is {who}’s rival and does not want to help.",
  ("Ask {other} to tell what they saw","{other} tells the exact truth, and hates every word. Everybody believes it, because it comes from a rival."),
  ("Look for other proof","You find a torn sleeve and a boot print that fit {who}’s story. {other} is offended that nobody called them as a witness.")),
 G("The Last Word","{who} and {other} are rivals. After “{new}” {who} said something about {other} at {a} in front of everybody, and people laughed. {other} has not left the house since.",
  ("Bring {who} to {other}’s door","{who} stands there for a long time before knocking. They say that it was not true, and that they had known it was not. {other} lets them in."),
  ("Tell {who} that it will blow over","It does, for everybody else. {other} moves to a table at the far end of the room, and gets up when {who} comes in."))],
# Family.
"kin":[
 G("Two Versions at Supper","{who} and {other} belong to one family. {who} has told the family about “{new}”, and {other} about “{old}”. Both left out that they were in real danger, and you know it.",
  ("Tell the family about the danger","There is a silence. Then the oldest aunt gets up and hugs them both, and scolds them until midnight."),
  ("Keep quiet about it","{who} and {other} look at you, and then at each other. After supper they do your washing-up, and thank you.")),
 G("The Family Trade","A child in the family of {who} and {other} wants to do the same work as they do, after hearing about “{old}” and “{new}”. The child asks you what that work is.",
  ("Say that it is helping people","The child starts at once, and carries water for the neighbors all day. Most of it arrives."),
  ("Say that it is dangerous","The child nods, and asks for a helmet. {who} finds one that nearly fits, and promises to teach them when they are older.")),
 G("What Runs in the Blood","{other} was drawn into “{old}”, and now their relative {who} into “{new}”. An aunt at {b} says that their grandmother had the same kind of adventures, and shows you a locked box that she left them.",
  ("Open the box with {who} and {other}","It holds the grandmother’s travel diary. {who} and {other} read it aloud all night, and learn that she was worse than both of them."),
  ("Advise the aunt to keep it locked","The aunt is relieved. The diary in it would make them want to travel, she says, and somebody has to stay for the harvest."))],
# A debt.
"owes":[
 G("Paid in Kind","{who} has owed {other} money for years. “{new}” has left {who} with enough to pay it back, but {other} does not want to take it. The debt is the only reason that they still visit each other.",
  ("Have {who} pay it anyway","The money is counted out on a table at {a}. The next week {other} comes to borrow a little of it back, and stays to supper."),
  ("Tell them to forget the debt","They tear up the paper. After that they meet every market day, for no reason at all.")),
 G("Interest","{who} owes {other} money. The day after “{new}” a stranger offers to buy that debt for twice what it is worth. Whoever holds it could ask {who} for favors.",
  ("Find out who the stranger works for","You follow the stranger to the house of a rich family that wants {who} in its power. {other} refuses to sell."),
  ("Advise {other} to sell","{other} is paid double. Soon afterward the new owner asks {who} to leave a gate unlocked one night, and {who} comes to you for help.")),
 G("Quits","{who} owed {other} a favor. {who} says that it was paid back in “{new}”. {other} says that it was already paid in “{old}”, and that now they are the one who owes a favor. They ask you to decide.",
  ("Say that they are even","Both grumble, and shake hands on it. An hour later they are arguing about who pays for the drinks."),
  ("Tell them to flip a coin","The coin rolls into a crack in the floor and is lost. They agree that they now both owe you a coin.")),
 G("The Same Favor Again","{who} still owes {other} for an old favor. After “{new}” they have come to ask for another one, and did not mention the first. {other} has said neither yes nor no, and asks what you would do.",
  ("Advise {other} to say no","{other} says no, and then says everything else as well. {who} puts what they owe on the step the next morning, wrapped in paper, and does not knock."),
  ("Ask {who} why they need it","{who} had been too ashamed to say. {other} hears it through to the end, gets their coat, and goes along to help."))],
# Trust.
"trusts":[
 G("The Spare Key","{who} trusts {other}, and after “{new}” gave them a locked box to look after. {other} is afraid to ask what is in it, and has not slept well since.",
  ("Ask {who} what is in the box","“Nothing,” says {who}. “I wanted {other} to know that I trust them.” You pass that on, and {other} sleeps for a whole day."),
  ("Tell {other} to give the box back","{who} takes it without a question, and offers {other} a spare key to the house instead. {other} accepts that.")),
 G("One Honest Opinion","Everybody at {a} praises {who} for “{new}”. Only {other}, whose opinion matters most to {who}, has said nothing. {who} is hurt.",
  ("Ask {other} to say what they think","“You could have been killed,” {other} tells {who}. “I was too frightened to be proud.” The two of them walk home together."),
  ("Tell {who} to let it go","{who} tries for a day, and then asks {other} anyway. They have a loud quarrel, and a very good supper.")),
 G("What Was Told at Night","{who} once told {other} something that nobody else was to know. Since “{new}” people at {a} have been repeating it. {who} has asked you whether it came from {other}.",
  ("Ask {other} to tell {who} themselves","It did. {other} had told one person, who was ill and frightened, because it might help. {who} is angry for a week. Then they ask how the ill person is."),
  ("Find out from the people who repeat it","It goes back from one to the next, and stops at {other}. You tell {who}. They thank you, and change the lock."))],
# Two who have become friends.
"friends":[
 G("The Usual Table","{who} and {other} have supper together at {a} every week now. Since “{new}” people keep coming to the table to ask about it, and the two of them never get to finish a sentence.",
  ("Sit at the next table and answer for them","You tell it eleven times. Behind you {who} and {other} are arguing happily about soup."),
  ("Find them a quieter place","There is a bench behind the bakery, and it is warm there from the oven. By the next week they have brought cushions.")),
 G("Half of the Praise","{who} is being thanked at {a} for “{new}”, and keeps saying that {other} did half of it. {other} did nothing of the kind, and does not know where to look.",
  ("Ask {who} why they say it","“I would not have dared to, without {other},” says {who}. {other} hears it, and has to go and look out of the window."),
  ("Tell people how it really was","They nod, and thank {other} all the same. In the end {other} gives up, and bows."))],
# Two who no longer speak to each other.
"parted":[
 G("Two Ways Round the Square","{who} and {other} no longer speak to each other. Since “{new}” both have business at {a}, and each goes the long way round so as not to meet the other. Today both have chosen the same long way.",
  ("Stay, and say good morning to both","They answer you, and then there is nobody left to look at. “You look tired,” says {who}. “So do you,” says {other}. They walk on together, slowly."),
  ("Call {who} over to ask the way","{who} is glad of it, and explains the way to you twice. When you look round {other} has gone.")),
 G("The Thing Left Behind","While {who} was busy with “{new}”, a coat of {other}’s turned up in a chest. The two of them do not speak any more. {who} has washed it and folded it, and does not know how to send it back.",
  ("Say that {who} should take it there","{who} is gone all afternoon, and comes home still carrying the coat. {other} has told them to keep it for when it rains, and to come back on a day when it does."),
  ("Offer to carry it","{other} takes the coat and feels in the pockets. There is a note in one of them. They read it when they think that you have gone, and do not send an answer.")),
 G("Asked About by Name","{who} hears you mention “{new}”, and asks whether {other} is well. It is the first time in a long while that {who} has said the name.",
  ("Say that {other} is well","“Good,” says {who}, and goes on sweeping the same piece of floor. They do not ask anything else."),
  ("Say that they could ask {other} that","{who} leaves the broom against the wall. {other} opens the door before the second knock, and for a while neither of them can think of how it started."))],
# Suspicion.
"suspects":[
 G("A Pattern of Behavior","{who} has suspected {other} for a long time. After “{old}” and “{new}” they have covered a wall with notes that are supposed to prove it, and they want to show you.",
  ("Check the notes with {who}","Every trail leads to the same thing: {other} has been planning a birthday party for {who}. The wall is taken down in time for it."),
  ("Tell {who} to stop spying on {other}","{who} adds a note about you to the wall. A week later they take all of it down, and say that they needed the space.")),
 G("Cleared","“{new}” has proved that {other} did not do what {who} suspected. {who} accused them in front of the whole of {a}, and does not know what to do now.",
  ("Tell {who} to apologize in public","{who} does it in the square, stiffly and too quietly. {other} asks to hear it again, louder, and then accepts it."),
  ("Tell {who} to apologize in private","{who} goes to {other}’s house after dark. {other} accepts the apology, and tells the whole town about it in the morning.")),
 G("Said Aloud","{who} suspects {other}, and after “{new}” somebody has told {other} so. Now {other} is waiting outside {who}’s house at {a}, and wants to hear it from {who}.",
  ("Ask {who} to go out and say it","{who} says it badly, and {other} answers it point by point. It takes until dark. At the end {who} has no more questions, and fetches a second chair."),
  ("Tell {other} that {who} is not at home","There is a light in the window, and {other} can see it as well as you can. “Then tell them that I came,” says {other}. They do not come again."))],
# Teacher and pupil.
"teaches":[
 G("The Lesson Nobody Planned","{who} is {other}’s teacher. But in “{new}” it was {other} who knew what to do, and since then {who} has been asking the questions in every lesson. Neither of them has mentioned it.",
  ("Say it aloud","Both turn red, and then they change chairs. From now on they teach each other, a day each."),
  ("Say nothing","The lessons go on as before. At the end of the month {who} gives the fee back without a word, and {other} takes it without a word.")),
 G("The Examination","{who} thinks that {other}, their pupil, has learned enough after “{old}” and “{new}”. One secret test is left: {who} will give a foolish order, and {other} has to refuse it.",
  ("Warn {other} about the test","{other} refuses the order before {who} has finished giving it. {who} knows at once that you talked, and lets {other} pass anyway."),
  ("Let the test go ahead","{who} orders {other} to burn all their notes. {other} says no, and is told that the lessons are over. They both cry a little."))],
# Two people on the same side, or on opposite sides.
"allies":[
 G("Friends in Common","{who} and {other} both support {side}. After “{old}” and “{new}”, {side} wants to put their faces on a poster to win new members. {who} and {other} are not sure about it.",
  ("Tell them to agree","The poster is a success, although the faces look like nobody at all. New members keep asking where those two people are."),
  ("Tell them to refuse","{side} gives a dinner in their honor instead. {who} and {other} use it to say what they think {side} is doing wrong.")),
 G("A Quiet Word","{who} and {other} have done a lot of good for {side} in “{old}” and “{new}”, but they never asked for permission. The leaders are annoyed, and ask you to talk to them.",
  ("Tell the two to ask first next time","They ask. The answer takes four months to arrive, and by then they have done it."),
  ("Tell the leaders to leave them alone","The leaders agree, as long as {side} gets the credit. {who} and {other} do not mind at all."))],
"opposed":[
 G("Across the Line","{who} and {other} are on opposite sides. Somebody has told {who} that “{old}” was an attack on them, and has told {other} the same about “{new}”. Neither is true.",
  ("Bring the two together at {a}","They compare what they were told, and it is the same story word for word. Now they both want to know who is spreading it."),
  ("Tell each of them alone that it is a lie","Neither quite believes you. But the next letter that passes between the two sides is polite.")),
 G("An Exchange of Favors","{who} and {other} are on opposite sides. {who} needs a paper that {other} found in “{old}”, and {other} needs to know what {who} saw in “{new}”. They are not allowed to speak to each other.",
  ("Carry the messages between them","You go back and forth with a basket of eggs, and the notes are under the eggs. Both get what they need."),
  ("Tell them to meet openly","They meet in the middle of the market. People stare, and nothing bad happens. A few others from both sides begin to talk too."))],
# Several things have now happened at one place.
"gathering":[
 G("The Place Where Things Happen","Three stories have ended at or near {b}, the latest of them “{new}”. Now visitors come every day and stand in the street, waiting for something else to happen.",
  ("Put up a bench for them","The visitors sit down and begin to talk to one another. Within a month two of them have opened a shop together, and the bench has been stolen once."),
  ("Send them home","They leave, disappointed. The baker, who sold them all their lunch, is even more disappointed.")),
 G("A Guide to {b}","Somebody at {b} sells guided walks to the places where “{old}” and “{new}” happened. Most of what the guide says is wrong. You were there, and you are standing in the crowd.",
  ("Correct the guide","The guide thanks you and writes it all down. The next day the walk is right, and costs twice as much."),
  ("Take the walk and say nothing","You hear that you are very tall, and that you fought a bear. At the end you give the guide a good tip.")),
 G("Enough for One Year","The people of {b} are tired after “{old}” and “{new}”. At a town meeting somebody proposes a rule that nothing new may happen until spring. The votes are equal, and they ask you to decide.",
  ("Vote for the rule","There are no visitors, no weddings and no lawsuits. After eleven days everybody is so bored that they meet again and cancel it."),
  ("Vote against the rule","The rule fails. From then on people at {b} say that whatever happens is your fault, and bring you the complaints."))],
# A neighbor where nothing has happened yet.
"overlooked":[
 G("Nothing to Report","The people of {b} have heard about “{new}”. Nothing exciting has ever happened to them, and they ask you, seriously, what they are doing wrong.",
  ("Visit them and look around","They show you a well that hums at night. They had thought that all wells did. They are very proud when you tell them."),
  ("Write to them that quiet is a good thing","Your letter is read aloud in the square. They decide to become famous for being quiet, and put it on a sign.")),
 G("A Borrowed Story","The people of {b} tell travelers that “{new}” happened there. It really happened at {a}, and the people of {a} are angry.",
  ("Ask {a} to let them have it","{a} agrees, for a cart of cheese every year. Now both towns tell the story, and both sell cheese to travelers."),
  ("Give {b} a true story of its own","You tell them something brave that you once saw a neighbor do there. They had never heard of it. They stop telling the other one."))],
# Something left behind by an event keeps growing.
"left":[
 G("What Stayed Behind","This is what “{old}” left behind: {said} Lately somebody has been coming at night to take care of it, and nobody at {a} knows who it is.",
  ("Stay up and see who it is","It is a stranger whom you once helped on the road. They wanted to do something in return, and ask you not to tell anybody."),
  ("Leave a warm drink out for them","In the morning the cup is empty and washed. It becomes a habit: every night a full cup, every morning a clean one.")),
 G("Handed Down","A teacher at {a} asked the children to draw what “{old}” left behind: {said} In every drawing there is a stranger standing at the edge. The teacher does not know why.",
  ("Ask the children who it is","“That is you,” they say, as if it were a stupid question. They have even drawn your boots."),
  ("Ask the teacher to hang the drawings up","The whole town comes to see them. A grandmother recognizes the coat of the stranger, and looks at you.")),
 G("A Small Correction","The town book of {a} tells what came of “{old}”: {said} Somebody has written “That is not how it was” beside it. The town clerk wants to erase the note.",
  ("Ask the clerk to keep the note","Other people begin to add what they remember. After a year the notes are longer than the book, and much better."),
  ("Find out who wrote it","It was an old woman who saw everything from her window. The clerk writes down her account, and puts it in the book."))],
# Two long stories have ended.
"endings":[
 G("Where Two Stories Cross","“{old}” and “{new}” are both over. Somebody at {a} lost a friend in each of them, and has told nobody. You notice them because they set the table for three and eat alone.",
  ("Sit down with them and ask","They talk about both friends until late. Nothing can bring them back, but the next evening they lay the table for two and invite you."),
  ("Ask {who} to look in on them","{who} still cooks too much food out of habit, and begins to eat there on most evenings. It does them both good.")),
 G("The Teller’s Mistake","A storyteller at {a} has mixed “{old}” and “{new}” into one story, with {who} as the hero of both. {who} is sitting in the third row, and is embarrassed.",
  ("Push {who} to stand up and correct it","{who} tells what really happened. People like it better, and the storyteller offers {who} a job."),
  ("Tell the storyteller afterward","The storyteller thanks you, and changes nothing. “It is shorter this way,” they say, “and nobody cries at the end.”")),
 G("Loose Ends","“{old}” and “{new}” both ended with promises, and some of the promises contradict each other. {who} has made a list of nine quarrels that came of it, and does not know where to begin.",
  ("Work through the list with {who}","Eight of the nine are misunderstandings, and are over in an afternoon. The ninth is about a goat, and it takes two days."),
  ("Tell {who} to put the list away for a month","After a month seven of the quarrels have been forgotten. {who} settles the other two over a drink."))],
# A faction has finished an objective.
"power":[
 G("Room to Be Generous","{side} has finished a great task, and has time and money to spare. Its leaders admire what {who} did in “{new}”, and ask what they can do for them. {who} asks you what to say.",
  ("Tell {who} to ask for help with repairs","Twenty people come with tools and fix every roof in {who}’s street. Then they ask for a signature on a very long form."),
  ("Tell {who} to say no, thank you","The leaders are a little hurt. They send a basket of fruit every season all the same.")),
 G("The Victory Dinner","{side} gives a dinner at {a} to celebrate what it has achieved. {who} is the guest of honor because of “{new}”. Two chairs are empty, for people who died, and nobody dares to mention them.",
  ("Stand up and say their names","It becomes very quiet. Then somebody tells a funny story about one of them, and after that the dinner is a real one."),
  ("Leave the table with {who}","The two of you eat in the kitchen with the cooks. They knew both of the dead, and talk about them all evening."))],
# The main story has moved on.
"main":[
 G("The News Arrives","The main story has now reached “{new}”, and the people of {b} have heard. After what they saw in “{old}” they are worried, and ask you whether the trouble will come to them.",
  ("Say that it will","They thank you, and begin to store wood and water. When it comes, they will be the best prepared town in the region."),
  ("Say that it is still far away","They are relieved. A few of them store wood and water anyway, behind the barn, where you are not supposed to see it.")),
 G("Volunteers","Eleven people from {b} have heard about “{new}” and want to help you. “{old}” showed them that things can be put right. None of them can fight, and two of them have brought soup ladles.",
  ("Give each of them something to do","They cook, mend, and carry messages. You had not known how much time you lost doing all of that alone."),
  ("Ask them to go home and keep {b} safe","They take it very seriously. When you next pass there is a guard at the gate, holding a ladle.")),
 G("A Better Offer","A stranger at {b} offers you money to stay out of the main story from now on. “You can have as many adventures like “{old}” as you want,” they say, “but leave this one alone.”",
  ("Ask for a very high price","The stranger pays it at once. Now you know how much somebody fears you, and you have the money to go on."),
  ("Ask who sent them","The stranger does not know, and shows you the letter. The paper has the same smell as the place where your search is leading."))],
# A clue leads away from the place where something has just ended.
"clue":[
 G("Now That You Mention It","“{new}” is settled. Now somebody at {a} remembers something odd that they noticed before it began: {said} It points to {b}.",
  ("Go to {b} and look","It is there, exactly as they described it. You write down what you see, and tell the people of {b} to keep an eye on it."),
  ("Tell them not to worry about it","They try. A month later they go and look for themselves, and write you a long letter about it.")),
 G("One Thing Left on the Table","Everything about “{new}” has been cleared up except for one thing that nobody can explain: {said}",
  ("Ask about it at {b}","An old man there has waited years for somebody to ask. He explains it, and apologizes for his part in it."),
  ("Write it down for the next traveler","You pin a note to the door of the inn. When you next pass, somebody has written the answer underneath."))],
# Something that grew has itself been settled.
"sequel":[
 G("And After That","You thought that “{old}” was over. But {who} comes back to {a} with news: a young stranger has done the same thing somewhere else, copying you, and would like to meet you.",
  ("Meet the young stranger","They have written their questions on their hand. You answer all that you can read, and they leave walking the way you walk."),
  ("Send {who} in your place","{who} comes back late, and in a good mood. “I told them about your mistakes,” they say. “They liked those best.”")),
 G("A Custom Begins","People at {a} act out “{old}” in the square every week now. Most of them were not there, and they get it wrong. The person who plays you wears a very large hat.",
  ("Play yourself","You put on the hat and say what you really said. The crowd shouts that the other actor was better."),
  ("Tell them how it really was","They listen politely. The next week there is a new part in the play: the person who interrupts to explain.")),
 G("The Quiet Year","There has been no trouble at {a} since “{old}”. {who} asks whether you find that strange too.",
  ("Say that you will enjoy the quiet","{who} brings out two chairs, and you sit in front of the house until it is dark."),
  ("Ask around whether it is true","There was trouble, three times. {who} dealt with it alone, and wanted to see whether anybody would notice. You help with the fourth."))],
# How the world talks about it all.
"talk":[
 G("The First Song","Somebody at {a} has written a song about what you have done. It has one verse, it is about “{new}”, and it makes you sound much braver than you were.",
  ("Learn the song and sing it","You forget the words in three places and make up others. A year later people everywhere sing it with your mistakes."),
  ("Ask for a second verse about your helpers","You name the people who helped you and were never thanked. The second verse becomes the one that everybody knows.")),
 G("Known on the Road","Everybody at {a} knows who you are now. They are friendly, but they stop talking when you come in, and you no longer hear any real news.",
  ("Go to the tavern in disguise","It works for as long as you keep quiet. In that hour you hear more than in the whole month before."),
  ("Ask them what they are hiding from you","It is only that they have raised their prices for you. They are ashamed, and give you your money back.")),
 G("A Portrait","A painter at {a} is making one large picture of everybody who had a part in your travels, up to “{new}”. They ask you who should stand in the middle.",
  ("Put {who} in the middle","{who} says that it is embarrassing. They are seen in front of it nearly every day."),
  ("Leave the middle empty","Visitors stand in front of the empty space so that they seem to be part of the picture. It becomes the best loved painting for miles.")),
 G("The Accounts","At the end of the season the clerk of {a} lists everybody whom your travels have touched: those who are better off, and those who are worse off. There is a third list, of people who are still waiting for help.",
  ("Ask to hear the third list","It takes an hour to read out. Nobody leaves, and before the end neighbors have promised to help most of the people on it."),
  ("Ask for a copy of it","You carry it in your coat from now on. Each time that you have helped somebody on it, you cross out a name."))],
}

# What the world does while nobody is looking. {it} is the story it happens to, {by} what set it off.
NEWS={
 "moves":["Nobody waited for you in “{it}”. {who} went ahead.","“{it}” has moved on by itself. {who} was tired of waiting.",
          "Word comes from {a}: “{it}” has gone a step further without you.","While you were busy with “{by}”, {who} made up their mind in “{it}”."],
 "ends":["“{it}” has come to its end without you.","You hear how “{it}” ended from somebody who was there."],
 "pushes":["Because of “{by}”, things have begun to move in “{it}”.","“{by}” was the push that “{it}” needed.",
           "{who} heard about “{by}”, and it was enough to get “{it}” going again."],
 "opens":["At {a} people have heard what happened. They will talk to you now about things that they used to keep quiet.","Word has gone around, and it has reached {a}. A door there that was shut to you is open now.",
          "{who} has heard what happened, and has something to tell you now, at {a}."],
 "fades":["“{it}” has come to nothing. {who} went home, and the rest of them forgot to be upset.","Nobody took up “{it}”. By now even {who} tells it as something that nearly happened.",
          "“{it}” has fizzled out. At {a} they have moved on to other things.","The moment for “{it}” has passed. {who} says that it is for the best, twice."],
 "stops":["“{by}” has put an end to “{it}” before it could begin.","After “{by}”, there is no room left for “{it}”. {who} has packed it away.",
          "“{it}” was called off as soon as {who} heard about “{by}”."],
 "rises":["Something else has come up where “{by}” left off: “{it}”.","“{by}” has turned into something new. They are calling it “{it}”.",
          "Out of “{by}” comes “{it}”."],
}

RULES.update({
"faded":[
 G("What Nearly Happened","Nothing came of “{new}” in the end. {who} is left with things that people lent for it: two tents, a ladder and a cooking pot. Nobody has asked for them back.",
  ("Help {who} to give it all back","Carrying the ladder is the hard part. At every house somebody invites {who} to supper."),
  ("Tell {who} to keep it for next time","{who} puts it all in the shed. Within a month half the town comes to borrow it.")),
 G("Somebody Else’s Turn","The grown people of {a} have given up on “{new}”. A child has decided to finish it, has drawn a plan, and asks you to help.",
  ("Do what the plan says","You spend the day as the anchor of a ship made of crates. The child declares “{new}” finished at sunset, and everybody claps."),
  ("Tell the child how it would have ended","The child listens to all of it, and says that their ending is better. It is.")),
 G("The Empty Chairs","A room at {a} was made ready for the people of “{new}”. It came to nothing and nobody arrived. The chairs are still standing in a circle, and the innkeeper asks what to do with them.",
  ("Invite the neighbors to use the room","A few come in and sit down. By evening most of the chairs are taken, and they agree to do it again next week."),
  ("Help to put the chairs away","Under the last chair is a list of the expected guests. Your own name is on it, and the innkeeper pours you the drink that was meant for you."))],
"stopped":[
 G("The One Who Was Ready","“{new}” was stopped before it began. {who} had already packed and said goodbye to everybody, and is now standing at the gate of {a} with a bag, too embarrassed to go home.",
  ("Ask {who} to carry a letter to {b}","{who} is gone before you have finished the sentence. They come back a week later with an answer and a sunburn."),
  ("Walk home with {who}","The neighbors have already lit the stove. Nobody says a word about the goodbye, except for one child.")),
 G("A Complaint","Three people at {a} bet money on how “{new}” would end. It was stopped before it could end, and all three say that they have won.",
  ("Settle it with a race","The three of them run round the square, and a goose overtakes them all. They agree to spend the money on supper, without the goose."),
  ("Hold the money until they agree","They do not agree for years. Now and then one of them comes by to look at the money.")),
 G("Under a New Name","“{new}” was forbidden, but the people who wanted it have not given up. They meet in secret at the washing place of {a}, and pretend to be doing laundry.",
  ("Join them with a basket of washing","They tell you their new plan. It is better than the first one, and this time somebody is keeping watch."),
  ("Warn them that people are talking","They thank you, and wash real clothes for two weeks. After that they meet somewhere else, and do not tell you where."))],
})

# The writers with a voice of their own.
for pool in voices.gather("RULES"):
    for rule,texts in pool.items():
        RULES[rule]=RULES.get(rule,[])+texts
