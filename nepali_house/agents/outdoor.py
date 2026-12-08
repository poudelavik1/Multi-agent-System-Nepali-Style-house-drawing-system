"""OutdoorAgent: the open land around the house - parking and a mini garden.

Open land = plot - land kept for road widening (right-of-way) - house. On it:
  1. an entrance path from the main door to the road stays clear;
  2. parking: 'inside' uses the ground-floor parking bay and keeps a driveway in front of it clear;
     'open_sky' places an outdoor bay (rule file site.parking_bay) on open land touching the road;
  3. mini garden (brief.garden): the largest planting bed that touches the parking (or its driveway),
     never on the driveway or the entrance path (site.garden: min_area, min_width, near_parking, max_area);
  4. KMC parking share: on plots over 4 aana, 20% of the plot area must be usable for parking, and setback
     land outside the right-of-way counts (site.parking_share).
Everything is in the house's local frame (the frame the floor plans are drawn in).
"""
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

from .base import Agent
from ..units import m2_to_aana

OUT = {"bottom": (0, -1), "top": (0, 1), "left": (-1, 0), "right": (1, 0)}


def _pieces(g):
    if g.is_empty:
        return []
    return [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.geom_type == "Polygon" and p.area > 1e-3]


def _rect(g):
    x0, y0, x1, y1 = g.bounds
    return (x0, y0, x1, y1)


class OutdoorAgent(Agent):
    name = "OutdoorAgent"

    def run(self, b):
        br, S = b.brief, b.rules.get("site", {})
        mode = br.parking_mode
        b.outdoor = {}
        if not S:
            return
        plot = Polygon(b.plot_poly) if b.plot_poly else box(0, 0, br.plot_width, br.plot_depth)
        road_lines, strips = self._roads(b, plot)
        from ..footprint import house_polygon
        house = house_polygon(b)
        open_land = plot.difference(strips).difference(house).buffer(0)
        out = b.outdoor = {"open_area": open_land.area, "road_strip": strips.area}

        # 1. entrance path from the main door to the road
        path = self._strip_out(b, b.entrance.get("p0"), b.entrance.get("p1"), b.entrance.get("side"),
                               S.get("entrance_path_width", 1.2), plot, house) if b.entrance else None
        out["path"] = path

        # 2. parking
        bay = drive = None
        inside = next((r for r in b.rooms_on(0) if r.type == "parking" and r.rect), None)
        if mode == "inside" and inside is None:
            # the ground floor is full: ask the orchestrator for open-sky parking (keeps a spot beside the house)
            self.issue(b, "error", "Parking inside the house did not fit on the ground floor.", "parking:open_sky")
            mode = "none"
        if mode == "inside":
            side = self._road_side_of(b, inside.rect)
            if side:
                x0, y0, x1, y1 = inside.rect
                seg = {"bottom": ((x0, y0), (x1, y0)), "top": ((x0, y1), (x1, y1)),
                       "left": ((x0, y0), (x0, y1)), "right": ((x1, y0), (x1, y1))}[side]
                drive = self._strip_out(b, *seg, side, S.get("driveway_width", 3.0), plot, house)
                self.say(b, f"Parking inside the house ({inside.id}); driveway kept clear to the {side} road.")
            out["parking"] = {"kind": "inside", "rect": inside.rect}
        elif mode == "open_sky":
            free = open_land.difference(path) if path is not None else open_land
            bay = self._place_bay(b, free, road_lines, S.get("parking_bay", {"width": 2.5, "length": 5.0}))
            if bay is None:
                self.issue(b, "warning", "No open land of {width} x {length} m touching the road is left for an "
                                         "open-sky parking bay.".format(**S.get("parking_bay", {"width": 2.5,
                                                                                                "length": 5.0})))
            else:
                out["parking"] = {"kind": "open_sky", "rect": _rect(bay)}
                self.say(b, f"Open-sky parking bay {bay.bounds[2] - bay.bounds[0]:.1f} x "
                            f"{bay.bounds[3] - bay.bounds[1]:.1f} m on open land beside the road.")
        out["driveway"] = drive

        # 3. KMC parking share (setback land outside the right-of-way counts)
        share, above = S.get("parking_share", 0), S.get("parking_share_above_aana", 0)
        aana = m2_to_aana(b.plot_area)
        if share and aana > above:
            usable = open_land.area + ((inside.rect[2] - inside.rect[0]) * (inside.rect[3] - inside.rect[1])
                                       if mode == "inside" and inside else 0.0)
            need = share * b.plot_area
            if usable + 1e-6 < need:
                self.issue(b, "error", f"Parking land {usable:.1f} m2 is less than the {share:.0%} of the plot "
                                       f"({need:.1f} m2) KMC requires on plots over {above} aana.", "parking_share")
            else:
                self.say(b, f"Parking share: {usable:.1f} m2 of open / setback land outside the right-of-way "
                            f">= {share:.0%} of the plot ({need:.1f} m2) OK.")

        # 4. mini garden next to the parking
        if br.garden:
            g = S.get("garden", {})
            used = [x for x in (path, drive, bay) if x is not None]
            free = open_land.difference(unary_union(used)).buffer(0) if used else open_land
            anchor = unary_union([x for x in (bay, drive) if x is not None] or
                                 ([box(*inside.rect)] if mode == "inside" and inside else []))
            near = "parking"
            if anchor.is_empty:                      # no parking: put it beside the entrance path instead
                anchor, near = (path if path is not None else house), "entrance"
            garden = self._place_garden(free, anchor, g)
            if garden is None:
                self.issue(b, "warning", f"Mini garden: no open strip at least {g.get('min_width', 1.0)} m wide "
                                         f"and {g.get('min_area', 3.0)} m2 is left next to the {near}.")
            else:
                gx0, gy0, gx1, gy1 = garden
                out["garden"] = garden
                self.say(b, f"Mini garden {gx1 - gx0:.1f} x {gy1 - gy0:.1f} m = {(gx1 - gx0) * (gy1 - gy0):.1f} m2 "
                            f"next to the {near} (keep it as soil and plants, not paved).")

    # ---------------------------------------------------------------------------------------------
    def _roads(self, b, plot):
        """road boundary lines (with the widening depth) and the strips kept for road widening"""
        lines, strips = [], []
        if b.plot_edges:
            for e in b.plot_edges:
                if e["kind"] != "road":
                    continue
                ln = LineString([e["p0"], e["p1"]])
                lines.append((ln, e.get("cut", 0.0)))
                if e.get("cut", 0) > 0:
                    strips.append(ln.buffer(e["cut"], cap_style=2, join_style=2).intersection(plot))
        else:
            W, D = b.brief.plot_width, b.brief.plot_depth
            for r in b.brief.roads:
                c = b.road_cut.get(r.side, 0.0)
                ln = {"bottom": LineString([(0, 0), (W, 0)]), "top": LineString([(0, D), (W, D)]),
                      "left": LineString([(0, 0), (0, D)]), "right": LineString([(W, 0), (W, D)])}[r.side]
                lines.append((ln, c))
                if c > 0:
                    strips.append({"bottom": box(0, 0, W, c), "top": box(0, D - c, W, D),
                                   "left": box(0, 0, c, D), "right": box(W - c, 0, W, D)}[r.side])
        return lines, unary_union(strips) if strips else Polygon()

    @staticmethod
    def _road_side_of(b, rect, e=1e-6):
        from ..footprint import rect_outside_sides
        on = {s: s in rect_outside_sides(b, rect) for s in ("left", "right", "bottom", "top")}
        roads = [r for r in b.brief.roads if on[r.side]]
        roads.sort(key=lambda r: not r.main)
        return roads[0].side if roads else None

    @staticmethod
    def _strip_out(b, p0, p1, side, width, plot, house):
        """strip of `width` centred on segment p0-p1 of the house wall, running out to the plot edge"""
        if p0 is None or side not in OUT:
            return None
        (ax, ay), (cx, cy) = p0, p1
        ox, oy = OUT[side]
        if ox == 0:
            m, h = (ax + cx) / 2, max(width, abs(cx - ax)) / 2
            y = ay
            g = box(m - h, min(y, y + oy * 100), m + h, max(y, y + oy * 100))
        else:
            m, h = (ay + cy) / 2, max(width, abs(cy - ay)) / 2
            x = ax
            g = box(min(x, x + ox * 100), m - h, max(x, x + ox * 100), m + h)
        g = g.intersection(plot).difference(house)
        return g if not g.is_empty else None

    @staticmethod
    def _place_bay(b, free, road_lines, size, step=0.25):
        """first spot (closest to the road, then to the house) for a bay inside `free` touching a road line"""
        bw, bl = size["width"], size["length"]
        x0, y0, x1, y1 = free.bounds
        hx = (b.buildable[0] + b.buildable[2]) / 2
        hy = (b.buildable[1] + b.buildable[3]) / 2
        fr = free.buffer(1e-6)
        best = None
        for w, h in ((bw, bl), (bl, bw)):
            nx, ny = int((x1 - x0 - w) / step) + 1, int((y1 - y0 - h) / step) + 1
            for i in range(max(nx, 0)):
                for j in range(max(ny, 0)):
                    cand = box(x0 + i * step, y0 + j * step, x0 + i * step + w, y0 + j * step + h)
                    if not fr.contains(cand):
                        continue
                    dr = min(cand.distance(ln) - c for ln, c in road_lines) if road_lines else 0
                    if dr > step + 0.05:
                        continue                      # must open onto the road (within one grid step of the RoW line)
                    cx, cy = cand.centroid.x, cand.centroid.y
                    key = (round(dr, 2), abs(cx - hx) + abs(cy - hy))
                    if best is None or key < best[0]:
                        best = (key, cand)
        return best[1] if best else None

    @staticmethod
    def _place_garden(free, anchor, g):
        from .plot_polygon import best_rectangle
        reach = anchor.buffer(g.get("near_parking", 1.0) + 6.0)
        best = None
        cap = g.get("max_area", 20.0)
        for piece in _pieces(free.intersection(reach)):
            r = best_rectangle(piece, 1e9, min_side=g.get("min_width", 1.0), max_aspect=8.0, step=0.1)
            if not r:
                continue
            x0, y0, x1, y1, area = r
            if area > cap:                       # "mini": shorten the long side, keeping the end at the parking
                if x1 - x0 >= y1 - y0:
                    L = cap / (y1 - y0)
                    near_lo = box(x0, y0, x0 + L, y1).distance(anchor) <= box(x1 - L, y0, x1, y1).distance(anchor)
                    x0, x1 = (x0, x0 + L) if near_lo else (x1 - L, x1)
                else:
                    L = cap / (x1 - x0)
                    near_lo = box(x0, y0, x1, y0 + L).distance(anchor) <= box(x0, y1 - L, x1, y1).distance(anchor)
                    y0, y1 = (y0, y0 + L) if near_lo else (y1 - L, y1)
                area = (x1 - x0) * (y1 - y0)
            if box(x0, y0, x1, y1).distance(anchor) > g.get("near_parking", 1.0) + 1e-6:
                continue
            if area + 1e-6 < g.get("min_area", 3.0):
                continue
            if best is None or area > best[4]:
                best = (x0, y0, x1, y1, area)
        return best[:4] if best else None
