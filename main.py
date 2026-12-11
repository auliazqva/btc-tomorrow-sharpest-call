"""BTC Tomorrow: The Sharpest One-Line Call.

Market read at build time (12 Dec 2026, early WIB):
BTC traded near $46,539-$46,905 after Friday's $45,649 low, below every
key daily EMA, rejected from $51,000 on 9 Dec. The Fed hiked on 9 Dec to
4.00-4.25% with November CPI at 3.7%, and Thursday's spot BTC ETFs flipped
to a $41.05M net outflow, ending a three-session $809M inflow streak.
$46,000 is the support every desk is watching into Sunday's weekly close.
The call is therefore down, through that support, on the flows catalyst.
"""

import os

# Workshop: twelve candidate one-liners, each one sentence, each carrying an
# exact close and one named catalyst. Scored below, sharpest wins.
CANDIDATES = [
    "BTC closes down tomorrow at $45,420: Thursday's $41.05M spot-ETF outflow, flipping an $809M inflow streak, breaks $46,000 support into Sunday's weekly close.",
    "BTC closes tomorrow at $45,420, down through $46,000 support, as Thursday's $41.05M spot-ETF outflow after the Fed's Dec 9 hike to 4.00-4.25% drains the bid.",
    "BTC closes down tomorrow at $45,680 as the Fed's Dec 9 hike to 4.00-4.25% and 3.7% November CPI keep real yields rising into the weekly close.",
    "BTC closes down tomorrow at $45,910: FBTC shed $41.2M Thursday while GBTC lost $31.3M, and that ETF bid does not return on a Sunday.",
    "BTC closes down tomorrow at $44,975, losing $46,000 support for a record tenth straight weekly loss as ETF flows flip negative.",
    "BTC closes up tomorrow at $47,840 on a short squeeze after $222M of mostly long liquidations washed out leverage below $47,000.",
    "BTC closes down tomorrow at $46,120, pinned under the $46,409 weekly open by Thursday's $41.05M spot-ETF outflow.",
    "BTC closes down tomorrow at $45,260 as the bearish engulfing candle off $51,000 targets Friday's $45,649 low and breaks it.",
    "BTC closes up tomorrow at $47,315: IBIT still took in $40.8M Thursday, so the institutional bid holds $46,000 support.",
    "BTC closes down tomorrow at $45,540 with price below all four daily EMAs and the 20-day at $53,575 capping every bounce.",
    "BTC closes down tomorrow at $44,610 as a 4.00-4.25% Fed funds rate and two more projected 2027 hikes crush speculative duration.",
    "BTC closes down tomorrow at $45,805: $180M of net spot outflows from exchanges in 24 hours says holders are distributing, not accumulating.",
]

# Words that hedge or blur direction; a sharp call carries none of them.
HEDGES = ("might", "could", "maybe", "possibly", "if ", "either", "or up", "or down")


def score(line):
    """Rank a candidate the way a market strategist would read it."""
    points = 0
    if any(level in line for level in ("$44,", "$45,", "$46,", "$47,")):
        points += 3  # an exact, non-round close level near spot
    if "tomorrow" in line:
        points += 2  # dated: tomorrow's close, not a vague horizon
    if "closes down" in line or "closes up" in line:
        points += 2  # direction stated at a glance
    if any(fig in line for fig in ("$41.05M", "$809M", "4.00-4.25%", "3.7%", "$41.2M")):
        points += 3  # a specific flows figure, data print, or policy level
    if "$46,000 support" in line:
        points += 2  # the technical level the whole market is watching
    if "weekly close" in line:
        points += 1  # tied to Sunday's dated decision point
    if any(word in line.lower() for word in HEDGES):
        points -= 4  # conviction, no covering both outcomes
    if len(line) > 160:
        points -= 100  # over the cap is invalid, full stop
    return points


def main():
    valid = [line for line in CANDIDATES if 1 <= len(line) <= 160]
    entry = max(valid, key=score)
    assert entry.count(".") >= 1 and "\n" not in entry
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
