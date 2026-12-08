"""Nepali land units and feet-inch formatting."""
import re

SQFT_TO_M2 = 0.09290304

# Hill system (Kathmandu valley): 1 ropani = 16 aana, 1 aana = 4 paisa, 1 paisa = 4 daam
AANA_SQFT = 342.25
# Terai system: 1 bigha = 20 kattha, 1 kattha = 20 dhur
DHUR_SQFT = 182.25


def ropani_to_m2(ropani=0, aana=0, paisa=0, daam=0):
    aana_total = ropani * 16 + aana + paisa / 4 + daam / 16
    return aana_total * AANA_SQFT * SQFT_TO_M2


def bigha_to_m2(bigha=0, kattha=0, dhur=0):
    dhur_total = bigha * 400 + kattha * 20 + dhur
    return dhur_total * DHUR_SQFT * SQFT_TO_M2


def parse_local_area(text):
    """'0-5-0-0 ropani' (R-A-P-D) or '0-1-5 bigha' (B-K-D) -> m2. Returns None if empty."""
    if not text:
        return None
    m = re.match(r"\s*([\d.\-]+)\s*(ropani|bigha)", text.lower())
    if not m:
        raise ValueError(f"Cannot parse land area '{text}'. Use e.g. '0-5-0-0 ropani' or '0-1-5 bigha'.")
    parts = [float(p) for p in m.group(1).split("-")]
    if m.group(2) == "ropani":
        parts += [0] * (4 - len(parts))
        return ropani_to_m2(*parts[:4])
    parts += [0] * (3 - len(parts))
    return bigha_to_m2(*parts[:3])


def m2_to_aana(m2):
    return m2 / SQFT_TO_M2 / AANA_SQFT


def ft_in(m):
    """3.6576 -> 12'-0\""""
    total_in = round(m / 0.0254)
    ft, inch = divmod(total_in, 12)
    return f"{ft}'-{inch}\""
