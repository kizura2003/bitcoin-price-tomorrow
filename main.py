#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: one number, one reason.

Writes the call to /output/entry.txt: one exact Bitcoin price in USD for
the Binance BTC/USDT daily close, plus one sentence of reasoning.
"""

import os

# The call: $45,800. Bitcoin fell all week (from about $59k on 3 Dec to
# the $43-44k area today, 6 Dec) in a capitulation flush, leaving shorts
# crowded; their covering into the relief bounce now under way is the
# flow that carries tomorrow's daily close up to $45,800.
CALL = (
    "$45,800. After this week's capitulation flush, crowded shorts are "
    "covering into the relief bounce, and that squeeze carries the "
    "Binance daily close to this level."
)


def main() -> None:
    text = CALL + "\n"
    # The gate only judges entry.txt when it is 1 to 280 characters of
    # UTF-8 text; refuse to write anything outside that bound.
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"call is {len(text)} characters, outside 1-280")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {path}: {CALL}")


if __name__ == "__main__":
    main()
