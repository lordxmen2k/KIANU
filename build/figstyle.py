"""Shared style for the book's figures.

Same palette as the pages and the cover plates (source/preamble.tex, cover), the
same three typefaces (IBM Plex Serif, Sans, Mono), drawn at 1:1 final size so a
point in the figure is a point on the page: text width 332.44 pt = 4.617 in.
Nothing is scaled by \includegraphics; every figure is placed at width=\textwidth.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams.update({
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "font.family": "IBM Plex Serif",
    "axes.linewidth": 0.5,
    "savefig.transparent": False,
})
from matplotlib import font_manager as fm

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
FIGDIR = ROOT / "figures"

for _f in sorted(FONTS.glob("IBMPlex*.ttf")):
    fm.fontManager.addfont(str(_f))

PAPER = "#F6EFDB"      # the page ground
PANEL = "#EDE2C8"      # a raised panel
INK = "#241E16"
SLATE = "#6B5C44"
INDIGO = "#1F3E7C"
INDIGOD = "#142A57"
WASHED = "#E3E8F1"
SAND = "#C8B48A"
TEAL = "#2A6A4F"
VERM = "#A5422B"
HAIR = "#DCCFAE"
RULE = "#EBE1C6"

WIDTH_IN = 4.617        # 332.44 pt, the text width

SERIF = "IBM Plex Serif"
SANS = "IBM Plex Sans"
MONO = "IBM Plex Mono"

T = 6.6   # base type size in the figures, in points
TS = 5.9  # small
TL = 7.4  # large


def canvas(h, w=WIDTH_IN):
    """A page-sized figure in inches: the axes are the page, 1 unit = 1 inch."""
    import matplotlib.pyplot as plt
    fig = plt.figure(figsize=(w, h), dpi=300)
    fig.patch.set_facecolor(PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_facecolor(PAPER)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    FIGDIR.mkdir(exist_ok=True)
    out = FIGDIR / (name + ".pdf")
    fig.savefig(out, facecolor=fig.get_facecolor())
    fig.savefig(FIGDIR / (name + ".png"), dpi=200, facecolor=fig.get_facecolor())
    import matplotlib.pyplot as plt
    plt.close(fig)
    print("figure:", out.name)
    return out


def label(ax, x, y, s, size=T, color=INK, family=SERIF, ha="left", va="baseline", **kw):
    return ax.text(x, y, s, fontsize=size, color=color, family=family,
                   ha=ha, va=va, **kw)


def sans(ax, x, y, s, size=TS, color=SLATE, ha="left", va="baseline", **kw):
    """A small letterspaced label, the way the book sets its running labels."""
    return ax.text(x, y, s, fontsize=size, color=color, family=SANS,
                   ha=ha, va=va, **kw)


def rule(ax, x0, x1, y, color=HAIR, lw=0.6, **kw):
    ax.plot([x0, x1], [y, y], color=color, lw=lw, solid_capstyle="butt", **kw)
