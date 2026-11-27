# The Score: visual language for "Twelve Tones"

One plate: the walker on the tetrahedron who never turns straight back, described twice,
by what you can count and by what you can hear. This design leads with the hearing. Its
world is the engraved orchestral score and the physicist's picture of a pure note, a hand
going round a dial. It uses no instruments, no notes and no clefs. What it takes from
music is how a score is read.

## Principles

1. **Read like a score.** Time runs left to right in steps 1…12. Each of the twelve tones
   has its own line, the way each player has a line in a conductor's score; players who
   play the same tone are bracketed together (that is the multiplicity, shown and not
   stated). Read *along* a line to follow one tone through time. Read *down* a column to
   hear everything sounding at one step. The bottom line is the count.
2. **A tone is a hand.** A complex number acts by turning and stretching. Each step, every
   tone's hand turns by the tone's angle and grows by the tone's size. The staff line
   through each hand is the direction of the counting line, so a hand pointing along it
   adds and a hand pointing back subtracts. This is the one new picture the reader has to
   learn, and it carries the rest of the page.
3. **The chord lands on a whole number.** At the chosen step the twelve hands are laid tip
   to tail. Mirror twins are laid one after the other, so the chain comes back to the
   counting line after every pair, always on a whole number. It finishes on the count. A
   close-up shows the eleven quiet hands inside the dashed circle they can never leave.
4. **Two inks, one meaning each.** Amber is what is counted. Teal is the tones. A teal
   chain ends on an amber dot. Everything else is sepia ink and greys on score paper.
5. **Every mark is a number; hairlines are structure.** Staff lines, brackets, ticks and
   dials are hairline grey. A hand's direction, a stem's length, a line's weight, a dot in
   the table, one small mark per round trip: each of these is a number.
6. **Counting is made literal.** Section IV draws every round trip of n steps as one small
   mark, up to all 3960 at n = 12, grouped into loops. The count is a quantity you can see.
7. **Complete at rest, moving only in time.** Each figure's default state (step 7) tells
   the whole story. The one motion is a step of time: every hand turns by its angle and
   stretches by its size. It follows the reader's stepping and is off under
   `prefers-reduced-motion`.

## Inks and neutrals

OKLCH is authoritative; hex is the sRGB rendering. Contrast is WCAG against paper.

| token | light OKLCH | light hex | dark OKLCH | dark hex | role |
|---|---|---|---|---|---|
| `--paper` | 0.968 0.011 88 | #f7f4ec | 0.205 0.011 65 | #1b1612 | score paper / walnut night |
| `--paper-2` | 0.945 0.013 85 | #f1ece3 | 0.235 0.012 65 | #221d18 | the chosen column; envelope fill |
| `--ink` | 0.25 0.016 60 | #28201a (14.6) | 0.925 0.013 85 | #eae6dd (14.4) | text, the selected thing |
| `--ink-2` | 0.45 0.016 62 | #5c534c (6.8) | 0.77 0.013 80 | #b9b3ab (8.6) | captions, notes |
| `--ink-3` | 0.62 0.013 70 | #8b857e (3.3) | 0.585 0.012 75 | #807b74 (4.3) | ticks, step numbers |
| `--rule` | 0.83 0.012 80 | #cbc7bf | 0.37 0.012 70 | #443f39 | staff lines, hairlines |
| `--rule-2` | 0.905 0.010 84 | #e3dfd8 | 0.29 0.012 68 | #2f2a25 | dial rims, faintest structure |
| **`--tone`** | **0.52 0.088 195** | **#047879** (4.8) | **0.76 0.085 192** | **#6bc3bf** (8.7) | **tone ink**: verdigris |
| `--tone-deep` | 0.44 0.072 198 | #025d60 (7.0) | 0.83 0.07 190 | #91d6d1 | tone ink for type |
| `--tone-tint` | 0.925 0.028 192 | #d2edeb | 0.30 0.035 198 | #163334 | selection wash only |
| **`--count`** | **0.64 0.145 58** | **#cc7219** (3.2) | **0.79 0.135 70** | **#f1aa4f** (9.1) | **counting ink**: amber |
| `--count-deep` | 0.50 0.125 52 | #994a08 (5.7) | 0.85 0.115 75 | #fac374 | counting ink for type |
| `--count-tint` | 0.93 0.045 72 | #fbe4c8 | 0.31 0.05 62 | #422a14 | selection wash only |

The pair is verdigris and amber: the patina on old bronze bells and organ pipes, and the
warm ochre of a tally. The hues are about 135° apart and differ in lightness, so the two
inks still separate in greyscale; shape does the rest (tone marks are hands and stems,
counted marks are dots and numerals). At night the paper is a warm walnut, not black. The
inks keep their hue angles and rise in lightness; amber gets a little more chroma so it
still glows. Text in an ink always uses `-deep`.

## Type

| voice | face | why |
|---|---|---|
| display, and every count | **Bodoni Moda** (variable `opsz` 6–96; OFL) | The didone of the engraved music title page. Its figures have high contrast and ball terminals, and an amber Bodoni "3960" reads as a struck total. |
| prose, labels, everything else | **Newsreader** (variable `opsz` 6–72, roman and italic; OFL) | A book face with optical sizes that holds up at 11 px figure labels. Its italic stands in for a score's performance directions ("read down to add"). |

The page uses no sans-serif. A score is set entirely in serif: player names in roman, directions
in italic, bar numbers small. Labels use lining tabular figures and prose uses old-style.
Small capitals mark structural words. Mathematics is set in Newsreader with Unicode
(−, √, ×, superscripts); the minus is always U+2212. Fallbacks: Didot, "Bodoni 72", Georgia;
"Iowan Old Style", Palatino, Georgia.

## Drawn forms

| form | encodes | ink |
|---|---|---|
| **dial note** (score cell) | the direction of one tone's n-th power; the staff line through it is the counting direction; the rim is structure | hand: tone |
| **bracketed staves** | one line per tone; a bracket groups repeated tones | hairline |
| **count line** (score foot) | round trips at each step, in Bodoni numerals | count |
| **chain** | the twelve n-th powers tip to tail, ending on the count; whole-number ticks | hands: tone; end: count |
| **close-up circle** | the eleven quiet hands, enlarged around 2ⁿ; dashed circle = the farthest they can reach, 6·(√2)ⁿ + 5 | tone; dashed hairline |
| **tuning plane** | the tones as points; distance = stretch per step, angle = turn per step; a dot plus rings = how many times; circle of radius √2 | tone |
| **rule drawn twice** | tetrahedron seen from above with two lanes per edge (the 12 places); the 12 × 12 table as dots | ink; the two next places in count |
| **walk on four lines** | one round trip in time, one line per corner; on the tetrahedron, line weight = times the trip uses a place | count |
| **wall of round trips** | one small mark per round trip, grouped by loop | count |
| **quiet waveform** | stems: count − 2ⁿ at each step; hairlines: ±(6·(√2)ⁿ + 5) | stems: tone |

Each form gets a "how to read" key the first time it appears: one enlarged instance from
the real data, with hairline leaders to short plain notes.

## Layout

One centred column of prose (about 40 rem) with a margin column (about 17 rem) for notes
and keys. Figures span both. Below 900 px the notes fold under their paragraph, behind a
hairline. Below 680 px the score turns on its side: time runs down the page and the twelve
lines become columns, because twelve readable columns of counts do not fit across a phone.
