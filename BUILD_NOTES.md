# Build notes

Notes on how this edition is produced. Not part of the book.

## Pipeline

```
sh build/make_covers.sh   # build/make_art.py -> figures/cover_*_art.pdf; two xelatex passes each cover
sh build/build.sh         # gates -> word count -> xelatex passes + makeindex -> page fixed point -> verify
```

`build/build.sh` steps: `check_manuscript.py`; word count with listings stripped; `xelatex`,
`makeindex`, `xelatex` twice; page count written to `source/generated.tex` and iterated to a
fixed point; the index rebuilt at the settled pagination; then `verify.py`.

`SOURCE_DATE_EPOCH=1798070400` is exported so the PDF is reproducible to the day of the facts
date.

## Gates

`build/check_manuscript.py`: twenty chapters, each with a title, a label, a lead, at least
three sections, a finding or caveat box, a decision box with its four fixed parts, four index
entries, a citation drawn from the ledger, no banned string, and 1,150 words of prose --- the
`record` and `Verbatim` environments are stripped before counting so a chapter cannot reach
the floor on a listing.

`build/verify.py`: LaTeX errors, undefined references, overfull hboxes over 25 pt, missing
characters, the count of `Warning` in the log, trim size, embedded fonts, stray tokens and
`??` in the extracted text, the PDF outline against the contents, at least twenty decision
boxes in the text, and the safe area of every word on every page.

## Things that needed a fix

- `\wedge` was defined in the preamble and already exists in LaTeX; removed.
- `breaklines` in a `Verbatim` environment needs `fvextra`, not `fancyvrb`; added.
- CJK titles in two ledger rows had no glyph in IBM Plex; `\newfontfamily\cjkfont{FandolSong-Regular.otf}`
  and the appendix generator wraps CJK runs in it.
- Underscores in URLs and in one index entry needed escaping; `_` is escaped by the appendix
  generator, and the index entry was renamed.
- Cover type offsets are in centimetres from the page edge (the trim is 15.24 x 22.86 cm), not
  in inches; the first layout overlapped and was rebuilt.
- The gate plate (Figure 13.2) had its two intro lines drawn inside the first box: the stack
  was set 0.24 in too high. Lowered to `h - 1.38` and the canvas raised to 4.62 in; the
  intro now sits above the box with a clear margin.

## Cover

Style drawn by the house rule, recorded in `research/cover_draw.json`: seed material is the
DOI, title, subtitle, author, imprint and edition; sha256, first 12 hex digits `1d36a5f19ae8`;
drawn style **watercolour**, not previously printed in the series. The owner's direction fixed
the idiom: Babylonian, a papyrus ground, cuneiform geometry. Plates are drawn in code
(`build/make_art.py`), no lettering; the type is set in `source/cover_front.tex` and
`source/cover_back.tex`.

## The figures

Sixteen figures were drawn for this edition and one was already in the front matter, so the
book carries seventeen plates and a List of Figures with seventeen entries. Each is drawn at
final size in `build/make_figures.py` on shared style in `build/figstyle.py`: the page
ground `#F6EFDB`, the lapis accent, the same three IBM Plex faces, over a 4.617-inch canvas
(332.44 pt, the text width) so that nothing is scaled by `\includegraphics`. Every number
in a figure is a number the ledger already carries, with the row cited in the caption: rows 4
and 24 for the two survey plates, rows 45 to 47 for the record and the demonstration.

The set, by chapter: 2.1 the first ten thousand identities as a stipple field; 2.2 validity
and reviewer coordination on three chains; 3.1 the five rules as one rule; 4.1 the key to
name chain beside a method; 6.1 pre-committed rotation; 7.1 the scope pattern test; 8.1 the two
roads; 9.1 the record and what it does not hold; 10.1 the lifetime of an identity; 11.1 the
nine fields and the two spans that cover them; 12.1 the fold and the difference, with the diff
the implementation prints; 13.1 the four legs and their reasons; 14.1 the nine entries on one
spine; 15.1 the five operations at their positions; 19.1 the three findings; 20.1 the six
fronts. `python3 build/make_figures.py` redraws all of them; naming one redraws one.

Two layout rules the figures forced. The front-matter plate is numbered `I`, not `0.1`: the
figure counter is chapter-based, and a grouped `\renewcommand{\thefigure}{\Roman{figure}}` in
`frontmatter.tex` keeps the preface out of chapter zero. And float pages are made to start at
the top (`\@fptop` 0pt) with `\topfraction` 0.85, which cost six pages: a tall plate now
shares a page with text instead of taking an empty one.

## Two collisions the safe-area check could not see

The finished PDF was clean on every gate and still had two places where words sat on top of
one another, both inside the text block, so no margin test could see them. A pass over the
word boxes from `pdftotext -bbox` found them: `claim_current` ran 5.1 pt into its neighbouring
column in Table 7.1, and the CJK ledger title in Appendix A row 6 (17 characters, no space in
it) ran 9.6 pt into the locator column. The widths were measured in the book's own fonts
before changing anything --- `claim_current` 66.93 pt, `outside_grant_scope` 100.32 pt, text
width 332.44 pt --- so the leg column is 0.215 of the text width, the reason column 0.315, and
every CJK character in Appendix A now carries an `\allowbreak` after it. The collision test is
now part of `verify.py`, so the build fails on the next one.

## The commit this edition cites

`\bookCommit` in `source/identity.tex` names the commit whose sources make this edition. A
commit cannot hold a hash of itself, so this takes two steps: the sources are committed
first, and the hash of that commit is written into the colophon and the book rebuilt. The
history is

- `7ac8dfb` (`7ac8dfbfac475f6ec3cbc647f6980ffca820ee58`): the complete edition ---
  specification, implementation, demonstration, twenty chapters, three appendices;
- `bb897b7` (`bb897b7c8017af9fa7027ae345c967d276808422`): the two layout fixes and the
  collision check in the gate;
- `749aadd` (`749aadd7ae895f46a0de65d9f7017128104745c4`): the seventeen figures, the prose
  that points at each of them, and the float rules that let a tall plate share a page with
  text;
- `6e86c64` (`6e86c647181c6e6271391de8b3ae431c6cec4b29`): the gate plate's intro lines
  lowered clear of its first box;
- the commit that records the hash. It differs from the commit it names only in
  `\bookCommit` itself and in the rebuilt PDF; every other byte of the sources is the
  edition it cites.

Nothing else in the text depends on the hash: the page count, the index and the word count
are unchanged by the substitution.

## Implementation

`pip install cryptography` then `python3 -m pytest tests/ -q` and `python3 -m kianu demo`. The
demonstration writes `demo/transcript.txt` only when run as a program; the test suite runs the
same function with the file not written, so the recorded transcript does not change under a
test run.
