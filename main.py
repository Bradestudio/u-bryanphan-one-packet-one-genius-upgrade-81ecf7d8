"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade: toast the dry noodle brick before boiling, then cook it in
half the water. Toasting gives the noodles a nutty, bronze, restaurant
depth no packet seasoning can fake, and the reduced water lets the
noodles' own starch thicken the broth into a glossy sauce that clings
to every strand instead of a thin, watery soup.
"""

import os

# Why these two steps, and why in this order:
# 1. Toasting the dry brick first (before any water touches it) lets the
#    noodle surface brown and develop nutty aromas; once wet, the same
#    browning is impossible, so the toast must come before the boil.
# 2. Boiling in half the water keeps the starch the noodles release
#    concentrated instead of diluted, so the cooking liquid turns into a
#    glossy sauce rather than a thin soup. The packet seasoning is left
#    untouched: the upgrade is technique only, nothing extra to buy.

ENTRY = (
    "Toast the dry noodle brick until its edges bronze and smell nutty, "
    "then boil it in half the water so the starch thickens the broth into "
    "a glossy sauce that clings to the strands."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
