"""CostAgent: planning estimate from built-up area, finish level, false ceiling and modular kitchen.
Compares with the budget and tells the orchestrator what to cut."""
from .base import Agent
from .code_check import CodeCheckAgent

SQM_TO_SQFT = 10.7639


class CostAgent(Agent):
    name = "CostAgent"

    FINISHES = ["basic", "standard", "premium"]
    CEILINGS = ["none", "pvc", "gypsum", "wooden"]

    def estimate(self, b, finish, ceiling):
        C, br = b.costs, b.brief
        built_sqft = CodeCheckAgent.built_up_area(b) * SQM_TO_SQFT
        base = built_sqft * C["finish_rate_per_sqft"][finish]
        ceil_sqft = wet_sqft = 0.0
        if ceiling != "none":
            for r in b.rooms:
                if not r.rect:
                    continue
                a = (r.rect[2] - r.rect[0]) * (r.rect[3] - r.rect[1]) * SQM_TO_SQFT
                if r.type in C["ceiling_rooms"]:
                    ceil_sqft += a
                elif r.type == "toilet":
                    wet_sqft += a
        ceil_cost = ceil_sqft * C["ceiling_rate_per_sqft"][ceiling] + \
            wet_sqft * C["ceiling_rate_per_sqft"][C["wet_room_ceiling"]]
        kitchens = len([r for r in b.rooms if r.type == "kitchen"])
        kitchen = kitchens * C["modular_kitchen_lump_sum"][finish if br.kitchen_style == "open" else "basic"]
        terrace = sum((r.rect[2] - r.rect[0]) * (r.rect[3] - r.rect[1]) for r in b.rooms
                      if r.type == "open_terrace") * SQM_TO_SQFT * C["terrace_open_rate_per_sqft"]
        wells = len(b.light_wells) * C["light_well_rate_lump_sum"]
        sub = base + ceil_cost + kitchen + terrace + wells
        cont = sub * C["contingency"]
        return {"built_up_sqft": built_sqft, "structure_finish": base, "false_ceiling": ceil_cost,
                "ceiling_sqft": ceil_sqft + wet_sqft, "modular_kitchen": kitchen, "open_terrace": terrace,
                "light_wells": wells, "contingency": cont, "total": sub + cont, "finish": finish,
                "ceiling": ceiling}

    def run(self, b):
        br = b.brief
        b.cost_options = [self.estimate(b, f, c) for f in self.FINISHES for c in self.CEILINGS]
        b.cost = self.estimate(b, br.finish, br.ceiling)
        self.say(b, f"Estimate: {b.cost['built_up_sqft']:,.0f} sq ft built-up, {br.finish} finish, {br.ceiling} "
                    f"ceiling -> NPR {b.cost['total'] / 1e5:,.1f} lakh (incl. contingency).")
        if not br.budget_npr:
            return
        if b.cost["total"] > br.budget_npr:
            # best option within budget: never upgrade beyond what was asked; finish matters more than ceiling
            fi, ci = self.FINISHES.index(br.finish), self.CEILINGS.index(br.ceiling)
            fits = [o for o in b.cost_options if o["total"] <= br.budget_npr
                    and self.FINISHES.index(o["finish"]) <= fi and self.CEILINGS.index(o["ceiling"]) <= ci]
            if fits:
                best = max(fits, key=lambda o: (self.FINISHES.index(o["finish"]), self.CEILINGS.index(o["ceiling"])))
                self.say(b, f"Over budget with {br.finish} + {br.ceiling} ceiling. Best fit: "
                            f"{best['finish']} finish + {best['ceiling']} ceiling = NPR {best['total'] / 1e5:,.1f} lakh.")
                br.finish, br.ceiling = best["finish"], best["ceiling"]
                b.cost = best
            else:
                self.issue(b, "error", f"Even basic finish without false ceiling (NPR "
                                       f"{min(o['total'] for o in b.cost_options) / 1e5:,.1f} lakh) is over the "
                                       f"budget of NPR {br.budget_npr / 1e5:,.1f} lakh.", "over_budget")
                return
        self.say(b, f"Within budget (NPR {br.budget_npr / 1e5:,.1f} lakh), margin NPR "
                    f"{(br.budget_npr - b.cost['total']) / 1e5:,.1f} lakh.")
