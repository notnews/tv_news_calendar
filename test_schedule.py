import csv
import unittest

from schedule import ROOT, calendar


class CalendarTests(unittest.TestCase):
    def test_grid_without_rules(self):
        rows = list(calendar([]))
        self.assertEqual(len(rows), 814 * 9 * 2)
        self.assertEqual(
            len({(r["network"], r["utc"]) for r in rows}), len(rows)
        )
        self.assertTrue(all(r["basis"] == "unknown" for r in rows))

    def test_lineup(self):
        with (ROOT / "rules.csv").open(encoding="utf-8") as f:
            rules = list(csv.DictReader(f))
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            list(calendar(rules + rules[:1]))
        cnn = {
            r["eastern"][:13]: r
            for r in calendar(rules)
            if r["network"] == "cnnw"
        }
        self.assertEqual(cnn["2022-02-01T21"]["expected"], "")
        self.assertEqual(
            cnn["2022-03-11T20"]["utc"], "2022-03-12T01:00:00+00:00"
        )
        self.assertEqual(
            cnn["2022-03-14T20"]["utc"], "2022-03-15T00:00:00+00:00"
        )
        self.assertEqual(
            cnn["2022-11-11T17"]["expected"],
            "The Situation Room With Wolf Blitzer",
        )
        self.assertEqual(
            cnn["2022-11-14T17"]["expected"], "The Lead With Jake Tapper"
        )
