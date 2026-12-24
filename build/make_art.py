#!/usr/bin/env python3
"""Draw the two cover plates for KIANU.

Style: watercolour (research/cover_draw.json, attempt 0, drawn by the house
rule).  Idiom: Babylonian.  A granulating papyrus ground, a lapis sky and an
ochre horizon, a stepped ziggurat, an eight-pointed star, and cuneiform wedges
pressed in rows.  The front is the agent's own record written in the open; the
back is a strip of the record read downward as a chain, with the lapis seal at
its foot.  No lettering is baked into the plates; the type is set over them in
LaTeX.
"""
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["pdf.fonttype"] = 3
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Rectangle, Circle

ROOT = pathlib.Path(__file__).resolve().parent.parent

PAPYRUS = "#F2E6C9"
PAPYRUS_D = "#E4D3AE"
INK = "#2A2118"
LAPIS = "#2B4C8C"
LAPIS_L = "#6E8CC0"
OCHRE = "#B98A3E"
OCHRE_L = "#D3A962"
REED = "#3E6B4F"

W, H = 6.0, 9.0


def page():
    fig = plt.figure(figsize=(W, H), dpi=300)
    fig.patch.set_facecolor(PAPYRUS)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.set_facecolor(PAPYRUS)
    ax.add_patch(Rectangle((0, 0), W, H, fc=PAPYRUS, ec="none", zorder=0))
    grain(ax)
    return fig, ax


def grain(ax):
    """A fibre texture laid over the ground: the tooth of the sheet."""
    rng = np.random.default_rng(20261224)
    n = 420
    base = np.array([1.0, 1.0, 1.0])
    noise = rng.normal(0.0, 0.055, size=(n, n, 1))
    fibres = rng.normal(0.0, 0.012, size=(n, 1, 1)) + rng.normal(0.0, 0.012,
                                                             size=(1, n, 1))
    tex = np.clip(base + noise + fibres, 0.0, 1.0)
    ax.imshow(tex, extent=(0, W, 0, H), origin="lower", interpolation="bilinear",
              alpha=0.55, zorder=1, aspect="auto")


def blob(ax, cx, cy, rx, ry, color, alpha=0.22, seed=0, wobble=0.16,
         edge=True, z=2, n=48):
    """One watercolour wash: a smooth uneven shape, with a pooled edge."""
    rng = np.random.default_rng(seed)
    theta = np.linspace(0, 2 * math.pi, n, endpoint=False)
    k = np.array([1.0, 0.55, 0.30, 0.16, 0.08])
    radii = np.ones(n)
    for i, amp in enumerate(k):
        radii += amp * rng.normal(0, wobble / (i + 1)) * np.cos(
            (i + 1) * theta + rng.uniform(0, 2 * math.pi))
    xs = cx + rx * radii * np.cos(theta)
    ys = cy + ry * radii * np.sin(theta)
    poly = np.column_stack([xs, ys])
    ax.add_patch(Polygon(poly, closed=True, fc=color, ec="none", alpha=alpha,
                         zorder=z))
    if edge:
        ax.plot(np.append(xs, xs[0]), np.append(ys, ys[0]), color=color,
                lw=0.9, alpha=min(0.45, alpha * 1.6), zorder=z + 0.1,
                solid_capstyle="round")


def wash_field(ax, y0, y1, color, seed, n=9, alpha=0.10, z=2):
    rng = np.random.default_rng(seed)
    for i in range(n):
        cx = rng.uniform(0.2, W - 0.2)
        cy = rng.uniform(y0, y1)
        blob(ax, cx, cy, rng.uniform(0.9, 2.0), rng.uniform(0.35, 0.8), color,
             alpha=alpha * rng.uniform(0.7, 1.25), seed=seed + i, wobble=0.22,
             edge=False, z=z)


def wedge(ax, x, y, w=0.20, h=0.11, angle=0.0, color=INK, alpha=0.85, z=6):
    """A cuneiform wedge: a triangular head and a tail."""
    tri = np.array([[0.0, -h / 2], [w * 0.5, 0.0], [0.0, h / 2]])
    tail = np.array([[w * 0.50, -h * 0.10], [w, 0.0],
                     [w * 0.50, h * 0.10]])
    ca, sa = math.cos(angle), math.sin(angle)
    def rot(pts):
        return np.array([[x + p[0] * ca - p[1] * sa, y + p[0] * sa + p[1] * ca]
                         for p in pts])
    ax.add_patch(Polygon(rot(tri), closed=True, fc=color, ec="none", alpha=alpha,
                         zorder=z))
    ax.add_patch(Polygon(rot(tail), closed=True, fc=color, ec="none",
                         alpha=alpha * 0.85, zorder=z))


def wedge_row(ax, x0, x1, y, n=4, color=INK, alpha=0.85, seed=0, z=6):
    rng = np.random.default_rng(seed)
    step = (x1 - x0) / n
    for i in range(n):
        wedge(ax, x0 + step * i, y + rng.uniform(-0.012, 0.012),
              w=step * rng.uniform(0.55, 0.72), h=0.10,
              angle=rng.uniform(-0.10, 0.10), color=color, alpha=alpha, z=z)


def wedge_column(ax, x, y0, y1, rows=6, per_row=3, width=0.62, color=INK,
                 alpha=0.86, seed=11, z=6):
    rng = np.random.default_rng(seed)
    step = (y1 - y0) / max(1, rows - 1)
    for r in range(rows):
        y = y0 + step * r
        n = per_row if r % 2 == 0 else max(1, per_row - 1)
        span = width * rng.uniform(0.8, 1.0)
        for i in range(n):
            x0 = x - span / 2 + (span / n) * i
            wedge(ax, x0, y + rng.uniform(-0.01, 0.01),
                  w=(span / n) * rng.uniform(0.55, 0.75), h=0.10,
                  angle=rng.uniform(-0.08, 0.08), color=color,
                  alpha=alpha * rng.uniform(0.85, 1.0), z=z)


def star8(ax, cx, cy, r, color=LAPIS, alpha=0.9, z=7):
    for rot in (0.0, math.pi / 4):
        pts = [(cx + r * math.cos(rot + k * math.pi / 2),
                cy + r * math.sin(rot + k * math.pi / 2)) for k in range(4)]
        ax.add_patch(Polygon(pts, closed=True, fc="none", ec=color, lw=1.5,
                             alpha=alpha, zorder=z))
    ax.add_patch(Circle((cx, cy), r * 0.16, fc=color, ec="none", alpha=alpha,
                        zorder=z))


def ziggurat(ax, cx, base_y, width, tiers=5, tier_h=0.44, inset=0.22,
             wash=OCHRE, alpha=0.30, ink=INK, z=4):
    for t in range(tiers):
        w = width - 2 * inset * t
        y = base_y + t * tier_h
        ax.add_patch(Rectangle((cx - w / 2, y), w, tier_h, fc=PAPYRUS,
                               ec="none", alpha=0.52, zorder=z - 0.1))
        ax.add_patch(Rectangle((cx - w / 2, y), w, tier_h,
                               fc=wash, ec="none", alpha=alpha * (1.0 - 0.07 * t) + 0.06,
                               zorder=z))
        ax.add_patch(Rectangle((cx - w / 2, y), w, tier_h, fill=False, ec=ink,
                               lw=0.8, alpha=0.55, zorder=z + 0.3))
        for sx in (cx - w / 2, cx + w / 2):
            ax.plot([sx, sx], [y, y + tier_h], color=ink, lw=0.6, alpha=0.35,
                    zorder=z + 0.3)
    top_y = base_y + tiers * tier_h
    w_top = width - 2 * inset * tiers
    ax.add_patch(Rectangle((cx - w_top * 0.22, top_y), w_top * 0.44, 0.22,
                           fc=PAPYRUS, ec=ink, lw=0.7, alpha=0.75, zorder=z + 0.4))
    ax.add_patch(Rectangle((cx - w_top * 0.22, top_y), w_top * 0.44, 0.22,
                           fc=wash, ec="none", alpha=0.22, zorder=z + 0.45))
    return top_y + 0.22


def ground_line(ax, y, xs=None, color=INK, alpha=0.5, lw=0.8, z=5):
    xs = xs or (0.35, W - 0.35)
    ax.plot(xs, [y, y], color=color, lw=lw, alpha=alpha, zorder=z)


def front():
    fig, ax = page()
    # lapis sky, higher and lighter as it lifts off the page
    wash_field(ax, 3.4, 5.75, LAPIS_L, seed=101, n=18, alpha=0.065)
    wash_field(ax, 4.6, 5.95, LAPIS, seed=141, n=8, alpha=0.045)
    # ochre ground: one broad band and a darker foot
    wash_field(ax, 2.15, 3.15, OCHRE_L, seed=201, n=14, alpha=0.11)
    wash_field(ax, 2.05, 2.6, OCHRE, seed=241, n=8, alpha=0.09)
    ground_line(ax, 2.62, (0.55, 5.45), alpha=0.55)
    # the ziggurat, off centre, and its star
    top = ziggurat(ax, 2.45, 2.66, 2.30, tiers=5, tier_h=0.42, inset=0.19)
    star8(ax, 2.45, top + 0.46, 0.40, color=LAPIS, alpha=0.85)
    # the cuneiform column beside it: the record, written in the open
    for i, (x, y0, y1) in enumerate([(4.72, 2.78, 5.42)]):
        wedge_column(ax, x, y0, y1, rows=7, per_row=3, width=0.60, seed=13 + i)
    fig.savefig(ROOT / "figures" / "cover_front_art.pdf", format="pdf",
                facecolor=PAPYRUS)
    plt.close(fig)


def back():
    fig, ax = page()
    wash_field(ax, 2.9, 5.9, LAPIS_L, seed=301, n=14, alpha=0.055)
    wash_field(ax, 5.4, 6.8, LAPIS, seed=341, n=7, alpha=0.04)
    # a papyrus strip low in the frame: the record read down as a chain
    x0, x1, y0, y1 = 0.80, 5.20, 1.05, 3.05
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=PAPYRUS_D, ec="none",
                           alpha=0.75, zorder=3))
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=INK,
                           lw=0.8, alpha=0.5, zorder=4))
    rows = 6
    step = (y1 - y0 - 0.28) / (rows - 1)
    for r in range(rows):
        y = y1 - 0.28 - step * r
        ax.plot([x0 + 0.18, x1 - 0.18], [y + 0.13, y + 0.13], color=INK,
                lw=0.4, alpha=0.30, zorder=4)
        wedge_row(ax, x0 + 0.22, x1 - 0.30, y, n=5, seed=77 + r, z=6)
        if r < rows - 1:
            ax.plot([x1 - 0.16, x1 - 0.16], [y - 0.02, y - step + 0.14],
                    color=LAPIS, lw=0.8, alpha=0.55, zorder=5)
    # the lapis seal at the foot of the column
    ax.add_patch(Circle((x1 - 0.16, y0 - 0.02), 0.13, fc="none", ec=LAPIS,
                        lw=1.1, alpha=0.8, zorder=7))
    ax.add_patch(Circle((x1 - 0.16, y0 - 0.02), 0.05, fc=LAPIS, ec="none",
                        alpha=0.75, zorder=7))
    fig.savefig(ROOT / "figures" / "cover_back_art.pdf", format="pdf",
                facecolor=PAPYRUS)
    plt.close(fig)


if __name__ == "__main__":
    (ROOT / "figures").mkdir(exist_ok=True)
    front()
    back()
    print("plates: figures/cover_front_art.pdf figures/cover_back_art.pdf")
