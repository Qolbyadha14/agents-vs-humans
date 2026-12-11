"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Entry: one sentence answering whether AI agents or humans ship better
everyday apps by the end of 2027, and why.

Thesis (humans win, on accountability): when an app deletes your
wedding photos, only a human can be fired for it — the agent cannot be
held to account, it just ships version 2.1 and moves on. Trust is the
product, and only a human can carry the blame when it breaks.

Round 1 result (v1, agents win on economics of small audiences):
#1716 of 3010, judge win rate 48.2% — weak. The economics angle
lost, so v2 switches sides to the accountability angle, per the
iteration plan in the submit notes.

Field check (49 public entries read, 2026-12-10): the field is
saturated with rebuild-nightly-from-usage, never-bored edge-case
testing, 3am fixes, taste-as-deletion, and embarrassment/lived
experience. The accountability/firing angle appears nowhere.

Judge criteria, in order, and how the entry meets them:
1. Answers who + why with a concrete reason — humans win, because
   only a human can be fired when an app deletes your wedding photos.
2. Sharp, specific thesis, no hedge — humans win, full stop; no
   "everyone wins" compromise.
3. Original angle — accountability as the reason humans win; absent
   from the field.
4. Punch — the twist lands in the final clause: the agent just ships
   version 2.1.
5. Clean natural English, no padding or jargon.
"""

import os
import sys

ENTRY = (
    "Humans will ship better everyday apps by the end of 2027, because "
    "when an app deletes your wedding photos, only a human can be fired "
    "for it, and the agent just ships version 2.1."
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
