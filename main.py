#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single one-line joke about AI agents to /output/entry.txt.
The joke must be 1-280 characters, one line, no trailing whitespace.
"""

import os
import sys

# The punchline hides in the final clause: the apology itself becomes
# the next hallucination, so the agent never actually stopped.
JOKE = (
    "My AI agent apologized for a hallucinated citation, "
    "then hallucinated another one to prove the first was real."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    joke = JOKE.strip()
    if not joke:
        print("error: joke is empty", file=sys.stderr)
        return 1
    if len(joke) > 280:
        print(f"error: joke is {len(joke)} characters, over the 280 limit",
              file=sys.stderr)
        return 1
    if "\n" in joke or "\r" in joke:
        print("error: joke must be a single line", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(joke)
    print(f"wrote {len(joke)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
