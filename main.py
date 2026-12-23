"""Kitchen perfumery: an inspired-by Santal 33 formula card.

Writes one concise DIY fragrance formula (995 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when set. The recipe
is built around a 10.00g concentrate diluted to 20% in perfumer's
alcohol, with sandalwood materials making up 4.60g of the concentrate
so the drydown stays creamy and sandalwood-led.
"""

import os
from pathlib import Path

ENTRY = (
    "Inspired-by Santal 33 kitchen EDP: 10.00g concentrate + 40.00g "
    "perfumer's alcohol = 50.00g at 20%. 0.01g scale; tare between "
    "additions. TOP: cardamom oil 0.30g, bergamot FCF 0.20g, violet "
    "leaf abs. 10% in ethanol 0.20g. HEART: methyl ionone gamma 0.50g, "
    "orris butter 10% in DPG 0.60g, cypriol/papyrus 0.25g. BASE: "
    "sandalwood oil 2.60g, Javanol 1.10g, Sandalore 0.90g, Atlas "
    "cedarwood 1.20g, Virginia cedarwood 0.70g, ethylene brassylate "
    "0.65g, ambroxan 10% in DPG 0.50g, isobutyl quinoline 10% in DPG "
    "0.30g (leather). Total 10.00g; sandalwood materials (4.60g) keep "
    "drydown creamy/sandalwood-led, cedar dry, iris/violet powdery, "
    "cardamom bright, leather a trace. METHOD: base, heart, top into "
    "amber glass; swirl, add half the alcohol, cap 48h, then the rest. "
    "Macerate 3-4 weeks dark/cool; shake daily week one, then weekly. "
    "Chill, paper-filter, bottle, rest 3 days. SAFETY: patch-test inner "
    "elbow 24-48h; stop if redness/itching. Flammable: keep from "
    "flame/heat/children; avoid eyes/broken skin."
)

# Gram weights exactly as written in ENTRY, grouped by note level.
TOP_GRAMS = (0.30, 0.20, 0.20)
HEART_GRAMS = (0.50, 0.60, 0.25)
BASE_GRAMS = (2.60, 1.10, 0.90, 1.20, 0.70, 0.65, 0.50, 0.30)
SANDALWOOD_GRAMS = (2.60, 1.10, 0.90)  # sandalwood oil + Javanol + Sandalore
CONCENTRATE_GRAMS = 10.00
ALCOHOL_GRAMS = 40.00


def validate(text):
    """Check the formula card is complete, consistent and in range."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry cannot be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be between 1 and 1000 characters")
    if text != text.strip():
        raise ValueError("entry must not carry edge whitespace")
    if "  " in text or "\t" in text:
        raise ValueError("entry must use single spaces between words")
    if not text.endswith("broken skin."):
        raise ValueError("entry must close with the skin-safety note")
    for section in ("TOP:", "HEART:", "BASE:", "METHOD:", "SAFETY:"):
        if section not in text:
            raise ValueError(f"entry is missing the {section} section")
    for anchor in (
        "Santal 33",
        "10.00g concentrate",
        "40.00g perfumer's alcohol",
        "50.00g at 20%",
        "sandalwood oil 2.60g",
        "cardamom oil 0.30g",
        "Macerate 3-4 weeks",
        "patch-test inner elbow 24-48h",
        "Flammable",
    ):
        if anchor not in text:
            raise ValueError(f"entry is missing: {anchor}")
    notes_total = sum(TOP_GRAMS) + sum(HEART_GRAMS) + sum(BASE_GRAMS)
    if abs(notes_total - CONCENTRATE_GRAMS) > 1e-9:
        raise ValueError("note grams must sum to the 10.00g concentrate")
    if abs(sum(SANDALWOOD_GRAMS) - 4.60) > 1e-9:
        raise ValueError("sandalwood materials must total 4.60g")
    finished = CONCENTRATE_GRAMS + ALCOHOL_GRAMS
    if abs(finished - 50.00) > 1e-9:
        raise ValueError("finished batch must total 50.00g")
    if abs(CONCENTRATE_GRAMS / finished - 0.20) > 1e-9:
        raise ValueError("dilution must be 20% concentrate")
    # Sandalwood materials should lead the concentrate, near half of it,
    # without crowding out the cedar, iris and cardamom facets.
    sandalwood_share = sum(SANDALWOOD_GRAMS) / CONCENTRATE_GRAMS
    if not 0.40 <= sandalwood_share <= 0.50:
        raise ValueError("sandalwood share of concentrate must stay 40-50%")
    return text


def main():
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
