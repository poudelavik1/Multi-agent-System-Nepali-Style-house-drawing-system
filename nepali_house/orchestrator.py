"""Orchestrator: runs the agents in order and loops on feedback until the design passes or can't improve.

Site -> Structure(grid) -> Daylight(pre) -> Program -> Layout(+Vastu) -> Vastu(door) -> Daylight(windows)
     -> Access(doors) -> CodeCheck -> Structure(check) -> Cost -> [feedback] -> Drafting + Elevation
"""
import copy
from pathlib import Path

import yaml

from .model import Brief, Building, Road, Neighbour
from .agents.site import SiteAgent
from .agents.structure import StructureAgent
from .agents.daylight import DaylightAgent
from .agents.program import ProgramAgent
from .agents.layout import LayoutAgent
from .agents.vastu import VastuAgent
from .agents.access import AccessAgent
from .agents.code_check import CodeCheckAgent
from .agents.cost import CostAgent
from .agents.drafting import DraftingAgent
from .agents.elevation import ElevationAgent

RULES = Path(__file__).parent / "rules"

CEILING_DOWN = {"wooden": "gypsum", "gypsum": "pvc", "pvc": "none"}
FINISH_DOWN = {"premium": "standard", "standard": "basic"}


FT = 0.3048


def load_brief(path):
    return brief_from_dict(yaml.safe_load(open(path, encoding="utf-8")))


def brief_from_dict(d):
    """Brief from a plain dict (house file or dashboard form). Lengths are in d['units'] (m or ft)."""
    import copy
    d = copy.deepcopy(d)
    # units: every length in the brief is in these units (m or ft); converted to metres here
    u = str(d.pop("units", "m")).lower()
    k = FT if u in ("ft", "feet", "foot") else 1.0
    if u not in ("m", "metre", "meter", "ft", "feet", "foot"):
        raise ValueError(f"units must be m or ft, not {u}")
    pts = d.get("plot_polygon") or d.pop("points", None)
    if pts:
        names = []
        conv = []
        for i, p_ in enumerate(pts):
            if isinstance(p_, dict):
                x = p_.get("x", p_.get("E", p_.get("e")))
                y = p_.get("y", p_.get("N", p_.get("n")))
                names.append(str(p_.get("name", f"P{i + 1}")))
            else:
                x, y = p_
                names.append(f"P{i + 1}")
            conv.append([float(x) * k, float(y) * k])
        d["plot_polygon"] = conv
        d["point_names"] = names
        for e in d.get("edges", []):
            for key in ("width", "row", "setback"):
                if key in e and e[key] is not None:
                    e[key] = float(e[key]) * k
    for key in ("plot_width", "plot_depth"):
        if key in d:
            d[key] = float(d[key]) * k
    for r in d.get("roads", []):
        r["width"] = float(r["width"]) * k
    d["units"] = "ft" if k != 1.0 else "m"
    d["roads"] = [Road(**r) for r in d.get("roads", [])]
    d["neighbours"] = [Neighbour(**n) for n in d.get("neighbours", [])]
    return Brief(**d)


class Orchestrator:
    def __init__(self, brief: Brief, max_rounds=12):
        self.brief = brief
        self.max_rounds = max_rounds
        self.history = []
        self.asked_finish, self.asked_ceiling = brief.finish, brief.ceiling

    def _new_building(self):
        # Agents rewrite the brief they get (polygon plots rotate north_deg and replace roads / plot size with
        # local-frame values; CostAgent lowers finish / ceiling). Each round works on its own copy, so those
        # changes are never applied twice. Only _react changes self.brief between rounds.
        b = Building(copy.deepcopy(self.brief))
        b.rules = yaml.safe_load(open(RULES / f"{self.brief.municipality}.yaml", encoding="utf-8"))
        b.vastu = yaml.safe_load(open(RULES / "vastu.yaml", encoding="utf-8"))
        b.costs = yaml.safe_load(open(RULES / "costs.yaml", encoding="utf-8"))
        return b

    def design_once(self, forced_full=(), seed=0):
        b = self._new_building()
        site, struct, day = SiteAgent(), StructureAgent(), DaylightAgent()
        site.run(b)
        if b.errors():
            return b
        struct.run(b)
        day.pre(b)
        ProgramAgent().run(b)
        for r in b.rooms:
            if r.id in forced_full:
                r.size = "full"
        if not LayoutAgent(day).run(b, seed=seed):
            return b
        VastuAgent().run(b)
        AccessAgent().run(b)
        day.post(b)
        CodeCheckAgent().run(b)
        struct.check(b)
        CostAgent().run(b)
        return b

    def run(self):
        forced_full = set()
        b = None
        seed, retries = 0, 0
        for k in range(1, self.max_rounds + 1):
            b = self.design_once(forced_full, seed=seed)
            b.log.insert(0, f"===== design round {k} =====")
            self.history.append(b.log[:])
            errs = b.errors()
            if not errs:
                b.log.append(f"[Orchestrator] Design accepted in round {k}.")
                return b
            hints = [e.fix_hint for e in errs]
            access_only = all(h.startswith(("access:", "needs_light:")) for h in hints)
            if access_only and retries < 3:
                # door / route problem after merging: try another equally good layout before cutting rooms
                retries += 1
                seed = 17 * retries + 1
                b.log.append(f"[Orchestrator] Door/route problem in this layout -> re-solving with another "
                             f"layout (seed {seed}) before changing the program.")
                self.history[-1] += [b.log[-1]]
                continue
            changed = self._react(b, errs, forced_full)
            self.history[-1] += [l for l in b.log if l.startswith("[Orchestrator]")]
            if not changed:
                b.log.append("[Orchestrator] Cannot fix remaining errors automatically - see report.")
                return b
        return b

    def _react(self, b, errs, forced_full):
        """Turn agent feedback into a change of the brief / program. Returns True if something changed."""
        br = self.brief
        say = lambda m: b.log.append(f"[Orchestrator] {m}")
        hints = [e.fix_hint for e in errs]
        for h in hints:
            if h.startswith("upsize:"):
                rid = h.split(":", 1)[1]
                if rid not in forced_full:
                    forced_full.add(rid)
                    say(f"{rid} too small as half bay -> make it a full bay.")
                    return True
        if ("infeasible" in hints or "too_small" in hints) and b.building_height() > 10.0 and br.floors > 1:
            br.floors -= 1
            say(f"Above 10 m the bylaws need bigger setbacks and the plot becomes too narrow -> "
                f"{br.floors} floors (stays under 10 m, keeps the smaller setback).")
            return True
        if any(h in ("infeasible",) or h.startswith(("no_place:", "access:", "needs_light:")) for h in hints):
            if br.vastu_mode == "strict":
                br.vastu_mode = "prefer"
                say("Hard rules clash with strict Vastu -> relaxing Vastu to 'prefer'.")
                return True
            if br.bedrooms > 1:
                br.bedrooms -= 1
                say(f"Not enough room for every space with access & daylight -> {br.bedrooms} bedrooms.")
                return True
        if "over_budget" in hints:
            if br.floors > 1:
                br.finish, br.ceiling = self.asked_finish, self.asked_ceiling
                br.floors -= 1
                say(f"Still over budget -> build {br.floors} floor(s) now (future floors can be added later; "
                    "design the columns/footings for the full height).")
                return True
        if "reduce_floors" in hints and br.floors > 1:
            br.floors -= 1
            say(f"FAR / light plane exceeded -> {br.floors} floors.")
            return True
        return False

    def draw(self, b, out_dir):
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        path = out / f"{b.brief.name.replace(' ', '_')}.dxf"
        dr = DraftingAgent()
        doc = dr.run(b, str(path))
        ElevationAgent().run(b, doc.modelspace(), origin_y=-30.0)
        doc.saveas(str(path))
        return path
