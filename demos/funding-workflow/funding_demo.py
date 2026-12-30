"""Illustrative funding pipeline using fictional records; not production code.

Run: python3 funding_demo.py
No external packages, credentials, or live data needed.
"""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Opportunity:
    name: str
    deadline: date | None
    amount: int | None
    stage: str


DEMO_TODAY = date(2027, 1, 4)
DEMO_OPPORTUNITIES = [
    Opportunity("Community Learning Fund (fictional)", date(2027, 1, 7), 25000, "Ready to apply"),
    Opportunity("Neighborhood Arts Fund (fictional)", date(2027, 1, 20), 10000, "Research"),
    Opportunity("Youth Access Fund (fictional)", None, 15000, "Research"),
    Opportunity("Local Service Award (fictional)", date(2026, 12, 31), None, "Research"),
    Opportunity("Digital Literacy Award (fictional)", date(2027, 2, 10), 20000, "Submitted"),
]


def next_action(item: Opportunity, today: date) -> tuple[int, str]:
    """Return priority and recommended action. Lower numbers rank first."""
    if item.stage == "Submitted":
        return (5, "Monitor decision")
    if item.deadline is not None and item.deadline < today:
        return (0, "Check whether late submission is permitted")
    if item.deadline is None or item.amount is None:
        return (1, "Review missing information")
    days = (item.deadline - today).days
    if days <= 7:
        return (2, "Prioritize deadline and prepare application")
    if days <= 30:
        return (3, "Prepare application materials")
    return (4, "Schedule follow-up")


def prioritized(items: list[Opportunity], today: date) -> list[Opportunity]:
    return sorted(items, key=lambda item: (
        next_action(item, today)[0],
        item.deadline or date.max,
        item.name,
    ))


def main() -> None:
    print("FICTIONAL FUNDING PIPELINE — illustrative only")
    print(f"Example date: {DEMO_TODAY.isoformat()}\n")
    for item in prioritized(DEMO_OPPORTUNITIES, DEMO_TODAY):
        amount = f"${item.amount:,}" if item.amount is not None else "Unknown"
        deadline = item.deadline.isoformat() if item.deadline else "Unknown"
        print(f"{item.name}\n  Deadline: {deadline} | Amount: {amount}\n  Next: {next_action(item, DEMO_TODAY)[1]}\n")


if __name__ == "__main__":
    main()
