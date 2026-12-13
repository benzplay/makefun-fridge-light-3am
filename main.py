#!/usr/bin/env python3
"""The fridge light speaks at 3 a.m., written for make.fun.

It names the leftover (a sister's last cheesecake slice), the
excuse rehearsed in the moment (blame the cat), and turns on
the last clause: the light stays on, respect dims.
"""

import os
from pathlib import Path

LINE = "Yes, I saw you eat your sister's last slice of cheesecake at 3 a.m. and rehearse blaming the cat — the light stays on, but my respect just dimmed."
assert 1 <= len(LINE) <= 160, "line must be at most 160 characters"
assert "\n" not in LINE, "line must stay on one line"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
