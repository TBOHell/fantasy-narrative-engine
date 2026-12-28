# Worldbook

A single-author fantasy world composer built on the Phase 38 SQLite schema. It runs offline using Python 3.11+ with SQLite 3.38+ and JSON support. Tested with Python 3.14 on Linux. The terminal and browser use only the Python standard library. The native editor additionally uses PyQt6 and Pillow. All three interfaces run locally.

## Native desktop editor

Run `python3 desktop.py` from source or `python3 Worldbook.pyz --desktop` with PyQt6 and Pillow installed. On Linux, `python3 install_desktop.py` adds launchers for Worldbook and Traveler to your application menu and desktop. It points to this checkout, so rerun the installer if you move the folder. Launching again activates the existing editor. No browser, server or network connection is needed.

The map takes most of the window. Click a place to read about it, scroll to zoom and drag to move.

- **New world…** opens the settings. The five main ones are at the top and the rest are folded away in groups. **Surprise me** makes a random world in one click, and asks first only if you have unsaved writing or story choices.
- **Contents** lists every story, place and event. The search box (Ctrl+F) looks through names and texts.
- **Read** shows the chosen page in sections that fold. Sections you open stay open on the next page. The arrow, or Alt+Left, goes back.
- **Long stories** and **Write** are the other two tabs.
- **Map options**, below the map, chooses what the map shows and explains the lines.
- **More** has Back to the world before (Ctrl+B), New terrain, Change one detail, Read everything as text, Export and Full screen (F11). Export saves the map as PNG, the data as JSON or your writing as Markdown.

Worlds from before map generation retain their original content. Generate a new world for the current terrain features. The browser still supports viewing older schematic atlases. The desktop editor requires the optional GUI dependencies and has been tested on Linux.

## First world

From the unpacked source folder run `python3 play.py`. With the standalone download use `python3 Worldbook.pyz`. Windows users can substitute `py -3` for `python3`.

Type `graph` to inspect the paths a reroll follows. Type `market` to change the neighboring settlement and goods. Type `practice` at the prompt to change the local custom. Try `maker` to change who the ferry keepers credit with building the ruin. The builder's actual identity stays open. Type `trace` to inspect the selections, `save` to accept, or `quit` to close. Rerolling creates a preview. Save again to make a new revision.

For the local browser interface run `python3 studio.py` or `python3 Worldbook.pyz --browser`. The app opens a loopback URL. If no browser opens, use the printed address. Stop it with Ctrl+C. The left form starts a new world. Save the current preview before leaving it. The latest 100 browser previews are kept in memory during the session.

## Examples

```sh
python3 play.py --mode quiet --seed orchard --title "River House" --people "The ferrymen"
python3 play.py --mode mystery --seed glass --godless --save --once
python3 play.py --list
python3 play.py --open PROJECT_ID --reroll maker --save --export account.json --once
```

Replace PROJECT_ID with an ID from the list. Use a fresh export filename. All interfaces use ~/worldbook.sqlite3 by default. Use --db to choose another fresh database. Keep historical research databases separate. JSON downloads include a snapshot and a generation trace. They are inspection copies. Reopen the project from its database to continue editing.

## What is implemented

* Woven, quiet, mystery and mythic briefs use a small original set of details. The original details cycle through four variations. Each market has six possible neighbors. The brief fixes the slot patterns and a seed selects their details. The lower-level composer also supports weighted choices across eligible families and patterns.
* The interpreter handles the 13 starter patterns using explicit bindings, grants and bounded effect templates. The terminal and browser expose a subset. See tests/test_prototype.py for examples including event timing, author policy, optional holds and local law exceptions.
* The sampler uses SHA-256 over compact sorted JSON for [version, seed, slot, stage, counter] in UTF-8. Candidate keys sort lexically. The first accepted digest modulo the weight sum is mapped through cumulative integer weights. There are at most 32 attempts. Reroll offsets wrap around the selected detail list. Reproducibility assumes unchanged definitions, details and code. Project and revision IDs are independent of the seed.
* Accepted snapshots and traces live in SQLite. Branches and manual edits are available through the Python repository. Initial acceptance creates the project and populated revision atomically. Later writes verify the base revision. Earlier revisions remain readable.
* Supported semantic rules include inherited deity restrictions, protected records, reserved builders, attributed accounts, opposite assertions, state conflicts, qualitative topology laws and overrides, event phases, and precedence cycles.

## Current boundaries

This is a local prototype with trusted author access. The browser is intended for a single local user. The author projection uses templates and includes author knowledge. No public reader permissions, procedural history simulation, general law language, free-text reasoning, policy release workflow or complete editing UI are implemented. The starter briefs do not cover every catalog pattern. See the [Phase 38 research checkpoint](PHASE_38.md) for the original design, schema, research and import manifest.

## Verification

Run `python3 -m unittest discover -s tests -v` from this folder. Run `python3 package.py` to create Worldbook.pyz and Worldbook-source.zip in the parent folder.

## Connected worlds

Run `python3 Worldbook.pyz --mode woven` or select Woven in the browser to combine all seven premise slots, a neighboring settlement, trade, and a seed fair. Older saves keep their original graph. Generate a new world to use this version.

* The new local authoring layer uses the existing locations, practices, routes, exchanges and derived_from links. No schema migration or catalog reseed is required.
* A deterministic selection among 72 community responses uses the actual local premise. Six trading partners carry distinct goods. Each of 24 pairings between a good and a custom has its own local use. The combinations are authored possibilities. A story about a builder remains a claim.
* In the graph view each level is the shortest number of dependency links from a source. Rerolling a source rechecks all downstream records. The engine reconstructs the candidate from its brief, verifies the affected graph and copies only the allowed changes. Identical results may remain unchanged. Modified dependencies and locked changes can block a reroll.
* Each brief includes a home and a trading partner. New Woven worlds also include a milling community. Conditions are qualitative. The seed fair is a practice, not a calendar simulation. Preserve the ordering of the custom options in world.py when extending the corresponding lists in catalog/crafts.json.
* Run `python3 samples.py` to export a static, interactive comparison of several generated snapshots to the parent folder.

## Shared history

Woven is now the default for new worlds in both interfaces. Use `history` to cycle through four seed fair histories, or `charter` to try the other reform for the current history. Both actions preview changes. Choose Save revision or type `save` to keep them. Existing projects retain the features of their original brief.

The fair calendar orders an incident, the founding of a shared institution two years later, and a charter revision ten years after that. Year 40 is the present. The growers and traders each offer a claim linked to its speaker. The founding follows the documented incident. Neither claim supplies its cause. Reforming the charter changes practices among growers, millers and traders. This is a finite set of authored histories and consequences, not an autonomous historical simulation.

## Regional atlas

Run `python3 Worldbook.pyz --browser` and generate a new world. Map size selects 5, 8 or 11 points of interest. Choose a pin or a place in the list to inspect objectives, or select an actor to highlight their sites. Use the connected places and linked goals to navigate. Rival factions, uneasy truces and open war give the guide and traders competing intentions at the crossing. Other settings give them cooperative goals. Story themes add investigation objectives.

Complete and Reopen update a preview. Save the revision to keep progress. A reroll reopens a completed objective if its target name, owner name or briefing changes. Relationships are advisory and do not automatically complete other objectives. Download map creates an offline interactive reader with the current status. Use the running studio to change progress. The JSON export includes snapshot records and atlas metadata in the generation trace. Older saves remain readable without a map.

The atlas is a regional schematic. Terrain is illustrative, paths can be explored in either direction, and travel time and territorial control are not simulated.

## Writing around the map

Select a layout in World controls. Mountain divide uses one pass between two regions. Island chain uses sea lanes. Two realms & a narrow border funnels travel through a single crossing. Open country has alternative routes. The layouts draw on familiar fantasy cartography and use original place names, routes and terrain.

Population sets the number of featured contacts per location to one, three or five. Each opening scene is a writing prompt connecting a local character with a neighbor. Your characters and Your story & lore are separate free-text fields for each location. Save world & writing commits all pages with the current world. Rerolls keep your prose at its original map slot even if you change a market or landmark name. Check any names in your own writing after rerolls. Generating a new preview starts a different world. Save before switching. Download map includes saved author material, so review it before sharing.

The generated cast uses graph entities. Characters you type and the written premise remain author notes and are not parsed automatically. Existing saves without a map remain unchanged.

## Terrain and discoveries

Choose a land formation and sea level. Terrain is a 216 × 140 seeded height field with shaded relief, 250 m contour intervals, drainage and paths that account for slopes and water crossings. Paths express narrative connections, including possible ferries. The world layout describes the travel network. Match layout uses a related land formation. Randomize terrain recomputes relief and placement while retaining the world and its writing.

Switch on Environments to compare a single landscape, broad regions or tightly packed contrasting environments. A selected home environment takes priority. The border premise describes why contrasting environments coexist.

Diamonds mark small route stories connected to an objective. Stars are independent discoveries placed in open terrain. Each has its own writing page. Set Independent discoveries to None for an atlas without them.

## Local sites and continents

Every major place has its own smaller sites to explore: always a signature site, a cave system with named chambers and a shrine, plus others such as watchtowers, saltworks, gardens and dens. Sites per major place selects 3, 5 or 8. Each site belongs to a local faction, names a contact who lives at the parent place, supports one of that place's objectives and has its own writing page. Selecting a place draws lines to its sites. In the desktop editor their names appear as you zoom in, and Small places, under Map options, hides them.

Continental interior and Continental coast fill the frame with land that carries on past the map. Rivers and roads leave through its open edges. Continental interior is the default for new worlds. Random island formation keeps the earlier behavior, and Random · all formations draws from both. Worlds saved before this version keep their original map and have no local sites.

## Stories, ties and clues

Every world has one main story and a regional story for each environment. The banner above the map states the main story in a few sentences, a gold path numbers its four steps, and each regional story is titled on its own ground. Stories come first in the place list and have their own writing pages.

Environments and creatures are fitted to the land. Marshes settle in low wet ground, dunes in dry country, tundra to the north and peaks on the heights, and each region's lair and curiosities are placed inside it. Grounded worlds replace every magical creature with an ordinary cause, and tell the story as a rumor.

Residents are tied to one another by family, debt, rivalry, trust, suspicion and teaching, and many side with a faction. Clues at local sites lead to discoveries and to other settlements. Relationships sets how dense this web is. Selecting a place draws its ties on the map, and All ties between people, under Map options, shows the whole web. Situations such as a divided family, a go-between or a chain of debts are worked out from the stored links rather than written in advance. New terrain keeps all stories, names and ties. Worlds saved before this version are unchanged.

## Environments, regional stories and daily life

There are 20 environments and 100 regional stories, five for each environment. A regional story says what came before it and how people live with it, so it can be felt in more than one place.

`lore.py` adds daily life to each place: how people make a living, an ordinary day, what they remember and what worries them.

Places and people go by what they are, such as the Ink Market or the patient night porter, so a story can be moved into another setting. Low and grounded worlds use stories with ordinary causes.

To add a regional story, add a `tale` to `regions.py`. `environments.py` and `outlands.py` hold the environments.

## Living in harsh lands

Deserts, salt flats, tundra, marshes, fungal forests and ten other harsh lands each have three ways of surviving there: two fantastical, one strange but possible without magic. People herd shadows for shade, lend water to the sky, or drink fog from boards shaped like a beetle's shell. A world gives each of its harsh lands one way, and the way runs through everything around it: the description of its towns, their work and customs, what strangers get wrong, what neighboring towns buy from them, one event across three places and one small scene. In Traveler you can ask people how they survive.

Two controls choose them. "How people survive in harsh lands" matches the kind of fantasy by default, so grounded and low worlds only get ways without magic; it can also be set to fantastical, strange but possible, or ordinary. "One way that has to be there" picks a way and puts its land into the world. Worlds saved earlier do not change. To add a way, add a row to `ways_hot.py`, `ways_cold.py` or `ways_wet.py`.

## Small stories

Many local sites hold a small story of their own, marked with a gold disc on the map and ❧ in lists. Small stories never touch the main story, a faction or an objective. Each one has a hook, a resident who asks for something, a truth that stays hidden until you choose Look closer, two endings that both cost something, and the sort of character it would test. Every site also has its own writing page.

There are 88 in `sidestories.py`. 64 fit anywhere and each environment has two of its own. A world tells each story at most once. Grounded worlds leave out the magical ones, and worlds without gods leave out the one about a god. Sites per major place sets how many appear: at least one, two or four at each place. To add a story, add a row to `TALES`; caves also need a line in `ROOMS`.

## Discoveries, connections and events

Each independent discovery has a story of its own in `wilds.py`: what is asked for, what is really going on, two ways it can end, and what grows out of it. Smaller spots around it carry their own short stories.

Smaller places can point to somewhere else through a mention, an object or a person you may meet (`echoes.py`). The control Links between small places sets how many.

Every place on the map has at least five events, and major places have more. The Events control raises the minimum to seven or ten; there is no upper limit. An event can happen in many kinds of place, uses the people and places already there, and may lead to another. To add one, add a row to `EVENTS` in `happenings.py`.

## Themes and story turns

`motifs.py` holds 200 patterns that recur across fantasy: 50 themes, 60 story turns in five stages, 30 kinds of land and 60 place features. They are written as ideas and story beats, with no characters, places or names taken from any existing work.

Themes and story turns sets how many appear, and Main theme lets you choose the theme or leave it to the seed. Any theme can lead any world and any turn can land in any story. Some lands and place features need suitable ground, and grounded worlds leave out the magical ones.

Swap for another changes one theme, turn, land or place feature and leaves the rest of the world alone. Swaps are saved with the world and survive a terrain change. Worlds made before this feature stay as they were.

## Compile all

Compile all gathers every story, place, event, tie, map and detail into one document. On the desktop it is a button at the top right, or press Ctrl+Shift+E. In the browser it is a link beside Export JSON, and downloads a single web page.

## Long stories that change each other

The Long stories tab of the desktop program holds stories in several steps. Each step gives two choices, and each story has three endings, one of them hidden.

- **Conditions.** A story, a step or a hidden ending can be closed until something else has happened: an event settled, a small story finished, another long story ended in a certain way, the main story reached a certain step. A closed story says what it needs and has a button that goes there.
- **One story affects another.** An ending can open a story that was closed. Every story stays in the world until you play it, and nothing moves by itself.
- **One becomes another.** Some long stories follow an earlier one, however it ends. Shorter ones grow out of what two finished stories have in common: a person, a place, a tie, a side.
- **Taking back.** Any choice can be taken back, together with whatever depended on it.

Only the list of choices is saved, in the record `progress`, together with what each one set off. `journal.py` works out the rest. To add stories, add a row to `SAGAS` in `sagas.py`, or a text to `RULES` or `NEWS` in `aftermaths.py`.

`journal.py` also has a world that moves without the player, where stories fade, are stopped or go on alone. It is tested but not offered in the controls yet.

The browser version can generate these stories and compile them into a document, but cannot play them yet.

## Writers with a voice of their own

Some of the long stories, events, small places, follow-up stories and links between places come from three writers, each with a manner of telling. The manner was learned from two older books each; the stories, people and places are new.

- **The saga teller** (`voice_saga.py`): short, dry and fateful, after *Grettir's Saga* and *Kwaidan*.
- **The town gossip** (`voice_gossip.py`): nosy, amused and exact about money, after *Lud-in-the-Mist* and *Strange Stories from a Chinese Studio*.
- **The evening storyteller** (`voice_evening.py`): gentle and a little homesick, after *The King of Elfland's Daughter* and *Phantastes*.

“Who tells the stories” in the controls keeps a world to one of them. Then nothing from the others is used, that writer’s own stories come first, and the plain ones that belong to nobody fill the gaps. The default is all of them, mixed.

To add a writer, write a file with the same seven lists, add it to `VOICES` in `voices.py`, and give it the sentences a journey needs in `narrators.py`.

**Word gets around.** One in three small things you settle, at a small place or in a meeting, is heard about in a nearby town, and something small comes of it there.

## Traveler, a text story to click through

Run `python3 desktop_traveler.py`, or `python3 traveler.py` in a terminal, or start Traveler from the application menu after `install_desktop.py`. It is text only. You are a traveler with an errand, in a world the engine makes up when you set out, and every page offers a few numbered choices.

- **Every journey is a new world.** What you know shows a word for it. Give that word to New journey, or to `--seed`, to walk the same world again.
- **One narrator.** At the start you choose who tells it: a plain teller, the saga teller, the town gossip or the evening storyteller. The stories and the sentences between them keep to that voice.
- **Clear pages.** A scene says who is there and what is wrong, a choice says what you will do, and the next page says what you did and what came of it.
- **What is in it.** The main story in steps, long stories, events, small stories, meetings with people, and what follows from all of them. The main story asks you to live in the world between its steps, but not to see everything.
- **Keeping it.** The journey is saved after every click. The one before it is kept too. Save as text writes down everything that has happened.

People can be asked why life is as it is in their land: what is scarce, what they fear losing, how they marry, settle quarrels and get through a bad year. Some towns have a quarrel that only their land could start. In the evening the errand comes back to mind, and work that takes the night ends in the morning.

You can also choose what kind of story it is before you set out: an epic quest, a cozy tale, a gothic one, court intrigue and eight others, or leave it open. The choice leans and does not fence: such stories come first and most often, and others still turn up where they fit. `genres.py` describes the kinds, `genre_fits.py` says which stories are at home in which, and `research/fantasy-genres.md` is what it is based on.

When you set out you choose whose story it is. In your own, the errand is the plot: it puts pressure on you along the road, people who knew you before turn up, and what you walk away from comes back later. In other people's, your errand stays in the background and you step into the lives you meet. The scenes of the first kind are in `traveler_lead.py`.

`traveler.py` decides what is on a page, `narrators.py` has the narrators’ sentences and `traveler_words.py` the errands, `outcomes.py` says what comes of each piece of work, and the engine does the rest.

## Meetings

Every place has at least one small human scene, and every town has four: an argument, a debt, somebody long lost. Each shows what you see, what is behind it, two ways to act and what stays afterward. They are in the place panel of the desktop program, in the browser, in the compiled document and in Traveler. To add some, add a row to `meetings_love.py`, `meetings_home.py` or `meetings_others.py`, or to `genre_scenes.py` for one that belongs to a kind of story.
