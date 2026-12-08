"""VastuAgent: main door position from plot facing + Vastu report of the solved layout.
(Zone scores are also used inside the LayoutAgent objective.)"""
import math

from .base import Agent

COMPASS_VEC = {"N": (0, 1), "E": (1, 0), "S": (0, -1), "W": (-1, 0),
               "NE": (0.707, 0.707), "SE": (0.707, -0.707), "SW": (-0.707, -0.707), "NW": (-0.707, 0.707)}


class VastuAgent(Agent):
    name = "VastuAgent"
    door_width = 1.05

    def _to_drawing(self, b, comp):
        """compass direction -> unit vector in drawing coordinates"""
        e, n = COMPASS_VEC[comp]
        t = math.radians(b.brief.north_deg)
        nvec, evec = (math.sin(t), math.cos(t)), (math.cos(t), -math.sin(t))
        return (e * evec[0] + n * nvec[0], e * evec[1] + n * nvec[1])

    def run(self, b):
        br = b.brief
        main = next(r for r in br.roads if r.main)
        etype = "stair" if br.use_type == "mixed" else "living"
        room = next(r for r in b.rooms_on(0) if r.type == etype)
        x0, y0, x1, y1 = room.rect
        if room.type == "stair":
            from .access import stair_geometry
            x0, y0, x1, y1 = stair_geometry(b, room)["floor_half"]
        seg = {"bottom": ((x0, y0), (x1, y0)), "top": ((x0, y1), (x1, y1)),
               "left": ((x0, y0), (x0, y1)), "right": ((x1, y0), (x1, y1))}[main.side]
        rule = b.vastu.get("entrance", {}).get(b.facing, {"prefer_toward": "N", "avoid": "none"})
        v = self._to_drawing(b, rule["prefer_toward"])
        p0, p1 = seg
        if (p0[0] * v[0] + p0[1] * v[1]) > (p1[0] * v[0] + p1[1] * v[1]):
            p0, p1 = p1, p0          # p1 = end toward preferred direction
        L = math.dist(p0, p1)
        self.door_width = 1.22 if br.style == "village" else 1.05     # village main door 4'-0"
        self.door_width = max(self.door_width, b.premium.get("main_door_width", 0))   # premium 4'-0"
        clear = 0.45
        t1 = (L - clear) / L
        t0 = max(0.0, t1 - self.door_width / L)
        if br.vastu_mode == "ignore":
            t0, t1 = 0.5 - self.door_width / (2 * L), 0.5 + self.door_width / (2 * L)
        a = (p0[0] + (p1[0] - p0[0]) * t0, p0[1] + (p1[1] - p0[1]) * t0)
        c = (p0[0] + (p1[0] - p0[0]) * t1, p0[1] + (p1[1] - p0[1]) * t1)
        b.entrance = {"room": room.id, "side": main.side, "p0": a, "p1": c,
                      "note": f"Main door on {b.facing}-facing road wall, toward {rule['prefer_toward']} end"
                              f" (avoid {rule['avoid']})."}
        self.say(b, b.entrance["note"])

        if br.vastu_mode == "ignore":
            return
        scored = [r for r in b.rooms if r.vastu_score is not None and r.type in b.vastu["rooms"]
                  and b.vastu["rooms"][r.type]]
        good = [r for r in scored if r.vastu_score > 0]
        bad = [r for r in scored if r.vastu_score < 0]
        self.say(b, f"Vastu: {len(good)}/{len(scored)} rooms in a preferred zone.")
        for r in bad:
            self.issue(b, "info" if br.vastu_mode == "prefer" else "warning",
                       f"Vastu: {r.id} is in {r.zone} zone (score {r.vastu_score}). "
                       "Accepted because code/daylight/structure rules come first.")
