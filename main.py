#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Entry for the make.fun bounty
u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.

Writes one reusable cold email formula to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when the runner sets it, otherwise
/output. Deterministic, standard library only.

The formula is one complete, copy-paste ready kit inside the
1000-character cap: five distinct subject line variants (outcome,
idea, social proof, personal question, process), a two-sentence
personalized opener whose bracketed placeholders a rep can fill in
seconds, a single low-friction call to action (reply "yes" for a
one-page example, no call asked for), and a short follow-up for the
same thread three days later. Placeholders live only in the subject
lines and opener; the call to action and follow-up are clean,
ready to send as written for any product, with no invented numbers.
"""

import os

ENTRY = """SUBJECT LINES — pick one:
1. [Company]: [outcome] without [pain]
2. Quick idea for [Company]'s [team/process]
3. How [similar company] cut [pain]
4. [First name], [pain] still on your plate?
5. [Company]'s [process], minus the [pain]

OPENER:
Hi [First name] — saw [Company] is [trigger: hiring, launching, expanding], which usually makes [specific pain] worse. We help [type of team] get [measurable outcome] without [usual cost or hassle], using [product] instead of [current workaround].

CALL TO ACTION:
Worth a look? Reply "yes" and I'll send a one-page example built for a team like yours. No call, no deck — just read it when you have two minutes.

FOLLOW-UP (same thread, 3 days later):
Floating this back to the top of your inbox. Happy to send that one-page example if it would help; a quick "not now" is fine too, and I'll close the loop. If this sits with someone else, just point me their way. Either way, thanks for your time."""


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-1000 characters, so fail
    # loudly here rather than silently writing an invalid entry.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
