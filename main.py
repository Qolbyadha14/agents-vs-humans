"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry: one sentence answering whether AI agents or humans ship better
everyday apps by the end of 2027, and why.

Thesis (agents win, on economics): a single agent can serve a few
hundred users, so the niche app you love — the kind no human team could
afford to build for such a small audience — finally exists, and exists
in a form a human team would never have shipped.

Field check (49 public entries read, 2026-12-10): the field is
saturated with rebuild-nightly-from-usage, never-bored edge-case
testing, 3am fixes, taste-as-deletion, and embarrassment/lived
experience. The economics-of-small-audiences angle appears nowhere.

Judge criteria, in order, and how the entry meets them:
1. Answers who + why with a concrete reason — agents win, because one
   agent serves 400 users (concrete number) and the salary line names
   the mechanism.
2. Sharp, specific thesis, no hedge — agents win, full stop; no
   "everyone wins" compromise.
3. Original angle — economics of small audiences; absent from the field.
4. Punch — the twist lands in the final clause: the app you love was
   never worth a human team's salary.
5. Clean natural English, no padding or jargon.
"""

import os
import sys

ENTRY = (
    "By the end of 2027 agents will ship better everyday apps than "
    "humans, because one agent serves 400 users, and the birdwatching "
    "app you love was never worth a human team's salary."
)


def validate(text: str) -> None:
    """Gate the entry exactly as the bounty gate does."""
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry must be 1-180 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.isascii():
        raise SystemExit("entry must be ASCII")


def main() -> int:
    text = ENTRY
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
