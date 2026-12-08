"""LayoutAgent: places every room into the structural grid bays (all floors solved together).

Hard rules : fits in bays, stair in the same bay on every floor, light wells kept open,
             shops on road frontage, entrance room on the main road, habitable rooms only in lit bays,
             open kitchen next to dining, lobby next to stair, Vastu 'strict' blocks.
Soft goals : Vastu score, attached toilets next to their bedroom, living next to dining,
             toilets stacked above each other (plumbing), bedrooms away from the road.
"""
from ortools.sat.python import cp_model

from .base import Agent
from .site import SiteAgent, zone_of_point
from .daylight import LIT_TYPES

HABITABLE_NEEDS_LIGHT = LIT_TYPES - {"shop"}


class LayoutAgent(Agent):
    name = "LayoutAgent"

    def __init__(self, daylight_agent):
        self.daylight = daylight_agent

    def run(self, b, time_limit=20.0, seed=0):
        g, br, vastu = b.grid, b.brief, b.vastu
        from ..footprint import cells as built_cells, lit_sides, outside_pieces
        cells = [c for c in sorted(built_cells(b)) if c not in b.light_wells]
        lit_on = {f: self.daylight.lit_cells(b, f) for f in range(b.n_floors)}   # borrowed light: floors 0-1
        dh_cell = b.double_height.get("cell")
        main_side = next(r.side for r in br.roads if r.main)
        road_sides = {r.side for r in br.roads}
        edge = {c: set(SiteAgent.edge_sides_of_cell(b, c)) for c in cells}
        litw = {c: set(lit_sides(b, c)) for c in cells}           # outside walls where windows are allowed
        adj = {c: {d for d in cells if abs(c[0] - d[0]) + abs(c[1] - d[1]) == 1} for c in cells}

        def zone(c, s=None):
            r = g.cell_rect(c) if s is None else g.half_rect(c, s)
            return zone_of_point(b, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2)

        def vscore(t, z):
            return vastu["rooms"].get(t, {}).get(z, 0)

        m = cp_model.CpModel()
        obj = []
        W_V = 0 if br.vastu_mode == "ignore" else 10
        block = vastu.get("strict_block", -3)
        place = {}    # (room.id, cell, slot or None) -> BoolVar
        occ = {}      # (room.id, cell) -> BoolVar / expression

        entrance_type = "stair" if br.use_type == "mixed" else "living"
        village = br.style == "village" and br.use_type != "mixed"
        rear_side = {"bottom": "top", "top": "bottom", "left": "right", "right": "left"}[main_side]
        if br.use_type == "rental_flats":
            entrance_type = "living"

        stair_cell = {c: m.NewBoolVar(f"stair_{c}") for c in cells}
        m.AddExactlyOne(stair_cell.values())

        for r in b.rooms:
            opts = []
            for c in cells:
                slots = [None] if r.size == "full" else [0, 1]
                for s in slots:
                    # --- hard filters -------------------------------------------------
                    if r.type == "shop" and r.floor == 0 and not (edge[c] & road_sides):
                        continue
                    if r.type == "parking" and not (edge[c] & road_sides):
                        continue                      # a car must drive in from a road
                    if r.type == "stair" and getattr(b, "stair_cells", None) and c not in b.stair_cells:
                        continue                      # only bays long enough for a dog-legged stair
                    if r.type in ("verandah", "balcony") and main_side not in edge[c]:
                        continue                      # front bay only
                    if village and r.type not in ("verandah", "balcony") and main_side in edge[c]:
                        continue                      # front bay is reserved for verandah / balcony
                    if village and r.type == "kitchen" and rear_side not in edge[c]:
                        continue                      # kitchen at the back with a door to the yard
                    if not village and r.floor == 0 and r.type == entrance_type and main_side not in edge[c]:
                        continue
                    if r.type in HABITABLE_NEEDS_LIGHT and c not in lit_on[r.floor]:
                        continue
                    if r.type == "double_height" and c != dh_cell:
                        continue                      # open to below: right above the double-height living
                    if dh_cell and r.type == "living" and r.floor == 0 and c != dh_cell:
                        continue                      # the living room is the double-height room
                    z = zone(c, s)
                    if br.vastu_mode == "strict" and vscore(r.type, z) <= block:
                        continue
                    v = m.NewBoolVar(f"{r.id}@{c}/{s}")
                    place[(r.id, c, s)] = v
                    opts.append(v)
                    obj.append(W_V * vscore(r.type, z) * v)
                    if r.type in ("master_bed", "bed", "guest_bed") and main_side in edge[c] and r.floor == 0:
                        obj.append(-5 * v)            # bedrooms not on the noisy road side of ground floor
                    if r.type in HABITABLE_NEEDS_LIGHT:
                        obj.append(4 * len(litw[c]) * v)   # more lit walls = brighter
            if not opts:
                self.issue(b, "error", f"No valid bay for {r.id} (check Vastu strict / daylight / frontage).",
                           fix_hint=f"no_place:{r.id}")
                return False
            m.AddExactlyOne(opts)
            for c in cells:
                vs = [place[k] for k in place if k[0] == r.id and k[1] == c]
                o = m.NewBoolVar(f"occ_{r.id}_{c}")
                m.Add(sum(vs) == o)
                occ[(r.id, c)] = o
            if r.type == "stair":
                for c in cells:
                    m.Add(occ[(r.id, c)] == stair_cell[c])

        # capacity: each bay = 2 half slots ("units")
        units = [(c, s_) for c in cells for s_ in (0, 1)]
        users = {}
        for f in range(b.n_floors):
            for u in units:
                c, s_ = u
                lst = []
                for r in b.rooms_on(f):
                    if r.size == "full" and (r.id, c, None) in place:
                        lst.append((r, place[(r.id, c, None)]))
                    elif r.size == "half" and (r.id, c, s_) in place:
                        lst.append((r, place[(r.id, c, s_)]))
                users[(f, u)] = lst
                if lst:
                    m.Add(sum(v for _, v in lst) <= 1)

        # access: every room needs a door-wide wall (>= 1.05 m) to circulation space
        # (lobby, living, dining, family, free passage) - or to its own bedroom for attached toilets
        from .access import shared_edge
        CIRC = {"lobby", "living", "dining", "family", "flat_living", "verandah", "balcony"}
        urect = {u: g.half_rect(*u) for u in units}

        x0b0, y0b0, x1b0, y1b0 = b.buildable

        def unit_on_side0(u, side, e=1e-6):
            ux0, uy0, ux1, uy1 = g.half_rect(*u)
            return {"left": abs(ux0 - x0b0) < e, "right": abs(ux1 - x1b0) < e,
                    "bottom": abs(uy0 - y0b0) < e, "top": abs(uy1 - y1b0) < e}[side]

        def seglen(sg):
            (a0, a1), (b0, b1) = sg
            return abs(b0 - a0) + abs(b1 - a1)
        unbr = {u: [v for v in units if v != u and (sg := shared_edge(urect[u], urect[v])) and seglen(sg) >= 1.05]
                for u in units}
        strip_units = {u for u in units if village and unit_on_side0(u, main_side)}
        for (rid, c, s_), v in list(place.items()):
            r = next(x for x in b.rooms if x.id == rid)
            if r.type in ("shop", "stair", "double_height") or (r.type == "living" and r.floor == 0):
                continue          # shops open to the road; ground-floor living has the main door; void: no door
            mine = [(c, 0), (c, 1)] if s_ is None else [(c, s_)]
            around = {w for u in mine for w in unbr[u]} - set(mine)
            terms = []
            for w in around:
                lst = users[(r.floor, w)]
                ok = [vv for rr, vv in lst if rr.type in CIRC or (r.attach_to and rr.id == r.attach_to)
                      or (r.floor == 0 and rr.type == "shop" and r.type in ("toilet", "store"))]
                terms += ok
                if w in strip_units:
                    continue                   # empty front-bay space is not a corridor
                if not lst:
                    terms.append(1)            # unit can never be used -> always free passage
                else:
                    terms.append(1 - sum(vv for _, vv in lst))   # free -> passage
            if terms:
                m.Add(sum(terms) >= v)
            else:
                m.Add(v == 0)

        # stair: a dog-legged stair is entered only at its floor-level end (one half of the bay, the
        # same end on every floor). That end must open to lobby / living / passage - never to a room door.
        x0b, y0b, x1b, y1b = b.buildable

        _uos = {}

        def unit_on_side(u, side, e=1e-6):
            """the half bay's side is an outside wall (any house shape)"""
            if (u, side) not in _uos:
                _uos[(u, side)] = bool(outside_pieces(b, urect[u], side))
            return _uos[(u, side)]
        stair_end = m.NewBoolVar("stair_end")      # 1 -> half-bay slot 1 is the floor-level end
        self._stair_end_var = stair_end
        zfh = {}                                   # (floor, unit) -> stair floor-level half is here
        for f in range(b.n_floors):
            st = next(r for r in b.rooms_on(f) if r.type == "stair")
            for c in cells:
                if (st.id, c, None) not in place:
                    continue
                pv = place[(st.id, c, None)]
                for s_ in (0, 1):
                    e = stair_end if s_ == 1 else stair_end.Not()
                    z = m.NewBoolVar("")
                    m.AddBoolAnd([pv, e]).OnlyEnforceIf(z)
                    m.AddBoolOr([pv.Not(), e.Not()]).OnlyEnforceIf(z.Not())
                    zfh[(f, (c, s_))] = z
                    terms = []
                    for w in unbr[(c, s_)]:
                        if w[0] == c:
                            continue
                        lst = users[(f, w)]
                        terms += [vv for rr, vv in lst if rr.type in CIRC]
                        terms.append(1 - sum(vv for _, vv in lst) if lst else 1)
                    if f == 0 and entrance_type == "stair":
                        # mixed use: residents enter the stair from the street -> floor-level end on the road
                        if not unit_on_side((c, s_), main_side):
                            m.Add(z == 0)
                        continue
                    if terms:
                        m.Add(sum(terms) >= z)
                    else:
                        m.Add(z == 0)

        # connected circulation: every walkable unit (lobby/living/dining/family/free passage, the stair's
        # floor-level half, shops on the ground floor) must be reachable from the entrance (ground floor)
        # or from the stair landing (upper floors). Single-commodity flow: each walkable unit consumes 1.
        N = len(units)
        arcs = [(u, w) for u in units for w in unbr[u] if w[0] != u[0] or True]
        for f in range(b.n_floors):
            cor, src = {}, {}
            for u in units:
                lst = users[(f, u)]
                non = [vv for rr, vv in lst if rr.type not in CIRC and not (f == 0 and rr.type == "shop")]
                zz = zfh.get((f, u))
                cv = m.NewBoolVar("")
                if u in strip_units:     # front bay: walkable only where it is verandah / balcony
                    m.Add(cv == sum(vv for rr, vv in lst if rr.type in ("verandah", "balcony")))
                else:
                    m.Add(cv == 1 - sum(non) + (zz if zz is not None else 0))
                cor[u] = cv
                # sources
                sv = []
                if f == 0:
                    for rr, vv in lst:
                        if rr.type == "shop":
                            sv.append(vv)
                        if rr.type == entrance_type and rr.type != "stair" and unit_on_side(u, main_side):
                            sv.append(vv)
                        if rr.type == "verandah":
                            sv.append(vv)
                    if entrance_type == "stair" and zz is not None:
                        sv.append(zz)
                elif zz is not None:
                    sv.append(zz)
                src[u] = sv
            inflow = {u: m.NewIntVar(0, N, "") for u in units}
            for u in units:
                if src[u]:
                    m.Add(inflow[u] <= N * sum(src[u]))
                else:
                    m.Add(inflow[u] == 0)
            fl = {}
            for (u, w) in arcs:
                v = m.NewIntVar(0, N, "")
                m.Add(v <= N * cor[u])
                m.Add(v <= N * cor[w])
                fl[(u, w)] = v
            for u in units:
                m.Add(inflow[u] + sum(fl[(w, x)] for (w, x) in arcs if x == u)
                      - sum(fl[(x, w)] for (x, w) in arcs if x == u) == cor[u])

        def near(a, bb, weight=None, hard=False, same_ok=True):
            """reward / require room a next to room bb (same bay or sharing a wall)."""
            pairs = []
            for c in cells:
                for d in ({c} if same_ok else set()) | adj[c]:
                    if (a.id, c) in occ and (bb.id, d) in occ:
                        p = m.NewBoolVar("")
                        m.AddImplication(p, occ[(a.id, c)])
                        m.AddImplication(p, occ[(bb.id, d)])
                        pairs.append(p)
            if hard:
                m.Add(sum(pairs) >= 1)
            elif weight:
                ok = m.NewBoolVar("")
                m.Add(sum(pairs) >= ok)
                obj.append(weight * ok)

        for f in range(b.n_floors):
            rooms = {r.id: r for r in b.rooms_on(f)}
            by_type = {}
            for r in rooms.values():
                by_type.setdefault(r.type, []).append(r)
            stair = by_type["stair"][0]
            for r in rooms.values():
                if r.attach_to and r.attach_to in rooms:
                    near(r, rooms[r.attach_to], weight=40)
                if r.type == "lobby":
                    near(r, stair, hard=True)
            for k in by_type.get("kitchen", []):
                if by_type.get("dining"):
                    near(k, by_type["dining"][0], hard=(br.kitchen_style == "open"), weight=30, same_ok=False)
                elif by_type.get("flat_living"):
                    near(k, by_type["flat_living"][0], weight=30, same_ok=False)
            if village and f == 0 and by_type.get("living") and by_type.get("verandah"):
                lv = by_type["living"][0]
                pairs = []
                for c in cells:
                    for d in adj[c]:
                        for vr in by_type["verandah"]:
                            if (lv.id, c) in occ and (vr.id, d) in occ:
                                p_ = m.NewBoolVar("")
                                m.AddImplication(p_, occ[(lv.id, c)])
                                m.AddImplication(p_, occ[(vr.id, d)])
                                pairs.append(p_)
                m.Add(sum(pairs) >= 1)          # main door from verandah into living
            if village and f > 0 and by_type.get("balcony"):
                ver = next((r for r in b.rooms_on(0) if r.type == "verandah"), None)
                if ver:
                    for c in cells:
                        if (by_type["balcony"][0].id, c) in occ and (ver.id, c) in occ:
                            p_ = m.NewBoolVar("")
                            m.AddImplication(p_, occ[(by_type["balcony"][0].id, c)])
                            m.AddImplication(p_, occ[(ver.id, c)])
                            obj.append(30 * p_)              # balcony right above the verandah
            if village:
                for t in by_type.get("toilet", []):
                    near(t, stair, weight=25, same_ok=False)    # stair + toilet wet core
            if by_type.get("living") and by_type.get("dining"):
                near(by_type["living"][0], by_type["dining"][0], weight=20, same_ok=False)
            # toilets stacked over toilets below (cheaper plumbing)
            if f > 0:
                below = [r for r in b.rooms_on(f - 1) if r.type == "toilet"]
                for t in by_type.get("toilet", []):
                    for t2 in below:
                        for c in cells:
                            p = m.NewBoolVar("")
                            m.AddImplication(p, occ[(t.id, c)])
                            m.AddImplication(p, occ[(t2.id, c)])
                            obj.append(6 * p)

        m.Maximize(sum(obj))
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = time_limit
        solver.parameters.num_workers = 8
        solver.parameters.random_seed = seed
        st = solver.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            self.issue(b, "error", "Layout solver found no arrangement that satisfies all hard rules.",
                       fix_hint="infeasible")
            return False

        for (rid, c, s), v in place.items():
            if solver.Value(v):
                r = next(x for x in b.rooms if x.id == rid)
                r.cell, r.slot = c, s
                r.rect = g.cell_rect(c) if s is None else g.half_rect(c, s)
                r.zone = zone(c, s)
                r.vastu_score = vscore(r.type, r.zone)
        b.stair_end = solver.Value(self._stair_end_var)
        self._fill_leftovers(b, cells)
        self.say(b, f"Layout solved ({solver.StatusName(st).lower()}, objective {solver.ObjectiveValue():.0f}). "
                    f"Stair bay {next(r.cell for r in b.rooms if r.type == 'stair')} on all floors.")
        return True

    def _fill_leftovers(self, b, cells):
        """Unused half-bays become passage / open terrace so the plan has no holes."""
        from ..model import Room
        g = b.grid
        b.rooms = [r for r in b.rooms if r.type not in ("passage", "open_terrace")]
        top = b.n_floors - 1
        for f in range(b.n_floors):
            used = set()
            for r in b.rooms_on(f):
                if r.size == "full":
                    used |= {(r.cell, 0), (r.cell, 1)}
                else:
                    used.add((r.cell, r.slot))
            k = 0
            for c in cells:
                free = [s for s in (0, 1) if (c, s) not in used]
                if not free:
                    continue
                k += 1
                t = "open_terrace" if (b.brief.terrace_floor and f == top) else "passage"
                if len(free) == 2:
                    r = Room(f"{t}{k}_F{f}", t, f, "full", 9)
                    r.cell, r.rect = c, g.cell_rect(c)
                else:
                    r = Room(f"{t}{k}_F{f}", t, f, "half", 9)
                    r.cell, r.slot, r.rect = c, free[0], g.half_rect(c, free[0])
                r.zone = zone_of_point(b, (r.rect[0] + r.rect[2]) / 2, (r.rect[1] + r.rect[3]) / 2)
                b.rooms.append(r)
        self._merge_leftovers(b)

    def _merge_leftovers(self, b):
        """Leftover bays join a neighbouring living/dining/family space when the union stays rectangular
        (bigger, brighter open-plan rooms instead of dead passages). Columns stay on the room edges."""
        def union(a, c, e=1e-6):
            ax0, ay0, ax1, ay1 = a
            cx0, cy0, cx1, cy1 = c
            if abs(ax0 - cx0) < e and abs(ax1 - cx1) < e and (abs(ay1 - cy0) < e or abs(cy1 - ay0) < e):
                return (ax0, min(ay0, cy0), ax1, max(ay1, cy1))
            if abs(ay0 - cy0) < e and abs(ay1 - cy1) < e and (abs(ax1 - cx0) < e or abs(cx1 - ax0) < e):
                return (min(ax0, cx0), ay0, max(ax1, cx1), ay1)
            return None
        GROW = ["living", "family", "flat_living", "dining", "lobby", "shop", "passage", "verandah", "balcony"]
        merged = 0
        changed = True
        while changed:
            changed = False
            for p in [r for r in b.rooms if r.type == "passage"]:
                hosts = sorted([r for r in b.rooms_on(p.floor) if r.type in GROW and r is not p],
                               key=lambda r: GROW.index(r.type))
                for h in hosts:
                    u = union(h.rect, p.rect)
                    if u and max(u[2] - u[0], u[3] - u[1]) <= 9.0:
                        h.rect = u
                        b.rooms.remove(p)
                        merged += 1
                        changed = True
                        break
                if changed:
                    break
        if b.brief.style == "village":
            main = next(r for r in b.brief.roads if r.main).side
            x0b, y0b, x1b, y1b = b.buildable
            front = lambda rc: {"bottom": abs(rc[1] - y0b) < 1e-6, "top": abs(rc[3] - y1b) < 1e-6,
                                "left": abs(rc[0] - x0b) < 1e-6, "right": abs(rc[2] - x1b) < 1e-6}[main]
            DRY = ["master_bed", "bed", "guest_bed", "living", "dining", "family", "study", "verandah", "balcony",
                   "open_terrace"]
            for p in [r for r in b.rooms if r.type in ("passage", "open_terrace") and front(r.rect)]:
                if b.brief.terrace_floor and p.floor == b.n_floors - 1:
                    continue
                hosts = sorted([r for r in b.rooms_on(p.floor) if r.type in DRY and r is not p],
                               key=lambda r: DRY.index(r.type))
                for h in hosts:
                    u = union(h.rect, p.rect)
                    if u:
                        h.rect = u
                        b.rooms.remove(p)
                        merged += 1
                        break
        # one continuous verandah / balcony along the front
        changed = True
        while changed:
            changed = False
            for t in ("verandah", "balcony"):
                for f in range(b.n_floors):
                    rs = [r for r in b.rooms_on(f) if r.type == t]
                    for i, a in enumerate(rs):
                        for c in rs[i + 1:]:
                            u = union(a.rect, c.rect)
                            if u:
                                a.rect = u
                                b.rooms.remove(c)
                                changed = True
                                break
                        if changed: break
                    if changed: break
                if changed: break
        if merged:
            self.say(b, f"{merged} leftover bay(s) merged into living/dining/family spaces (open plan).")
