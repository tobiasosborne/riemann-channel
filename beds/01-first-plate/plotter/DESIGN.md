# The Plotter — visual language for plate 01

**Idea.** The page is a sheet that came off a pen plotter. A machine has followed every walk the
walker can take and drawn each one with a hairline pen. Nothing on the sheet is an illustration
of a walk; every stroke *is* one. Where many walks pass, the ink is dense, so density is the count.
The text is set around the drawing the way a draughtsman lays out a title block around a plot:
quiet, ruled, exact.

## Principles

1. **One stroke, one walk.** The big drawing has exactly as many strokes as there are walks.
   Change n and the machine replots. Nothing is drawn freehand, nothing is smoothed into an
   area: a dense patch is many hairlines.
2. **Two inks, one meaning each.** Counting ink (green) for things that are counted: walks,
   round trips, whole numbers. Tone ink (brass) for the twelve tones and their powers.
   Nothing else is coloured. Selection is weight, never a third hue.
3. **Grey is the rest of the count.** Walks that do not come home are drawn too, in pencil grey,
   so the ratio of green to grey is visible: about one in twelve.
4. **Structure is hairline.** Lanes, ticks and leaders are 0.5 px rules in the neutrals.
   No boxes, no cards, no shadows. The only "frame" is the plotter's registration ticks.
5. **Overprint.** Strokes are composited the way ink is laid down: `multiply` on paper,
   `screen` at night. Two crossing strokes are darker than one.
6. **Read first, then touch.** The still page tells the whole story at n = 9. Touching changes n
   and picks out single walks; it never reveals something hidden.
7. **The drawing is the frontispiece.** The plot opens the page, directly under the title, with
   its own caption in plain words. The definitions follow it, the way a plate faces its chapter.

## Inks and neutrals

Paper is a cool drafting-film white, not cream. Neutrals lean slightly blue-green, towards the
counting ink. Hex is the sRGB rendering.

| token | light OKLCH | light hex | dark OKLCH | dark hex | role |
|---|---|---|---|---|---|
| `--paper` | 0.982 0.004 195 | `#f6fafa` | 0.185 0.014 225 | `#0c1417` | ground |
| `--paper-2` | 0.958 0.006 195 | `#edf2f2` | 0.225 0.016 225 | `#141d21` | the selected column, rare |
| `--ink` | 0.235 0.014 225 | `#172023` | 0.93 0.008 195 | `#e2eae9` | text |
| `--ink-2` | 0.44 0.014 225 | `#4b5458` | 0.76 0.010 210 | `#aab3b4` | notes, labels |
| `--ink-3` | 0.60 0.012 225 | `#798286` | 0.58 0.012 220 | `#737c7f` | ticks, pencil strokes |
| `--rule` | 0.85 0.008 225 | `#c8cfd2` | 0.36 0.012 225 | `#373f42` | hairlines |
| `--rule-2` | 0.925 0.006 225 | `#e2e7e9` | 0.28 0.012 225 | `#232a2d` | faintest structure |
| **`--count`** | **0.50 0.10 165** | **`#117555`** | **0.76 0.125 163** | **`#59ca9a`** | counting ink: marks |
| `--count-deep` | 0.42 0.085 165 | `#095b41` | 0.80 0.11 163 | `#76d4a9` | counting ink: type |
| **`--tone`** | **0.64 0.135 70** | **`#bf7b0f`** | **0.80 0.125 78** | **`#eab358`** | tone ink: marks |
| `--tone-deep` | 0.50 0.105 64 | `#8c5413` | 0.84 0.11 80 | `#f0c374` | tone ink: type |

Why these two: green is the pen of the old four-pen plotters and of surveyors' field books,
where things are tallied; brass is the metal of tuning forks and bells, where things are heard.
At night the paper becomes dark film and the inks become lighter pigments of the same hue,
added with `screen` so dense bundles glow instead of blot. Contrast of type inks against paper
is above 5.4 in both themes.

## Type

| voice | face | why |
|---|---|---|
| prose, title | **Spectral** (Production Type, OFL), 300–500, italic | a book face drawn for screens: light, sharp, unfussy; its italic is quiet enough for the claim and the asides |
| labels, numbers in drawings, the strip | **Martian Mono** (Evil Martians, OFL), width 75–100, weight 300–500 | a machine face with a width axis: condensed for dense ticks, wide for the plotted counts. It reads as instrument lettering, the voice of the plotter |

Text figures in prose are old-style; every number in a drawing or the strip is lining and
tabular. Maths is Spectral italic for the single letter n and roman for everything else, with
real superscripts and the minus sign U+2212.

## Drawn forms

| form | encodes | ink |
|---|---|---|
| **the plot** (hero) | every walk of n steps from the edge A→B: 2ⁿ strokes, no more, no fewer. Four rows are the corners A–D; columns are the corners passed, in order, so a walk of n steps crosses n + 2 columns (its first edge, n turns, its last edge). Within a row, every walk is stacked at one fixed spacing, the same for both inks, so a bundle's width and darkness are its number of walks and green against grey is the true proportion (about one in twelve). Inside each bundle the round trips are gathered at the centre, so they run through the cloth of grey as one green cord. All walks share their first edge, so they leave from one point. Stroke opacity is set from coverage, 1 − (1 − T)^(1/k) for k overlapping strokes, so dense bundles darken by overprinting rather than going solid. Green: the walk ends on A→B again (a round trip). Pencil grey: it ends anywhere else. Phone: the plot turns on its side, time running down. | count, grey |
| **the solid** | the tetrahedron, its 12 places as 12 arrowheads; a picked walk is redrawn on it | grey, count |
| **the strip** | n = 1…12: the number of round trips, 2ⁿ, and a gauge with the allowed band ±(6·(√2)ⁿ + 5) and the actual difference as a dot. It is also the control for n. | count, grey, tone |
| **the tone plane** | the twelve tones as points in the complex plane, repeated tones as clustered dots; the circle of radius √2; pairs that multiply to 2 joined by hairline arcs | tone |
| **the spiral** | one complex tone raised to powers 1…n, tip to tail from the origin | tone |
| **the chain** | the twelve n-th powers laid tip to tail, ending on the count. Order: the long arrow 2ⁿ, then each complex tone followed by its mirror image (three times: a zigzag, since each pair lands back on the real axis), then the five short ones. Drawn twice: a strip true to scale, and a magnified inset of the end with a hairline loupe joining them. When magnifying would gain less than about 2×, only the whole chain is drawn. | tone, count at the landing |

## Keys

Each form's first appearance has a "how to read" key: one real instance, enlarged, with
hairline leaders to short notes in Martian Mono.

## Controls

- n: a row of twelve numerals directly above the plot, and the strip further down (press or
  drag along it; arrow keys when focused). Both are the same state.
- a walk: point at any stroke (nearest green within 10 px wins); ↑ ↓ on the focused plot steps
  through the round trips. The picked walk is drawn heavy, spelled out letter by letter, and
  redrawn on the solid.

## Motion

None. Changing n replots at once; nothing animates, so `prefers-reduced-motion` has nothing to
switch off. The only motion is the reader's own pointer picking a walk. The plotted strokes are
cached as one bitmap per n and size, so picking redraws only the heavy walk.
