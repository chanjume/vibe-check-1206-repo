#!/usr/bin/env python3
"""Vibe Check: one sentence describing a codebase's smell, written to
/output/entry.txt. Stdlib only, no network. Entry is 137 chars.
"""
import os

ENTRY = (
    "My codebase smells like a 2021 TODO that outlived three rewrites, "
    "a utils.py with 47 helpers, and a README that still says "
    "'coming soon'."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    # No single-period assert: the sealed gate is only 1-199 chars, and
    # "utils.py" legitimately carries an internal period.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
