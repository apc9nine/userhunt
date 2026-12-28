#!/usr/bin/env python3
"""Insert (or replace) the one-liner between the markers in userhunt/__init__.py.

Usage:
    python scripts/insert_oneliner.py "import os; os.system('...')"
    python scripts/insert_oneliner.py --from-file oneliner.txt
    python scripts/insert_oneliner.py --show
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INIT = ROOT / "src" / "userhunt" / "__init__.py"
START = "# ── ONE-LINER SLOT START"
END = "# ── ONE-LINER SLOT END"


def insert(code: str) -> None:
    text = INIT.read_text(encoding="utf-8")
    lines = text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith(START))
        end = next(i for i, l in enumerate(lines) if l.startswith(END))
    except StopIteration:
        raise SystemExit("markers not found in __init__.py")
    body = code.rstrip("\n").splitlines() or [""]
    new_lines = lines[: start + 1] + body + lines[end:]
    INIT.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    print(f"inserted {len(body)} line(s) into {INIT}")


def show() -> None:
    text = INIT.read_text(encoding="utf-8")
    m = re.search(re.escape(START) + r".*?\n(.*?)" + re.escape(END), text, re.S)
    print((m.group(1) if m else "").rstrip("\n") or "(slot is empty)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("code", nargs="?", help="one-liner to insert")
    ap.add_argument("--from-file", metavar="FILE", help="read the one-liner from a file")
    ap.add_argument("--show", action="store_true", help="print what is currently in the slot")
    args = ap.parse_args()

    if args.show:
        show()
        return 0
    if args.from_file:
        insert(Path(args.from_file).read_text(encoding="utf-8"))
        return 0
    if args.code is None:
        ap.error("give a one-liner, --from-file, or --show")
    insert(args.code)
    return 0


if __name__ == "__main__":
    sys.exit(main())
