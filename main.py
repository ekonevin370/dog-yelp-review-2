#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry."""

import os
from pathlib import Path

ENTRY = "★★★☆☆ Toast eaten over the sink so I get no crumbs, vet trips sold as 'adventures,' kettle serenades at dawn — yet my pills come hidden in cheese and I get the warm laundry. Loyal customer."


def main() -> None:
    # Guard against stray line breaks or padding sneaking into the review:
    # judges count the line as written, so it must be exactly one clean line.
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
