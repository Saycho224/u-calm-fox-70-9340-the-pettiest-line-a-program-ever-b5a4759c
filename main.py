#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (<=140 chars) to /output/entry.txt.
Standard library only. No network, no subprocess, no eval.
Deterministic: the same bytes on every run.
"""

import os

LINE = "My password manager filled my password into the username field, then asked if I wanted to save it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Verify the write: read back and check the gate (1-140 chars, not blank).
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert 1 <= len(written) <= 140, "entry.txt length out of gate"
    assert written.strip(), "entry.txt is blank"
    print(f"wrote {path}: {len(written)} chars")

if __name__ == "__main__":
    main()
