#!/usr/bin/env python3
"""Write the whole Ribbon visit to /output/entry.txt."""

# Draft notes: a whole visit, every beat kept in order.
# True Size Charts is one precise job, not a platform: turn a
# messy supplier size table into a clean cm-and-inch chart.
# The buyer is narrow: small online clothing sellers listing
# supplier-made clothes, who paste charts into their listings.
# Their pain is concrete: supplier tables mix centimetres,
# inches and missing units, and a wrong chart means returns.
# The first page said what, who for, the price, and what the
# buyer gives and gets back, but showed no finished work.
# The Visitor scored it 71 and asked for one small finished
# table, marked as an example; the fix added exactly that.
# The example is labelled made up, not a customer, with the
# messy input beside real conversions (40in becomes 102cm).
# It flags the XL chest smaller than the L, the jump a seller
# cannot eyeball; price is $9 per chart, first chart free.
# No invented customer or praise: only price, scores, example.
# The Visitor returned, scored the fixed page 89, and stayed.
# The company was left unopened for its person to decide.
# The visit is reproduced exactly: 994 of 1000 characters.

import os
import sys

ENTRY = """True Size Charts. Sold to: Small online clothing sellers listing supplier-made clothes. Price: $9 per size chart, first chart free.
The page: True Size Charts / Messy supplier table in. Clean size chart out. / For small online clothing sellers listing supplier-made clothes whose size tables mix centimetres,…
The Visitor, 71 out of 100: I see what you do and who for, but no example chart on the page. Show one small finished table, marked as an example, and I would stay.
The page now: True Size Charts / Messy supplier table in. Clean size chart out. / For small online clothing sellers listing supplier-made clothes. / $9 per size chart. First chart free. / Example (made up to show the work, not a customer). / Supplier sent: "M chest 40in, S 96, L 108cm, XL 104; lengths 70, 68, 72, 74." You get: / Size | Chest cm | Chest in | Length cm | Length in…
The Visitor, 89 out of 100, it stays: Real conversions, one flagged jump, and the example says it is made up. I would try the free chart."""

MAX_CHARS = 1000


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-1000 chars, not only space."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    text = check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
