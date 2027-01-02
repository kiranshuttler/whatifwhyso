# How to make a day of "What If, Why So"

One story a day, told in three Reels (Part 1, 2, 3), 30 to 50 seconds each. Parts 1 and 2 must end on a real cliffhanger.

## Cast
- **Whiskers** (W): white rabbit, round glasses, bow tie. The host. Tells the story.
- **Iffy** (I): curious girl with a question-mark curl. Asks what the viewer is thinking.
- **Yuso** (Y): wise old snail. Explains the clue or the science.

## Kiran's decisions on 2 January 2027 (these come before anything older in this file)
- **One full film per story. No parts.** Split into parts only when a film would be longer than 3 minutes. (Instagram recommends Reels to new people only up to 3 minutes.)
- **HOLD on the Tamil, Telugu, Kannada and Hindi voices (Kiran, 2 January, 9 PM: "Voice doesn't seem natural").** Do not voice, render, ask about or post films in these four languages with the voices in `kit/indic.py`. Until a new voice is set up here, make the English film and write langs.py, and stop there. The chat where the films are made is choosing the new voice with Kiran.
- **Popular Indian stories first.** "What if Karna said yes?" got the most views of all films: famous people, a famous moment, one changed choice, real emotion. Choose stories that everyone in India already knows.
- **Every film in five languages:** English, Hindi, Tamil, Telugu, Kannada. Same drawings, own voice, own words on screen in the language's own script.
- **Everyday spoken language**, the way people talk at home, not textbook language. Use the name people really use there: தர்மர், ధర్మరాజు, ಧರ್ಮರಾಯ, युधिष्ठिर.

## Languages
1. Write story.py in English first, with `cues=lambda g,s,T,W:`. Use `W("line",n)` in cues and `wt('line',n)` in scenes for every moment that must hit a word.
2. Write langs.py like `episodes/2027-01-02-dice-refused/langs.py`. For each language: `lines` (every line id), `text` (words on screen), `series`, `caption` (Instagram). Put `[n]` before the word that matches the n-th English word used in a `W` or `wt`, in rising order.
3. Words on screen go through `tx('key','ENGLISH')`. Leave 155 px between title rows in other languages, because letters hang below the line, and look at a title close up.
To redo only some scenes of a finished film: `ONLY=0,1 python3 kit/build.py EPISODE 1 render`.
4. `sh kit/setup_indic.sh` once (voices, about 5 minutes), then `python3 kit/build.py EPISODE 1 voice --lang ta` (also te, kn, hi), then `python3 kit/listen_indic.py EPISODE 1 ta`. Below 0.8 on a line of three words or more: read what it heard, and reword or split the line. Then `look --lang ta` and `render --lang ta`.
5. Read each line aloud in your head as a local would. Avoid words that are insults in that language (Telugu "na kodaka", Kannada "nan magane"). Speak of gods and elders with the respect people use at home.
6. Speakers with a voice in every language: E, KR, KA, KU, YU, DU, SH, DR, VY (in `kit/indic.py`). Add a new one in all four languages.

## The concept (read this first)
Kiran said it plainly on 1 January 2027: the channel is **What if**, and it needs **imagination**. A true story with a "What if" line on top is a documentary, and he found it boring. Older Reels that fit: what if the monsoon forgot its way, what if satellite clocks were one second off, what if the Delhi iron pillar rusted.

Every story changes ONE impossible thing about the world and then plays it out:
1. **What if:** the impossible change, shown in the first three seconds, not explained.
2. **Then:** three things that happen because of it, each bigger than the last. We see them happen, and someone we care about is at risk.
3. **Trouble:** the change goes too far. Something the characters want is now at risk.
4. **Twist:** a surprise the viewer did not guess.
5. **Why so:** ONE real fact, in one or two lines, that says why our world is not like this. This is the only documentary part.
6. **Your turn:** a question that makes people write their own "what if".

**Tone: serious, dramatic, emotional.** On 1 January 2027 Kiran called a funny cartoon version (`extra-2027-01-02-mind-screen`) too silly and childish. No slapstick, no joke voices, no gags. Think of a short film: big stakes, hard choices, real feelings, a twist that hurts or surprises, and a last question that people will argue about.

**Look: film style.** Use `kit/epic.js` (see "Film style" below), not the cartoon drawings. Whiskers, Iffy and Yuso stay out of serious stories unless Kiran asks for them.

**Copy `episodes/extra-2027-01-02-karna-yes`**: its script, pace, look, music and captions.

Test before drawing anything: if the script still works after you delete the "what if", it is a documentary. Start again.

One film of 75 to 110 seconds: hook, the famous moment, the changed choice, joy, then it goes wrong, the worst moment, why so, and a question people will argue about. Only if a story needs more than 3 minutes: three parts, each ending at a cliff.

## Story rules
- Themes: the Mahabharata and the Ramayana first, then Indian history, geography, old crimes and mysteries, science.
- The epics: tell them with respect. Show gods calm and dignified, never as a joke, and never change what they stand for. Say "in the story we know" before the change, and name the book and part for the real fact. Popular versions differ from Valmiki and Vyasa: check which one a detail comes from.
- The imagined part must be clearly imagined. The "why so" fact must be true: check it against at least two good sources.
- Never put a real living person in an invented scene. Use made-up people or objects that come alive. Real cases only from long ago, with no gore and no blame.
- Do not copy films, film characters or songs. Avoid religion against religion, caste, party politics and disputed borders. Never draw a map of India or its borders. Treat faith, gods and human remains with respect.
- Do not draw real people's faces.
- Simple words, short lines. Show the title from the first frame. Part 3 ends with a one-line teaser for tomorrow's "what if".

## Film style (`kit/epic.js`)
Start scenes.js with `epicMode();` (film captions and titles). One film runs 75 to 110 seconds.
- `man` (full figure: `who` karna, krishna, arjuna, duryo, bhima, yudhi, nakula, sahadeva, or your own colours; `back`, `sit`, `walk`, `cape`, `crown`, arms with `reach`), `bust` (close-up face: eye, brow, smile, open, tear, veil, beard), `bowDown`, `hand`.
- `lit(c, draw, {rim, dx, dy, a})` puts light on one edge of a dark figure. Use it for every person. Light must come from the side where the sun or lamp is.
- Places and props: `eSky`, `eSun`, `rays`, `streaks`, `ridge`, `army`, `arrows`, `chariot`, `horse`, `wheel`, `bowShape`, `gada`, `throne`, `tent`, `torch`, `diya`, `trees`, `rain`, `petals`, `dust`, `embers`, `haze`, `foot`, `grade`, `flash`, `mukut`, `gtxt`.
- Added for Abhimanyu (`episodes/2027-01-04-abhimanyu-way-out`, the first three-part film: copy it for the part label, hooks and end cards): `wheelTop` and `vyuha` (rings of soldiers from above and from a hill), `stoneRings`, `stoneWall`, `lady` (woman, full figure), `bustBack`, `pasa` (long dice), `partCard` (PART TWO / coming today), `bust` options `vc` (veil colours, `VEIL.gold`), `htop` (hair without a crown), `plain` (no jewellery).
- Names already used in the kit (`ground`, `TH` and others) cannot be declared again in scenes.js: the page stops with "already been declared".
- Voices: E storyteller, KR, KA (men), KU (woman), AB (young man), DU (proud king). Write Indian names as `{Karna}` in the spoken text and add new ones to NAMES in `kit/tts.py`.
- Music: moods `e_open`, `e_krishna`, `e_twist`, `e_rise`, `e_war`, `e_glory`, `e_sad`, `e_none`.
- Crowds and shadows never get grinning faces.

## Files
`episodes/YYYY-MM-DD-name/story.py` (lines, scenes, moods, sound cues, Instagram captions) and `scenes.js` (drawings). Start by copying the newest episode and read both files fully: they show every pattern. Reuse old drawings where they fit, but give each day its own setting and colours.

- `kit/art.js`: helpers (`seg`, `eio`, `back`, `lerp`, `cl`, `line`, `circ`, `ell`, `rr`, `lg`, `rg`, `glow`, `at`, `txt`), `sky`, `moon`, `town`, `wall`, `water`, `fish`, `palm`, `pot`, `iffy`, `iffyBack`, `yuso`, `laddu`, `spark`, `heart`.
- `kit/cast.js`: `whiskers`, hand props (`lantern`, `magnifier`, `umbrella`), `skull`, `bone`, `rangerBack`, `himal` (night, day, storm, old), `snow`, `hail`, `badge`, `stamp`, `cross`, `card`, `board`, `helix`. Add new reusable drawings here.
- Invented people and the big screen (`kit/cast.js`): `cric` with `face:{mood}` and `skn`, `pface`, `bucket`, `bigscreen`, `dots`, `bolt`. Extra voices in story.py: P, B, U, Z. Extra sounds: zap, bonk, cheer, ha.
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
One story a day, five films, India time: English 7:00 AM, Hindi 10:00 AM, Tamil 1:00 PM, Telugu 5:00 PM, Kannada 8:00 PM, unless Kiran gives other times.

## Files for posting
Instagram needs a public link to the MP4. Put each day's files on the `media` branch, which holds only that day: make it fresh as an orphan branch and force-push that branch only. Never force-push `main`. Name them `YYYY-MM-DD-story-en.mp4`, `-hi`, `-ta`, `-te`, `-kn`. Upload each film only shortly before it is posted.
