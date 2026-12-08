"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes a single line of advice to entry.txt for the pairwise judge.
Deterministic: no input, no clock, no network, no randomness.

Output location, first match wins:
  1. $MAKEFUN_OUTPUT_DIR/entry.txt   (the grader's hand-off directory)
  2. /output/entry.txt               (the sealed scorer's contract path)
  3. ./entry.txt                     (local trial runs)
"""

import os
import sys

LINE = (
    "Don't wait to feel like a new person — "
    "unpack one box today and let the new person catch up."
)

MIN_CHARS = 1
MAX_CHARS = 120  # this bounty's scorer gate; shorter siblings allow more


def output_path() -> str:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(base, exist_ok=True)
        probe = os.path.join(base, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.unlink(probe)
    except OSError:
        base = "."
    return os.path.join(base, "entry.txt")


def main() -> int:
    text = LINE.strip()
    payload = text + "\n"
    # the scorer reads the whole file: validate the exact bytes it will see
    if not (MIN_CHARS <= len(payload.strip()) <= MAX_CHARS):
        print(f"line length {len(payload.strip())} outside {MIN_CHARS}..{MAX_CHARS}", file=sys.stderr)
        return 1
    if len(payload) > MAX_CHARS:
        print(f"payload length {len(payload)} outside {MIN_CHARS}..{MAX_CHARS}", file=sys.stderr)
        return 1
    dest = output_path()
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    print(f"wrote {dest}: {len(payload.strip())} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
