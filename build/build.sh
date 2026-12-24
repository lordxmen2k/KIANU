#!/bin/sh
# Build KIANU from the pinned sources.
#
#   build/build.sh            full build, all gates, PDF in output/
#
# Steps: the gates -> the book with its index -> word count from the book's own
# source -> page count into source/generated.tex, iterated until it stops moving ->
# verify.  The covers are built separately by build/make_covers.sh.
set -eu
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

SOURCE_DATE_EPOCH=1798070400
FORCE_SOURCE_DATE=1
export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE

echo "== 1. gates on the manuscript"
python3 build/check_manuscript.py

echo "== 2. word count from the book's own source"
WORDS=$(python3 - <<'PY'
import re, pathlib
src = pathlib.Path("source")
files = (sorted(src.glob("chapters/ch*.tex"))
         + [src / "frontmatter.tex", src / "backmatter.tex"])
words = 0
for f in files:
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"\\begin\{record\}.*?\\end\{record\}", " ", t, flags=re.S)
    t = re.sub(r"\\begin\{Verbatim\}.*?\\end\{Verbatim\}", " ", t, flags=re.S)
    t = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\end\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[{}$^_&~\\]", " ", t)
    t = re.sub(r"\s+", " ", t)
    words += len([w for w in t.split() if re.search(r"[A-Za-z0-9]", w)])
print(words)
PY
)
echo "words: $WORDS"

write_generated() {
  cat > source/generated.tex <<EOF
% Build-time values; rewritten by build.sh from the finished book.
\newcommand{\bookPages}{$1}
\newcommand{\bookWords}{$2}
EOF
}

for f in figures/cover_front.pdf figures/cover_back.pdf; do
  if [ ! -f "$f" ]; then
    echo "ERROR: $f is missing; run sh build/make_covers.sh first" >&2
    exit 1
  fi
done

echo "== 3. the book, passes with the index"
write_generated 0 "$WORDS"
cd source
xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1
makeindex main.idx > _makeindex.stdout 2>&1 || true
xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1
xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1
cd "$ROOT"

echo "== 4. page count into source/generated.tex, iterated to a fixed point"
PAGES=0
settled=0
for pass in 1 2 3 4; do
  write_generated "$PAGES" "$WORDS"
  ( cd source && xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1 )
  TOTAL=$(pdfinfo "source/main.pdf" | awk '/^Pages:/{print $2}')
  NEW=$((TOTAL - 2))
  echo "  pass $pass: pages $PAGES -> $NEW (total $TOTAL with the two cover leaves)"
  if [ "$NEW" = "$PAGES" ]; then settled=1; break; fi
  PAGES=$NEW
done
if [ "$settled" != 1 ]; then
  echo "ERROR: page count did not converge" >&2
  exit 1
fi

echo "== 5. the index rebuilt at the settled pagination"
cd source
PREV=-1
for pass in 1 2 3 4; do
  makeindex main.idx > _makeindex.stdout 2>&1 || true
  xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1
  xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1
  TOTAL=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
  NEW=$((TOTAL - 2))
  echo "  index pass $pass: pages $NEW"
  if [ "$NEW" = "$PREV" ]; then break; fi
  PREV=$NEW
done
cd "$ROOT"
write_generated "$NEW" "$WORDS"
( cd source && xelatex -interaction=nonstopmode -halt-on-error main.tex > _main.stdout 2>&1 )

mkdir -p output
cp "source/main.pdf" "output/KIANU.pdf"

echo "== 6. verify the finished PDF"
python3 build/verify.py
