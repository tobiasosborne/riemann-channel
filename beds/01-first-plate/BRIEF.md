# Bed 01: one plate, three hands

This is the brief for everyone working in `beds/01-first-plate/`. Read all of it first.
If something here is wrong, say so in your report and leave the rest alone.

## 0. What this bed is for

We are starting a new kind of mathematical artifact from an empty repository: a beautiful,
explorable explanation that a curious reader can enter with nothing and leave able to play.
Before anything else we need to know what it should look and read like. So three designers
each make **the same single plate**, independently, in three different visual languages, and
the author picks. Most of what is planted here will be composted. That is the plan.

The bar is the author's own book *PicoGPT* (local: `/home/tobias/Projects/PicoGPT.jl`,
web: https://tobiasosborne.github.io/PicoGPT.jl/). Read its `README.md`, `DESIGN.md`,
`BRIEF.md` §9, and one chapter (`book/chapters/05-attention.md`) before you draw anything.
Take its **discipline**: a specimen small enough to see whole, every mark a number, inks with
one meaning each, "how to read" keys, direct manipulation, print-quality stillness.
Do **not** take its look. Its palette, typefaces and glyphs belong to that book. This subject
needs its own.

Do not open `deprecated-2026-11-12/`. Nothing in it is to be used, quoted or assumed.

## 1. The reader

The author, a physicist, and readers like them. They know counting, complex numbers as points
in the plane, and a first course in linear algebra (matrix, eigenvalue). They know no number
theory and no graph theory, and nothing may be assumed from any other field.

The one rule that outranks every other rule in this brief:

> **No term and no symbol appears before it has been introduced in plain words on this page.**

Unfamiliar jargon or notation stops this reader dead. Plain length does not: the reader skips
what they know. So spend words freely on the basics, define everything, and prefer a sentence
to a symbol. If you need a symbol, say what it is in words at the place you introduce it and
keep it the same thereafter. Index gymnastics, Greek letters used for the sake of it, and
"clearly" are out.

Specialist names are welcome in exactly one place: a closing strip, "Names for these things",
that tells the reader what a mathematician and what a physicist would call each object they
have just understood. There the jargon is shown *as* jargon. Banned everywhere else on the
page: zeta, Ihara, Riemann, Ramanujan, Hashimoto, non-backtracking, spectrum, trace, operator,
graph, vertex, regular, primitive, orbit, and anything else a first-year student would have to
look up. ("Prime" may be used only if you define it on the page and say why the word fits.)

Voice: a good printed science book. Dry wit is allowed. Hype, exclamation marks and
"Let's dive in" are not.

## 2. The organising idea (provisional; this bed tests it)

> Everything has two descriptions: **what you can count**, and **what you can hear**.
> Counting the ways home and listening to the tones are the same information.

Two spot inks carry this, and nothing else is coloured:

- **counting ink** marks things that are counted: walks, round trips, loops, whole numbers;
- **tone ink** marks the tones: a short fixed list of numbers, some of them complex.

Each ink has this one meaning everywhere on the plate. Which two colours they are is yours to
choose. Everything else is paper, near-black, and greys.

## 3. The plate: the walker who never turns straight back

**The specimen.** A tetrahedron: four corners, six edges. A walker moves along the edges. On
arriving at a corner it leaves by either of the two *other* edges. It never turns straight
back along the edge it came by. Where the walker "is" must therefore say which edge it is on
and which way it is heading: 12 possibilities, each with exactly 2 next moves.

**What you can count.** Take a number of steps, n. In how many ways can the walker be exactly
where it began (same edge, same heading) after n steps? Add this up over the 12 places it
could begin. Call the total the number of **round trips** of length n.

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| round trips | 0 | 0 | 24 | 24 | 0 | 96 | 168 | 168 | 528 | 1200 | 1848 | 3960 |

(24 at n = 3: four triangles, two directions round each, three places to begin.)

**What you can hear.** Write the walker's rule as a table with 12 rows and 12 columns: a 1
where one place leads to another, 0 elsewhere. The twelve eigenvalues of that table are the
**tones**:

- 2, once;
- 1, three times; −1, twice;
- (−1 + i√7)/2 and (−1 − i√7)/2, three times each.

**The claim.** For every n, the number of round trips is the sum of the n-th powers of the
twelve tones. Raising a complex number to the n-th power turns it and stretches it; lay the
twelve results tip to tail and the chain ends exactly on a whole number on the real axis: the
count. (This picture is exact and is the heart of the plate. How you draw it is yours.)

**What to notice.**

1. The tone 2 is forced. From any one place there are exactly 2ⁿ walks of n steps (two
   choices at every step), and roughly one in twelve of them ends where it began, so over the
   twelve starting places about 2ⁿ return.
2. Eight of the tones come in four pairs whose product is exactly 2. The tone 2 is paired
   with one of the 1s. The remaining two 1s and the two −1s are bookkeeping: they come from
   the shape alone (six edges minus four corners is two, hence two of each).
3. The other three pairs are the six complex tones, and all six sit on one circle, of radius
   √2, the square root of the number of choices. Because a pair multiplies to 2, it is either
   on that circle or has one member inside and one outside. On the circle is the quietest a
   pair can be.
4. Consequence: the round trips number 2ⁿ, give or take at most 6·(√2)ⁿ + 5. That is a
   statement about the total over all twelve starting places, and about how fast the error
   can grow as n grows: on the circle, each pair's contribution grows as slowly as a pair's
   can. It does not say the returns are even at each single n (there are none at all at
   n = 5).

**Optional, if it earns its place.** A *loop* is a round trip with its starting place
forgotten. Some loops are a shorter loop walked several times; the rest are the building
blocks. Building-block loops of length 1…12 number 0, 0, 8, 6, 0, 12, 24, 18, 56, 120, 168,
320: close to 2ⁿ/n, and the closeness is again the circle.

**Names for these things** (the closing strip; write it so each name lands on something the
reader now owns). Mathematics: the tetrahedron is the complete graph on four vertices; the
table is its non-backtracking (Hashimoto) matrix; one function that packages all the
building-block loops, as a product with one factor per loop, is the Ihara zeta function; "the six tones lie on the circle of radius √2" is the Ramanujan
property, which is the Riemann hypothesis for this object. Physics: round trips are periodic
orbits, tones are resonances, and the identity is a trace formula.

Every number above is a reference value for checking. **The page computes all of them from
the 12 × 12 table at load and asserts that they match** (console error and a visible notice
if not). Nothing on the page is a typed-in result.

**Corrected 2026-11-12, after the analyst's check** (`analysis/derivations.md`, "Corrections to
the brief"): the wording of points 1 and 4 above and of the zeta sentence in the names strip was
tightened. Every number was confirmed. If you read this brief before the correction, use the
wording as it stands now.

## 4. What a plate is

- One self-contained file, `plate.html`, in your folder. No build step, vanilla JS, SVG or
  canvas. Prefer no libraries at all.
- **Every mark is a number** computed from the specimen. If a mark is not a number, a label
  or a hairline of structure, do not draw it.
- A **"how to read" key** the first time a drawn form appears: one enlarged instance from
  the real data, with hairline leaders to short plain notes.
- **Direct manipulation**, not menus: the reader drags, steps or points. At minimum the
  reader chooses n and sees both descriptions respond. No dropdowns, no tabs, no cards,
  no dashboard chrome, no neon-on-black, no purple gradients, no emoji.
- **Complete at rest.** The first still frame, untouched, already tells the story. Motion
  only where something happens in time, scrubbable, and off under
  `prefers-reduced-motion`.
- Works at 1400 px and at 400 px wide with no sideways scrolling of the page. Keyboard
  reachable, visible focus.
- Mathematics is set in the page's own type (HTML, Unicode, or MathML). No LaTeX fonts
  bolted on.

**Publishing contract** (the file is published as a hosted page; obey this exactly):

- Write page content directly: **no** `<!doctype>`, `<html>`, `<head>` or `<body>` tags.
  Start the file with `<title>` (a two-to-four-word name, no subtitle), then
  `<meta name="claude:viewport-fit-sides" content="cover">`, then your `<style>`.
- Side gutter on the outer wrapper:
  `padding-left: max(16px, env(safe-area-inset-left, 0px))` and the same on the right;
  vertical padding with `padding-block`.
- Every colour is a token on bare `:root` (light values). Dark values are redefined, tokens
  only, under `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { … ;
  color-scheme: dark } }` and again under `:root[data-theme="dark"] { … ; color-scheme: dark }`.
  `body` sets an explicit `background` and `color` from tokens. Design both themes with care;
  the dark one is not an inversion.
- Stylesheets may load only from `https://fonts.googleapis.com` (open-licensed faces, with a
  real fallback stack). Scripts may load only from `https://cdnjs.cloudflare.com`, pinned to
  an exact version. No other network access of any kind, no `fetch`.
- No `alert`, `confirm`, `prompt`, no downloads, no `window.print`.

## 5. How to work

1. Read the PicoGPT references, then this brief again.
2. Settle your visual language and write it down first, short, as `DESIGN.md` in your
   folder: principles, the two inks and the neutrals (OKLCH and hex, light and dark), type
   (which faces, for which voice, why), the drawn forms and what each encodes.
3. Build `plate.html`.
4. Look at it. `tools/shoot.sh <plate.html> <out.png> [width] [height] [light|dark]` renders
   a screenshot with headless Chrome exactly as the published page will be wrapped. Shoot
   1400 and 400 wide, light and dark; open the PNGs and criticise them as a design lead
   would; fix; repeat until you would sign it. Keep the final four as `shots/`.
5. Stay inside your folder. Do not commit. Do not touch anything else in the repository.

**Report back** (your final message): what you made and the idea behind the look; how you
verified the numbers and the layout; every word on the page you were unsure the reader owns;
what is unfinished; anything in this brief you think is wrong.
