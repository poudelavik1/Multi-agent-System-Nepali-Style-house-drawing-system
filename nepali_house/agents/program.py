"""ProgramAgent: decides WHAT goes on each floor from the use type (residential / mixed / rental_flats)."""
from .base import Agent
from .site import SiteAgent
from ..model import Room


class ProgramAgent(Agent):
    name = "ProgramAgent"

    def run(self, b):
        br, g = b.brief, b.grid
        b.rooms = []
        self._n = {}
        road_sides = {r.side for r in br.roads}
        from ..footprint import cells as built_cells
        frontage = [c for c in sorted(built_cells(b)) if set(SiteAgent.edge_sides_of_cell(b, c)) & road_sides
                    and c not in b.light_wells]
        top = b.n_floors - 1
        full_floors = range(br.floors)

        if br.style == "village" and br.use_type != "mixed":
            self._village(b, frontage)
            self._premium(b)
            self._fit(b)
            for f in range(b.n_floors):
                self.say(b, f"{b.floor_name(f)}: " + ", ".join(r.id for r in b.rooms_on(f)))
            return

        # --- ground floor --------------------------------------------------------
        self.add(b, "stair", 0, prio=1)
        if br.use_type == "mixed":
            n_shops = max(1, len(frontage) - 1)          # every road-facing bay except the stair bay
            for _ in range(n_shops):
                self.add(b, "shop", 0, prio=2)
            if br.parking_mode == "inside":
                self.add(b, "parking", 0, prio=4)
            self.add(b, "toilet", 0, size="half", prio=4)   # shared toilet for shops
            self.add(b, "store", 0, size="half", prio=8)
            self.say(b, f"Mixed use: {n_shops} shop(s) along the road, separate residential stair "
                        "with its own door from the road. Floors above are residential.")
            res_floors = list(full_floors)[1:]
        else:
            res_floors = list(full_floors)
            self.say(b, "Residential house." if br.use_type == "residential"
                     else "Rental flats: ground floor owner unit, each upper floor a self-contained flat.")

        # --- residential floors --------------------------------------------------
        if br.use_type == "rental_flats":
            self._owner_unit(b, 0, beds=1)
            for f in res_floors[1:]:
                self.add(b, "lobby", f, size="half", prio=1)
                self.add(b, "flat_living", f, prio=2)
                self.add(b, "kitchen", f, prio=2)
                self.add(b, "bed", f, prio=3)
                self.add(b, "bed", f, prio=6)
                self.add(b, "toilet", f, size="half", prio=2)
        elif res_floors:
            first = res_floors[0]
            beds_left = br.bedrooms
            # living floor
            if first > 0:
                self.add(b, "lobby", first, size="half", prio=1)
            self.add(b, "living", first, prio=1)
            self.add(b, "kitchen", first, prio=1)
            self.add(b, "dining", first, prio=3)
            self.add(b, "toilet", first, size="half", prio=2)
            if br.use_type == "residential" and br.parking_mode == "inside" and first == 0:
                self.add(b, "parking", 0, prio=5)
            sleeping = res_floors[1:] or [first]
            if len(res_floors) > 1:
                self.add(b, "guest_bed", first, prio=4)
                beds_left -= 1
            for k in range(max(0, beds_left)):
                f = sleeping[k % len(sleeping)]
                t = "master_bed" if k == 0 else "bed"
                bed = self.add(b, t, f, prio=2 if k == 0 else 3 + k)
                self.add(b, "toilet", f, size="half", prio=3 + k, attach_to=bed.id)
            for f in sleeping:
                if f != first:
                    self.add(b, "lobby", f, size="half", prio=1)
                    self.add(b, "family", f, prio=7)

        # --- terrace floor (mumty) ---------------------------------------------------
        if br.terrace_floor:
            self.add(b, "puja", top, size="half", prio=2)
            self.add(b, "store", top, size="half", prio=7)

        # stair continues on every floor
        for f in range(1, b.n_floors):
            self.add(b, "stair", f, prio=1)
        if b.double_height:      # first-floor part of the double-height living room: open to below
            self.add(b, "double_height", 1, prio=1)

        self._premium(b)
        self._fit(b)
        for f in range(b.n_floors):
            names = ", ".join(r.id for r in b.rooms_on(f))
            self.say(b, f"{b.floor_name(f)}: {names}")

    def _village(self, b, frontage):
        """Village house (reference: front verandah, stair+toilet core at the back, kitchen with back door,
        open balcony above the verandah, pooja + guest room upstairs)."""
        br = b.brief
        main = next(r for r in br.roads if r.main).side
        from ..footprint import cells as built_cells
        strip = [c for c in sorted(built_cells(b)) if main in SiteAgent.edge_sides_of_cell(b, c)]
        self.say(b, f"Village house: {len(strip)} front bay(s) as verandah, balcony above; stair + toilet core "
                    "at the back; kitchen with a back door to the yard.")
        top = b.n_floors - 1
        for f in range(b.n_floors):
            self.add(b, "stair", f, prio=1)
        self.add(b, "verandah", 0, prio=1)     # one front bay; the rest of the front bay joins the room behind
        self.add(b, "living", 0, prio=1)
        self.add(b, "kitchen", 0, prio=1)
        self.add(b, "dining", 0, prio=3)
        self.add(b, "toilet", 0, size="half", prio=2)
        beds = br.bedrooms
        if br.floors == 1:
            for k in range(beds):
                self.add(b, "master_bed" if k == 0 else "bed", 0, prio=2 + k)
            self.add(b, "puja", 0, size="half", prio=4)
        else:
            self.add(b, "master_bed", 0, prio=2)
            ups = list(range(1, br.floors))
            for f in ups:
                self.add(b, "balcony", f, prio=2)
                self.add(b, "lobby", f, size="half", prio=1)      # small hall at the head of the stair
                self.add(b, "toilet", f, size="half", prio=2)
            self.add(b, "puja", ups[0], size="half", prio=3)
            self.add(b, "guest_bed", ups[0], prio=4)
            for k in range(beds - 1):
                self.add(b, "bed", ups[k % len(ups)], prio=3 + k)
        if br.terrace_floor:
            self.add(b, "store", top, size="half", prio=8)

    def _premium(self, b):
        """Premium design (rules/premium.yaml): en-suite toilet for every bedroom, walk-in closet off the
        master bedroom, utility / laundry off each kitchen. Low priority, so on a tight plot these extras
        are dropped before any bedroom is."""
        p = b.premium.get("program", {})
        if not p:
            return
        added = []
        beds = [r for r in b.rooms if r.type in ("master_bed", "bed", "guest_bed")]
        if p.get("ensuite_every_bedroom"):
            for bed in beds:
                if not any(r.attach_to == bed.id and r.type == "toilet" for r in b.rooms):
                    self.add(b, "toilet", bed.floor, size="half", prio=6, attach_to=bed.id)
                    added.append(f"en-suite toilet for {bed.id}")
        if p.get("walk_in_closet"):
            for m in [r for r in beds if r.type == "master_bed"]:
                self.add(b, "dress", m.floor, size="half", prio=7, attach_to=m.id)
                added.append(f"walk-in closet for {m.id}")
        if p.get("utility_room"):
            for k in [r for r in b.rooms if r.type == "kitchen"]:
                self.add(b, "utility", k.floor, size="half", prio=8, attach_to=k.id)
                added.append(f"utility / laundry next to {k.id}")
        if added:
            self.say(b, "Premium design: " + ", ".join(added) + ".")

    def _owner_unit(self, b, f, beds):
        self.add(b, "living", f, prio=1)
        self.add(b, "kitchen", f, prio=1)
        self.add(b, "dining", f, prio=4)
        for k in range(beds):
            bed = self.add(b, "master_bed" if k == 0 else "bed", f, prio=2)
            self.add(b, "toilet", f, size="half", prio=2, attach_to=bed.id)

    def add(self, b, t, f, size="full", prio=5, attach_to=None):
        k = self._n.get((t, f), 0) + 1
        self._n[(t, f)] = k
        rid = f"{t}{k}_F{f}" if t not in ("stair",) else f"stair_F{f}"
        r = Room(rid, t, f, size, prio, attach_to)
        b.rooms.append(r)
        return r

    def _fit(self, b):
        """Drop lowest-priority rooms until each floor fits its bays."""
        from ..footprint import cells as built_cells
        cap = 2 * (len(built_cells(b)) - len(b.light_wells))
        for f in range(b.n_floors):
            while True:
                rooms = b.rooms_on(f)
                need = sum(2 if r.size == "full" else 1 for r in rooms)
                if need <= cap:
                    break
                victim = max(rooms, key=lambda r: r.priority)
                b.rooms.remove(victim)
                for t in [r for r in b.rooms if r.attach_to == victim.id]:
                    b.rooms.remove(t)
                sev = "error" if victim.priority <= 2 else "warning"
                self.issue(b, sev, f"Not enough space on {b.floor_name(f)}: dropped {victim.id}.",
                           fix_hint="too_small" if sev == "error" else "")
