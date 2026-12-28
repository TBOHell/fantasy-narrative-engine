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
 G("A Habit of Being There","{who} was part of “{old}”, and then of “{new}”. At {a} people have begun to send for them before anything has gone wrong.",
  ("Tell them to say no sometimes","{who} says no, once, and nothing terrible happens. They sleep until noon."),
  ("Suggest that they charge for it","There is a sign on {who}’s door now, with hours. The knocking outside those hours is no quieter.")),
 G("What {who} Has Not Said","Two stories about {who} are going round {a}, one from “{old}” and one from “{new}”. They cannot both be true of the same person, and {who} has heard them both.",
  ("Ask which one is right","“The worse one,” says {who}, “but I had help.” They seem lighter for having said so."),
  ("Tell them that you liked both","{who} laughs for the first time since “{old}”. Both stories get longer.")),
 G("The Third Time","After “{old}” and “{new}”, {who} has packed a bag and hung it on the back of the door. They say that these things come in threes.",
  ("Wait with them","Nothing comes. It is a very good evening, and that may have been the third thing."),
  ("Unpack the bag","At the bottom is a letter that they had written to be found. They let you burn it.")),
 G("A Room Full of Souvenirs","{who} has kept something from “{old}” and something from “{new}”, and has put them side by side on a shelf. People have begun to come and look.",
  ("Help them to write the labels","The labels are very honest. Attendance falls, and the people who still come stay longer."),
  ("Suggest that they give it all back","It takes {who} a month to return two things, because nobody will let them leave without a meal."))],
# Rivals who have each been through something.
"rival":[
 G("Keeping Score","{who} came out of “{new}” well. {other}, who came through “{old}”, has asked three separate people how well.",
  ("Tell {other} the truth","{other} had hoped for worse. They send {who} a present, which is either a peace offering or an insult."),
  ("Tell {other} that it was close","{other} is comforted, and {who} finds out. They are now rivals over which of them was luckier.")),
 G("The Same Side of the Table","Nobody at {a} knows what to do about what “{new}” left behind. The only two people with any experience are {who} and {other}, and they are rivals.",
  ("Put them in one room","The shouting stops after an hour. When you open the door they have a plan, and will not say whose it was."),
  ("Ask them separately","You get the same answer twice. You are asked, twice, not to mention it to the other one.")),
 G("A Rival’s Reference","{who} needs somebody to swear to what they did in “{new}”. The only witness anybody at {a} would believe is {other}, because {other} has no reason to be kind.",
  ("Ask {other} to speak","{other} tells the exact truth, with evident pain. It is the finest thing that anybody has said about {who}."),
  ("Find another way","{who} manages without. {other} hears that they were not asked, and minds more than they expected."))],
# Family.
"kin":[
 G("Two Versions at Supper","{who} has told the family about “{new}”. {other} has told them about “{old}”. It is becoming clear that each has left something out.",
  ("Tell them what was left out","There is a silence, and then somebody passes the bread. It is the first true supper in years."),
  ("Let them work it out","They work it out in a glance across the table, and neither says a word. They wash up together.")),
 G("The Family Trade","A child at {a} has announced that they will grow up to do what {who} and {other} do. Nobody in the family is able to say what that is.",
  ("Say that it is helping","The child begins at once. The family’s hens have now been helped several times."),
  ("Say that it is trouble","The child nods. They had thought so. They ask when they can start.")),
 G("What Runs in the Blood","First {other}, in “{old}”. Now {who}, in “{new}”. An aunt at {b} takes you aside to say that it happened to their grandmother too, and that there is a box.",
  ("Open the box with both of them","It holds a list of dates. The last is still some years off, and they plan to meet on it."),
  ("Leave the box shut","The aunt is relieved. She adds a slip of paper to it, with two more names."))],
# A debt.
"owes":[
 G("Paid in Kind","{who} owes {other}. After “{new}” they have something to pay with, and {other}, after “{old}”, is no longer sure that they want it.",
  ("Settle it today","It is counted out on a table at {a}. Both feel the lack of it for weeks."),
  ("Tear up the paper","Without the debt they have no reason to meet. They find another one.")),
 G("Interest","Somebody has offered to buy what {who} owes {other}, for more than it is worth. The offer came the day after “{new}”, and it knows too much about “{old}”.",
  ("Find out who is asking","The trail goes through two false names and stops at a very comfortable house. {other} refuses to sell."),
  ("Sell, and see what happens","The new owner asks {who} for one small favor. It is small. {who} does it, and cannot stop thinking about it.")),
 G("Quits","{who} says that “{new}” makes them even. {other} says that it was “{old}” that made them even, and that {who} is now ahead.",
  ("Judge between them","You find for both. They agree that you are a poor judge, and are pleased to agree on something."),
  ("Tell them to flip a coin","It lands on its edge in a crack in the floor at {a}. They have left it there."))],
# Trust.
"trusts":[
 G("The Spare Key","{who} trusts {other} completely. After “{new}” they have asked {other} to keep something for them, and have not said what it is.",
  ("Ask {other} whether they looked","They did not. It is worrying them terribly. They ask you to tell {who} that they did not."),
  ("Ask {who} what it is","It is nothing: an empty box. {who} wanted to give {other} something to be trusted with, after “{old}”.")),
 G("One Honest Opinion","{who} is being praised for “{new}” all over {a}. {other}, whom they trust, has said nothing at all.",
  ("Ask {other} to say it","“You were lucky,” says {other}, “and I was frightened.” {who} thinks about the second half for a long time."),
  ("Tell {who} not to ask","{who} asks anyway. They walk home the long way, talking, and it is all right."))],
# Suspicion.
"suspects":[
 G("A Pattern of Behavior","{who} has always suspected {other}. “{old}” made it worse, and “{new}” has made it a wall with string and pins.",
  ("Follow the string","It all leads to a surprise party, two years late. {other} had been waiting for {who} to be in a better mood."),
  ("Add a pin of your own","The wall now points at you. {who} is delighted, as at last it makes sense.")),
 G("Cleared","What happened in “{new}” proves that {other} could not have done what {who} suspects. {who} has been walking round {a} all morning with nothing to do.",
  ("Suggest an apology","It is stiff and brief, and {other} asks them to say it again, louder, for the neighbors."),
  ("Suggest a new hobby","{who} takes up birds. They suspect one of them already."))],
# Teacher and pupil.
"teaches":[
 G("The Lesson Nobody Planned","{who} was teaching {other}. Since “{new}” it has been going the other way, and neither has mentioned it.",
  ("Mention it","They change chairs. It takes a week before either of them can keep a straight face."),
  ("Leave it alone","The lessons go on. The fee goes back and forth between them in the same envelope.")),
 G("The Examination","{who} says that {other} is ready, after “{old}” and “{new}”, and that there is only one test left. {other} has to refuse to do something that {who} asks.",
  ("Warn {other}","{other} obeys at once, looking you in the eye. {who} is furious, and then very proud."),
  ("Say nothing","{other} says no before the sentence is finished. They have been wanting to for years."))],
# Two people on the same side, or on opposite sides.
"allies":[
 G("Friends in Common","{who} and {other} both side with {side}. After “{old}” and “{new}”, somebody has had the idea of putting them on a poster.",
  ("Encourage it","The likenesses are terrible. Recruits arrive asking for two people who do not look like that."),
  ("Talk them out of it","There is a dinner instead. It is long, and by the end {who} and {other} have stopped agreeing with everything.")),
 G("A Quiet Word","Word has reached {side} that {who} and {other} get things done, and that they do them without asking.",
  ("Advise them to ask next time","They ask. The answer takes four months, by which time it is done."),
  ("Advise them not to be noticed","From now on things simply turn out well at {a}, and the credit goes to {side}."))],
"opposed":[
 G("Across the Line","{who} and {other} are on opposite sides, and each has been told that the other’s part in “{old}” or “{new}” was a move against them.",
  ("Arrange a meeting at {a}","They compare what they were told. It is word for word the same. They leave as people with a common question."),
  ("Tell each that it was not","Neither believes you, but both sleep better. The next message between the sides is almost polite.")),
 G("An Exchange of Favors","{who}’s side wants something that {other} brought away from “{old}”. {other}’s side wants to know what {who} saw in “{new}”. Nobody is allowed to say so.",
  ("Carry it between them","You make eleven trips with a basket of eggs. Everybody has what they wanted, and there are a great many eggs."),
  ("Tell them to ask each other","They do, in public. Two factions find out that nothing falls down when that happens."))],
# Several things have now happened at one place.
"gathering":[
 G("The Place Where Things Happen","Three stories have now ended at or near {b}, and the latest was “{new}”. People come to stand there in the hope of a fourth.",
  ("Give them something to look at","A bench is put up. Within a month there are two marriages and a theft, all on the bench."),
  ("Send them home","They go, slowly. One of them left a hat behind on purpose, and will have to come back.")),
 G("A Guide to {b}","Somebody is selling a walk round {b}, past the scene of “{old}” and the scene of “{new}”. The details are wrong, and it is quite expensive.",
  ("Correct the details","The guide thanks you, writes everything down, and raises the price."),
  ("Take the walk","You learn that you were taller, and that it was raining. It is a better story.")),
 G("Enough for One Year","A meeting has been called at {b}. After “{old}” and “{new}” and the rest, a motion has been proposed that nothing else shall happen until the spring.",
  ("Vote for it","It passes. For eleven days nothing happens at all, and then the meeting is called again out of boredom."),
  ("Vote against it","It fails by your one vote. You are given a badge, and the next thing is officially your fault."))],
# A neighbor where nothing has happened yet.
"overlooked":[
 G("Nothing to Report","News of “{new}” has reached {b}, where nothing has happened to anybody. They would like to know what they are doing wrong.",
  ("Go and visit","They have saved things up to show you. One of them is quite alarming, and they had thought that it was normal."),
  ("Write to them","Your letter is read aloud, and then framed. Replies come by every cart.")),
 G("A Borrowed Story","At {b} they have begun to say that “{new}” happened there. The people of {a} have heard, and are putting on their boots.",
  ("Let {b} keep it","There are now two places where it happened. Travelers prefer the one with the better soup."),
  ("Give {b} one of their own","You tell them something small that you saw there once. They had no idea. They ask you to tell it again."))],
# Something left behind by an event keeps growing.
"left":[
 G("What Stayed Behind","After “{old}”, this was left: {said} Since “{new}” somebody has been taking care of it, at night, and is not from {a}.",
  ("Wait up to see who","It is a person whom you helped without noticing. They would prefer to go on not being noticed."),
  ("Leave them a flask of something hot","The flask comes back clean, and with a different lid. It is exchanged every week after that.")),
 G("Handed Down","A teacher at {a} has set the children to draw what “{old}” left behind: {said} In every one of the drawings there is an extra person at the edge.",
  ("Ask the children who it is","“The one who comes after,” they say, as if you were slow. Since “{new}”, all of them have been drawing you."),
  ("Hang the drawings up","They are hung in a row, and the extra person walks slightly farther in from one to the next.")),
 G("A Small Correction","The account of “{old}” says: {said} Somebody who was at “{new}” remembers it differently, and has written in the margin.",
  ("Keep both versions","The margin fills up. In a year it is longer than the account, and far better."),
  ("Find out who is right","They were both right, on different days. You are the only person who is pleased by this."))],
# Two long stories have ended.
"endings":[
 G("Where Two Stories Cross","“{old}” ended in one way and “{new}” in another, and at {a} there is somebody who lost something in both. They had not complained. They had only stopped buying two of anything.",
  ("Ask what they lost","It takes an evening. None of it can be put right, and they buy two loaves on the way home."),
  ("Introduce them to {who}","{who} has been cooking for too many people since it ended. The problem more or less solves itself.")),
 G("The Teller’s Mistake","A traveling teller at {a} has run “{old}” and “{new}” together into one tale, with one hero. It is {who}. {who} is in the third row.",
  ("Encourage {who} to stand up","{who} stands up, and corrects the ending. The teller asks whether they would do the same tomorrow, for money."),
  ("Buy the teller a drink","The teller explains that the two always were one story. After the second drink you can nearly see it.")),
 G("Loose Ends","Everything was settled by “{old}”, and everything was settled by “{new}”, and the two settlements do not agree. {who} has a list.",
  ("Work through the list","There are nine items. Eight are misunderstandings, and the ninth is a goat."),
  ("Lose the list","It turns up a year later. By then all nine have been forgotten by everyone but the goat."))],
# A faction has finished an objective.
"power":[
 G("Room to Be Generous","One great task is behind {side}. For the first time in years there is time to take an interest in what {who} did in “{new}”.",
  ("Ask for help","It comes at once, with a form to fill in. The help is real, and so is the form."),
  ("Ask to be left alone","Feelings are a little hurt. A fruit basket comes every quarter all the same.")),
 G("The Victory Dinner","There is a dinner at {a} to celebrate what was achieved by {side}, and {who} is at the head of the table because of “{new}”. Two chairs are empty, and everybody is being careful not to look at them.",
  ("Say the names","You say them. There is a long breath, and then the dinner really begins."),
  ("Have the chairs taken away","The chairs go. {who} goes with them, and eats in the kitchen with the people who carried them."))],
# The main story has moved on.
"main":[
 G("The News Arrives","The main story has reached “{new}”, and word of it has come to {b}. The people there are weighing it against “{old}”, which they saw for themselves.",
  ("Tell them that it will reach them too","They thank you, and begin to stack wood. They are ready before anyone else is."),
  ("Tell them that it is a long way off","They are glad to hear it, and stack the wood anyway, where you cannot see.")),
 G("Volunteers","Because of “{old}”, eleven people at {b} believe that things can be put right. They have heard about “{new}”, and have come to help. Two of them have brought ladles.",
  ("Find work for all of them","It turns out that a great deal of any great deed is soup."),
  ("Send them home with a task","They are to keep {b} exactly as it is. It is the hardest task of all, and they manage most of it.")),
 G("A Better Offer","Somebody who would prefer the main story to go no farther than “{new}” has come to {b}. They ask what it would cost for you to go on having adventures like “{old}” instead.",
  ("Name a price","They pay it. It is that easy, and so you know how worried they are."),
  ("Ask who sent them","They do not know. They show you the letter. It smells of the place where the trail ends."))],
# A clue leads away from the place where something has just ended.
"clue":[
 G("Now That You Mention It","With “{new}” settled, someone at {a} has had time to think about the thing that they had noticed: {said}",
  ("Follow it to {b}","It is still there, and it is exactly as described. That is the unsettling part. You leave it as you found it."),
  ("Tell them to forget it","They try. A month later they go themselves, and send back a postcard with nothing on it.")),
 G("One Thing Left on the Table","Everything from “{new}” has been cleared away except for one question. {said}",
  ("Take the question to {b}","Somebody there has been expecting it. It is quite a long answer, and it starts with an apology."),
  ("Write it down for whoever comes next","You put it where it will be found. When you next pass, somebody has added: “Thank you. Yes.”"))],
# Something that grew has itself been settled.
"sequel":[
 G("And After That","“{old}” seemed to be the end of it. It was not. {who} has come back to {a} to say that somebody has done the same thing again, better, and is asking to meet you.",
  ("Meet them","They are very young, and they have questions written on their hand. You answer as many as you can read."),
  ("Send {who} in your place","They come back late, and thoughtful. “I was good at that,” says {who}.")),
 G("A Custom Begins","What was done in “{old}” has now been done every week at {a}, by people who were not there. They have added a hat.",
  ("Join in","The hat is passed to you. There is a correct way to wear it, already, and you are doing it wrong."),
  ("Tell them how it really was","They listen politely. The next week there is a second hat, for the person who explains.")),
 G("The Quiet Year","Because of “{old}”, and because of what came before it, there has been no trouble at {a}. {who} asks whether you find that as strange as they do.",
  ("Enjoy it","You do. The two of you sit outside until it is properly dark."),
  ("Look into it","There was trouble. {who} has been dealing with it, alone, and had wanted to see whether anybody would ask."))],
# How the world talks about it all.
"talk":[
 G("The First Song","Somebody at {a} has made a song out of what you have done so far. It has only one verse, and “{new}” is rhymed with something unforgivable.",
  ("Learn it","You sing it badly in three places. It is the bad version that lasts."),
  ("Offer a second verse","The second verse is about somebody else, who was there and was not thanked. It becomes the one that people know.")),
 G("Known on the Road","You no longer have to say who you are at {a}. It is convenient, and it also means that everybody has been careful what they tell you.",
  ("Go in disguise","It lasts until you speak. But in those four minutes you learn more than you did all month."),
  ("Ask them what they are not saying","It is mostly about prices. One person waits until the others have gone.")),
 G("A Portrait","A painter has set up at {a} and wants everyone who was in any of it, from the start up to “{new}”, in one picture. They need to know who goes in the middle.",
  ("Put {who} in the middle","{who} hates it, and visits it often."),
  ("Leave the middle empty","People stand there, in front of it, and have their friends look. It is the most popular picture for miles.")),
 G("The Accounts","At the end of the season {a} adds up what has changed. There are more names on the good side than on the bad one, and a third column that nobody has a heading for.",
  ("Give it a heading","You write “Not yet”. It is adopted, and other places copy it."),
  ("Read out the third column","It takes an hour, and nobody leaves. Most of the names are there to hear it."))],
}

# What the world does while nobody is looking. {it} is the story it happens to, {by} what set it off.
NEWS={
 "moves":["Nobody waited for you in “{it}”. {who} went ahead.","“{it}” has moved on by itself. {who} was tired of waiting.",
          "Word comes from {a}: “{it}” has gone a step further without you.","While you were busy with “{by}”, {who} made up their mind in “{it}”."],
 "ends":["“{it}” has come to its end without you.","You hear how “{it}” ended from somebody who was there."],
 "pushes":["Because of “{by}”, things have begun to move in “{it}”.","“{by}” was the push that “{it}” needed.",
           "{who} heard about “{by}”, and it was enough to get “{it}” going again."],
 "opens":["After “{by}”, people have started to talk about “{it}”. You can go and see for yourself now.","Because of how “{by}” ended, people will now talk to you about “{it}”.",
          "{who} has heard about “{by}”, and is ready to tell you about “{it}”."],
 "fades":["“{it}” has come to nothing. {who} went home, and the rest of them forgot to be upset.","Nobody took up “{it}”. By now even {who} tells it as something that nearly happened.",
          "“{it}” has fizzled out. At {a} they have moved on to other things.","The moment for “{it}” has passed. {who} says that it is for the best, twice."],
 "stops":["“{by}” has put an end to “{it}” before it could begin.","After “{by}”, there is no room left for “{it}”. {who} has packed it away.",
          "“{it}” was called off as soon as {who} heard about “{by}”."],
 "rises":["Something else has come up where “{by}” left off: “{it}”.","“{by}” has turned into something new. They are calling it “{it}”.",
          "Out of “{by}” comes “{it}”."],
}

RULES.update({
"faded":[
 G("What Nearly Happened","“{new}” came to nothing, and {who} has begun to collect what is left of it: two letters, a borrowed ladder and an apology that nobody used.",
  ("Help to give it all back","The ladder is the hard part. By the end {who} has been invited to three dinners.") ,
  ("Ask to keep the apology","It is a good one. You find a use for it within the month.")),
 G("Somebody Else’s Turn","A child at {a} has decided to finish “{new}”, since the grown people could not be bothered, and has drawn up a plan with a boat in it.",
  ("Be in the plan","You are the anchor. It is an important part, and it goes on until dark."),
  ("Tell the child how it might have gone","They listen to the end and correct two things. They are right about both.")),
 G("The Empty Chairs","A room at {a} was made ready for “{new}”. Nobody came, and the chairs are still standing in a ring.",
  ("Sit down and wait","Somebody looks in, and sits. By evening most of the chairs are taken, and nobody asks what it is for."),
  ("Put the chairs away","Under the last one is a list of who was expected. Your name is on it."))],
"stopped":[
 G("The One Who Was Ready","{who} had packed for “{new}”. Now that it has been stopped, they are standing at the gate of {a} with a bag and nowhere to be.",
  ("Give them somewhere to be","They are there before you are. It turns out they had been hoping for any reason at all."),
  ("Help them unpack","At the bottom of the bag is a present for somebody they have yet to meet. They leave it out on the shelf.")),
 G("A Complaint","Three people at {a} had bet on how “{new}” would end, and want to know who is going to pay now that it has not.",
  ("Settle it by a race","All three lose to a goose. The goose is paid in full."),
  ("Tell them that you will hold the money","You hold it for years. Now and then one of them comes by to look at it.")),
 G("Under a New Name","“{new}” was stopped, but the people who wanted it have not gone anywhere. They are meeting at {a} on washing days, and there is a great deal of washing.",
  ("Bring a basket and join them","They have learned something from the first attempt. This time there are jokes, and a lookout."),
  ("Leave a warning with the soap","The next meeting is a real washing day. The one after that is not."))],
})

# The writers with a voice of their own.
for pool in voices.gather("RULES"):
    for rule,texts in pool.items():
        RULES[rule]=RULES.get(rule,[])+texts
