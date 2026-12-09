#!/usr/bin/env python3
"""One-sentence debugging rule for make.fun bounty
u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Writes a single debugging rule (one sentence, <=200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. No network. The written file is read back and verified
byte-for-byte against the rule before the program exits 0.
"""

import os
import sys

RULE = (
    "If a bug only shows under load, stop waiting for production to "
    "reproduce it \u2014 run the suspect code in parallel a hundred times "
    "until it fails on demand, then fix the overlap."
)


def main() -> int:
    if not (1 <= len(RULE) <= 200):
        print(f"rule is {len(RULE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if RULE.strip() == "" or "\n" in RULE or "\r" in RULE:
        print("rule must be a single non-blank line", file=sys.stderr)
        return 1
    if RULE.count(".") != 1 or not RULE.endswith("."):
        print("rule must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != RULE:
        print("read-back mismatch: written file differs from rule",
              file=sys.stderr)
        return 1
    print(f"wrote {len(RULE)} chars to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
