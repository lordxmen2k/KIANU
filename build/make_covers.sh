#!/bin/sh
# Build the two cover documents (front and back), separately from the book.
# Each is a 6 x 9 in single page; the plates are drawn by build/make_art.py and the
# type is set over them in the fonts of the book.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

python3 build/make_art.py

cd "$ROOT/source"
for name in cover_front cover_back; do
  xelatex -interaction=nonstopmode -halt-on-error "$name.tex" > "_$name.stdout" 2>&1 || {
    tail -30 "$name.log"; exit 1; }
  xelatex -interaction=nonstopmode -halt-on-error "$name.tex" > "_$name.stdout" 2>&1 || {
    tail -30 "$name.log"; exit 1; }
done

cp cover_front.pdf "$ROOT/figures/cover_front.pdf"
cp cover_back.pdf  "$ROOT/figures/cover_back.pdf"
mkdir -p "$ROOT/preview"
pdftoppm -r 120 -png -singlefile cover_front.pdf "$ROOT/preview/cover_front"
pdftoppm -r 120 -png -singlefile cover_back.pdf  "$ROOT/preview/cover_back"

for name in cover_front cover_back; do
  echo "== $name"
  grep -c 'Warning' "$name.log" || true
  grep -n 'Overfull\|Missing character\|^!' "$name.log" || true
done
echo "covers: ok"
