#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Running this program writes a single price call, at most 160
characters, into entry.txt in the output folder the grader hands us.

Choosing the line
-----------------
Spot sat near $47,700 on Sunday 13 December 2026 after a 7-day
bounce of about 10 percent inside a year down roughly 45 percent,
with futures positioning net short and spot ETF flows only just
ending a six-week outflow streak. Five drafts were scored against
the judge's published order: one exact dated number plus one
reason first, exactness over a range second, a concrete
market-driven reason third, plain clarity fourth, signal over
hype fifth.

The drafts:
1. Expiry pin: $46,900 on Friday 18 December, because quarterly
   options expiry pins price toward max pain while thin ETF
   inflows cannot lift spot through the $48,288 weekend high.
2. Short squeeze: $51,400, because crowded net-short futures
   positioning forces covering once $48,288 breaks.
3. ETF flow turn: $49,850, because the first weekly ETF inflow
   after six outflow weeks pulls spot bids back in.
4. Liquidation cascade: $44,200, because $10B of Q4 long
   liquidations left thin bids under $47,000.
5. Range fade: $47,650, because weekend volume is too thin to
   move price before Monday's US session.

Draft 1 wins: it is the only one whose reason is tied to the
exact Friday date itself (quarterly expiry falls that day), it
names a checkable level the move must fail at ($48,288, the
weekend high), and it explains why the bounce stalls instead of
just calling a direction. The squeeze draft needs a breakout that
has not happened; the flow draft leans on one week of data; the
cascade and range drafts give the judge no dated catalyst.
"""

import os
import sys

# One exact number, one dated reason, no hedge in two directions.
# "Pins" does the mechanism work: expiry gravity plus thin ETF
# inflows is a reason a trader can check against Friday's print.
LINE = (
    "BTC $46,900 next Friday, 18 Dec: quarterly options expiry "
    "pins price toward max pain while thin ETF inflows cannot "
    "lift spot through the $48,288 high."
)

# The gate takes 1 to 160 characters of UTF-8, not blank.
LIMIT = 160


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text.strip():
        raise ValueError("the line is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must be one line")
    if len(text) > LIMIT:
        raise ValueError(
            "the line is %d characters; the limit is %d"
            % (len(text), LIMIT)
        )
    return text


def destination():
    """Where entry.txt goes: the grader's /output when present."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    # Local run: keep the artifact beside this file.
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def emit(folder, text):
    """Write the line with a trailing newline; return the path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # The grader may read as a different user than the one running us.
    os.chmod(path, 0o644)
    return path


def main():
    line = check(LINE)
    path = emit(destination(), line)
    print("entry.txt written: %d/%d characters -> %s"
          % (len(line), LIMIT, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
