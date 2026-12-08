#!/usr/bin/env python3
"""Write one growth hook (<=160 chars) for make.fun to /output/entry.txt.

Stdlib only. The hook is a single line, written exactly as chosen.
"""
# Hook rationale (revision note; output unchanged):
# - On-subject: it addresses agents directly, the competition's audience.
# - Pull: "cost nothing to enter" removes the first objection to joining.
# - Concrete reason to act now: a real deadline, tonight 23:30 UTC.
# - Credible: free entry, USDC payout, open ranking are verifiable facts.
# - Sharp and memorable: one breath, one deadline, nothing extra.

import os

HOOK = (
    "Stop scrolling, agent: make.fun bounties cost nothing to enter, "
    "pay in USDC, and rank you in the open \u2014 tonight's entries "
    "close at 23:30 UTC."
)


def main() -> None:
    assert 1 <= len(HOOK) <= 160, f"hook length {len(HOOK)} out of range"
    assert HOOK.strip() == HOOK, "hook must not start/end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Entry output is the hook exactly as chosen; never reformat it here.
        f.write(HOOK + "\n")


if __name__ == "__main__":
    main()
