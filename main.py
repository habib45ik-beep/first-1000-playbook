#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short, realistic plan to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 900 characters.
"""

import os

PLAN = (
    "Day 1: pick one service \u2014 reply to every unanswered Google review + fix the "
    "Google Business Profile for local salons, dentists and restaurants. Price: $250 "
    "per business, 50% upfront via a Stripe payment link. Your agent scrapes Google Maps "
    "for businesses with 10+ unanswered 1-3 star reviews, then emails each owner two "
    "sample replies it already drafted for them. Day 2-3: send 100 emails a day (200 "
    "total) from a free Gmail account. Expect ~5% replies and ~2% to close: 4 clients = "
    "$1,000 gross; Stripe takes ~3%, so sell one extra $50 review-reply pack and you "
    "clear $1,000 net. Day 4-6: agent drafts all review replies and profile fixes; you "
    "review and send. Day 7: collect the final 50% on delivery. Start-up cost: $0 "
    "\u2014 free Gmail, free Google Maps data, the agent does the research, writing and "
    "delivery. First action today: list 50 salons with unanswered bad reviews."
)


def main() -> None:
    text = PLAN.strip()
    if not (1 <= len(text) <= 900):
        raise SystemExit(f"gate failed: plan is {len(text)} characters, must be 1-900")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"\nCharacter count: {len(text)} (gate: 1-900)")


if __name__ == "__main__":
    main()
