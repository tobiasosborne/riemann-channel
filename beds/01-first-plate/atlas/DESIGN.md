# Atlas: design note for Plate I

**The idea.** The plate is a leaf from a nineteenth-century scientific folio: one engraved plate
(the frontispiece, inside a hairline plate mark) followed by its *Explanation of the plate*, with
figures numbered and their parts lettered, as Haüy's crystal plates were. The specimen is laid out
and described, not sold. Stillness is part of the look: nothing moves unless the reader moves it,
and every state is a plate that could be printed.

## Principles

1. **Plate, then explanation.** The top of the page is the plate: the specimen counted (Fig. 1)
   beside the specimen heard (Fig. 2), joined by an engraved equals sign. A short lede defines
   every word the plate uses. Below, the explanation goes figure by figure.
2. **Lettered parts.** Corners are capitals A, B, C, D in the display face; places are written
   A→B; figures are *Fig. 1…7* in italic. One name per thing, used everywhere.
3. **Engraved line.** Structure is hairline (0.6 px), the specimen's edges a firm line (1.1 px),
   the hidden edge dashed as in a crystal drawing. No fills except the counted discs.
4. **Two inks, one meaning each, told apart by shape too.** Counted things are *filled discs* and
   numerals in carmine; tones are *open rings* and links in verdigris. In greyscale the shapes
   still differ.
5. **Every mark a number.** Disc area is a count; a ring is one occurrence of a tone (three rings,
   three times); a link's length and angle are a power of a tone. Faint dots in empty table cells
   are zeros, which are numbers.
6. **Direct manipulation.** One state, n (steps) and the start place, shared by every figure. The
   reader drags the engraved scale, clicks a lane, a chain or a table row; arrow keys do the same.
   No animation: changing n redraws the plate, as turning to the next state of an engraving.
7. **Credit lines.** Under the plate mark, where an engraver signs, the plate states where its
   numbers came from and how many checks passed.

## Inks and neutrals

OKLCH is authoritative; hex is the sRGB rendering.

| token | light OKLCH | light hex | dark OKLCH | dark hex | role |
|---|---|---|---|---|---|
| `--paper` | 0.968 0.010 85 | #f7f4ed | 0.205 0.010 65 | #1a1612 | folio stock / umber night |
| `--paper-2` | 0.942 0.014 82 | #f1ebe2 | 0.245 0.011 65 | #241f1b | selection wash |
| `--ink` | 0.235 0.014 60 | #231d18 | 0.925 0.012 85 | #eae6dd | text, the specimen's edges |
| `--ink-2` | 0.43 0.014 60 | #564e48 | 0.77 0.012 80 | #b8b3ac | captions, notes |
| `--ink-3` | 0.59 0.012 65 | #827c76 | 0.58 0.010 75 | #7e7a74 | ticks, leaders, zeros |
| `--rule` | 0.79 0.012 75 | #bfbab2 | 0.40 0.010 70 | #4b4742 | hairline rules, plate mark |
| `--rule-2` | 0.885 0.012 80 | #ddd8d0 | 0.31 0.010 70 | #34302b | faintest structure |
| **`--count`** | **0.50 0.165 22** | **#ae2c35** | **0.71 0.14 27** | **#ec7c71** | **counting ink, carmine** |
| `--count-deep` | 0.44 0.15 22 | #94212a | 0.77 0.115 27 | #f5978c | carmine for small type |
| **`--tone`** | **0.52 0.085 192** | **#137875** | **0.76 0.09 185** | **#68c4b8** | **tone ink, verdigris** |
| `--tone-deep` | 0.45 0.075 195 | #076262 | 0.82 0.075 185 | #8bd4ca | verdigris for small type |

Carmine and verdigris are the two lakes of hand-coloured maps and mineral plates; they sit almost
opposite on the wheel, so they never need a legend. Night is not an inversion: the stock turns to
a warm umber, the inks are lifted and slightly desaturated so they glow like gouache on dark
paper, not like neon.

## Type

| voice | face | why |
|---|---|---|
| lettering, title, corner letters, the big counts | **Bodoni Moda** (variable `opsz` 6–96, OFL) | the engraved Didone of plate titles and lettered figures; the optical sizes keep it sturdy small |
| prose, captions, labels, tables | **Newsreader** (variable `opsz` 6–72, OFL) | a book face with optical sizes, real italics and small caps; tabular lining figures in tables and figures, old-style in running text |

No grotesque at all: an atlas letters its plates with the same roman as its text. Maths is set
in the text face with Unicode (A→B, 2⁷, √2, (−1 + i√7)/2, minus sign U+2212).

## Drawn forms

| form | encodes | ink |
|---|---|---|
| **the specimen** (Fig. 1): tetrahedron in a crystal-drawing view, hidden edge dashed; each edge carries two lanes, one per heading, arrow at the forward end | the twelve places | ink, hairline lanes |
| **counted disc** on a lane | area ∝ number of n-step walks from the ringed start that end on that place; numeral beside | carmine |
| **chain** (Fig. 2): the twelve n-th powers of the tones laid tip to tail from 0 | each link's length and direction are one tone to the n-th power; the end is the count | verdigris links, carmine end |
| **the table** (Fig. 3, Fig. 4): 12 × 12 grid, rows grouped by the corner left | Fig. 3 the rule (dots are 1s); Fig. 4 the table taken n times, disc area ∝ entry; diagonal summed in a column | carmine |
| **tone rings** (Fig. 5): rings at the tones in the plane; concentric rings for a tone met more than once; the circle of distance √2 | the twelve tones | verdigris |
| **allowance disc** (Fig. 6): twelve small multiples, one per n, centred at 2ⁿ, radius 6·(√2)ⁿ + 5 | how far the eleven smaller links could carry the chain, and where it lands | verdigris, carmine end |
| **loop catalogue** (Fig. 7): small specimens, one per building-block loop of length 3 and 4 | each loop's lanes | carmine |
