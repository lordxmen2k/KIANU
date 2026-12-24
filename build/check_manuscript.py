#!/usr/bin/env python3
"""Gate: the manuscript is structurally complete.

Per chapter: title and label, a lead paragraph, at least three sections, at least one
finding or caveat box, one decision box with its four fixed parts, at least four index
entries, at least one citation drawn from the source ledger, no banned string, and a
length floor.  Labels are unique across the whole manuscript.  Every citation number in
the text is a row of research/source_ledger.md.

The word count is prose only: the record environments that carry listings are stripped
before counting, so a chapter cannot reach the floor on a quoted transcript.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CH = ROOT / "source" / "chapters"
NCHAPTERS = 20
WORD_FLOOR = 1150
BANNED = ["Mavis", "MiniMax", "ChatGPT", "PLACEHOLDER", "TODO", "lorem ipsum",
          "as an AI", "\\cite{"]


def ledger_rows():
    out = set()
    for line in (ROOT / "research" / "source_ledger.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|", line)
        if m:
            out.add(int(m.group(1)))
    return out


def count_words(text):
    t = re.sub(r"\\begin\{record\}.*?\\end\{record\}", " ", text, flags=re.S)
    t = re.sub(r"\\begin\{Verbatim\}.*?\\end\{Verbatim\}", " ", t, flags=re.S)
    t = re.sub(r"\\idx\{[^}]*\}", " ", t)
    t = re.sub(r"\\label\{[^}]*\}", " ", t)
    t = re.sub(r"\\src\{[^}]*\}", " ", t)
    t = re.sub(r"\\ref\{[^}]*\}", " ", t)
    t = re.sub(r"\\eqref\{[^}]*\}", " ", t)
    t = re.sub(r"\\hyperlink\{[^}]*\}", " ", t)
    t = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[^A-Za-z0-9'\- ]", " ", t)
    return len(re.findall(r"[A-Za-z][A-Za-z'\-]+", t))


def main(numbers=None):
    bad = 0
    labels = {}
    SRC = ledger_rows()
    for n in (numbers if numbers else range(1, NCHAPTERS + 1)):
        name = "ch%02d.tex" % n
        path = CH / name
        if not path.exists():
            print("%s: missing" % name)
            bad += 1
            continue
        text = path.read_text(encoding="utf-8")

        def need(cond, msg, name=name):
            nonlocal bad
            if not cond:
                print("%s: %s" % (name, msg))
                bad += 1

        need(re.search(r"\\chapter\{[^}]+\}", text) is not None, "no chapter command")
        need("\\label{ch:%02d}" % n in text, "no chapter label")
        need("\\chapterlead{" in text, "no chapterlead")
        need("\\chapter*" not in text, "uses a starred chapter")
        need(len(re.findall(r"\\section\{", text)) >= 3, "fewer than three sections")
        need("\\begin{findingbox}" in text or "\\begin{caveatbox}" in text,
             "no findingbox or caveatbox")
        need("\\begin{decisionbox}" in text, "no decisionbox")
        for part in ["What this means.", "The decision.", "What would change it.",
                     "The limit."]:
            need(part in text, "decision box misses %r" % part)
        idx = len(re.findall(r"\\idx\{[^}]+\}", text))
        need(idx >= 4, "%d index entries (want >= 4)" % idx)
        cites = sorted({int(x) for x in re.findall(r"\\src\{([0-9]+)\}", text)})
        need(len(cites) >= 1, "no citation")
        for c in cites:
            if c not in SRC:
                print("%s: cites [%d], not in research/source_ledger.md" % (name, c))
                bad += 1
        for m in re.finditer(r"\\label\{([^}]+)\}", text):
            lab = m.group(1)
            if lab in labels:
                print("%s: duplicate label %s (also in %s)" % (name, lab, labels[lab]))
                bad += 1
            labels[lab] = name
        words = count_words(text)
        need(words >= WORD_FLOOR, "%d words (floor %d)" % (words, WORD_FLOOR))
        for b in BANNED:
            if b in text:
                print("%s: banned string %r" % (name, b))
                bad += 1
        if "??" in text:
            print("%s: literal ?? in source" % name)
            bad += 1

    print("check_manuscript: %s" % ("ok" if bad == 0 else "%d problem(s)" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:]]
    sys.exit(main(args))
