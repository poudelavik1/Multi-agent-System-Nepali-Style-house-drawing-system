"""Irregular (polygon) plots - most Kathmandu land parcels are not rectangles.

1. Every plot edge gets its own setback (road widening + 1.5 m, neighbour setback by height, 1 m for a close wall).
   Buildable polygon = plot minus a strip of that width along each edge.
2. The house stays a regular rectangular RCC frame (NBC 105 prefers regular plans for earthquakes).
   For each plot edge as alignment candidate (road edges preferred), the plot is rotated so that edge is
   horizontal, and the largest axis-aligned rectangle inside the buildable polygon is found
   (ground-coverage cap, min width, max aspect ratio). The best candidate wins.
3. Everything after that works in this rotated "local" frame; north_deg is rotated with it.
"""
import math

from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

from ..model import Road, Neighbour


def _ccw(pts):
    a = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    return pts if a > 0 else pts[::-1]


def _rotate(pts, ang):
    c, s = math.cos(ang), math.sin(ang)
    return [(x * c - y * s, x * s + y * c) for x, y in pts]


def edge_setbacks(rules, edges, height, use_type):
    sb = rules["setbacks"]
    kind = "mixed" if use_type == "mixed" else "residential"
    nb_set = next(row[kind] for row in sb["neighbour_by_height"] if height <= row["max_h"])
    from .site import road_rule
    out = []
    for e in edges:
        if e.get("setback") is not None:              # explicit offset given for this edge
            out.append(e["setback"])
        elif e["kind"] == "road":                     # road type (dead_end / inner / main / highway) + RoW
            out.append(road_rule(rules, e.get("type"), e["width"], e.get("row"))["total"])
        elif e.get("attached"):
            out.append(sb["attached_column_inset"])
        else:
            out.append(nb_set)
    return out, nb_set


def buildable_polygon(pts, setbacks):
    plot = Polygon(pts)
    strips = [LineString([pts[i], pts[(i + 1) % len(pts)]]).buffer(setbacks[i], cap_style=2, join_style=2)
              for i in range(len(pts)) if setbacks[i] > 0]
    bp = plot.difference(unary_union(strips)) if strips else plot
    if bp.geom_type == "MultiPolygon":
        bp = max(bp.geoms, key=lambda g: g.area)
    return bp


def _chord(poly, y):
    """longest horizontal chord of poly at height y -> (xl, xr) or None"""
    minx, _, maxx, _ = poly.bounds
    seg = poly.intersection(LineString([(minx - 1, y), (maxx + 1, y)]))
    if seg.is_empty:
        return None
    parts = list(seg.geoms) if hasattr(seg, "geoms") else [seg]
    parts = [p for p in parts if p.geom_type == "LineString"]
    if not parts:
        return None
    p = max(parts, key=lambda q: q.length)
    xs = [c[0] for c in p.coords]
    return min(xs), max(xs)


def best_rectangle(poly, area_cap, min_side=4.0, max_aspect=3.0, step=0.1):
    """largest axis-aligned rectangle inside poly (area capped by ground coverage). Returns (x0,y0,x1,y1,area)."""
    _, ymin, _, ymax = poly.bounds
    n = int((ymax - ymin) / step)
    ys = [ymin + 1e-6 + k * step for k in range(n + 1)] + [ymax - 1e-6]
    ch = [_chord(poly, y) for y in ys]
    best = None
    for i in range(len(ys)):
        if ch[i] is None:
            continue
        lo, hi = ch[i]
        for j in range(i + 1, len(ys)):
            if ch[j] is None:
                break
            lo, hi = max(lo, ch[j][0]), min(hi, ch[j][1])
            w, d = hi - lo, ys[j] - ys[i]
            if w < min_side:
                break
            if d < min_side:
                continue
            if max(w, d) / min(w, d) > max_aspect:
                continue
            area = w * d
            eff = min(area, area_cap)
            # prefer more usable area, then wider frontage (road at the bottom), then closer to the road
            key = (round(eff, 1), round(w, 1), -ys[i])
            if best is None or key > best[0]:
                best = (key, (lo, ys[i], hi, ys[j]))
    if not best:
        return None
    x0, y0, x1, y1 = best[1]
    if (x1 - x0) * (y1 - y0) > area_cap:          # trim depth from the back to meet ground coverage
        y1 = y0 + area_cap / (x1 - x0)
    return x0, y0, x1, y1, (x1 - x0) * (y1 - y0)


def plan_polygon_plot(b, say, issue):
    """Fills b.plot_poly, b.plot_edges, b.buildable_poly, b.buildable and rewrites roads/neighbours/north
    in the local frame. Returns False on failure."""
    br, R = b.brief, b.rules
    pts = [tuple(p) for p in br.plot_polygon]
    edges = [dict(e) for e in br.edges]
    names = list(br.point_names or [f"P{i + 1}" for i in range(len(pts))])
    survey_pts, survey_edges, survey_north = list(pts), [dict(e) for e in edges], br.north_deg
    if len(edges) != len(pts):
        issue("error", f"plot_polygon has {len(pts)} corners but {len(edges)} edges were described.")
        return False
    if _ccw(pts) is not pts:                       # keep edge i = pts[i] -> pts[i+1] after reversing order
        pts = pts[::-1]
        edges = [edges[(len(pts) - 2 - i) % len(pts)] for i in range(len(pts))]
        names = names[::-1]
    plot_area = Polygon(pts).area
    height = b.building_height()
    sbs, nb_set = edge_setbacks(R, edges, height, br.use_type)
    gc_max = next(g["max"] for g in R["ground_coverage"] if plot_area <= g["max_plot_m2"])
    cap = gc_max * plot_area
    s = R["structure"]

    roads = [i for i, e in enumerate(edges) if e["kind"] == "road"]
    if not roads:
        issue("error", "No road edge in the polygon plot.")
        return False
    main = max(roads, key=lambda i: edges[i]["width"])

    results = []
    for i in range(len(pts)):
        p0, p1 = pts[i], pts[(i + 1) % len(pts)]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        if math.hypot(dx, dy) < 3.0:
            continue
        # rotate so that this edge runs along +x with the plot above it (outward normal pointing -y)
        ang = -math.atan2(dy, dx)
        rp = _rotate(pts, ang)
        bp = buildable_polygon(rp, sbs)
        if bp.is_empty:
            continue
        r = best_rectangle(bp, cap, max_aspect=s.get("max_plan_aspect", 3.0))
        if not r:
            continue
        pref = 1.0 if i == main else (0.97 if i in roads else 0.92)   # facade parallel to the road preferred
        results.append((r[4] * pref, i, ang, rp, bp, r))
    if not results:
        issue("error", "No rectangular house of at least 4 x 4 m fits inside the setbacks of this plot.")
        return False
    score, i, ang, rp, bp, r = max(results, key=lambda t: t[0])

    # translate so the plot bounding box starts at (0,0)
    minx = min(p[0] for p in rp)
    miny = min(p[1] for p in rp)
    T = lambda p: (p[0] - minx, p[1] - miny)
    lp = [T(p) for p in rp]
    from shapely import affinity
    bp = affinity.translate(bp, -minx, -miny)
    x0, y0, x1, y1, area = r
    b.buildable = (x0 - minx, y0 - miny, x1 - minx, y1 - miny)
    # house shape: a grid over the whole buildable area, building only the bays inside it, often gives much more
    # floor than the largest rectangle (StructureAgent keeps those bays and the ground-coverage limit)
    mode = br.footprint or R.get("footprint", {}).get("default", "rectangle")
    if mode == "auto":
        gx0, gy0, gx1, gy1 = bp.bounds
        nx, ny = max(1, math.ceil((gx1 - gx0) / s["max_span"])), max(1, math.ceil((gy1 - gy0) / s["max_span"]))
        xs = [gx0 + (gx1 - gx0) * k / nx for k in range(nx + 1)]
        ys = [gy0 + (gy1 - gy0) * k / ny for k in range(ny + 1)]
        inside = [box(xs[a_], ys[c_], xs[a_ + 1], ys[c_ + 1]) for a_ in range(nx) for c_ in range(ny)
                  if bp.buffer(0.02).contains(box(xs[a_], ys[c_], xs[a_ + 1], ys[c_ + 1]))]
        grid_area = min(sum(q.area for q in inside), cap)
        if grid_area > 1.10 * area and len(inside) >= R.get("footprint", {}).get("min_bays", 4):
            say(f"House shape: a grid over the whole buildable area fits {grid_area:.1f} m2 of bays against "
                f"{area:.1f} m2 for the largest rectangle -> the house follows the plot (L / stepped).")
            b.buildable = (gx0, gy0, gx1, gy1)
            x0, y0, x1, y1 = gx0 + minx, gy0 + miny, gx1 + minx, gy1 + miny
            area = grid_area
    br.plot_width = max(p[0] for p in lp)
    br.plot_depth = max(p[1] for p in lp)
    br.north_deg = (br.north_deg - math.degrees(ang)) % 360
    b.plot_poly = lp
    b.buildable_poly = bp
    b.plot_area_m2 = plot_area
    b.local_rotation_deg = math.degrees(ang)
    b.survey = {"pts": survey_pts, "names": list(br.point_names or [f"P{i + 1}" for i in range(len(survey_pts))]),
                "edges": survey_edges, "north": survey_north, "ang": ang, "minx": minx, "miny": miny}

    # describe edges in the local frame
    b.plot_edges = []
    for k, e in enumerate(edges):
        q0, q1 = lp[k], lp[(k + 1) % len(lp)]
        ex, ey = q1[0] - q0[0], q1[1] - q0[1]
        L = math.hypot(ex, ey)
        nrm = (ey / L, -ex / L)                     # outward normal (plot is CCW)
        from .site import road_rule
        cut = (road_rule(R, e.get("type"), e["width"], e.get("row"))["cut"]
               if e["kind"] == "road" and e.get("setback") is None else 0.0)    # land kept for road widening
        b.plot_edges.append({**e, "p0": q0, "p1": q1, "length": L, "normal": nrm, "setback": sbs[k], "cut": cut,
                             "name": f"{names[k]}{names[(k + 1) % len(names)]}"})

    # house sides: nearest boundary edge decides kind / windows / setback shown
    X0, Y0, X1, Y1 = b.buildable
    sides = {"bottom": LineString([(X0, Y0), (X1, Y0)]), "top": LineString([(X0, Y1), (X1, Y1)]),
             "left": LineString([(X0, Y0), (X0, Y1)]), "right": LineString([(X1, Y0), (X1, Y1)])}
    outward = {"bottom": (0, -1), "top": (0, 1), "left": (-1, 0), "right": (1, 0)}
    b.window_sides, b.setbacks, b.side_kind = set(), {}, {}
    road_sides = {}
    for sname, seg in sides.items():
        # edges this wall faces: outward normals within 80 deg of the wall's outward direction
        facing = []
        for e in b.plot_edges:
            dot = e["normal"][0] * outward[sname][0] + e["normal"][1] * outward[sname][1]
            if dot > math.cos(math.radians(80)):
                facing.append((seg.distance(LineString([e["p0"], e["p1"]])), e))
        if not facing:
            facing = [(seg.distance(LineString([e["p0"], e["p1"]])), e) for e in b.plot_edges]
        dist = min(t[0] for t in facing)
        # the edge this wall really looks at: cast 5 lines straight out from the wall, count the hits
        (ax, ay), (bx, by) = seg.coords[0], seg.coords[-1]
        ox_, oy_ = outward[sname]
        hits = {}
        for f_ in (0.1, 0.3, 0.5, 0.7, 0.9):
            px, py = ax + (bx - ax) * f_, ay + (by - ay) * f_
            ray = LineString([(px, py), (px + ox_ * 200, py + oy_ * 200)])
            best_e, best_d = None, 1e9
            for e_ in b.plot_edges:
                hit = ray.intersection(LineString([e_["p0"], e_["p1"]]))
                if not hit.is_empty:
                    d_ = hit.distance(LineString([(px, py), (px, py)]).centroid)
                    if d_ < best_d:
                        best_e, best_d = id(e_), d_
            if best_e:
                hits[best_e] = hits.get(best_e, 0) + 1
        e = next((e_ for e_ in b.plot_edges if id(e_) == max(hits, key=hits.get)), None) if hits else \
            min(facing, key=lambda t: t[0])[1]
        b.setbacks[sname] = dist
        kind = "road" if e["kind"] == "road" else ("attached" if e.get("attached") else "neighbour")
        b.side_kind[sname] = kind
        # windows: every neighbour edge this wall faces must be >= window_min away
        ok = all(d + 1e-6 >= R["setbacks"]["window_min"] or ee["kind"] == "road" for d, ee in facing
                 if not ee.get("attached")) and kind != "attached"
        if kind == "attached" and dist + 1e-6 >= R["setbacks"]["window_min"]:
            ok = True
        if ok:
            b.window_sides.add(sname)
        if kind == "road":
            road_sides[sname] = e                      # the road edge this wall faces (width, type, RoW)
    # roads / neighbours in local side terms (the rest of the system speaks in sides)
    main_e = b.plot_edges[main]
    mn = main_e["normal"]
    main_side = max(outward, key=lambda s_: mn[0] * outward[s_][0] + mn[1] * outward[s_][1])
    br.roads = [Road(main_side, main_e["width"], True, main_e.get("type", ""), main_e.get("row"))] + \
               [Road(s_, e_["width"], False, e_.get("type", ""), e_.get("row"))
                for s_, e_ in road_sides.items() if s_ != main_side]
    br.neighbours = [Neighbour(s_, attached=(b.side_kind[s_] == "attached")) for s_ in sides
                     if b.side_kind[s_] != "road"]

    used = area / bp.area * 100
    say(f"Polygon plot: {len(pts)} sides, {plot_area:.1f} m2. Edge setbacks: " +
        ", ".join(f"E{k + 1} {e['kind']} {sbs[k]:.2f} m" for k, e in enumerate(edges)) + ".")
    say(f"Buildable polygon {bp.area:.1f} m2. Best house frame aligned to edge E{i + 1}"
        f"{' (main road)' if i == main else ''}: {x1 - x0:.2f} x {y1 - y0:.2f} m = {area:.1f} m2 "
        f"({used:.0f}% of buildable, ground coverage {area / plot_area:.0%} of max {gc_max:.0%}).")
    left = bp.difference(box(*b.buildable))
    if not left.is_empty:
        big = max(left.geoms, key=lambda g: g.area) if hasattr(left, "geoms") else left
        b.open_space = (big.representative_point().x, big.representative_point().y, big.area)
        say(f"Leftover open land {left.area:.1f} m2 - largest piece {big.area:.1f} m2 kept as parking / garden.")
    return True
