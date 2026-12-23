"""Expand regular weekday lineups into one row per network and hour."""

import csv
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

FIRST = date(2022, 2, 1)
LAST = date(2025, 3, 15)
EASTERN = ZoneInfo("America/New_York")
NETWORKS = ("cnnw", "foxnewsw")
HOURS = range(15, 24)
ROOT = Path(__file__).resolve().parent


def weekdays(start, end):
    while start <= end:
        if start.weekday() < 5:
            yield start
        start += timedelta(days=1)


def calendar(rules):
    """Keep hours with no rule and reject conflicting assignments."""
    titles = {}
    for rule in rules:
        net, hour = rule["network"], int(rule["hour"])
        start = date.fromisoformat(rule["start"])
        end = date.fromisoformat(rule["end"])
        if net not in NETWORKS or hour not in HOURS or start > end:
            raise ValueError(f"Invalid period: {rule}")
        if not all(rule[k].strip() for k in ("expected", "basis", "source")):
            raise ValueError(f"Incomplete rule: {rule}")
        for day in weekdays(max(start, FIRST), min(end, LAST)):
            key = net, day, hour
            if key in titles:
                raise ValueError(f"Overlapping rules: {key}")
            titles[key] = rule

    for day in weekdays(FIRST, LAST):
        for net in NETWORKS:
            for hour in HOURS:
                local = datetime(
                    day.year, day.month, day.day, hour, tzinfo=EASTERN
                )
                rule = titles.get((net, day, hour), {})
                yield {
                    "network": net,
                    "utc": local.astimezone(timezone.utc).isoformat(),
                    "eastern": local.isoformat(),
                    "expected": rule.get("expected", ""),
                    "basis": rule.get("basis", "unknown"),
                    "source": rule.get("source", ""),
                }


if __name__ == "__main__":
    with (ROOT / "rules.csv").open(encoding="utf-8", newline="") as f:
        rows = list(calendar(csv.DictReader(f)))
    with (ROOT / "expected.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
