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
        b.grid = Grid(xs, ys)
        nx, ny = len(xs) - 1, len(ys) - 1
        self.say(b, f"Column grid {nx + 1} x {ny + 1} lines, bays ~{L / nx:.2f} x {B / ny:.2f} m, "
                    f"{(nx + 1) * (ny + 1)} columns of {s['column_size'] * 1000:.0f} mm min. "
                    f"Same grid on every floor (no floating columns).")
        if b.brief.style != "village" and min(L / nx, B / ny) < s["min_span"]:
            self.say(b, "Note: one bay direction is below the preferred minimum span; rooms may feel narrow.")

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
        self.say(b, "Frame check done (preliminary, not a substitute for analysis).")
