"""House footprint = the set of grid bays that are built (an L, T or stepped shape, not only a rectangle).

The column grid still covers the bounding rectangle b.buildable (one regular RCC frame, NBC 105), but only the
bays in b.footprint are built. An empty footprint means every bay (the old rectangular house).
Helpers here answer, for any shape:
  - which sides of a bay / room are outside walls (on the house perimeter),
  - the pieces of a room's side that are outside wall,
  - whether a window is allowed on an outside wall piece (bylaw distance to the plot boundary),
  - the house outline as a polygon.
"""
import math

from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

OUT = {"bottom": (0, -1), "top": (0, 1), "left": (-1, 0), "right": (1, 0)}
STEP = {"bottom": (0, -1), "top": (0, 1), "left": (-1, 0), "right": (1, 0)}   # grid index step per side
EPS = 1e-6


def cells(b):
    """built bays"""
    return set(b.footprint) if b.footprint else set(b.grid.cells())


def is_full(b):
    return not b.footprint or len(b.footprint) == len(b.grid.cells())


def house_polygon(b):
    if is_full(b):
        return box(*b.buildable)
    return unary_union([box(*b.grid.cell_rect(c)) for c in cells(b)]).buffer(0)


def cell_outside_sides(b, c):
    """sides of bay c that are outside walls (no built bay next to it on that side)"""
    built = cells(b)
    return [s for s, (di, dj) in STEP.items() if (c[0] + di, c[1] + dj) not in built]


def _cells_along(b, rect, side):
    """grid bays touching the inside of `rect`'s side, with the stretch of that side each one covers"""
    g = b.grid
    x0, y0, x1, y1 = rect
    out = []
    if side in ("bottom", "top"):
        y = y0 + EPS if side == "bottom" else y1 - EPS
        for i in range(g.nx):
            lo, hi = max(x0, g.xs[i]), min(x1, g.xs[i + 1])
            if hi - lo > EPS:
                j = next((j for j in range(g.ny) if g.ys[j] - EPS <= y <= g.ys[j + 1] + EPS), None)
                if j is not None:
                    out.append(((i, j), lo, hi))
    else:
        x = x0 + EPS if side == "left" else x1 - EPS
        for j in range(g.ny):
            lo, hi = max(y0, g.ys[j]), min(y1, g.ys[j + 1])
            if hi - lo > EPS:
                i = next((i for i in range(g.nx) if g.xs[i] - EPS <= x <= g.xs[i + 1] + EPS), None)
                if i is not None:
                    out.append(((i, j), lo, hi))
    return out


def outside_pieces(b, rect, side):
    """pieces (p0, p1) of `rect`'s side that are outside wall. Works for half bays and merged rooms."""
    x0, y0, x1, y1 = rect
    built = cells(b)
    di, dj = STEP[side]
    pieces = []
    for c, lo, hi in _cells_along(b, rect, side):
        # the room side must lie on the bay's edge on that side, and the bay beyond must not be built
        r = b.grid.cell_rect(c)
        edge = {"bottom": abs(y0 - r[1]), "top": abs(y1 - r[3]), "left": abs(x0 - r[0]), "right": abs(x1 - r[2])}[side]
        if edge > EPS or (c[0] + di, c[1] + dj) in built:
            continue
        if pieces and abs(pieces[-1][1] - lo) < EPS:
            pieces[-1] = (pieces[-1][0], hi)
        else:
            pieces.append((lo, hi))
    if side in ("bottom", "top"):
        y = y0 if side == "bottom" else y1
        return [((lo, y), (hi, y)) for lo, hi in pieces]
    x = x0 if side == "left" else x1
    return [((x, lo), (x, hi)) for lo, hi in pieces]


def rect_outside_sides(b, rect):
    return [s for s in OUT if outside_pieces(b, rect, s)]


def on_bbox(b, p0, p1, side):
    x0, y0, x1, y1 = b.buildable
    v = {"bottom": (p0[1], y0), "top": (p0[1], y1), "left": (p0[0], x0), "right": (p0[0], x1)}[side]
    return abs(v[0] - v[1]) < EPS


def _plot_edges(b):
    """(LineString, kind) for every plot boundary edge, in the local (drawing) frame"""
    if b.plot_edges:
        return [(LineString([e["p0"], e["p1"]]), "road" if e["kind"] == "road" else
                 ("attached" if e.get("attached") else "neighbour")) for e in b.plot_edges]
    W, D = b.brief.plot_width, b.brief.plot_depth
    lines = {"bottom": ((0, 0), (W, 0)), "top": ((0, D), (W, D)), "left": ((0, 0), (0, D)), "right": ((W, 0), (W, D))}
    return [(LineString(p), b.side_kind.get(s, "neighbour")) for s, p in lines.items()]


def window_ok(b, p0, p1, side):
    """May this outside wall piece have windows? Walls on the bounding rectangle follow the site rule
    (b.window_sides); walls set back inside it (an L's inner corner, a dropped bay) look at their real distance
    to the plot boundary: a road is fine, otherwise at least the bylaw window distance (1.5 m)."""
    if is_full(b) and on_bbox(b, p0, p1, side):
        return side in b.window_sides     # rectangular house: the site rule per side
    wmin = b.rules["setbacks"]["window_min"]
    court = b.rules.get("footprint", {}).get("courtyard_min", 3.0)
    ox, oy = OUT[side]
    house = house_polygon(b)
    for f in (0.25, 0.5, 0.75):
        px, py = p0[0] + (p1[0] - p0[0]) * f + ox * 0.01, p0[1] + (p1[1] - p0[1]) * f + oy * 0.01
        ray = LineString([(px, py), (px + ox * 200, py + oy * 200)])
        own = ray.intersection(house.buffer(-EPS))
        if not own.is_empty and Point(px, py).distance(own) + 0.01 < court:
            return False          # looks at its own other wing too close (needs a courtyard of court m)
        hits = []
        for ln, kind in _plot_edges(b):
            h = ray.intersection(ln)
            if not h.is_empty:
                hits.append((Point(px, py).distance(h), kind))
        if not hits:
            continue
        d, kind = min(hits)
        if kind != "road" and d + 0.01 < wmin:
            return False
    return True


def lit_sides(b, c):
    """outside sides of bay c where a window is allowed"""
    r = b.grid.cell_rect(c)
    out = []
    for s in cell_outside_sides(b, c):
        segs = outside_pieces(b, r, s)
        if segs and window_ok(b, segs[0][0], segs[0][1], s):
            out.append(s)
    return out


def connected(cs):
    cs = set(cs)
    if not cs:
        return False
    start = next(iter(cs))
    seen, todo = {start}, [start]
    while todo:
        i, j = todo.pop()
        for n in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if n in cs and n not in seen:
                seen.add(n)
                todo.append(n)
    return len(seen) == len(cs)


def reentrant_projections(b):
    """IS 1893 Table 5 / NBC 105 re-entrant corners: for each cut-out of an L / T / stepped plan, the projections
    of the building beyond the inside corner as shares of the plan size in x and y. The plan is irregular when
    BOTH shares of one corner exceed the limit (15%). Returns the worst corner's (x share, y share)."""
    if is_full(b):
        return 0.0, 0.0
    house = house_polygon(b)
    x0, y0, x1, y1 = house.bounds
    missing = box(x0, y0, x1, y1).difference(house)
    worst = (0.0, 0.0)
    for m in (missing.geoms if hasattr(missing, "geoms") else [missing]):
        if m.is_empty:
            continue
        mx0, my0, mx1, my1 = m.bounds
        p = ((mx1 - mx0) / (x1 - x0), (my1 - my0) / (y1 - y0))
        if min(p) > min(worst):
            worst = p
    return worst
