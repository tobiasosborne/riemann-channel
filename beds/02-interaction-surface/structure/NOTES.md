# Structure: a section through the repository

`build.py` reads the repository and writes `surface.html` (6.9 MB, one file). The page layout
lives in `surface.src.html`, and `build.py` pours the data into it. Run `python3 build.py`
from this folder. It takes about 4 s and is safe to re-run while other beds are being written.

## The idea (written before building)

Draw the repository the way an engineer draws a building cut open: a **section**. A horizontal
ground line is the lab book, its sections laid end to end in the book's own order. Above the
ground stand the 637 stated results, each one a small brick. A brick sits exactly as high as
the longest chain of other results beneath it. A result that rests on nothing lies on the
ground; a result resting on a result resting on a result stands three bricks up. So the skyline
*is* the dependency structure, with no lines drawn: towers are long chains of reasoning, flat
stretches are results that stand alone. Below the ground, under the part of the lab book each
file feeds, lie the files themselves in three layers: the written notes, then the code, then
the raw output (numbers, tables, pictures). Files that nothing in the lab book reaches are
heaped at the far right, and the project's own bookkeeping (logs, plans, the register) stands
at the far left. The hairball is avoided by never drawing the whole network: position carries
the structure, and lines appear only for the one thing you are pointing at, as a single thread
(down to everything it rests on, up to everything resting on it, down again into the notes and
code it came from). Zooming is continuous: the whole section first; then a stretch of the lab
book whose bricks gain names; then a single brick grown large enough to hold its own
statement. The margin holds the full text.

**What changed while building.** The section is 1,040 world units long and 40 deep, a 26:1
strip that would be a hairline on any screen. So the page **wraps the section into lines like
a page of text**. Each line has its own ground, and the wrap is recomputed for the window's
shape (five lines on a laptop, seven on a phone). Following a thread in the drawing alone was
still hard where it crossed lines, so the margin also draws **the thread alone**: a small clean
picture of just that result's chain, using the same height rule.

## The three scales, as built

1. **Whole** (first frame, untouched). Every result and every file at once: 637 bricks,
   2,413 tracked files plus the garden, wrapped into lines under chapter brackets ("03 What the
   Riemann Hypothesis Has Become", "04 The Riemann Channel", …) taken from the book's own titles.
   The margin is the "how to read" key, with counts.
2. **A part**: click a section's ground, or zoom. The bricks become paper slips with their
   names, and faint lines fade in that join each slip to the slips beneath it in the same
   section. The band under the ground grows into the section's title in large type. The files
   gain their names. A map of the whole appears in the corner with a red frame on where you are,
   and the running head reads *the whole repository › 08 … › 08h …*. Each place in that line is
   a link back out.
3. **Reading**: click a brick twice, press Enter, or keep zooming. The slip grows to hold the
   result's statement from the register. The margin gives the statement, its height, how many
   results rest on it, the thread drawn alone, what it rests on (↓) and what rests on it (↑) as
   walkable lists, the files it is written out in, and **the lab book's own text for it**: the
   LaTeX environment with its proof, typeset with KaTeX as MathML using the book's own macros
   from `report/macros.tex`. Files at this scale show their first lines inside the block; the
   margin carries the opening of each text file.

One gesture out at every scale: `Esc`, the first link in the running head, or the corner map.

## What each mark encodes

| mark | encodes |
|---|---|
| a brick | one row of `db/claims.tsv` (637). All bricks are the same size. |
| a brick's height above its ground | the longest chain of `deps` beneath it (0–7) |
| a brick's left-to-right place | its section, in the order of `\include` in `report.tex`; inside a section, placed over the bricks it rests on (a few passes of averaging) |
| a brick's fill | status, by fill and never by colour: solid ink = proved here (266); solid blue = found by computation (57); open outline = taken as given, cited (106) or assumed (38); half-tone = not finished: argued in outline (145), open (13), guessed (3); open and struck through = shown false (9) |
| black ground segment | one lab-book section (75); width = room for its widest row of bricks or its files |
| dotted ground | a column that is not a lab-book section (bookkeeping, unreached folders, the garden) |
| a block under ground | one file. Its width is fixed. Its height is a third of a brick for every tenfold in size. |
| a block's layer and colour | warm grey = written note (`.md .tex .html .bib`); blue = code; pale blue = raw output (everything else, pictures included) |
| a block's paleness | how many steps of mention lie between the file and its section (1 step = full tone; 4 or more = pale; never reached = palest) |
| which column a file is in | its "home". The section that names it, or that it names. After that, follow mentions downward only: the files those files name. Where several sections compete, the one with the most mentions wins. |
| the vermilion thread | the pointed-at item's links: for a result, every result beneath it, every result above it, and the files named in its `proof`/`review`/`note` columns plus what those files name; for a file, what it names and what names it |
| faint grey lines (scale 2 only) | `deps` within one section |

Blue is spent on one meaning, computation: computed results, code, raw output. Vermilion is
spent on one meaning, the thread you are following. Everything else is ink and paper.

## What the picture says (all computed by `build.py`)

- 211 of the 637 results stand entirely alone: nothing beneath, nothing on top. 357 lie on the
  ground. The tallest stack is 7.
- 498 reliances, 214 of them between different sections.
- 1,233 files are reached from the lab book by following mentions down; **1,133 are never
  reached**: most of `notes/rtp-round-2/` (327 files) and `notes/astra-2026-10-25/` (316),
  all of `figures/` (148), most of `outputs/`. That heap at the right is the most striking
  thing in the first frame.
- Section 03, *What the Riemann Hypothesis Has Become*, sits on the deepest roots: 424 files.
  Most hang 3 to 7 steps away through `notes/what-rh-has-become.md`, which names the whole later
  GKP line of work. The paleness shows how distant those files are.

## What worked

- **Height = depth of reliance.** You see which parts are towers and which are flat at a glance,
  and no line is drawn. Pick any brick and its foundations are always *lower*, the results resting
  on it always *higher*. So direction needs no colour or arrowhead.
- **One thread at a time, over a faded whole.** The thread is legible even when it crosses
  four lines of the drawing, because nothing else is drawn in that ink.
- **The thread drawn alone** in the margin. It is the cleanest answer to "a DAG you can
  navigate". A thread is at most 34 results, which is small enough to draw without a crossing
  mess, and the height rule matches the big drawing.
- **Bricks that turn into readable slips.** Zooming into the wall until the bricks hold their
  own words feels like one motion. Typeset lab-book text in the margin is real reading.
- Keyboard walking (↓ ↑ ← →) with the camera following. `space` frames the whole thread.

## What failed, or is weak

- **The single long section had to be wrapped.** That breaks the purest form of the idea (one
  ground, one horizon). A thread that crosses lines of the drawing loops between them, and the
  wrap points move when the window changes shape. This is honest but a little disorienting.
- **The overview's bricks are small** (about 6 × 4 px on a laptop). The skyline reads; single
  statuses barely do. Most of the first frame's ink is files, not results, because files
  outnumber results four to one.
- **The "home" rule for files is a judgement.** "Named by a section, then follow mentions down"
  is explainable, but any single home misplaces files that serve several sections. Section 03
  hoovers up the later work through one overview note. The paleness hedges this; it does not
  fix it.
- **Mentions are found by matching path-shaped text.** A script that writes `outputs/` through
  a computed name is invisible, and so is `\includegraphics` without an extension. That is
  why `figures/` and much of `outputs/` look "never reached".
- I tried faint lines for every reliance at the whole scale. At that size they were invisible;
  where visible they began to tangle. They now fade in only from scale 2 and only within a
  section.
- The tiny columns (bookkeeping, garden, front matter) lose their labels at the whole scale.
  You must point at them to learn what they are.
- Hover previews a thread; touch has no hover. A tap selects, and a second tap reads.

## Left out of the page, and why

- Pictures and binary files (PNG, PDF, NPZ…): not carried. The margin says so. They would take
  the page past 8 MB.
- Text is cut to fit about 7 MB: notes up to 6,000 characters each, code 2,400, raw output
  1,200. The lab-book sections are not carried whole: each result carries its own LaTeX
  environment and proof (up to 5,000 characters), and each section its summary. The margin
  says when a file is cut.
- `db/definitions.tsv`, `notation.tsv` and `provenance.tsv` are not drawn as marks. Nothing in
  `deps` points at them. The notation feeds KaTeX's macros.
- Git history is not used at all. This prototype is about structure, not time.
- The sibling prototypes in this bed (`space/`, `time/`) are deliberately skipped by the garden
  walk, and so is this folder.

## What I would try next

- **Fold, don't wrap.** Let the lines of the drawing be one continuous strip that turns at the
  margins like a snake (boustrophedon). Neighbouring sections then stay neighbours across a turn.
- Make the thread drawn alone the *main* view at scale 2. The camera would hand over from the
  section to the clean thread and back, so the pretty picture and the true picture swap places
  as you approach.
- Better mentions: parse `\includegraphics`, `open(...)` and `savefig(...)` calls, and folder
  names. Then measure how much of the "never reached" heap is real.
- A "load" reading: shade each brick by how many results rest on it. That answers "what holds
  everything up" in the first frame, not just on pointing.
- Search by typing a name.

## What it would need to become the front door

- A home rule the author agrees with, or several shown side by side.
- The garden drawn as first-class sections of its own as beds grow (now one dotted column),
  with the archive behind it.
- Pictures as thumbnails at scale 3 (a separate asset store rather than the page).
- Building on every commit, so the drawing is never stale; and a permalink per brick
  (`#thm:qihara-general`) so the drawing can be cited.

## Corrections to the brief

- The Playwright path is wrong: there is no `PicoGPT.jl/web/node_modules/playwright`. It is at
  `/home/tobias/Projects/PicoGPT.jl/print/node_modules/playwright`.
- "About 17.5 MB" does not match: the 2,413 tracked files are about 287 MB in the working tree
  (the `.txt` outputs alone are 116 MB), and the git pack is 139 MiB.
- The `beds/` and `tools/` garden is untracked, so `git ls-files` alone shows none of it. I
  walked those two folders on disk as well.
