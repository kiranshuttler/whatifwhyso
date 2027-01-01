# How to make a day of "What If, Why So"

One story a day, told in three Reels (Part 1, 2, 3), 30 to 50 seconds each. Parts 1 and 2 must end on a real cliffhanger.

## Cast
- **Whiskers** (W): white rabbit, round glasses, bow tie. The host. Tells the story.
- **Iffy** (I): curious girl with a question-mark curl. Asks what the viewer is thinking.
- **Yuso** (Y): wise old snail. Explains the clue or the science.

## Story rules
- True stories only: Indian history, geography, and old crime mysteries. Check every fact against at least two good sources (a museum, a journal, a court record, a national newspaper, an encyclopedia). Say "legend says" for legends and "nobody knows" when nobody knows.
- Crime: only old, well-documented cases. Never accuse a living person, never name victims or private people, no gore, no methods anyone could copy. Do not copy film scenes, film characters or songs.
- Avoid religion against religion, caste, party politics and disputed borders. Never draw a map of India or its borders. Treat faith, gods and human remains with respect.
- Do not draw real people's faces. Use figures seen from behind, or silhouettes.
- Simple words, short lines. Part 1: the strange fact, then a question. Part 2: a clue that seems to solve it, then a twist. Part 3: the answer, or why it is still open, then "What do you think?" and a true one-line teaser for tomorrow.
- The first line is the hook. Show the title from the first frame.

## Files
`episodes/YYYY-MM-DD-name/story.py` (lines, scenes, moods, sound cues, Instagram captions) and `scenes.js` (drawings). Start by copying the newest episode and read both files fully: they show every pattern. Reuse old drawings where they fit, but give each day its own setting and colours.

- `kit/art.js`: helpers (`seg`, `eio`, `back`, `lerp`, `cl`, `line`, `circ`, `ell`, `rr`, `lg`, `rg`, `glow`, `at`, `txt`), `sky`, `moon`, `town`, `wall`, `water`, `fish`, `palm`, `pot`, `iffy`, `iffyBack`, `yuso`, `laddu`, `spark`, `heart`.
- `kit/cast.js`: `whiskers`, hand props (`lantern`, `magnifier`, `umbrella`), `skull`, `bone`, `rangerBack`, `himal` (night, day, storm, old), `snow`, `hail`, `badge`, `stamp`, `cross`, `card`, `board`, `helix`. Add new reusable drawings here.
- `kit/engine.js`: `SC` scenes, `TR` transitions, `LN.id.t0/t1`, `wt(id,n)` = time of the n-th word, `ST`/`EN` = scene start/end, `say(speaker,t)` for lip sync, `title`, `nextPart`.
- Sound cues: pop, boom, sting, whoosh, wind, ding, low, stamp, step, crack, hail, heart, tick, bells. Moods: mystery, tension, wonder, calm, silent.

## Layout (1080 x 1920)
- Titles and labels between y=300 and y=1000. The profile grid cuts off everything above y=240 and below y=1680.
- "Part x of 3" sits at y=236 to 300. Keep big text below y=330.
- Characters stand at about y=1300 to 1410. Captions sit at y=1400 to 1560, so keep that band clear. Nothing important below y=1600 or right of x=980.
- `iffy` with `stand:1`: y is the hip, about 118 x scale above the feet. `whiskers` and `yuso`: y is the ground.
- Check that no label is hidden behind a character.

## Steps
1. `sh kit/setup.sh` once in a new workspace.
2. `python3 kit/build.py EPISODE 1 voice` (then 2 and 3), then `python3 kit/listen.py EPISODE`. Fix misread words with the "spoken text" field.
3. `python3 kit/build.py EPISODE 1 look` and open `build/p1/look.jpg`. Fix overlaps. Give times to see exact frames: `look 3.2 10.9`.
4. `python3 kit/build.py EPISODE 1 render` for each part (about 90 seconds each, one after another, in the foreground).
5. Set `COVER` in story.py: for each part, a moment in milliseconds when the title is complete and all eyes are open. Look at the frame before choosing it.

## Single videos
For one full video instead of three parts, set `SINGLE=True` in story.py and use only part 1 (see `episodes/extra-2027-01-01-honest-captain`). Name the folder `extra-DATE-name`, and do not add it to the dated list in PLAN.md. `ALIGN="near"` in story.py matches captions to the voice better when a line has several pauses. Stories about living people: only well-documented facts, fair to everyone, no faces, no guesses about motives, and leave families out.

## The week
Two scheduled tasks share this repo:
- **Making** (twice a day) makes one story for the next free date and stops once stories are made up to seven days ahead.
- **Weekly yes** (every evening) stays quiet unless it is Sunday or tomorrow's story is not approved yet. Then it shows Kiran every waiting story, asks for one yes, and posts from that chat.

## Status marks in PLAN.md
`[ ]` planned, `[~]` made and waiting for Kiran's yes, `[>]` approved and scheduled, `[x]` posted. Only the weekly task sets `[>]`, and only after his yes. Always `git pull --rebase` before changing PLAN.md, and push right after.

The order in PLAN.md matters: Part 3 of each story teases the next one on the list, so do not reorder stories that are already made.

Other stories depend on `kit/`. Add new drawings and options, but do not change how existing ones look or behave.

## Posting times
7:00 AM, 1:00 PM and 5:00 PM, India time. Part 1 ends with "Part two, coming today", Part 2 with "Part three, this evening".

## Files for posting
Instagram needs a public link to the MP4. Put each day's three files on the `media` branch, which holds only that day: make it fresh as an orphan branch and force-push that branch only. Never force-push `main`. Name them `YYYY-MM-DD-p1.mp4` and so on. Upload each part only shortly before it is posted, so the ending is not visible early.
