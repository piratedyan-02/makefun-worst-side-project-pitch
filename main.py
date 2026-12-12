#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Pitch Your Worst Side Project" ($2.50, https://make.fun/bounty/u-bryanphan-pitch-your-worst-side-project-50de6e41), by @piratedyan-02.
Gate: at most 160 characters, one family-friendly sentence. 126 characters, absurd machinery pitched like a real launch post.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'Introducing FridgeCoin: a blockchain that logs every fridge opening and judges your midnight snack with a smart-contract sigh.'

def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
