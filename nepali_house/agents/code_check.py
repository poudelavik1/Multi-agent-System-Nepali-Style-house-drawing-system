"""CodeCheckAgent: checks the plan against Nepal bylaws (2072 basic standards, KMC 2075) and NBC 206:2024."""
from .base import Agent

TYPE_RULE = {"kitchen": "kitchen", "toilet": "toilet", "puja": "puja", "store": "store", "shop": "shop",
             "stair": "stair", "parking": "parking"}


class CodeCheckAgent(Agent):
    name = "CodeCheckAgent"

    def run(self, b):
        R, br = b.rules, b.brief
        wall = R["structure"]["wall_thickness"]
        n_err0 = len(b.errors())

        # rooms: clear size inside walls
        for r in b.rooms:
            if r.rect is None:
                continue
            key = TYPE_RULE.get(r.type, "habitable" if r.type in R["habitable_types"] else None)
            if not key:
                continue
            x0, y0, x1, y1 = r.rect
            cw, cd = (x1 - x0) - wall, (y1 - y0) - wall
            area, width = cw * cd, min(cw, cd)
            lim = R["rooms"][key]
            if area < lim["min_area"] - 1e-6 or width < lim["min_width"] - 1e-6:
                hint = f"upsize:{r.id}" if r.size == "half" else ""
                self.issue(b, "error", f"{r.id}: clear {cw:.2f} x {cd:.2f} m = {area:.1f} m2 is below "
                                       f"NBC 206 minimum {lim['min_area']} m2 / {lim['min_width']} m.", hint)

        # stair fit: floor landing + 8 treads x 250 mm + mid landing (>= flight width, min 0.9 m)
        from .access import stair_geometry, FLIGHT_TREADS, TREAD
        for st in [r for r in b.rooms if r.type == "stair" and r.rect]:
            geo = stair_geometry(b, st)
            x0, y0, x1, y1 = st.rect
            length = (y1 - y0 if geo["vertical"] else x1 - x0) - wall
            width = (x1 - x0 if geo["vertical"] else y1 - y0) - wall
            need = getattr(b, "stair_landing", {}).get(st.floor, 0) + FLIGHT_TREADS * TREAD + max(0.9, min(width / 2, 1.2))
            if width / 2 < 0.9:
                self.issue(b, "error", f"{st.id}: flight width {width / 2:.2f} m < 0.9 m.")
            if length + 1e-6 < need:
                self.issue(b, "warning", f"{st.id}: stair bay {length:.2f} m long, a comfortable dog-legged stair "
                                         f"needs {need:.2f} m - risers will be steeper or use a winder.")
                break
        # clear height
        clear = R["floor_height"] - R["slab_depth"]
        if clear < R["min_clear_height"]:
            self.issue(b, "error", f"Clear height {clear:.2f} m < {R['min_clear_height']} m (NBC 206).")

        # ground coverage and FAR
        plot = br.plot_width * br.plot_depth
        x0, y0, x1, y1 = b.buildable
        foot = (x1 - x0) * (y1 - y0)
        gc_max = next(g["max"] for g in R["ground_coverage"] if plot <= g["max_plot_m2"])
        gc = foot / plot
        if gc > gc_max:
            self.issue(b, "error", f"Ground coverage {gc:.0%} > {gc_max:.0%} allowed.", "reduce_footprint")
        else:
            self.say(b, f"Ground coverage {gc:.0%} (max {gc_max:.0%}) OK.")
        built = self.built_up_area(b)
        far = built / plot
        if far > R["far_max"]:
            self.issue(b, "error", f"FAR {far:.2f} > {R['far_max']} (national residential default; your ward "
                                   "may allow more - set far_max in the rule file).", "reduce_floors")
        else:
            self.say(b, f"FAR {far:.2f} (max {R['far_max']}) OK. Built-up {built:.1f} m2.")

        # light plane on main road: H <= 2 * (RoW + 2 * setback)
        main = next(r for r in br.roads if r.main)
        row = max(main.width, R["setbacks"]["road_row_min"])
        hmax = R["light_plane_factor"] * (row + 2 * R["setbacks"]["road_front"])
        h = br.floors * R["floor_height"]
        if h > hmax:
            self.issue(b, "error", f"Height {h:.1f} m breaks the 63.5 deg light plane from the road "
                                   f"(max {hmax:.1f} m).", "reduce_floors")
        else:
            self.say(b, f"Light plane: {h:.1f} m <= {hmax:.1f} m OK.")

        # doors and windows on blank walls
        for w in b.windows:
            if w["dir"] not in ("light well", "verandah", "balcony") and w["side"] not in b.window_sides:
                self.issue(b, "error", f"Window in {w['room']} on {w['side']} wall within "
                                       f"{R['setbacks']['window_min']} m of neighbour - not allowed.")
        if br.floors > R["structure"]["analysis_required_above_storeys"]:
            self.issue(b, "info", "More than 3 storeys: soil test and seismic analysis required.")
        n_new = len(b.errors()) - n_err0
        self.say(b, "All bylaw / NBC 206 checks passed." if n_new == 0 else f"{n_new} code error(s).")

    @staticmethod
    def built_up_area(b):
        x0, y0, x1, y1 = b.buildable
        foot = (x1 - x0) * (y1 - y0)
        area = foot * b.brief.floors
        if b.brief.terrace_floor:
            top = b.n_floors - 1
            area += sum((r.rect[2] - r.rect[0]) * (r.rect[3] - r.rect[1])
                        for r in b.rooms_on(top) if r.rect and r.type not in ("open_terrace",))
        for c in b.light_wells:
            x0, y0, x1, y1 = b.grid.cell_rect(c)
            area -= (x1 - x0) * (y1 - y0) * b.brief.floors
        return area
