# Bed 02: a surface for the whole repository

This is the brief for everyone working in `beds/02-interaction-surface/`. Read all of it first.
If something here is wrong, say so in your report and leave the rest alone.

## 0. What this bed is for

The author, thinking aloud:

> "I would love a graphical interface to all the repo content that is navigable at multiple
> scales. One starts completely 'zoomed out' and can click into modules etc. I wonder if 3d vis
> is a way to do this? Scrubbing a movie? DAG you can navigate."

and the instruction: **"experiment dramatically with the interaction surface."**

So this bed is a set of experiments, not a product. Three designers each build one working
prototype around a different central idea: space, time, structure. Be bold. A prototype that
tries something strange and half fails teaches more than a tidy file browser. Most of what is
planted here will be composted; an honest account of what did not work is a result.

## 1. What must be true of every prototype

1. **It opens completely zoomed out.** The first frame, untouched, shows the *whole*
   repository at once, and the picture is already informative: where the mass is, what the
   parts are, how they relate.
2. **At least three scales, continuous between them.** Whole → a part (a module, a bed, a
   line of work, a day) → an actual piece of content you can read: real words from a real
   file, not a title. Moving between scales should feel like one motion, not page loads.
3. **You never get lost.** At every scale the reader can see where they are in the whole and
   get back out in one gesture.
4. **Direct manipulation.** Drag, zoom, scrub, point, click. Keyboard reachable. No menus of
   options, no dashboards, no tabs-and-cards chrome.
5. **Every mark is data.** Size, position, density, colour all encode something real about
   the repository, and a short "how to read" key says what. Nothing decorative, nothing
   invented.
6. **Plain words in the interface itself.** The author is stopped dead by unexplained jargon
   or notation. The files' own contents are what they are, but every label, hint and legend
   that *you* write uses ordinary words.

## 2. The material

The repository is `/home/tobias/Projects/riemann-channel`. Treat it as a corpus to be shown,
read-only. Use `git ls-files` to decide what exists: 2413 tracked files, about 287 MB (most of it PDFs and images; the text is far smaller), 264
commits from 2026-09-11 to 2026-10-28. Ignore anything untracked or ignored under
`deprecated-2026-11-12/` (there is a 4.6 GB data clone in there; never walk it).

- **The archive**, `deprecated-2026-11-12/`: seven weeks of an abandoned research notebook,
  frozen. It is large and structured, which makes it good material:
  - `notes/` about 365 Markdown write-ups in ~50 topic folders, with rendered HTML beside some;
  - `report/sections/*.tex` a 286-page lab book in ~75 shards;
  - `db/claims.tsv` 637 rows, one per stated result, with columns `id kind status deps shard
    statement proof author review note`; **`deps` makes a real dependency graph**;
    `db/definitions.tsv`, `db/notation.tsv`, `db/provenance.tsv`;
  - `docs/worklog/*.md` one dated log per working day; `docs/handoff-archive.md`, `HANDOFF.md`;
  - `scripts/` 53 Python scripts, `outputs/` their captured output; `zst/`, `ihz/` C code;
  - `transcript/transcript.md` the founding conversation; `figures/`, `viz/`.
  - **The git history is the archive's growth over time.** Paths in history are the old ones,
    without the `deprecated-2026-11-12/` prefix (the move is staged, not committed).
- **The garden**, everything else: `beds/` (new work; other agents are writing there as you
  read this, so expect it to change and build tolerantly) and `tools/`.

The archive is material, not truth. Do not judge, summarise or "fix" its mathematics. Show it.

**Git is strictly read-only**: `git log`, `git show`, `git ls-tree`, `git ls-files`,
`git diff --stat` and the like. Never `checkout`, `reset`, `stash`, `add`, `commit`, or
anything that changes the working tree or the index. Several agents share this checkout.

## 3. What you deliver, in your own folder only

- `build.py` (or `build.mjs`): reads the repository and writes the prototype with its data
  inside it. Re-runnable. No hand-typed data.
- `surface.html`: the prototype, one self-contained file, at most about 8 MB. It need not
  carry every word of every file, but it must carry enough real text that scale three is
  real reading wherever the reader lands. Say in your notes what you left out and why.
- `NOTES.md`: the interaction idea in a paragraph; what each visual variable encodes; what
  worked; what failed and why; what you would try next; what the idea would need to become
  the real front door of this repository.
- `shots/`: screenshots of the zoomed-out state and of each scale, at 1400 px wide, light
  and dark, plus one at 400 px wide.

**Publishing contract** for `surface.html` (it will be published as a hosted page):

- Write page content directly: **no** `<!doctype>`, `<html>`, `<head>` or `<body>` tags.
  Start with `<title>` (a two-to-four-word name), then
  `<meta name="claude:viewport-fit-sides" content="cover">`, then your `<style>`.
- Side gutter on the outer wrapper: `padding-left: max(16px, env(safe-area-inset-left, 0px))`
  and the same on the right. A full-window canvas may bleed to the edges; text and controls
  keep the gutter. Size a one-screen app with `height: 100%` on `html` and `body`, not `100vh`.
- Every colour is a token on bare `:root` (light values); dark values redefined, tokens only,
  under `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { … ;
  color-scheme: dark } }` and again under `:root[data-theme="dark"] { … ; color-scheme: dark }`.
  `body` sets an explicit `background` and `color` from tokens. Canvas and WebGL drawing must
  read the same tokens and follow the theme.
- Scripts may load only from `https://cdnjs.cloudflare.com`, pinned to an exact version, UMD
  builds that define a global (three.js r128 and d3 7.9.0 are there). Stylesheets only from
  `https://fonts.googleapis.com`. No other network access, no `fetch`, no workers from URLs.
- No `alert`/`confirm`/`prompt`, no downloads, no `window.print`. Respect
  `prefers-reduced-motion`. Must still be usable at 400 px wide and by touch.

## 4. The bar

The author's standard for craft is his book *PicoGPT* (local:
`/home/tobias/Projects/PicoGPT.jl`; read `README.md` and `DESIGN.md`, and open the images in
`media/readme/`, the "traces" and the contents map above all). Take its discipline (every
mark a number, restraint, inks with meaning, print-quality stillness). Do not copy its look.
In the author's words: "design is super important to me. I want to be visually delighted."
Avoid everything that reads as generic generated design: dark neon, purple gradients, glowing
node-link hairballs, rounded cards, emoji.

## 5. How to work

1. Explore the material until you know its real shape. Count things.
2. Write your idea down in `NOTES.md` before building, in a paragraph.
3. Build. Look at it: `tools/shoot.sh <file.html> <out.png> [width] [height] [light|dark]`
   renders a screenshot with headless Chrome exactly as the published page is wrapped
   (software WebGL works; set `SHOOT_BUDGET_MS` to wait longer). For checking interaction
   you may drive a browser with Playwright
   (`/home/tobias/Projects/PicoGPT.jl/print/node_modules/playwright`, browsers already
   installed). Open your screenshots and criticise them as a design lead would. Iterate.
4. Stay inside your folder. Do not commit. Do not look at the sibling folders in this bed:
   the point is three different answers.

**Report back** (your final message): the idea; what it feels like to use, honestly; what
failed; the one thing in your prototype most worth keeping; anything in this brief that is
wrong.
