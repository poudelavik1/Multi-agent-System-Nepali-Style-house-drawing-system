"""StructureAgent: proposes the column grid first (rooms snap to it), checks the frame after layout."""
import math

from .base import Agent
from ..model import Grid


class StructureAgent(Agent):
    name = "StructureAgent"

    def run(self, b):
        """Propose a regular column grid inside the buildable area."""
        s = b.rules["structure"]
        x0, y0, x1, y1 = b.buildable
        L, B = x1 - x0, y1 - y0
        nx = max(1, math.ceil(L / s["max_span"]))
        ny = max(1, math.ceil(B / s["max_span"]))
        xs = [x0 + L * k / nx for k in range(nx + 1)]
        ys = [y0 + B * k / ny for k in range(ny + 1)]
        if b.brief.style == "village":
            # front bay 8 ft (2.44 m) for the verandah / balcony, the rest split evenly
            vb = 2.44
            main = next(r for r in b.brief.roads if r.main).side

            def split(a, c, front_at_start):
                rest = (c - a) - vb
                n = max(1, math.ceil(rest / s["max_span"]))
                if front_at_start:
                    return [a] + [a + vb + rest * k / n for k in range(n + 1)]
                return [a + rest * k / n for k in range(n + 1)] + [c]
            if main in ("bottom", "top"):
                ys = split(y0, y1, main == "bottom")
            else:
                xs = split(x0, x1, main == "left")
            self.say(b, "Village style: 8'-0\" front bay on the road side for verandah / balcony.")
        xs, ys = self._fit_stair(b, xs, ys)
        b.grid = Grid(xs, ys)
        b.stair_cells = [c for c in b.grid.cells() if self.stair_fits(b, b.grid.cell_rect(c))]
        nx, ny = len(xs) - 1, len(ys) - 1
        sx = sorted({round(xs[k + 1] - xs[k], 2) for k in range(nx)})
        sy = sorted({round(ys[k + 1] - ys[k], 2) for k in range(ny)})
        self.say(b, f"Column grid {nx + 1} x {ny + 1} lines, bays {'/'.join(f'{v:.2f}' for v in sx)} x "
                    f"{'/'.join(f'{v:.2f}' for v in sy)} m, "
                    f"{(nx + 1) * (ny + 1)} columns of {s['column_size'] * 1000:.0f} mm min. "
                    f"Same grid on every floor (no floating columns).")
        if b.brief.style != "village" and min(L / nx, B / ny) < s["min_span"]:
            self.say(b, "Note: one bay direction is below the preferred minimum span; rooms may feel narrow.")

    # stair bay ------------------------------------------------------------------------------
    @staticmethod
    def stair_need(b, across):
        """centre-line length a dog-legged stair bay needs, for a bay `across` m wide (centre-lines):
        floor landing 1.0 m + 8 treads x 250 mm + mid landing (flight width, 0.9..1.2 m) + wall"""
        from .access import FLIGHT_TREADS, TREAD
        wall = b.rules["structure"]["wall_thickness"]
        flight = b.rules["structure"].get("stair_min_flight", 0.9)
        mid = max(flight, min((across - wall) / 2, 1.2))
        return 1.0 + FLIGHT_TREADS * TREAD + mid + wall

    @classmethod
    def stair_fits(cls, b, rect):
        """a dog-legged stair fits this bay: long enough along its long side, and two flights of the
        minimum width (0.9 m, premium 1.0 m) side by side across it"""
        x0, y0, x1, y1 = rect
        long_, short = max(x1 - x0, y1 - y0), min(x1 - x0, y1 - y0)
        wall = b.rules["structure"]["wall_thickness"]
        flight = b.rules["structure"].get("stair_min_flight", 0.9)
        return long_ + 1e-6 >= cls.stair_need(b, short) and short - wall >= 2 * flight - 1e-6

    def _fit_stair(self, b, xs, ys):
        """With equal bays a small house gets bays too short for a real stair (e.g. 3.2 m where 4.4 m is needed).
        Then one row (or column) of bays is made long enough for the stair, at the back away from the road
        (at the front for mixed use, where the stair opens onto the street), and the rest is shared equally.
        Keeps every span <= max_span and every other span usable."""
        s = b.rules["structure"]
        spans = lambda v: [v[k + 1] - v[k] for k in range(len(v) - 1)]
        if any(self.stair_fits(b, (xs[i], ys[j], xs[i + 1], ys[j + 1]))
               for i in range(len(xs) - 1) for j in range(len(ys) - 1)):
            return xs, ys
        wall = b.rules["structure"]["wall_thickness"]
        min_other = b.rules["rooms"]["habitable"]["min_width"] + wall + 0.2   # a bedroom still fits across
        main = next(r for r in b.brief.roads if r.main).side
        village = b.brief.style == "village"
        best = None
        for axis in ("y", "x"):
            v, other = (ys, xs) if axis == "y" else (xs, ys)
            need = self.stair_need(b, max(spans(other)))
            sp = spans(v)
            if need > s["max_span"] + 1e-9 or len(sp) < 2:
                continue
            # rear end = away from the main road; a village front bay stays as it is
            rear_last = main in (("bottom",) if axis == "y" else ("left",))
            front_fixed = village and main in (("bottom", "top") if axis == "y" else ("left", "right"))
            fixed = {0 if rear_last else len(sp) - 1} if front_fixed else set()
            free = [k for k in range(len(sp)) if k not in fixed]
            if len(free) < 2:
                continue
            # mixed use: the residents' stair opens onto the street, so its bay goes at the front
            at_rear = b.brief.use_type != "mixed"
            big = free[-1] if rear_last == at_rear else free[0]
            other_len = (sum(sp[k] for k in free) - need) / (len(free) - 1)
            if other_len < min_other:
                continue
            new = [sp[k] if k in fixed else (need if k == big else other_len) for k in range(len(sp))]
            if best is None or other_len > best[0]:
                best = (other_len, axis, new, need)
        if best is None:
            self.say(b, "Note: no bay can be made long enough for a full dog-legged stair on this plot.")
            return xs, ys
        other_len, axis, new, need = best
        v = ys if axis == "y" else xs
        lines = [v[0]]
        for d in new:
            lines.append(lines[-1] + d)
        lines[-1] = v[-1]
        self.say(b, f"Stair bay: equal bays were too short for a dog-legged stair -> one "
                    f"{'row' if axis == 'y' else 'column'} of bays made {need:.2f} m for the stair, "
                    f"the others {other_len:.2f} m.")
        return (xs, lines) if axis == "y" else (lines, ys)

    def check(self, b):
        s = b.rules["structure"]
        g = b.grid
        x0, y0, x1, y1 = b.buildable
        L, B = max(x1 - x0, y1 - y0), min(x1 - x0, y1 - y0)
        if L / B > s["max_plan_aspect"]:
            self.issue(b, "warning", f"Footprint aspect ratio {L / B:.1f} > {s['max_plan_aspect']}: "
                                     "consider a seismic separation joint (NBC 105).")
        # soft storey: shops with open shutters on the ground floor, walls above
        shops = [r for r in b.rooms_on(0) if r.type == "shop"]
        if shops:
            self.issue(b, "warning",
                       f"{len(shops)} shop(s) with open shutters on the ground floor under walled floors = "
                       "soft-storey risk. Keep the rear and side infill walls full height, avoid removing "
                       "walls later, and run a proper NBC 105 analysis (ETABS / OpenSeesPy).")
        # stair core eccentricity -> torsion
        stair = next((r for r in b.rooms if r.type == "stair"), None)
        if stair and stair.cell:
            i, j = stair.cell
            if i in (0, g.nx - 1) and j in (0, g.ny - 1) and g.nx * g.ny > 4:
                self.issue(b, "info", "Stair core sits in a corner bay: if the stair walls are RCC, "
                                      "check torsional irregularity.")
        if b.double_height:
            self.issue(b, "info", f"Double-height room in bay {b.double_height['cell']}: first-floor slab left out "
                                  "there - keep the beams on all four sides at first-floor level (they tie the "
                                  "columns and edge the opening) and check the slab opening in the NBC 105 model.")
        self.say(b, "Frame check done (preliminary, not a substitute for analysis).")
