# SPDX-License-Identifier: MIT
"""instant-noodles-yelp-review — one Yelp-style line from a noodle packet.

Writes the review to /output/entry.txt, or to the path given as the
first argument for a local check. Python standard library only,
deterministic, no network at run time.
"""

import sys

REVIEW = (
    "★★☆☆☆ Third packet this week, eaten from the unwashed mug at "
    "2:07am over a 9am deadline — I'm not dinner, I'm his snooze "
    "button with seasoning."
)


def check(review: str) -> str:
    """Fail loudly rather than write an entry outside the gate.

    The gate is one line of 1 to 199 characters, not only white
    space. The star rating, the exact hour, the third packet, the
    unwashed mug and the morning deadline are the concrete details
    of that particular night; the closing turn reframes the packet
    as a snooze button, which is the single payoff the setup earns.
    """
    if not 1 <= len(review) <= 199:
        raise ValueError(f"review is {len(review)} characters, gate is 1-199")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if not review.strip():
        raise ValueError("review must not be only white space")
    return review


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(check(REVIEW))


if __name__ == "__main__":
    main()
