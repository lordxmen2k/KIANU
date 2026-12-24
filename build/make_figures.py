#!/usr/bin/env python3
"""Draw the figures of the book.

Each function draws one plate at final size in the house palette and returns the
path of the PDF in figures/.  Numbers are the survey's own (rows 4 and 24 of the
ledger); a figure adds no fact that the ledger does not carry.

Usage: python3 build/make_figures.py [name ...]     (no argument: all)
"""
import sys

from matplotlib.patches import Rectangle, FancyArrowPatch, FancyBboxPatch

from figstyle import (canvas, save, label, sans, rule, WIDTH_IN,
                      PAPER, PANEL, INK, SLATE, INDIGO, INDIGOD, WASHED, SAND,
                      TEAL, VERM, HAIR, RULE, SERIF, SANS, MONO, T, TS, TL)


def dots(ax, x0, y0, n, cols, pitch, size, color, alpha=1.0, zorder=3):
    """n dots in a grid of `cols` columns, bottom left at (x0, y0), pitch in
    inches, marker area `size` pt^2."""
    xs, ys = [], []
    for i in range(n):
        c, r = i % cols, i // cols
        xs.append(x0 + c * pitch)
        ys.append(y0 + r * pitch)
    ax.scatter(xs, ys, s=size, c=color, alpha=alpha, linewidths=0, zorder=zorder)


def arrow(ax, p0, p1, color=INDIGO, lw=0.7, style="-|>", rad=0.0, ms=5, zorder=4, ls="-"):
    a = FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color,
                        lw=lw, connectionstyle="arc3,rad=%s" % rad, zorder=zorder,
                        linestyle=ls, shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    return a


def box(ax, x, y, w, h, fc=PANEL, ec=None, lw=0.5, r=0.03, zorder=2):
    b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=%s" % r,
                       facecolor=fc, edgecolor=ec or "none", linewidth=lw, zorder=zorder)
    ax.add_patch(b)
    return b


# -------------------------------------------------------- 02 the survey ----

def fig02_population():
    """The first ten thousand identities on mainnet, and what they carry."""
    h = 3.05
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE FIRST TEN THOUSAND IDENTITIES ON ETHEREUM MAINNET")

    pitch = 0.0116
    fx, fy = 0.26, 1.15
    dots(ax, fx, fy, 10000, 100, pitch, 0.40, SAND, alpha=0.95, zorder=2)
    label(ax, fx, fy - 0.19, "10,000 identities", size=TS, color=SLATE, family=SANS)
    label(ax, fx, fy - 0.33, "one dot, one identity", size=TS, color=SLATE, family=SANS)

    rows = [
        (628, 26, 2.18, "receive feedback"),
        (67, 12, 1.62, "expose a service record"),
        (19, 7, 1.07, "combine metadata, services,\nfeedback and cross-chain registration"),
    ]
    for n, cols, yc, text in rows:
        nrows = (n + cols - 1) // cols
        y0 = yc - (nrows - 1) * pitch / 2
        dots(ax, 1.62, y0, n, cols, pitch, 1.35, INDIGO)
        label(ax, 2.36, yc, "%d" % n, size=TL, color=INK, ha="right", va="center")
        label(ax, 2.46, yc, text, size=T, color=INK, va="center", linespacing=1.25)

    by = 0.34
    t0, t1 = 0.26, 4.36
    ax.add_patch(Rectangle((t0, by), t1 - t0, 0.13, facecolor=RULE, edgecolor="none"))
    ax.add_patch(Rectangle((t0, by), (t1 - t0) * 0.514, 0.13, facecolor=INDIGO, edgecolor="none"))
    label(ax, t0 + 0.03, by + 0.048, "ten largest owner wallets, 51.4 per cent",
          size=TS, color=PAPER, family=SANS)
    label(ax, t0 + (t1 - t0) * 0.514 + 0.05, by + 0.048, "9,860 other wallets",
          size=TS, color=SLATE, family=SANS)
    return save(fig, "fig02-population")


def fig02_chains():
    """Validity and reviewer coordination on three chains, on one per-cent scale."""
    h = 2.30
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "VALID REGISTRATION FILE AND COORDINATED REVIEWERS, THREE CHAINS")
    chains = [("Ethereum", 3, 73.5), ("BNB Smart Chain", 4, 59.2), ("Base", 15, 90.6)]
    x0, x1 = 0.98, 4.30
    top, step = h - 0.60, 0.44
    for t in (0, 25, 50, 75, 100):
        xt = x0 + (x1 - x0) * t / 100
        ax.plot([xt, xt], [top - 0.60, top + 0.16], color=RULE, lw=0.5, zorder=0)
    for i, (name, valid, coord) in enumerate(chains):
        y = top - i * step
        label(ax, x0 - 0.12, y, name, size=T, color=INK, ha="right")
        ax.plot([x0, x1], [y, y], color=HAIR, lw=0.5, zorder=1)
        xv = x0 + (x1 - x0) * valid / 100
        xc = x0 + (x1 - x0) * coord / 100
        ax.plot([xv, xc], [y, y], color=SAND, lw=0.9, zorder=2)
        ax.scatter([xv], [y], s=22, c=INDIGO, zorder=3, linewidths=0)
        ax.scatter([xc], [y], s=22, c=VERM, zorder=3, linewidths=0)
        label(ax, xv, y + 0.10, "%d%%" % valid, size=TS, color=INDIGO, ha="center")
        label(ax, xc, y + 0.10, "%.1f%%" % coord, size=TS, color=VERM, ha="center")
        if i == len(chains) - 1:
            for t in (0, 25, 50, 75, 100):
                xt = x0 + (x1 - x0) * t / 100
                ax.plot([xt, xt], [y - 0.22, y - 0.16], color=HAIR, lw=0.5)
                label(ax, xt, y - 0.36, "%d" % t, size=TS, color=SLATE, ha="center")
            label(ax, x1 + 0.06, y - 0.36, "%", size=TS, color=SLATE, ha="left")
    ax.scatter([0.30], [0.24], s=16, c=INDIGO, linewidths=0)
    label(ax, 0.38, 0.24, "exposed a valid registration file with a live service endpoint",
          size=TS, color=SLATE, family=SANS)
    ax.scatter([0.30], [0.07], s=16, c=VERM, linewidths=0)
    label(ax, 0.38, 0.07, "reviewers classified as coordinated", size=TS, color=SLATE, family=SANS)
    return save(fig, "fig02-chains")


# --------------------------------------------------- 03 the interlock ----

def fig03_interlock():
    """The five rules as one rule: a pair, a triangle, and one joint."""
    h = 3.34
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE FIVE RULES HOLD ONLY AS A SET")

    def node(x, y, w, num, text):
        box(ax, x, y, w, 0.40, fc=PANEL, ec=HAIR, lw=0.5)
        label(ax, x + 0.09, y + 0.20, num, size=TL, color=INDIGO, va="center")
        label(ax, x + 0.30, y + 0.20, text, size=6.3, color=INK, va="center", linespacing=1.2)

    node(0.30, 2.44, 1.05, "1", "the key is\nthe root")
    node(0.30, 1.12, 1.05, "4", "pre-committed,\nno recovery")
    arrow(ax, (0.62, 2.44), (0.62, 1.52), color=INDIGO, lw=0.8, style="<|-|>", ms=5)
    label(ax, 0.72, 1.98, "one decision,\ntwo sides", size=TS, color=SLATE, va="center",
          style="italic", linespacing=1.25)

    node(3.05, 2.30, 1.31, "2", "one named chain,\nin clear")
    node(2.03, 1.38, 1.40, "3", "every change\nis an entry")
    node(3.05, 0.46, 1.31, "5", "a live check at\nthe operation")
    arrow(ax, (3.32, 2.30), (3.05, 1.78), color=INDIGO, lw=0.7)
    arrow(ax, (3.02, 1.38), (3.42, 0.86), color=INDIGO, lw=0.7)
    arrow(ax, (4.12, 0.86), (4.12, 2.30), color=INDIGO, lw=0.7)
    arrow(ax, (2.03, 1.58), (1.35, 1.32), color=VERM, lw=0.7, rad=-0.15)

    label(ax, 3.44, 2.02, "anyone can read it", size=TS, color=SLATE, style="italic")
    label(ax, 3.34, 1.16, "the view it reads", size=TS, color=SLATE, style="italic")
    label(ax, 4.22, 1.58, "authority to act", size=TS, color=SLATE, style="italic",
          rotation=90, ha="center", va="center")
    label(ax, 1.60, 1.78, "carries the\ncommitment", size=TS, color=VERM, style="italic",
          ha="center", va="center", linespacing=1.25)
    return save(fig, "fig03-interlock")


# ------------------------------------------------- 06 pre-rotation ----

def fig06_prerotation():
    """Pre-committed rotation: the statement is made, held, and later published."""
    h = 3.46
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE COMMITMENT IS MADE BEFORE IT IS NEEDED")

    colw = 1.92
    x = [0.26, 0.26 + colw + 0.16]
    bands = [("K0", "the key that signs now"), ("K1", "committed at K0, current after the rotation")]
    for i, (name, note) in enumerate(bands):
        y = 2.52
        ax.add_patch(Rectangle((x[i], y), colw, 0.46, facecolor=PAPER, edgecolor=HAIR, lw=0.5))
        label(ax, x[i] + 0.12, y + 0.31, name, size=TL, color=INDIGO, family=MONO, va="center")
        label(ax, x[i] + 0.12, y + 0.13, note, size=TS, color=SLATE, va="center")
    ents = [(0, "register", "key K0\ncommit_next = H(stmt K1)"),
            (1, "rotate", "publishes stmt K1\nkey K1, commit_next = H(stmt K2)")]
    for i, kind, body in ents:
        y = 1.82
        box(ax, x[i], y, colw, 0.58, fc=PANEL, ec=None)
        label(ax, x[i] + 0.12, y + 0.44, kind, size=TS, color=INDIGO, family=MONO)
        label(ax, x[i] + 0.12, y + 0.20, body, size=TS, color=INK, va="center", linespacing=1.35)
    label(ax, 0.26, 1.68, "entries on the chain", size=TS, color=SLATE, family=SANS)

    sy = 0.86
    box(ax, 0.30, sy, 1.84, 0.52, fc=PAPER, ec=SAND, lw=0.7)
    label(ax, 0.42, sy + 0.38, "statement, signed by K0", size=TS, color=INK, family=SANS)
    label(ax, 0.42, sy + 0.16, "{agent, kind: rotate, key: K1}", size=TS, color=SLATE,
          style="italic")
    label(ax, 0.30, sy - 0.16, "held, not published", size=TS, color=SLATE, family=SANS)
    arrow(ax, (2.14, sy + 0.40), (2.22, 1.80), color=SAND, lw=0.9, rad=0.25, ms=5)
    label(ax, 2.44, 1.28, "published at the rotation", size=TS, color=SLATE, style="italic")

    ty = 0.14
    box(ax, 2.72, ty - 0.02, 1.64, 0.50, fc=PAPER, ec=VERM, lw=0.5)
    label(ax, 2.82, ty + 0.33, "a thief holding K0", size=TS, color=VERM, family=SANS)
    label(ax, 2.82, ty + 0.14, "any successor it names\nfails the commitment", size=TS,
          color=SLATE, style="italic", va="center", linespacing=1.3)
    label(ax, 0.26, ty + 0.33, "it can sign claims while K0 is current", size=TS, color=INK)
    label(ax, 0.26, ty + 0.13, "it cannot take the name", size=TS, color=INK)
    return save(fig, "fig06-prerotation")


# ------------------------------------------------- 11 entry anatomy ----

def fig11_anatomy():
    """The nine fields, what the signature covers and what the hash covers."""
    fields = [("v", "1"), ("chain", "kianu-reference"), ("seq", "4"), ("prev", "64 hex"),
              ("type", "claim"), ("agent", "ki1:2d194b46\u2026"),
              ("body", "{claims: {skills, assignments, scope}}"),
              ("sig", "{key, alg, value}"), ("hash", "64 hex")]
    rows = len(fields)
    rh, gap = 0.27, 0.095
    h = 0.60 + rows * (rh + gap) + 0.46
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE NINE FIELDS OF ONE ENTRY, IN ORDER")
    top = h - 0.52
    ys = []
    for i, (name, value) in enumerate(fields):
        y = top - (i + 1) * (rh + gap) + gap
        ys.append(y)
        box(ax, 0.26, y, 3.72, rh, fc=PANEL if i % 2 == 0 else PAPER, ec=HAIR, lw=0.4)
        label(ax, 0.36, y + rh / 2, name, size=T, color=INDIGO, family=MONO, va="center")
        label(ax, 0.98, y + rh / 2, value, size=T, color=INK, va="center")

    def bracket(x, y0, y1, text, color):
        ax.plot([x, x], [y0, y1], color=color, lw=0.7)
        for yy in (y0, y1):
            ax.plot([x - 0.05, x], [yy, yy], color=color, lw=0.7)
        label(ax, x + 0.09, (y0 + y1) / 2, text, size=TS, color=color, family=SANS,
              rotation=90, ha="center", va="center")

    ytop = ys[0] + rh
    bracket(4.02, ys[6] + rh, ytop, "signed: v to body", INDIGO)
    bracket(4.26, ys[7] + rh, ytop, "hashed: v to sig", SLATE)
    label(ax, 0.26, 0.22,
          "prev is the hash of the entry before; at seq 0 it is sixty-four zeros",
          size=TS, color=SLATE, family=SANS)
    return save(fig, "fig11-anatomy")


# ------------------------------------------------------- 13 the gate ----

def fig13_gate():
    """The four legs of the live check, and the reason each one returns."""
    h = 4.62
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE LIVE CHECK RETURNS ON THE FIRST FAILURE")
    label(ax, 0.26, h - 0.52, "an operation: actor, action, resource, delegator, seq, signed",
          size=TS, color=INK)
    label(ax, 0.26, h - 0.68,
          "read against the actor's view at that seq, and the delegator's if there is one",
          size=TS, color=SLATE, style="italic")

    gates = [
        ("1", "key_current", "is the signing key the key current at that position?",
         ["key_superseded", "bad_signature"]),
        ("2", "claim_current", "does the actor's claim at that position carry the action?",
         ["claim_missing"]),
        ("3", "grant_current",
         "if delegated, does the delegator's claim assign that action\nover that resource, inside the grant's scope, to this actor?",
         ["grant_missing", "outside_grant_scope"]),
        ("4", "in_scope", "is the resource covered by the actor's own claimed scope?",
         ["outside_scope"]),
    ]
    bx, bw, bh = 0.94, 2.36, 0.60
    ytop, step = h - 1.38, 0.78
    for i, (num, leg, q, reasons) in enumerate(gates):
        y = ytop - i * step
        box(ax, bx, y, bw, bh, fc=PANEL, ec=HAIR, lw=0.45)
        label(ax, bx + 0.10, y + bh - 0.15, num, size=TS, color=INDIGO, va="center")
        label(ax, bx + 0.26, y + bh - 0.15, leg, size=5.3, color=INDIGO, family=MONO, va="center")
        label(ax, bx + 0.10, y + 0.20, q, size=5.8, color=INK, va="center", linespacing=1.3)
        arrow(ax, (bx + bw, y + bh - 0.15), (bx + bw + 0.12, y + bh - 0.15),
              color=VERM, lw=0.7, ms=4)
        for j, r in enumerate(reasons):
            label(ax, bx + bw + 0.16, y + bh - 0.15 - j * 0.16, r, size=5.3, color=VERM,
                  family=MONO, va="center")
        if i < len(gates) - 1:
            arrow(ax, (bx + 0.26, y), (bx + 0.26, y - step + bh), color=INDIGO, lw=0.7, ms=4)

    yend = ytop - 3 * step
    box(ax, bx, yend - 0.60, 1.40, 0.40, fc=WASHED, ec=None)
    label(ax, bx + 0.10, yend - 0.40, "all four true \u2192 OK", size=T, color=TEAL, va="center")
    arrow(ax, (bx + 0.26, yend), (bx + 0.26, yend - 0.20), color=INDIGO, lw=0.7, ms=4)
    return save(fig, "fig13-gate")


# --------------------------------------------- 14 the two entities ----

def fig14_spine():
    """Nine entries of one chain, written by two agents on either side of the spine."""
    rows = [
        (0, "K", "register\nkey 023c75\u2026, commitment 8ab9eb\u2026"),
        (1, "O", "register\nkey 02ce1f\u2026, commitment a97741\u2026"),
        (2, "K", "claim\nfreight.book, scope consignment/*"),
        (3, "O", "claim\ncustoms.file, scope consignment/*"),
        (4, "K", "claim\nassigns customs.file to orinoco-9\nover consignment/C-4417"),
        (5, "O", "claim\nadds customs.brokerage"),
        (6, "K", "claim\nnarrows the scope to\nconsignment/bookings/*"),
        (7, "O", "claim\nnarrows its own scope to entry/*"),
        (8, "K", "rotate\nto the key committed at seq 0"),
    ]
    h = 4.14
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "ONE CHAIN, NINE ENTRIES, TWO AGENTS")
    spine = 2.31
    ax.plot([spine, spine], [0.44, 3.56], color=HAIR, lw=0.7, zorder=1)
    label(ax, spine - 0.12, 3.68, "kestrel-114", size=T, color=INDIGO, ha="right", family=SANS)
    label(ax, spine + 0.12, 3.68, "orinoco-9", size=T, color=TEAL, family=SANS)

    ytop, step = 3.42, 0.355
    for i, (seq, who, text) in enumerate(rows):
        y = ytop - i * step
        col = INDIGO if who == "K" else TEAL
        ax.scatter([spine], [y], s=11, c=col, zorder=3, linewidths=0)
        label(ax, 0.26, y, str(seq), size=TS, color=SLATE, va="center", family=MONO)
        if who == "K":
            label(ax, spine - 0.10, y, text, size=5.9, color=INK, ha="right", va="center",
                  linespacing=1.3)
        else:
            label(ax, spine + 0.10, y, text, size=5.9, color=INK, va="center", linespacing=1.3)

    # the grant at seq 4 is what the first operation rests on
    y4 = ytop - 4 * step
    arrow(ax, (spine + 0.06, y4), (spine + 0.40, y4), color=TEAL, lw=0.7, ms=4)
    label(ax, spine + 0.48, y4, "the grant the first\noperation rests on", size=TS, color=TEAL,
          style="italic", va="center", linespacing=1.3)
    return save(fig, "fig14-spine")


# --------------------------------------------------- 15 the verdicts ----

def fig15_verdicts():
    """Five operations placed at the position they are checked under, and the verdict."""
    h = 3.06
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "FIVE OPERATIONS AGAINST THE POSITIONS OF THE RECORD")
    x0, x1 = 0.90, 4.28

    def X(seq):
        return x0 + (x1 - x0) * seq / 8

    axis_y = 2.02
    ax.plot([0.82, 4.34], [axis_y, axis_y], color=HAIR, lw=0.6)
    types = ["register", "claim", "claim", "claim", "claim", "claim", "claim", "claim", "rotate"]
    who = "KOKOKOKOK"
    for s, t in enumerate(types):
        ax.plot([X(s), X(s)], [axis_y - 0.05, axis_y + 0.05], color=HAIR, lw=0.5)
        ax.scatter([X(s)], [axis_y], s=12, c=INDIGO if who[s] == "K" else TEAL,
                   zorder=3, linewidths=0)
        label(ax, X(s), axis_y + 0.22, t, size=4.9, color=SLATE, ha="center")
        label(ax, X(s), axis_y - 0.20, str(s), size=TS, color=SLATE, ha="center")

    ops = [("op1", 4, "OK"), ("op2", 6, "grant_missing"), ("op3", 7, "outside_scope"),
           ("op4", 8, "key_superseded"), ("op5", 8, "OK")]
    ytop = 1.50
    for i, (name, seq, verdict) in enumerate(ops):
        y = ytop - i * 0.29
        ok = verdict == "OK"
        col = TEAL if ok else VERM
        label(ax, 0.26, y, name, size=5.8, color=INK, family=MONO, va="center")
        ax.plot([0.62, X(seq)], [y, y], color=HAIR, lw=0.5, zorder=1)
        ax.scatter([X(seq)], [y], s=22, c=col, zorder=3, linewidths=0)
        if X(seq) > 3.80:
            label(ax, X(seq) - 0.14, y, verdict, size=5.2, color=col, family=MONO,
                  ha="right", va="center")
        else:
            label(ax, X(seq) + 0.14, y, verdict, size=5.2, color=col, family=MONO,
                  va="center")
    label(ax, 0.26, 0.08,
          "at 8 the record also refuses an altered entry, and a claim appended with the superseded key",
          size=TS, color=SLATE, style="italic")
    return save(fig, "fig15-verdicts")



# ------------------------------------------------- 04 key and name ----

def fig04_keyname():
    """The name is the key; a method is a resolver."""
    h = 2.66
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE NAME IS THE KEY; A METHOD IS A RESOLVER")

    y = 1.80
    label(ax, 0.26, y + 0.30, "the rule in this protocol", size=TS, color=SLATE, family=SANS)
    box(ax, 0.26, y - 0.19, 1.06, 0.38, fc=PANEL)
    label(ax, 0.34, y, "public key, 33 bytes", size=5.6, va="center")
    arrow(ax, (1.34, y), (1.62, y))
    label(ax, 1.48, y + 0.14, "sha256", size=5.0, color=SLATE, family=MONO, ha="center")
    box(ax, 1.66, y - 0.19, 1.02, 0.38, fc=PANEL)
    label(ax, 1.74, y, "40 hex digits", size=5.6, va="center")
    arrow(ax, (2.70, y), (2.98, y))
    box(ax, 3.02, y - 0.19, 1.34, 0.38, fc=WASHED)
    label(ax, 3.10, y, "ki1:40ec28\u2026", size=5.8, family=MONO, color=INDIGO, va="center")

    y2 = 0.74
    label(ax, 0.26, y2 + 0.30, "a method on a chain", size=TS, color=SLATE, family=SANS)
    box(ax, 0.26, y2 - 0.19, 1.30, 0.38, fc=PANEL)
    label(ax, 0.34, y2, "did:ethr:0x\u2026", size=5.8, family=MONO, va="center")
    arrow(ax, (1.58, y2), (1.86, y2))
    box(ax, 1.90, y2 - 0.19, 0.94, 0.38, fc=PANEL)
    label(ax, 1.98, y2, "the resolver", size=5.6, va="center")
    arrow(ax, (2.86, y2), (3.14, y2))
    box(ax, 3.18, y2 - 0.19, 1.18, 0.38, fc=PANEL)
    label(ax, 3.26, y2, "the keys it names", size=5.6, va="center")
    label(ax, 0.26, 0.18,
          "a document says which keys can sign; it does not say what the holder may do",
          size=TS, color=SLATE, style="italic")
    return save(fig, "fig04-keyname")


# ----------------------------------------------------- 07 the scope ----

def fig07_scope():
    """A scope is a pattern: the prefix before the wildcard has to match."""
    h = 2.72
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "A SCOPE IS A PATTERN: THE PREFIX HAS TO MATCH")
    res = "consignment/C-4417"
    x0, pitch = 0.98, 0.100
    y = 2.16
    label(ax, 0.26, y, "resource", size=TS, color=SLATE, family=SANS)
    for i, ch in enumerate(res):
        label(ax, x0 + i * pitch, y, ch, size=6.4, family=MONO, ha="center", va="center")
    rule(ax, x0 - 0.05, x0 + 17 * pitch + 0.05, y - 0.14, color=HAIR, lw=0.5)

    rows = [("consignment/*", 12, True, "covered", "the wildcard takes the rest"),
            ("consignment/bookings/*", 12, False, "not covered", "the prefix is longer"),
            ("entry/*", 0, False, "not covered", "the first letter differs")]
    for k, (pat, mm, ok, verdict, why) in enumerate(rows):
        yy = 1.62 - k * 0.58
        for i, ch in enumerate(pat):
            col = INK if i < mm or (ok and ch != "*") else (VERM if i == mm else SLATE)
            if ch == "*" and ok:
                col = INDIGO
            label(ax, x0 + i * pitch, yy, ch, size=6.4, family=MONO, ha="center", va="center",
                  color=col)
        # the bar under the pattern: how far it agrees with the resource
        span = 18 if ok else mm
        ax.add_patch(Rectangle((x0 - 0.03, yy - 0.22), max(span * pitch, 0.02), 0.035,
                               facecolor=TEAL if ok else SAND, edgecolor="none"))
        if ok:
            label(ax, x0 + 13.5 * pitch, yy - 0.14, "the rest", size=4.8, color=SLATE,
                  family=SANS, ha="center")
        else:
            label(ax, x0 + mm * pitch, yy - 0.14, "\u00d7", size=6.0, color=VERM, ha="center")
        label(ax, 3.34, yy + 0.04, verdict, size=5.8, color=TEAL if ok else VERM, va="center")
        label(ax, 3.34, yy - 0.13, why, size=5.2, color=SLATE, style="italic", va="center")
    return save(fig, "fig07-scope")


# ------------------------------------------------------ 08 two roads ----

def fig08_roads():
    """The consensus stack and this protocol, side by side, to the same question."""
    h = 3.50
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "TWO ROADS TO THE SAME QUESTION: WHO ANSWERS FOR THIS AGENT?")
    cols = [("THE CONSENSUS STACK, 2026", 0.26, INDIGO,
             ["an organisation issues the identity",
              "a sponsor stands behind it",
              "short-lived credentials carry the scope",
              "the sponsor can withdraw it"],
             "accountability: a principal who can be asked"),
            ("THIS PROTOCOL", 2.42, TEAL,
             ["the agent generates its own key",
              "the key is the name",
              "the record carries the claims",
              "pre-committed rotation; nobody can withdraw"],
             "accountability: a record anyone can read")]
    for title, cx, col, items, acc in cols:
        label(ax, cx, h - 0.56, title, size=TS, color=col, family=SANS)
        y = h - 0.80
        for i, it in enumerate(items):
            box(ax, cx, y - 0.36, 1.90, 0.36, fc=PANEL, ec=HAIR, lw=0.4)
            label(ax, cx + 0.10, y - 0.18, "%d  %s" % (i + 1, it), size=5.7, va="center")
            if i < 3:
                arrow(ax, (cx + 0.18, y - 0.36), (cx + 0.18, y - 0.54), color=col, lw=0.6, ms=4)
            y -= 0.56
        label(ax, cx, 0.56, acc, size=TS, color=col)
    box(ax, 0.26, 0.12, 4.10, 0.30, fc=WASHED)
    label(ax, 2.31, 0.27, "the wager: the public record replaces the sponsor", size=TS,
          color=INDIGO, ha="center", va="center")
    return save(fig, "fig08-roads")


# ------------------------------------------------- 09 the boundary ----

def fig09_boundary():
    """The record holds four things; a list of things it deliberately does not hold."""
    h = 3.02
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE RECORD, AND WHAT IT DOES NOT HOLD")
    box(ax, 0.26, 0.60, 1.64, 1.96, fc=PANEL, ec=HAIR, lw=0.5)
    label(ax, 0.38, 2.34, "the record holds", size=TS, color=INDIGO, family=SANS)
    y = 2.04
    for it in ["the key, and the commitment", "skills", "assignments", "scope"]:
        label(ax, 0.38, y, it, size=T, color=INK)
        y -= 0.30
    label(ax, 0.38, 0.76, "four fields, folded into a view", size=TS, color=SLATE, style="italic")
    label(ax, 2.12, 2.34, "and it does not hold", size=TS, color=VERM, family=SANS)
    rows = [("endpoints", "a routing question, not a claim"),
            ("reputation", "a second authority, not this one"),
            ("an off-chain document", "the seam this record avoids"),
            ("a receipt", "the check writes nothing"),
            ("a timestamp", "a position is not a time"),
            ("a person's name", "a claim that cannot lawfully be read")]
    y = 2.04
    for name, why in rows:
        label(ax, 2.12, y, "\u00d7  " + name, size=5.8, color=VERM)
        label(ax, 3.12, y, why, size=5.5, color=SLATE, style="italic")
        y -= 0.25
    label(ax, 0.26, 0.26,
          "a field that cannot lawfully be read by anyone does not become a claim",
          size=TS, color=SLATE, family=SANS)
    return save(fig, "fig09-boundary")


# ------------------------------------------------- 10 the lifetime ----

def fig10_mortality():
    """The lifetime of an identity: rotations, and the end that no entry reverses."""
    h = 2.98
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE LIFETIME OF AN IDENTITY")
    y = 1.42
    xs = [0.46, 1.22, 1.98]
    ax.plot([0.30, 2.46], [y, y], color=INDIGO, lw=1.0, zorder=2)
    for i, xx in enumerate(xs):
        ax.scatter([xx], [y], s=16, c=INDIGO, zorder=3, linewidths=0)
        label(ax, xx, y + 0.22, "K%d" % i, size=T, color=INDIGO, family=MONO, ha="center")
        label(ax, xx, y - 0.26, ["born", "rotate", "rotate"][i], size=TS, color=SLATE,
              ha="center", family=SANS)
    xe = 2.52
    ax.plot([xe, xe], [y - 0.10, y + 0.10], color=VERM, lw=0.9)
    ax.plot([xe - 0.07, xe + 0.07], [y - 0.07, y + 0.07], color=VERM, lw=0.9)
    ax.plot([xe - 0.07, xe + 0.07], [y + 0.07, y - 0.07], color=VERM, lw=0.9)
    label(ax, xe, y - 0.26, "the key is lost", size=TS, color=VERM, ha="center")
    ax.plot([xe + 0.10, 3.02], [y, y], color=HAIR, lw=0.7, ls=(0, (2, 1.6)))

    label(ax, 0.26, 2.30, "what every other design in the survey keeps", size=TS, color=SLATE,
          family=SANS)
    arrow(ax, (0.46, y + 0.34), (xe, y + 0.34), color=SAND, lw=0.8, ls=(0, (3, 1.6)), ms=4,
          rad=-0.22)
    label(ax, 1.02, 2.10, "a way back, kept by every other design", size=TS,
          color=SLATE, style="italic")

    label(ax, 3.20, 2.02, "the line stops.", size=T, color=INK)
    label(ax, 3.20, 1.80, "no entry restores it;", size=TS, color=INK)
    label(ax, 3.20, 1.62, "no custodian can.", size=TS, color=INK)
    label(ax, 3.20, 1.34, "the history stays", size=TS, color=SLATE)
    label(ax, 3.20, 1.16, "readable: the last", size=TS, color=SLATE)
    label(ax, 3.20, 0.98, "key has stopped", size=TS, color=SLATE)
    label(ax, 3.20, 0.80, "signing.", size=TS, color=SLATE)
    label(ax, 0.26, 0.30,
          "the authority to use a way back is an identity other than the key",
          size=TS, color=SLATE, family=SANS)
    return save(fig, "fig10-mortality")


# ------------------------------------------------------ 12 the fold ----

def fig12_fold():
    """The view is a fold up to a position; two folds make a difference."""
    h = 3.76
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "A VIEW IS A FOLD UP TO A POSITION")
    x0, x1 = 0.42, 4.22

    def X(s):
        return x0 + (x1 - x0) * s / 8

    y = 3.06
    label(ax, 0.26, y + 0.36, "the chain of nine entries", size=TS, color=SLATE, family=SANS)
    ax.plot([x0 - 0.10, x1 + 0.10], [y, y], color=HAIR, lw=0.6)
    for s in range(9):
        ax.scatter([X(s)], [y], s=10, c=INDIGO if s % 2 == 0 else TEAL, linewidths=0,
                   zorder=3)
        label(ax, X(s), y - 0.20, str(s), size=TS, color=SLATE, ha="center")

    # two views
    views = [(3, 0.26, 2.06, "orinoco-9 at seq 3",
              "skills: [\"customs.file\"]\nscope:  [\"consignment/*\"]"),
             (5, 2.28, 4.34, "orinoco-9 at seq 5",
              "skills: [\"customs.file\",\n         \"customs.brokerage\"]\nscope:  [\"consignment/*\"]")]
    for seq, bx0, bx1, title, body in views:
        box(ax, bx0, 2.02, bx1 - bx0, 0.74, fc=PANEL, ec=HAIR, lw=0.45)
        label(ax, bx0 + 0.10, 2.60, title, size=TS, color=INDIGO, family=SANS)
        label(ax, bx0 + 0.10, 2.30, body, size=5.3, color=INK, family=MONO, va="center",
              linespacing=1.4)
        arrow(ax, (X(seq), y - 0.06), ((bx0 + bx1) / 2, 2.78), color=SAND, lw=0.8, ms=4,
              rad=-0.10 if seq == 3 else 0.10)

    # the difference
    box(ax, 0.26, 0.44, 4.08, 1.10, fc=PAPER, ec=HAIR, lw=0.45)
    label(ax, 0.40, 1.36, "the difference of the two views, as the implementation prints it",
          size=TS, color=SLATE, family=SANS)
    label(ax, 0.40, 1.04,
          "{\"skills\": {\"after\": [\"customs.brokerage\",\n              \"customs.file\"],",
          size=5.6, color=INK, family=MONO, linespacing=1.6)
    label(ax, 0.40, 0.68, "              \"before\": [\"customs.file\"]}}",
          size=5.6, color=INK, family=MONO)
    return save(fig, "fig12-fold")


# --------------------------------------------------- 19 the findings ----

def fig19_findings():
    """The verdict at the facts date: three findings and what each rests on."""
    h = 2.94
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "THE VERDICT AT THE FACTS DATE: THREE FINDINGS")
    rows = [("no earlier specification was found to combine the five rules",
             "the survey of 24 December 2026, rows 1 to 44 of the ledger"),
            ("the position is coherent and it is bounded",
             "five rules that hold as a set; two departures stated as arguments"),
            ("the record is writable, readable and implemented",
             "9 fields, 3 types, 9 entries, 5 verdicts, 30 checks")]
    y = h - 0.62
    for i, (finding, rests) in enumerate(rows):
        box(ax, 0.26, y - 0.62, 4.08, 0.62, fc=PANEL if i % 2 == 0 else PAPER, ec=HAIR, lw=0.4)
        label(ax, 0.40, y - 0.22, "%d" % (i + 1), size=TL, color=INDIGO, va="center")
        label(ax, 0.70, y - 0.22, finding, size=T, color=INK, va="center")
        label(ax, 0.70, y - 0.45, "rests on: " + rests, size=TS, color=SLATE, style="italic",
              va="center")
        y -= 0.78
    return save(fig, "fig19-findings")


# ----------------------------------------------------- 20 the fronts ----

def fig20_fronts():
    """Six observations that would change the verdict."""
    h = 3.04
    fig, ax = canvas(h)
    sans(ax, 0.26, h - 0.20, "SIX OBSERVATIONS THAT WOULD CHANGE THE VERDICT")
    items = [("the chain", "a deployment on a real chain"),
             ("the second implementation", "a divergence in the canonical form"),
             ("the abandonment rate", "whether mortality is tolerable"),
             ("the privacy question", "whether in-clear claims survive the law"),
             ("the standards bodies", "a specification that combines the rules"),
             ("the wager", "unsponsored agents taking each other's claims")]
    for i, (name, settle) in enumerate(items):
        cx = 0.26 if i % 2 == 0 else 2.34
        y = h - 0.60 - (i // 2) * 0.76
        box(ax, cx, y - 0.60, 2.00, 0.60, fc=PANEL if i % 2 == 0 else PAPER, ec=HAIR, lw=0.4)
        label(ax, cx + 0.12, y - 0.20, name, size=TS, color=INDIGO, family=SANS)
        label(ax, cx + 0.12, y - 0.42, settle, size=5.6, color=INK, style="italic")
    return save(fig, "fig20-fronts")

FIGURES = {
    "fig02-population": fig02_population,
    "fig02-chains": fig02_chains,
    "fig03-interlock": fig03_interlock,
    "fig06-prerotation": fig06_prerotation,
    "fig11-anatomy": fig11_anatomy,
    "fig13-gate": fig13_gate,
    "fig14-spine": fig14_spine,
    "fig15-verdicts": fig15_verdicts,
    "fig04-keyname": fig04_keyname,
    "fig07-scope": fig07_scope,
    "fig08-roads": fig08_roads,
    "fig09-boundary": fig09_boundary,
    "fig10-mortality": fig10_mortality,
    "fig12-fold": fig12_fold,
    "fig19-findings": fig19_findings,
    "fig20-fronts": fig20_fronts,
}


if __name__ == "__main__":
    names = sys.argv[1:] or list(FIGURES)
    for n in names:
        FIGURES[n]()
