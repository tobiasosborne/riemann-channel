# A printed experiment that still moves

Riemann Channel has three HTML editions. One lets the reader change a calculation. The eight-page guide tells the story in pictures. The 24-page paper states the hypotheses and puts the proof next to each observation. The PDFs are impressions of the latter two HTML documents. The cover and page spreads in the [README](README.md) are browser renderings too.

## References and decisions

**Josef Müller-Brockmann, the *musica viva* concert posters.** A circular construction carries the cover. Put 257 equally spaced labels on a circle, starting at the top. Join each label to its multiple, reducing modulo 257. Doubling makes the guide cover, tripling makes the paper cover. The vermilion path begins at 7 and follows at most sixteen steps. Every chord is generated. The small printer’s mark repeats the doubling construction on seventeen labels. This illustration wraps at the rim. The measured clock uses a truncated shift.

**Oliver Byrne, *The First Six Books of the Elements of Euclid* (1847).** Give color a local mathematical job. On the cover, ultramarine is the map and vermilion is one trajectory. On the overlap plot the two inks distinguish the real and imaginary parts. A dashed neutral line is the ordinary comparison. Labels, numbers and line patterns carry the distinction alongside color.

**Edward Tufte, *Envisioning Information*.** Keep the qualification within sight of the drawing. The interactive page uses the outer column for the live reading or a caveat. In print the same information moves under the plate. The six errors have their own scale so a small discrepancy stays inspectable even when two marks coincide.

**Two related repositories.** [PicoGPT.jl](https://github.com/tobiasosborne/PicoGPT.jl) suggested carrying a computed plate from the book to an experiment, with local fonts, HTML print composition and native mathematics. [Disorder-averaged channel](https://github.com/tobiasosborne/disorder-averaged-channel) suggested the short reading path, page spreads in the README and close placement of the limits of each claim. This edition uses its 189 × 246 mm book format.

## Type and construction

EB Garamond 12 sets running text, with its italic for the second half of the title. Garamond Math carries mathematical symbols and Inter Medium carries scales, tables, controls and notes. The four WOFF2 assets and their license notices live in [design/fonts](design/fonts). Each generated HTML file embeds the assets and notices, so local reading requires no server, font service or network. Hyperlinks to the notebook use GitHub.

[Temml](https://github.com/ronkok/Temml) converts the equation source to native MathML at build time. The equations retain their source annotations. The browser handles the actual typesetting. Chromium prints tagged PDFs with selectable text, vector plots, internal navigation and external references. On small screens the HTML books reflow into sections. Wide displayed formulas scroll within their lines.

| Edit | Source | Built edition |
|---|---|---|
| Interactive essay | [Markup](web/source.html) · [styles](web/essay.css) · [interactions](web/essay.js) | [index.html](index.html) |
| Illustrated guide | [Source](summary/source.html) | [HTML](summary/summary.html) · [PDF](summary/summary.pdf) |
| Research paper | [Source](paper/source.html) | [HTML](paper/paper.html) · [PDF](paper/paper.pdf) |
| Common plates | [SVG geometry](design/plates.js) · [arithmetic](design/data.py) | [Readings](design/readings.json) |
| README | [Cover](design/readme.html) · [styles](design/readme.css) | [Three PNGs](design/readme) |

The two book sources are HTML fragments. A line beginning with two percent signs starts a folio, followed by its anchor, running head and source references separated by vertical bars. A reference such as 18:spectrum.md resolves inside the eighteenth folder in the [register](design/beds.txt). Letters distinguish repeated references to the same bed. The [builder](design/build.mjs) expands the plates, checks the paths, sets [shared type](design/type.css), applies [print styles](design/print.css) and checks each folio for overflow before printing.

## Rebuild

From the repository root, use Python 3, Node.js with npm, a local Chrome or Chromium and Poppler tools for the PDF checks. The edition was rendered with Node 24 and Chrome 159 on Linux. Override the Chrome executable with the CHROME environment variable. The checked-in readings suffice for a normal build.

~~~sh
npm --prefix design ci
npm --prefix design run build
npm --prefix design test
~~~

For a single edition use e.g. `node design/build.mjs paper`. GitHub serves individual raw HTML files as plain text. The [download bundle](design/riemann-channel-html.zip) packages the three standalone editions with index.html at the top level. Run `node design/build.mjs bundle` to refresh it separately. Rebuild the README spreads with `node design/build.mjs readme` after rebuilding the books. Set PROOFS to a scratch directory to also save desktop and phone proofs of the essay. Chrome versions can change line breaks. Inspect the pages after a browser change. The optional [font utility](design/fonts/subset.sh) documents the source font files and subsetting commands.

To recompute the data, use Python 3 with NumPy, SciPy and mpmath as in the [verification record](beds/VERIFICATION.md).

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B design/data.py
npm --prefix design run build
npm --prefix design test
~~~

The data script integrates 1,201 positions for each of conductors 1, 5 and 7 using [Bed 09](beds/09-dilation/checks/clock.py). Conjugation supplies the fourth choice. The four finite clocks come from [Bed 18](beds/18-rational-clock/checks/spectrum.py). The script assembles all matrices before it locates the comparison zeros. The layer and twist experiments evaluate elementary finite sums and conductor identities directly.

[The edition checks](design/test.mjs) exercise the controls offline, sum the overlapping contributions, check narrow and wide layouts, read the printed text and verify link destinations. They test the publication and its arithmetic examples. The underlying research checks remain separate.
