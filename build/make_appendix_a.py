#!/usr/bin/env python3
"""Generate Appendix A (the source ledger table) from research/source_ledger.md."""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "research" / "source_ledger.md"
OUT = ROOT / "source" / "appendix_a.tex"

BREAK = "/.,;:-"


CJK = lambda ch: 0x3000 <= ord(ch) <= 0x9FFF or 0xFF00 <= ord(ch) <= 0xFFEF


def brk(s):
    out = []
    run = []
    run_len = 0
    for ch in s:
        if ch == "|":
            continue
        if CJK(ch):
            run.append(ch)
            continue
        if run:
            out.append("{\\cjkfont %s}" % "\\allowbreak{}".join(run))
            run = []
        if ch == "_":
            out.append("\\_")
        elif ch in "&%#":
            out.append("\\" + ch)
        elif ch in BREAK or ch in "?=&":
            out.append(ch + "\\allowbreak{}")
        else:
            out.append(ch)
        if ch.isalnum():
            run_len += 1
            if run_len and run_len % 7 == 0:
                out.append("\\allowbreak{}")
        else:
            run_len = 0
    if run:
        out.append("{\\cjkfont %s}" % "\\allowbreak{}".join(run))
    return "".join(out)


def main():
    rows = []
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|", line)
        if m:
            rows.append((int(m.group(1)), m.group(2), m.group(3)))
    rows.sort()
    out = []
    out.append("\\chapter{The source ledger}\n"
               "\\label{app:ledger}\n"
               "\\markboth{Appendix A. The source ledger}{}\n\n"
               "Every source cited in the text has a row here: the number printed beside the\n"
               "citation, the source, and the identifier or locator at which it was read. Rows 1\n"
               "to 44 are the survey of 24 December 2026, kept in the order in which the survey\n"
               "listed them; rows 45 to 47 are the KIANU repository at the commit named in the\n"
               "colophon; and row 48 is the naming check made on the survey date.\n\n")
    out.append("{\\footnotesize\n\\renewcommand{\\arraystretch}{1.10}\n"
               "\\begin{longtable}{@{}P{0.42cm}P{4.30cm}P{4.60cm}@{}}\n"
               "\\toprule\n\\textbf{\\#} & \\textbf{Source} & "
               "\\textbf{Identifier or locator} \\\\\n\\midrule\n\\endhead\n")
    for n, src, loc in rows:
        out.append("%d & %s & %s \\\\\n" % (n, brk(src), brk(loc)))
    out.append("\\bottomrule\n\\end{longtable}\n}\n\n")
    out.append("What each row supports is stated in the notes and references, and in full in\n"
               "the ledger in the repository. Three habits keep the table usable. The identifiers\n"
               "are URLs, arXiv numbers, EIP numbers and draft names rather than page numbers, so\n"
               "that a reader can go to the record. The rows that carry a moving figure --- the fee\n"
               "rows, the two empirical studies --- say on what date they were read. And the row\n"
               "numbers are the ones the text prints: a citation is a row, and a row is a source.\n")
    OUT.write_text("".join(out), encoding="utf-8")
    print("appendix A: %d rows" % len(rows))


if __name__ == "__main__":
    main()
