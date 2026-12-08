"""SiteAgent: which side the road is on, compass facing, setbacks, buildable area."""
import math

from .base import Agent
from ..units import parse_local_area, m2_to_aana

# outward normal of each drawing side, as a bearing in drawing space (clockwise from +y)
SIDE_BEARING = {"top": 0, "right": 90, "bottom": 180, "left": 270}
COMPASS8 = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]


def compass(bearing):
    return COMPASS8[round((bearing % 360) / 45) % 8]


class SiteAgent(Agent):
    name = "SiteAgent"

    def run(self, b):
        br, rules = b.brief, b.rules
        if br.plot_polygon:
            from .plot_polygon import plan_polygon_plot
            ok = plan_polygon_plot(b, lambda m: self.say(b, m), lambda sev, m: self.issue(b, sev, m))
            if not ok:
                return
            b.side_facing = {s_: compass(SIDE_BEARING[s_] - br.north_deg) for s_ in SIDE_BEARING}
            main = next(r for r in br.roads if r.main)
            b.facing = b.side_facing[main.side]
            local = parse_local_area(br.plot_area_local)
            self.say(b, f"House faces the main road on its {main.side} side -> {b.facing}-facing. "
                        f"Plot {b.plot_area:.1f} m2 = {m2_to_aana(b.plot_area):.2f} aana.")
            if local and abs(local - b.plot_area) / local > 0.05:
                self.issue(b, "warning", f"Polygon area {b.plot_area:.1f} m2 differs from '{br.plot_area_local}' "
                                         f"= {local:.1f} m2 by more than 5%. Check the survey.")
            self.say(b, "Windows allowed on house walls: " + ", ".join(
                f"{s_} ({b.side_facing[s_]}, {b.setbacks[s_]:.2f} m to {b.side_kind[s_]})" for s_ in SIDE_BEARING
                if s_ in b.window_sides) + ". Blank: " + (", ".join(
                f"{s_} ({b.setbacks[s_]:.2f} m)" for s_ in SIDE_BEARING if s_ not in b.window_sides) or "none") + ".")
            return
        W, D = br.plot_width, br.plot_depth

        # 1. compass direction each plot side faces
        b.side_facing = {s: compass(SIDE_BEARING[s] - br.north_deg) for s in SIDE_BEARING}

        # 2. roads: main frontage = widest road
        if not br.roads:
            self.issue(b, "error", "No road given. A plot needs at least one road side.")
            return
        if not any(r.main for r in br.roads):
            max(br.roads, key=lambda r: r.width).main = True
        main = next(r for r in br.roads if r.main)
        b.facing = b.side_facing[main.side]
        sides_txt = ", ".join(f"{r.side} ({b.side_facing[r.side]}, {r.width} m)" for r in br.roads)
        self.say(b, f"Road on: {sides_txt}. Plot is {b.facing}-facing.")
        if len(br.roads) > 1:
            self.say(b, "Corner plot: setbacks applied on every road side.")

        # 3. plot area cross-check with ropani/aana
        area = W * D
        local = parse_local_area(br.plot_area_local)
        self.say(b, f"Plot {W:.2f} x {D:.2f} m = {area:.1f} m2 = {m2_to_aana(area):.2f} aana.")
        if local and abs(local - area) / local > 0.05:
            self.issue(b, "warning", f"Plot dimensions give {area:.1f} m2 but '{br.plot_area_local}' "
                       f"= {local:.1f} m2 (>5% difference). Check the lalpurja / survey.")

        # 4. setbacks (Nepal: आधारभूत निर्माण मापदण्ड २०७२ + KMC 2075)
        sb = rules["setbacks"]
        height = b.building_height()
        kind = "mixed" if br.use_type == "mixed" else "residential"
        nb_set = next(row[kind] for row in sb["neighbour_by_height"] if height <= row["max_h"])
        self.say(b, f"Building height ~{height:.1f} m ({br.floors} floors"
                    f"{' + mumty' if br.terrace_floor else ''}) -> neighbour setback {nb_set} m ({kind}).")
        road_sides = {r.side: r for r in br.roads}
        nb = {n.side: n for n in br.neighbours}
        for s in SIDE_BEARING:
            if s in road_sides:
                r = road_sides[s]
                row_cut = max(0.0, (sb["road_row_min"] - r.width) / 2)   # land given up for road widening
                b.setbacks[s] = row_cut + sb["road_front"]
                b.side_kind[s] = "road"
                b.window_sides.add(s)
                if row_cut > 0:
                    self.say(b, f"{s} road {r.width} m < {sb['road_row_min']} m right-of-way: "
                                f"{row_cut:.2f} m of plot left for road widening + {sb['road_front']} m setback.")
            elif s in nb and nb[s].attached:
                b.setbacks[s] = sb["attached_column_inset"]
                b.side_kind[s] = "attached"
                self.say(b, f"{s} ({b.side_facing[s]}) side towards neighbour built close: columns "
                            f"{sb['attached_column_inset']} m inside boundary, BLANK wall (no windows, < "
                            f"{sb['window_min']} m).")
                if br.floors > sb.get("attached_allowed_max_storeys", 3):
                    self.issue(b, "error", f"Close/attached wall on {s} side but {br.floors} storeys: only "
                                           "houses up to 3 storeys may be joined.", fix_hint=f"detach:{s}")
            else:
                b.setbacks[s] = nb_set
                b.side_kind[s] = "neighbour"
                if b.setbacks[s] + 1e-9 >= sb["window_min"]:
                    b.window_sides.add(s)
        blank = [f"{s} ({b.side_facing[s]})" for s in SIDE_BEARING if s not in b.window_sides]
        self.say(b, "Windows allowed on: " + ", ".join(f"{s} ({b.side_facing[s]}, {b.side_kind[s]})"
                                                       for s in SIDE_BEARING if s in b.window_sides)
                 + (". Blank walls: " + ", ".join(blank) if blank else "."))
        x0, x1 = b.setbacks["left"], W - b.setbacks["right"]
        y0, y1 = b.setbacks["bottom"], D - b.setbacks["top"]
        # ground coverage: on a big plot the setbacks alone can leave more than the allowed share
        # (60% above 250 m2) -> make the house shallower at the back, as irregular plots already do
        gc_max = next(g["max"] for g in rules["ground_coverage"] if W * D <= g["max_plot_m2"])
        cap = gc_max * W * D
        if (x1 - x0) * (y1 - y0) > cap + 1e-6:
            rear = {"bottom": "top", "top": "bottom", "left": "right", "right": "left"}[main.side]
            if rear in ("top", "bottom"):
                cut = (y1 - y0) - cap / (x1 - x0)
                y1, y0 = (y1 - cut, y0) if rear == "top" else (y1, y0 + cut)
            else:
                cut = (x1 - x0) - cap / (y1 - y0)
                x1, x0 = (x1 - cut, x0) if rear == "right" else (x1, x0 + cut)
            b.setbacks[rear] += cut
            self.say(b, f"Ground coverage limit {gc_max:.0%}: house made {cut:.2f} m shallower at the back "
                        f"({rear} side); that land stays open (garden / parking).")
        if x1 - x0 < 3 or y1 - y0 < 3:
            self.issue(b, "error", f"Buildable area {x1 - x0:.2f} x {y1 - y0:.2f} m is too small after setbacks.")
            return
        b.buildable = (x0, y0, x1, y1)
        self.say(b, f"Buildable area after setbacks: {x1 - x0:.2f} x {y1 - y0:.2f} m.")

    # helpers used by other agents -------------------------------------------------
    @staticmethod
    def edge_sides_of_cell(b, cell):
        """Which plot sides (drawing) a grid cell touches on the building perimeter."""
        g = b.grid
        i, j = cell
        out = []
        if i == 0: out.append("left")
        if i == g.nx - 1: out.append("right")
        if j == 0: out.append("bottom")
        if j == g.ny - 1: out.append("top")
        return out


def zone_of_point(b, x, y):
    """3x3 Vastu zone of a point, with the grid fixed to TRUE north."""
    x0, y0, x1, y1 = b.buildable
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    t = math.radians(b.brief.north_deg)
    nvec = (math.sin(t), math.cos(t))
    evec = (math.cos(t), -math.sin(t))
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    def proj(px, py):
        dx, dy = px - cx, py - cy
        return dx * evec[0] + dy * evec[1], dx * nvec[0] + dy * nvec[1]

    es, ns = zip(*[proj(*c) for c in corners])
    e, n = proj(x, y)
    emin, emax, nmin, nmax = min(es), max(es), min(ns), max(ns)
    col = "W" if e < emin + (emax - emin) / 3 else ("E" if e > emax - (emax - emin) / 3 else "")
    row = "S" if n < nmin + (nmax - nmin) / 3 else ("N" if n > nmax - (nmax - nmin) / 3 else "")
    return (row + col) or "C"
