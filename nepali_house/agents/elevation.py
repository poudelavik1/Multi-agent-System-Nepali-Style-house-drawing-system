"""ElevationAgent: front (road) and side elevations projected from the same building model,
so every window, door and shutter lines up with the plans."""
from ezdxf.enums import TextEntityAlignment

from .base import Agent
from ..units import ft_in

PLINTH = 0.45
SILL, WIN_H = 0.9, 1.5
VENT_SILL, VENT_H = 2.0, 0.6
DOOR_H = 2.1
SHUTTER_H = 2.6


class ElevationAgent(Agent):
    name = "ElevationAgent"

    def run(self, b, msp, origin_y):
        br = b.brief
        main = next(r for r in br.roads if r.main).side
        order = ["bottom", "right", "top", "left"]
        i = order.index(main)
        # viewer walks round the house: front, its right, back, its left
        sides = [main, order[(i + 3) % 4], order[(i + 2) % 4], order[(i + 1) % 4]]
        names = ["FRONT", "RIGHT SIDE", "BACK", "LEFT SIDE"]
        x = 0.0
        for k, side in enumerate(sides):
            label = f"{names[k]} ELEVATION - {b.side_facing[side]} FACE"
            w = self.draw(b, msp, side, x, origin_y, label)
            x += w + 8.0
        self.say(b, f"Elevations drawn: {', '.join(b.side_facing[s] for s in sides)} faces.")

    def _u(self, b, side, p):
        """project plan point to horizontal elevation coordinate (viewer standing outside, facing the wall)"""
        W, D = b.brief.plot_width, b.brief.plot_depth
        x, y = p
        return {"bottom": x, "top": W - x, "left": D - y, "right": y}[side]

    def draw(self, b, msp, side, ox, oy, label):
        R, br = b.rules, b.brief
        fh = R["floor_height"]
        WIN = 1.22 if br.style == "village" else WIN_H
        x0, y0, x1, y1 = b.buildable
        span = {"bottom": (x0, x1), "top": (x0, x1), "left": (y0, y1), "right": (y0, y1)}[side]
        corners = {"bottom": ((x0, y0), (x1, y0)), "top": ((x1, y1), (x0, y1)),
                   "left": ((x0, y1), (x0, y0)), "right": ((x1, y0), (x1, y1))}[side]
        ua, ub = sorted(self._u(b, side, c) for c in corners)
        L = lambda p, q, layer="WALL": msp.add_line((p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy),
                                                    dxfattribs={"layer": layer})
        box = lambda a, c, y_lo, y_hi, layer="WALL": msp.add_lwpolyline(
            [(a + ox, y_lo + oy), (c + ox, y_lo + oy), (c + ox, y_hi + oy), (a + ox, y_hi + oy)], close=True,
            dxfattribs={"layer": layer})

        def T(s, x, y, h=0.2, layer="TEXT", al=TextEntityAlignment.MIDDLE_CENTER):
            t = msp.add_text(s, height=h, dxfattribs={"layer": layer})
            t.set_placement((x + ox, y + oy), align=al)

        top_full = PLINTH + br.floors * fh
        # ground line and plinth
        L((ua - 2.0, 0), (ub + 2.0, 0), "PLOT")
        box(ua, ub, 0, PLINTH)
        # floors: slab bands + wall outline
        for f in range(br.floors):
            lvl = PLINTH + f * fh
            box(ua, ub, lvl, lvl + fh)
            box(ua - 0.05, ub + 0.05, lvl + fh - R["slab_depth"], lvl + fh)   # slab band
            T(f"+{lvl - PLINTH:.2f} ({ft_in(lvl - PLINTH)}) {b.floor_name(f)}", ub + 0.8, lvl + 0.15, 0.17,
              "DIM", TextEntityAlignment.LEFT)
            L((ub + 0.2, lvl), (ub + 0.7, lvl), "DIM")
        # parapet
        box(ua, ub, top_full, top_full + R["parapet"])
        T(f"+{top_full - PLINTH:.2f} TERRACE", ub + 0.8, top_full + 0.15, 0.17, "DIM", TextEntityAlignment.LEFT)
        # columns as faint vertical lines on the face
        g = b.grid
        lines = g.xs if side in ("bottom", "top") else g.ys
        for c in lines:
            u = self._u(b, side, (c, y0) if side in ("bottom", "top") else (x0, c))
            L((u, -0.15), (u, 0.0), "GRID")      # grid tick at ground line only (keeps facade clean)

        # mumty / enclosed terrace rooms seen from this side
        if br.terrace_floor:
            tf = b.n_floors - 1
            for r in b.rooms_on(tf):
                if r.type in ("open_terrace",) or not r.rect:
                    continue
                rx0, ry0, rx1, ry1 = r.rect
                us = sorted([self._u(b, side, (rx0, ry0)), self._u(b, side, (rx1, ry1))])
                hh = R.get("mumty_height", 2.7)
                box(us[0], us[1], top_full, top_full + hh)
                box(us[0] - 0.3, us[1] + 0.3, top_full + hh, top_full + hh + 0.12)   # roof slab projection
            T(f"+{top_full + R.get('mumty_height', 2.7) - PLINTH:.2f} MUMTY", ub + 0.8,
              top_full + R.get("mumty_height", 2.7) + 0.15, 0.17, "DIM", TextEntityAlignment.LEFT)

        # windows / ventilators on this face
        for w in b.windows:
            if w["side"] != side or w["dir"] in ("light well", "double height"):
                continue
            if w["dir"] in ("verandah", "balcony") and side != next(r for r in br.roads if r.main).side:
                continue
            lvl = PLINTH + w["floor"] * fh
            if br.terrace_floor and w["floor"] == b.n_floors - 1:
                lvl = top_full
            us = sorted([self._u(b, side, w["p0"]), self._u(b, side, w["p1"])])
            if w.get("tall"):                     # double-height window: sill on floor 0, head under floor 1 slab
                lo, hi = lvl + w["sill"], lvl + w["sill"] + w["height"]
                box(us[0], us[1], lo, hi, "WINDOW")
                tr = PLINTH + fh - R["slab_depth"] / 2                    # transom at the first-floor level
                L((us[0], tr), (us[1], tr), "WINDOW")
                for kk in (1, 2):
                    uu = us[0] + (us[1] - us[0]) * kk / 3
                    L((uu, lo + 0.05), (uu, hi - 0.05), "WINDOW")
                box(us[0] - 0.1, us[1] + 0.1, hi, hi + 0.1, "WINDOW")       # lintel / chajja
            elif w["kind"] == "ventilator":
                box(us[0], us[1], lvl + VENT_SILL, lvl + VENT_SILL + VENT_H, "WINDOW")
            else:
                box(us[0], us[1], lvl + SILL, lvl + SILL + WIN, "WINDOW")
                um = (us[0] + us[1]) / 2
                L((um, lvl + SILL), (um, lvl + SILL + WIN), "WINDOW")           # mullion
                for kk in (1, 2):                                                 # glazing bars
                    uu = us[0] + (us[1] - us[0]) * kk / 3
                    L((uu, lvl + SILL + 0.05), (uu, lvl + SILL + WIN - 0.05), "WINDOW")
                box(us[0] - 0.1, us[1] + 0.1, lvl + SILL + WIN, lvl + SILL + WIN + 0.1, "WINDOW")  # lintel/chajja
        # main door
        if b.entrance and b.entrance["side"] == side:
            us = sorted([self._u(b, side, b.entrance["p0"]), self._u(b, side, b.entrance["p1"])])
            box(us[0], us[1], PLINTH, PLINTH + DOOR_H, "DOOR")
            box(us[0] - 0.3, us[1] + 0.3, PLINTH + DOOR_H, PLINTH + DOOR_H + 0.1, "DOOR")   # canopy
            # steps
            for k in range(3):
                box(us[0] - 0.2, us[1] + 0.2, k * PLINTH / 3, (k + 1) * PLINTH / 3, "DOOR")
        # other outside doors (kitchen back door)
        for d in getattr(b, "doors", []):
            if d.get("kind") != "back":
                continue
            q0, q1 = d["p0"], d["p1"]
            on = {"bottom": abs(q0[1] - y0) < 1e-6, "top": abs(q0[1] - y1) < 1e-6,
                  "left": abs(q0[0] - x0) < 1e-6, "right": abs(q0[0] - x1) < 1e-6}[side]
            if on:
                us = sorted([self._u(b, side, q0), self._u(b, side, q1)])
                box(us[0], us[1], PLINTH, PLINTH + DOOR_H, "DOOR")
                box(us[0] - 0.15, us[1] + 0.15, PLINTH + DOOR_H, PLINTH + DOOR_H + 0.1, "DOOR")
        # village front: verandah posts + steps, balcony railing, decorative gable
        main_side = next(r for r in br.roads if r.main).side
        if side == main_side:
            for r in b.rooms:
                if r.type not in ("verandah", "balcony") or not r.rect:
                    continue
                rx0, ry0, rx1, ry1 = r.rect
                us = sorted([self._u(b, side, (rx0, ry0)), self._u(b, side, (rx1, ry1))])
                lvl = PLINTH + r.floor * fh
                if r.type == "verandah":
                    gl = [gx for gx in (g.xs if side in ("bottom", "top") else g.ys)]
                    for c in gl:
                        u = self._u(b, side, (c, y0) if side in ("bottom", "top") else (x0, c))
                        if us[0] - 1e-6 <= u <= us[1] + 1e-6:
                            box(u - 0.15, u + 0.15, lvl, lvl + fh - R["slab_depth"])   # verandah post
                    for k in range(3):
                        box(us[0] - 0.3 * (3 - k), us[1] + 0.3 * (3 - k), k * PLINTH / 3, (k + 1) * PLINTH / 3, "DOOR")
                    T("VERANDAH", (us[0] + us[1]) / 2, lvl + fh - 0.45, 0.16)
                else:
                    L((us[0], lvl + 1.0), (us[1], lvl + 1.0), "WALL")      # railing top
                    L((us[0], lvl + 0.9), (us[1], lvl + 0.9), "WALL")
                    uu = us[0] + 0.12
                    while uu < us[1]:
                        L((uu, lvl), (uu, lvl + 0.9), "WALL")               # balusters
                        uu += 0.12
                    if r.floor == br.floors - 1:                             # gable over the top balcony
                        gt = top_full
                        mid = (us[0] + us[1]) / 2
                        half = (us[1] - us[0]) / 2 + 0.3
                        L((mid - half, gt), (mid, gt + 1.4), "WALL")
                        L((mid, gt + 1.4), (mid + half, gt), "WALL")
                        L((mid - half + 0.25, gt), (mid, gt + 1.2), "WALL")
                        L((mid, gt + 1.2), (mid + half - 0.25, gt), "WALL")
        # shop shutters
        for r in b.rooms_on(0):
            if r.type != "shop":
                continue
            rx0, ry0, rx1, ry1 = r.rect
            seg = {"bottom": ry0 == y0, "top": ry1 == y1, "left": rx0 == x0, "right": rx1 == x1}[side]
            if not seg:
                continue
            us = sorted([self._u(b, side, (rx0, ry0)), self._u(b, side, (rx1, ry1))])
            a, c = us[0] + 0.15, us[1] - 0.15
            box(a, c, PLINTH, PLINTH + SHUTTER_H, "DOOR")
            yy = PLINTH + 0.15
            while yy < PLINTH + SHUTTER_H:
                L((a, yy), (c, yy), "DOOR")
                yy += 0.15
            T("SHUTTER", (a + c) / 2, PLINTH + SHUTTER_H + 0.2, 0.15)
        # overall height dim
        total = top_full + R["parapet"]
        L((ua - 1.0, 0), (ua - 1.0, total), "DIM")
        T(f"{total:.2f} m", ua - 1.3, total / 2, 0.2, "DIM")
        T(label, (ua + ub) / 2, -1.0, 0.4)
        return ub - ua + 4.0
