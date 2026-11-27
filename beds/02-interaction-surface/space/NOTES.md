# Space: the repository as a building you fly through

Files here: `build.py` reads the repository and fills `surface.src.html` (the page, with a
placeholder for the data) to make `surface.html`, which is self-contained (7.2 MB).
`python3 build.py` rebuilds it. `shots/` holds the screenshots.

## The idea (written before building, kept as written)

The repository becomes one structure standing on a plan, like an architect's axonometric of a
building with floors and columns. **The ground is the map**: every file owns one equal square
of ground, and the folders are districts drawn on the ground, siblings laid out in the order
they were born. **Height is time**: the ground is 11 September 2026, when the notebook was
founded, and each day lifts you one storey. **Each file is a block standing on its own square
at the moment it was first written**, rising to the moment it was last changed, with a thin ring
for every change between. A file written once is a thin tile floating at its day; a file that
was kept alive (the handoff log, the lab book, the claims table) is a column running up through
the floors. So the bursts of work become floors, the living documents become pillars, and the
shape of the whole thing, seen from far away, is the history of the project: where its mass is
(look down) and when it was made (look across). Close up, a block lifts a sheet of paper with
the file's real text on it, set in ordinary screen type, never slanted, and you read it. The
camera is never free: it always orbits something that has a name, a line of plain words at the
top says where you are, a small plan in the corner shows the whole with your view drawn on it,
and one key (Esc) or one click takes you back out.

The bet: the third dimension is worth having here because the two flat pictures one would
otherwise draw (the map of folders, and the timeline) are the two projections of this one
object, and turning the object turns one into the other continuously.

(One change from that paragraph: siblings on the plan are packed largest first, not in birth
order. Birth order produced slivers a few pixels wide. Inside a folder its own files are still
in birth order, front row first.)

## What each visual variable encodes

| mark | encodes | computed from |
|---|---|---|
| position on the ground | which folder the file is in; a folder is a rectangle of exact 10 × 10 squares, one per file, with a street round it; a folder's own files stand in rows along its front edge in the order they were born, its sub-folders are packed behind them on shelves, tallest first | `git ls-files`, plus a walk of `beds/` and `tools/` (untracked) |
| height of a block's bottom | the moment the file was first committed | `git log --name-only` (old paths, given the `deprecated-2026-11-12/` prefix) |
| height of a block's top | the moment it was last committed; a file committed once is a tile 4 units (about five hours) thick | same |
| thin rings on a block | one per later commit that touched the file | same |
| width of a block | its size in bytes, on a scale of tens: 100 B is 26 % of its square, 50 MB is 90 % | file size on disk |
| colour of a block | who the file is for: teal, writing for people (`.md .tex .tsv .bib`); ochre, programs; mid grey, what the computer wrote back (output, data); pale grey, pictures and printed copies (`.png .svg .pdf .html`) | file extension |
| glass (faint) blocks | outside the folder you are in; while reading, everything except the file and the files the lab book links it to | your position, not the data |
| red arcs and red names | links the lab book makes: claims-table rows (`shard` to `proof` and `review`) and each shard's `SHARD-NOTES` / `SHARD-SCRIPTS` header; 210 distinct links | `db/claims.tsv`, `report/sections/*.tex` |
| the scale of days on the near edge | one tick a day (Berlin time, so the 25 October clock change is honoured); Monday ticks longer; a bar per day whose length grows with the square root of the files first saved that day | commit times |
| floor labels on that scale | every day on which 40 or more files were first saved, and the garden's day | same |
| named columns | the six files changed 12 or more times | same |
| the plan in the corner | every file's square, coloured as above; your view's footprint on the level you are looking at; a red dot for the point you circle | same |
| the time strip in the corner | the same per-day bars; a grey band for the days in view; when you cut the building, a red line at that day | same |
| red horizontal frame | the day you have cut the building at | your choice |

The words in labels, hints and the key are mine and plain. Folder and file names are the
repository's own and are shown as they are; each top-level folder gets a short plain gloss
("what the programs printed", "the lab book, written in LaTeX, cut into sections").

## How to use it

Drag to turn. Scroll or pinch to go nearer: you go towards whatever is under the pointer, and
the line at the top follows you into whichever folder fills the view. Click a folder's ground
to go one level in; click a block to read it; click glass to go to that folder. Esc steps back
out one level; Home goes back to the whole. "Look straight down" and "look across" (in the key)
turn the building into the map and into the timeline. Drag the little time strip in the corner
to see the building as it stood on the evening of any day; "watch it grow" plays the seven
weeks in nine seconds (a day at a time, with no gliding, under reduced motion). Keyboard:
arrows turn, + and − go nearer and further, Enter opens what is in the middle, `[` `]` step to
the previous and next file in the same folder while reading, and the time strip takes up and
down arrows when focused.

## What the building shows (all of it computed, none of it typed)

- **The lab book stopped on 24 September.** Nothing in `report/`, `report.tex`, `report.pdf` or
  `db/` (87 files) changes after that day: `report.pdf` (changed 45 times), `claims.tsv` (35),
  `status.tex` (34), `SHARD_CATALOG.md` (30) and `report.tex` (28) are columns that all end at
  the same storey. The work went on for five more weeks, and from far away you can see it
  happening in floors that float above, unconnected to those columns. Of the files begun
  before 24 September, only seven are still being changed afterwards, chief among them
  `HANDOFF.md` (changed 76 times), the one column that runs the full height to 28 October.
- **The work came in bursts.** 26 September (629 files first saved), 25 October (456),
  14 September (129), 23 October (120): the floors. Between 7 and 22 October one file was
  begun (a day's work log); the building there is empty air.
- **Most of the mass is machine output.** 1,141 of 2,439 files are grey; the `checks/`
  folders inside each round are mostly grey and ochre, and the teal of writing is a thin layer.
- **The garden** (`beds/`, `tools/`) is a small cluster at the top right, fifteen storeys above
  the archive's last floor.

## What worked

- **The overview is a real object.** The first frame is an annotated axonometric: the parts
  are named with plain glosses and leaders, the days are on the near edge, and the long-lived
  documents stand out as columns. It is informative before you touch it.
- **The two projections.** Looking straight down gives the map of folders (`05`); looking across
  gives the timeline with its floors (`06`); you get from one to the other by turning, and the
  building between them shows both at once. This is the one thing a flat picture cannot do
  without choosing.
- **Cutting the building at a day** (`07`) and watching it grow. Time made into height means the
  past is literally lower down, and a horizontal cut is the obvious, physical way to ask "what
  did it look like then".
- **Glass for everything outside where you are.** Once nearer folders turned to glass, the
  folder you came to see could no longer be hidden behind them, which is the usual failure of
  3D.
- **Text is never set in 3D.** Every label, name and page is ordinary screen type, placed at
  the projected point. Labels are measured once and placed greedily: a label that cannot sit on
  its mark moves outward, avoiding both other labels and the blocks themselves (a coarse map of
  what is drawn), and a hairline leads back. Reading pages arrive at exactly their own size, so
  the type is as crisp as on any web page.
- **Continuous scale.** Going in, names appear on the blocks, then sheets stand up on the
  nearest blocks showing only their titles in large type, then the sheet shows the file's first
  lines; one click and it becomes the full page, with the lab book's links in red and the
  neighbouring files in the same folder one key away. It does feel like one motion.

## What failed, and why

- **The middle scale is worse in 3D than it would be on a plane.** A folder seen at an angle is a
  grid of cubes foreshortened, partly hidden, with names crowding each other; the same folder
  drawn flat would be a clean table. I spent most of the effort on making the middle scale
  merely acceptable: glass, occupancy masks, leaders, framing on the folder's floor.
- **Tall thin folders.** A folder with a few files that were kept alive for weeks (for example
  `notes/adelic-gkp/`, whose notes were annotated until 28 October) is a tall thin box. Framing
  the camera on that box makes the folder's actual floor of 100 files tiny. I now frame a folder
  on the days on which the middle 80 % of its files were born and let its columns run out of the
  top of the view, which is honest but means the columns are cut off.
- **Reading gains nothing from 3D.** At scale three the page is a flat page. The building is
  only the way you got there, and behind the page it is visual noise, which is why everything
  turns to glass while you read.
- **Packing wastes ground.** Exact equal squares for every file, packed bottom-up on shelves,
  leave only about 20 % of the ground covered. The streets are honest but make the whole
  thing sparse from afar.
- **Label clutter in the overview.** With 14 parts, 6 columns, 10 floor labels and the scale of
  days, the first frame is dense. It is readable, but not yet calm in the way the PicoGPT
  contents map is calm.
- **LaTeX stays raw.** The sheets show notes and lab-book sections as their source, with `$…$`
  and `\section{…}` visible. Rendering it would need KaTeX's stylesheet, and stylesheets may only
  come from Google Fonts under the publishing contract.
- **It is a flight, not a free walk.** I first let the camera be free; you get lost in seconds.
  The version here always circles something that has a name. That is the right decision, but it
  means "flying through" is really "being carried along rails".

## Does the third dimension earn its place? My verdict

Partly. **At the first scale it earns it clearly**: the building carries where the mass is,
when it was made and which documents were kept alive, in one form, and turning it (down for
the map, across for the time, a cut for a day) is a better way to ask those three questions
than three separate flat charts. **At the second and third scales it costs more than it gives**:
a deep zoomable 2D plane would show a folder and its files more legibly, and reading is flat
anyway. The evidence is in `shots/`: compare `01-whole-light.png` (the form says something no
flat projection says alone) with `03b-nearer-light.png` (a grid of cubes at an angle, which a
flat table would do better), and look at `05` and `06`, the two flat views the building already
contains.

So what I would try next is a hybrid: the building as the front door, and as you descend into a
folder the camera tilts itself down until, at the folder scale, you are looking straight down at
a flat plan whose files are laid out with time running across it, and the pages open on that
plane. The third dimension would be spent where it pays (the whole, the time cut, the long-lived
columns) and given back where it does not.

## What I left out of the page, and why

The page has to stay under about 8 MB. It carries, compressed, 15.1 MB of text:

- **writing** (`.md`, `.tex`, `.tsv`, `.bib`, 475 files): the first 40 KB of each; 371 are
  complete, 104 are cut (10.3 of 14.2 MB carried). The tables in `db/`, `HANDOFF.md` and the
  founding transcript are carried whole.
- **programs** (653 files): the first 9 KB of each; 169 cut (3.4 of 5.7 MB).
- **machine output and data** (1,141 files, 239 MB): the first 1.6 KB of each, which is enough to
  see what kind of thing it is; 740 cut (1.4 MB carried). The 50 MB output files are the reason.
- **pictures and printed copies** (170 files, 39 MB): nothing; the sheet says so. The `.html`
  files are printed copies of notes that are carried as text beside them.

A cut sheet says where it stops and how big the file really is.

The garden (`beds/`, `tools/`) is not in git, so its files' times are when they were last
written to disk, and they are drawn at that one moment. The two sibling prototypes in this bed
(`time/`, `structure/`) are left out on purpose and never read.

## What it would need to become the real front door

1. **A layout that does not move.** Today a new file re-packs its folder's shelves. A front door
   needs addresses that stay put as the repository grows, for example rows that only ever
   append, in birth order, with space reserved.
2. **The tilt-to-flat descent** described above, so the middle scale is a clean plan.
3. **Search**: type part of a name or a phrase and fly there; the building is a good place to
   *show* where a search result is, in space and in time at once.
4. **Rebuilt on every commit**, from the repository itself (the build already is; it takes
   seconds).
5. **Rendered mathematics** on the sheets, which needs either a relaxed stylesheet rule or
   rendering to MathML at build time.
6. **A calmer overview**: fewer labels at once, perhaps the parts named in a margin column with
   leaders, as a printed plate would do it.
7. **Level of detail** if the repository grows past a few tens of thousands of files (2,439
   blocks are trivial for a graphics card; 50,000 would want merging small files into slabs
   from afar).
