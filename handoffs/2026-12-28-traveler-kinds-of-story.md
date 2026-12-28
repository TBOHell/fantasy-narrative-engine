# Handoff, 2026-12-28: Traveler, choosing a kind of story

The user asked for the helpers to finish, then for a handoff, then to stop. Nothing is running.

## Where things stand

On `main` and pushed:

- A player may choose a kind of story (genre) before setting out, or leave it open. Twelve kinds, in `genres.py`. It is a strong lean, not a filter.
- `genre_stories.py` (32 long stories), `genre_scenes.py` (64 small scenes, 8 for each of eight kinds), and `genre_fits.py` (which title is at home where; generated, do not edit by hand).
- `moods.py` puts up to three long stories of the chosen kind first.
- New with this handoff, in `traveler.py` and `traveler_words.py`:
  - At each place, scenes and events of the chosen kind are listed first (`things`).
  - The page of reasons for travelling shows at most six and "Surprise me". Those that suit the kind come first, and "Surprise me" picks from them (`why_go`, `traveler_words.SUITS`). So far only gothic (house) and mystery (blame, sister) have one; the other ten names in `SUITS` are skipped until their errands exist.
  - "And what else?" pages show four things instead of seven.
  - A small place inside a larger story closes once that story is decided (`finished`), so the cooks of The Endless Feast no longer wait for a cancelled wedding.

## Why the errands matter

Two blind readers read twelve journeys of thirty pages. They named the right kind first in only about 3 of 12 (hope, comic, partly voyage). The errand coloured everything, and it was chosen without regard to the kind: the inherited house reads as gothic, the strongbox as mystery. The changes above have NOT been blind tested yet.

## Next step: put in the ten new errands

Four Codex helpers wrote them. They are in `genre-work/errand-drafts/`, with their briefs and an example:

| File | Kinds |
|---|---|
| `e1.txt` | epic, comic, grit |
| `e2.txt` | sword, tale, hope |
| `e3.txt` | court, cozy |
| `e4.txt` | folk, voyage |

Checked by script only: all ten parse, have the same `ERRAND` keys as the existing errands, three stages, 3x4 traces, five answers, six scenes, matching marks, labels under 75 characters, no dashes. **Nobody has read them yet.** They are not in the game.

1. Read all ten against the writing rules below.
2. Put them in a new `genre_errands.py` and merge into `traveler_words.ERRANDS`, `TRACES`, `ASKED` and `traveler_lead.PRESS`, under the same keys as in `SUITS` (epic, comic, grit, ...).
3. `tests/test_traveler.py`, `test_every_errand_and_past_can_be_the_story` uses `pasts[n]`; there are 6 pasts and there will be 15 errands, so it needs `pasts[n%len(pasts)]`.
4. Run all tests, then the blind test again, then push and tell the user.

A reader's idea worth trying: let people at a stop recognise the errand (the key, a name), so that it touches local troubles.

## Tools, all in this folder

- `bash handoffs/all_tests.sh`: every test, six at a time, a few minutes. Do not edit project `.py` files while it runs.
- `python3 handoffs/genre-work/blind.py EMPTY_FOLDER`: twelve journeys for blind readers; the key is written beside the folder. Give readers `blind-reader-task.txt` and only that folder.
- `python3 handoffs/genre-work/share.py` (from the project folder): how much of what a player meets first is at home in the chosen kind.
- `python3 handoffs/genre-work/build_fits.py`: writes `genre_fits.py` again from the readers' sortings in `sortings/`.

## After that

From the writing research, in order:

1. People with a want and a mistaken belief.
2. Disputes with three or four sides.
3. Slow consequences.

Stories that go wrong, relationships that change, and a mood for each world are done.

Also open:

- More hard events for dark and bleak worlds (only 16).
- Blind test of a journey with an errand of one's own: "does the character still feel like a camera?" (promised to the user).
- The three kinds of journey should be completely different. "Your own story" is built, the observer is not, and "Other people's" needs more of its own.
- Magic visible early where there is magic, and plain explanations where there is none (leaks at `scenery.py` lines 63, 64, 66, 112).
- Stories that jump without a link (the fire in The Summer Guests).
- Small: "Tonight" and "Every evening" on afternoon pages (the horn); "help somebody first" shown right after helping; "Today nobody may speak until sunset" on evening pages; the creature at `voice_evening.py:233` is a boy; the purse "fastened with a penny" repeats; the bath-ticket joke in somber moods; shorter text on revisits; the second half of the 192 large discoveries still needs its clarity rewrite.

## What the user decided

- The kind of story is optional, and other stories may still happen if they make sense to the larger story.
- No romance anywhere. Love between family, friends, old couples and for the dead is good.
- The player's character is ambiguously gendered and aromantic. The text never announces it.
- Not every world needs the same number of each type of story. Cozy worlds stay cozy.
- Readers are judged on whether their picture makes sense in the story, not on exact facts. Mysteries may stay open or unfold slowly.
- Point-and-click feel, without images. New controls stay out of sight until wanted.
- Keep GitHub updated.

## Writing rules in use

- A scene says who, what is wrong and why. A choice is an exact action: verb first, at least four words, under 75 characters, no final period. The result says what happens.
- Plain words, American spelling, curly quotes, no dashes, no weekday names, general names instead of invented ones, grounded low fantasy.
- `{who}` and `{other}` are "they". The player is never he, she, sir or madam.
- Sad but human: no gore, no purely evil villains.
- One to nine choices on a page.
- Old saves must keep loading. New random choices use a `Random` of their own, seeded from the world.
