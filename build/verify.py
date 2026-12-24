#!/usr/bin/env python3
"""Verify the finished PDF against the checklist, not against the build log.

Checks: LaTeX errors, undefined references, overfull boxes above 25 pt, missing
characters, the count of the word Warning in the log, trim size, embedded fonts, stray
control sequences and '??' in the extracted text, the PDF outline against the table of
contents, the decision-box count, the safe area of every word on every page, and whether any two
words on a line have run into each other (a narrow table column overflowing a neighbour).
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
LOG = SRC / "main.log"
PDF = ROOT / "output" / "KIANU.pdf"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def check_log():
    bad = []
    if not LOG.exists():
        return ["main.log missing"]
    log = LOG.read_text(encoding="utf-8", errors="replace")
    errors = [l for l in log.splitlines() if l.startswith("! ")]
    if errors:
        bad.append("%d LaTeX error line(s): %s" % (len(errors), errors[:3]))
    if re.search(r"Reference .* undefined", log):
        bad.append("undefined references in log")
    over = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log)]
    if over and max(over) > 25.0:
        bad.append("overfull hbox %.1f pt > 25 pt" % max(over))
    missing = log.count("Missing character")
    if missing:
        bad.append("%d Missing character lines" % missing)
    warn = log.count("Warning")
    if warn:
        bad.append("%d Warning occurrences in the log" % warn)
    return bad


def check_pdf(pdf):
    bad = []
    info = run(["pdfinfo", str(pdf)])
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    size = re.search(r"Page size:\s+([0-9.]+) x ([0-9.]+) pts", info)
    w, h = float(size.group(1)), float(size.group(2))
    if abs(w - 432.0) > 1.5 or abs(h - 648.0) > 1.5:
        bad.append("trim is %.1f x %.1f pt, not 432 x 648" % (w, h))

    fonts = run(["pdffonts", str(pdf)])
    for line in fonts.splitlines()[2:]:
        parts = line.split()
        if len(parts) >= 4 and parts[-4] == "no":
            bad.append("font not embedded: %s" % parts[0])

    text = run(["pdftotext", "-layout", str(pdf), "-"])
    for token in ["\\idx{", "\\begin{", "\\item", "PLACEHOLDER", "TODO", "Mavis",
                  "MiniMax", "ChatGPT"]:
        if token in text:
            bad.append("stray token in text: %r" % token)
    if "??" in text:
        bad.append("literal ?? in the extracted text")
    boxes = text.count("DECISION BOX")
    if boxes < 20:
        bad.append("only %d decision boxes in the text (want at least 20)" % boxes)

    toc = SRC / "main.toc"
    if toc.exists():
        def plain(s):
            s = re.sub(r"\\texorpdfstring\{([^{}]*)\}\{([^{}]*)\}", r"\2", s)
            s = re.sub(r"\\numberline \{[^{}]*\}", "", s)
            s = re.sub(r"\\hspace \{[^{}]*\}", " ", s)
            s = re.sub(r"\\[A-Za-z]+", "", s)
            s = re.sub(r"[{}$_^~]", "", s)
            s = s.replace("---", "\u2014").replace("--", "\u2013").replace("\u2014", "\u2013")
            return re.sub(r"\s+", " ", s).strip()
        titles = []
        for line in toc.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\\contentsline \{[^}]*\}\{(.*)\}\{[^}]*\}\{[^}]*\}%?$", line)
            if m:
                titles.append(plain(m.group(1)))
        from pypdf import PdfReader
        rd = PdfReader(str(pdf))
        def walk(items, out):
            for it in items:
                if isinstance(it, list):
                    walk(it, out)
                else:
                    out.append(plain(it.title or ""))
        outline = []
        walk(rd.outline, outline)
        joined = " | ".join(outline)
        missing = [t for t in titles if t and t not in joined]
        if missing:
            bad.append("%d contents entries not in the PDF outline: %s"
                       % (len(missing), missing[:3]))

    bbox = run(["pdftotext", "-bbox", str(pdf), "-"])
    page_no = 0
    for line in bbox.splitlines():
        m = re.search(r'<page width="([0-9.]+)" height="([0-9.]+)">', line)
        if m:
            page_no += 1
            continue
        if page_no == 0 or "<word " not in line:
            continue
        wm = re.search(r'xMin="([0-9.]+)" yMin="([0-9.]+)" xMax="([0-9.]+)" yMax="([0-9.]+)"',
                       line)
        if not wm:
            continue
        x0, y0, x1, y1 = (float(v) for v in wm.groups())
        if x0 < 4 or x1 > 428 or y0 < 4 or y1 > 644:
            bad.append("word outside the safe area on page %d: %r" % (page_no, line[-40:]))
            break

    # Two words that collide sit inside the text block, so the safe-area test above
    # cannot see them: a narrow table column overflows into its neighbour. Compare the
    # boxes of words set on one line; an overlap beyond kerning tolerance is a defect.
    words = {}
    page_no = 0
    for line in bbox.splitlines():
        m = re.search(r'<page width="([0-9.]+)" height="([0-9.]+)">', line)
        if m:
            page_no += 1
            continue
        wm = re.search(r'<word xMin="([0-9.]+)" yMin="([0-9.]+)" xMax="([0-9.]+)" '
                       r'yMax="([0-9.]+)">(.*)</word>', line)
        if page_no == 0 or not wm:
            continue
        x0, y0, x1, y1, txt = wm.groups()
        key = round((float(y0) + float(y1)) / 2)
        words.setdefault((page_no, key), []).append((float(x0), float(x1), txt))
    collisions = 0
    for (pg, _), row in sorted(words.items()):
        row.sort()
        for a, b in zip(row, row[1:]):
            if b[0] < a[1] - 1.2:
                if collisions < 4:
                    bad.append("words collide on page %d: %r into %r by %.1f pt"
                               % (pg, a[2], b[2], a[1] - b[0]))
                collisions += 1
    if collisions > 4:
        bad.append("%d collisions in all" % collisions)
    return bad, pages


def main():
    pdf = PDF
    args = sys.argv[1:]
    if "--pdf" in args:
        pdf = pathlib.Path(args[args.index("--pdf") + 1])
    bad = check_log()
    if not pdf.exists():
        bad.append("PDF missing: %s" % pdf)
    else:
        b2, pages = check_pdf(pdf)
        bad += b2
        print("pages: %d" % pages)
    print("verify: %s" % ("ok" if not bad else "FAILED"))
    for b in bad:
        print("  -", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
