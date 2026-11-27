# The Long Exposure — notes

`surface.html` (6.9 MB) is built by `python3 build.py`, which reads the git history and the
working folder and fills the page template `surface.src.html` (all the page's code and words). Nothing in it is typed by hand except the interface's own words and a one-line plain
gloss for each top-level folder (`GLOSS` in `build.py`).

## The idea (written before building)

The repository is shown as a film of its own making, and the film is the whole screen. Each
saved version (git commit) is one frame; the 264 frames stand side by side from left to right,
so the first thing you see is every frame at once: a long exposure of seven weeks. Down the
screen, every file of the repository is a thin band, stacked in the order the work was born,
so the picture is a cross-section of sediment: each band starts where its file was first
saved, thickens as the file grows, runs on flat when nobody touches it, and ends if it was
deleted. Whatever a frame wrote is marked in the one spot ink, so a column of red shows
exactly which files that commit touched. There is no scrub bar under the picture, because
the picture is the scrub bar: drag anywhere and the playhead follows; to its left the
repository stands in ink, to its right the future is a faint pencil, and a subtitle at the
bottom speaks the commit's own message. Zoom in time with the wheel, press on a line of work
to swell it to fill the screen, press on a file and the film splits open at the playhead:
the file as it stood in that frame, its newly written lines in red, each line's margin
showing the frame it was written in. Arrow keys step that page backwards and forwards
through its own versions, so at the deepest scale you watch one document being written.
A ribbon under the film ties every frame to the true calendar, so the cuts (nights, a
fortnight of silence) are never hidden.

## How it is used

| gesture | does |
|---|---|
| drag anywhere on the film (or the calendar ribbon) | moves the playhead; everything to its left is inked, to its right pencilled |
| wheel / pinch (shift-wheel or horizontal swipe pans) | zooms time around the pointer; below about 40 px per frame, clock times appear |
| click a band | **scale 2**: its line of work swells to three quarters of the height, time zooms to that line's life, the playhead stands where the line is complete, every file is named |
| click a file in the swollen line | **scale 3**: the film parts at the playhead and the file is set as it stood in that frame |
| ← → | one frame; with a page open, one version of that file (shift: one frame) |
| ↑ ↓ then Enter | choose a line of work by keyboard and go in; Enter again opens its biggest file |
| space | plays the film at 7 frames a second (one step per half second under reduced motion) |
| Esc | out one scale; the breadcrumb in the header does the same in one click |

## What each mark encodes

- **x**: frame number, one equal column per commit, in order of author time (264 commits), plus
  a 265th, hatched column for the working folder on 12 November, which is not a commit (the
  archive moved under `deprecated-2026-11-12/`, staged; the garden in `beds/` begun). Equal
  columns are the film's frames; real time is in the subtitle and the ribbon.
- **y**: the stack. Files are ordered by line of work (folder one or two levels deep), lines of
  work by the frame in which their first file appeared, files within a line by birth. A 1.5 px
  gap separates lines of work. So the lower-left edge of the picture is the order of birth.
- **band thickness**: square root of the file's size in bytes at that frame. One scale for every
  file and frame of the view; at scale 2 the swollen line gets a larger scale and the rest a
  smaller one (the key says thickness is relative).
- **tone** (one hue, three greys): darkest = written words (`.md`, `.tex`, the `db/` tables, the
  transcript); middle = code (`.py .c .h .sh .gp .js`, `Makefile`); palest = everything programs
  and tools produced (text output, JSON, data, pictures, PDFs, rendered HTML).
- **red** (the only colour): what a frame wrote. A new or deleted file is red through its whole
  thickness; an edit is a strip whose thickness is the share of the file that frame added
  (lines added, from `git log --numstat`, over the file's lines after), never thinner than 0.9 px.
- **paper hairlines** between files appear only where a band is thick enough to be one file.
- **ghost**: right of the playhead the same picture at 15 % ink.
- **faint verticals**: the frame where the calendar day changes.
- **ribbon**: one hairline per frame, from its column to its moment on a true calendar of
  11 September to 12 November (ticks per day, longer on Mondays, a dot on each day with a
  worklog). The playhead's line is heavy.
- **subtitle**: the commit's own message, its time, author, the number of files it wrote, and the
  first line of that day's worklog.
- **page margin**: each line's tick reaches as far right as the frame in which that line was
  written (left edge 11 Sep, right edge 12 Nov); red if written in the version shown. Removed
  lines stand where they were, struck through in red. The strip under the path is the file's
  own versions along the whole film; click a dot to go there.

## The union model (a real decision)

Branches ran in parallel (cloud sessions on `claude/*` branches, merged later). If each frame
showed its own commit's tree, the picture would jump back and forth between branches. Instead
the state at frame *f* is "everything written so far on any branch": each file stands as the
latest commit (by time) that wrote it left it. Merge commits add a version only where the
merged file differs from what was already there (conflict resolutions, combined HANDOFFs).
Old paths are shown as they were, without the `deprecated-2026-11-12/` prefix.

## What is carried, and what is left out

The material is 286 MB (the brief says 17.5 MB; see the report). The page carries:

- **written words**: every version of every `.md`, `.tex` and `db/` file, as line edits between
  versions, but only the **first 400 lines** of each version (lines cut at 1600 characters).
  109 files are longer than that at the end; the page says how many lines it does not carry.
- **code**: the **latest version only, first 120 lines**. Earlier versions of code are not
  carried; the page says so when you look at code before its last change.
- **machine output**: the **opening 20 lines** (160 characters each) of the latest version.
- **pictures, PDFs, archives**: size only.

Why: full history of the prose alone is 5.2 MB gzipped, 7 MB as base64, and the page must stay
near 8 MB. The text is gzip + base64 inside the page and unpacked with the browser's own
`DecompressionStream`, after the film is already on screen.

## What worked

- **The first frame is informative without touching it.** The staircase down the lower edge is the
  order in which lines of work were born; the long flat run from 6 to 22 October is the fortnight
  nothing was committed, visible as a stretch of frames with no red and a fan of ribbon lines
  leaping across the calendar; the pale slabs say most of the mass is machine output
  (rtp-round-2, figures, outputs); the dark strata are the writing (reviews, the lab book, the
  zeta-spectral-triples notes, the ideation ledger).
- **The picture as the scrub bar.** Dragging anywhere and watching ink advance over pencil is
  immediate, and needs no explanation once seen.
- **Scale 2 on the lab book** (`report/sections`): 75 sections, each named at the playhead in
  birth order beside its band, red wedges where each was born, thin red strips for later edits.
  This is the screen I would show first.
- **Scale 3 on HANDOFF.md**: the version strip shows 84 dots, the lines the frame rewrote are red,
  the removed ones stand struck through, and ← → plays the hand-over being rewritten. Watching a
  document being written is the thing this idea gives that a file browser cannot.
- **Dark mode** turns the written words into the brightest strata, which reads even better.
- **The calendar ribbon** keeps time honest without giving up equal frames.

## What failed, or is weak

- **Equal frames lie a little.** A frame that added 456 files and a frame that fixed a typo get
  the same width. The red column height carries the difference, but the eye reads width.
- **Zoomed into a day, most frames do almost nothing.** Bands run flat with hair-thin red strips;
  it is accurate and dull. The film is only lively at the whole and the line-of-work scale.
- **Within a frame the stack slopes from before to after.** That reads as motion, but the slope is
  an artefact of drawing, not a time inside the commit.
- **Square-root thickness** keeps prose visible, but sums of square roots are not a size; the total
  height means nothing and the key has to say thickness is only comparable band to band.
- **The parting page is cramped when the playhead sits near an edge**, and on a phone it leaves only
  slivers of film; the "never lost" promise there rests on the breadcrumb and ribbon.
- **Code history is not carried**, so scale 3 on code is a snapshot, not a film.
- **Rendering the whole view takes ~200 ms in headless software rendering** (measured on a machine
  with load average 60; not measured on a real GPU); scrubbing is cheap
  (it only re-composites), but the first zoom step from the whole view stutters.
- **The garden (`beds/`, `tools/`) is a single hatched frame**: it has no history yet in git, and the
  sibling prototypes of this bed are left out on purpose.

## What I would try next

- Width by work: give each frame a width from lines written (with a floor), and let the ribbon
  carry clock time; compare against equal frames side by side.
- Lines as the unit at scale 3 for the whole line of work: the swollen band drawn as its files'
  actual lines (one pixel row per line, ink by line age), so the band *is* the text, and the
  page simply magnifies it.
- Carry code history and the full prose with a stronger compressor (xz is a third smaller than
  gzip on this corpus; a small inline LZMA decoder would pay for itself).
- Sound-free "cuts": jump keys to the next frame that wrote more than N files, the next day,
  the next frame touching the open file.
- Link the claims table: when a frame writes `db/claims.tsv`, list which result rows changed.

## What it would need to become the front door

- A build that runs on every commit (it is re-runnable already, ~15 s on an idle machine) and a
  published URL, so the film always ends at today.
- The garden given its own history (it is untracked now): once `beds/` is committed it would grow
  in the film like everything else.
- Fast rendering at the whole view (WebGL, or a pre-rendered whole-film image for the first frame).
- Every carried text complete, which means a better compressor or fetching on demand, which the
  publishing contract forbids today.
- A plain-words name for each line of work written by the author: the folder names are the
  archive's own jargon, and only the top-level folders have glosses.
