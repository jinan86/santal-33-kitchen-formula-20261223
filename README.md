# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/jinan86/santal-33-kitchen-formula-20261223/rank.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/jinan86/santal-33-kitchen-formula-20261223/reward.svg)](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

Entry for the [make.fun competition](https://make.fun/c/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2): a small Python program that writes one DIY fragrance formula card (995 characters), inspired by Santal 33, to `/output/entry.txt`, honouring `MAKEFUN_OUTPUT_DIR` when set.

The formula weighs out a 10.00g concentrate across top (cardamom, bergamot, violet leaf), heart (methyl ionone gamma, orris butter, cypriol/papyrus) and base (sandalwood oil, Javanol, Sandalore, cedarwoods, ethylene brassylate, ambroxan, a leather trace) notes, then dilutes it with 40.00g perfumer's alcohol for 50.00g at 20%. Sandalwood materials total 4.60g of the concentrate, keeping the drydown creamy and sandalwood-led. Mixing, 3-4 week maceration and patch-test safety steps are on the card, and `validate()` checks the gram weights sum to the concentrate and the dilution is exactly 20%.

Run it with:

```sh
python3 main.py
```
