"""BriefAgent (optional): turns a free-text / Nepali-English brief into a Brief using Claude.
Needs `pip install anthropic` and ANTHROPIC_API_KEY. The rest of the system is deterministic."""
import json
import os

from ..model import Brief, Road, Neighbour

SCHEMA = """Return ONLY JSON with keys:
name, owner, plot_width (m), plot_depth (m), plot_area_local (e.g. "0-5-0-0 ropani"), north_deg,
roads: [{side: bottom|top|left|right, width (m)}], neighbours: [{side, attached (bool), note}],
use_type: residential|mixed|rental_flats, floors (int), terrace_floor (bool), bedrooms (int),
wants_parking (bool), vastu_mode: strict|prefer|ignore, daylight: high|normal, kitchen_style: open|closed,
ceiling: none|pvc|gypsum|wooden, finish: basic|standard|premium, budget_npr (number, 1 crore = 10000000,
1 lakh = 100000).
Convert feet to metres (1 ft = 0.3048 m). If the plot faces a compass direction and north_deg is 0
(north up): east road = right, west = left, north = top, south = bottom.
Unknown values: use sensible Kathmandu defaults."""


class BriefAgent:
    model = "claude-sonnet-5-5"

    def run(self, text):
        import anthropic
        client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        msg = client.messages.create(model=self.model, max_tokens=1500,
                                     messages=[{"role": "user", "content": f"{SCHEMA}\n\nBrief:\n{text}"}])
        raw = msg.content[0].text.strip().removeprefix("```json").removesuffix("```")
        d = json.loads(raw)
        d["roads"] = [Road(**r) for r in d.get("roads", [])]
        d["neighbours"] = [Neighbour(**n) for n in d.get("neighbours", [])]
        return Brief(**{k: v for k, v in d.items() if k in Brief.__dataclass_fields__})
