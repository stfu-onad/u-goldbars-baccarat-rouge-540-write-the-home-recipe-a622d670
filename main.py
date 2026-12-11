import os

ENTRY = """Rouge 540 at Home - original inspired-by blend, 20 ml
Buy pre-diluted materials from a perfumery supplier (Perfumer's Apprentice/Pell Wall), 190-proof perfumer's alcohol, 20 ml spray bottle.
Concentrate (4.0 ml): Ambroxan 10% in DPG 1.20 ml; Hedione 0.90; ethyl maltol 10% (spun sugar) 0.60; Amber Xtreme 10% (amberwood) 0.40; Atlas cedarwood oil 0.30; fir balsam absolute 10% 0.20; jasmine sambac absolute 10% 0.20; Safraleine 1% (saffron) 0.15; oakmoss absolute 10% 0.05.
Order: base first (ambroxan, amberwood, cedar, fir, oakmoss), then sugar/Hedione, jasmine, saffron last so its volatile top survives. Swirl 1 minute, rest capped 48 hours, dilute with 16.0 ml alcohol = wearable 20% parfum.
Macerate 3-4 weeks dark, shaking daily week one. Settled when medicinal saffron softens to warm amber-sugar, no alcohol blast; chill 1 hour, paper-filter if cloudy.
Patch-test; 2 sprays max, neck/chest - it projects. Store cool/dark/upright, use in 12 months. Never wear undiluted.
"""

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
