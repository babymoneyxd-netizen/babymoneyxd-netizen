import unittest
from datetime import date
from funding_demo import DEMO_OPPORTUNITIES, DEMO_TODAY, Opportunity, next_action, prioritized


class FundingDemoTests(unittest.TestCase):
    def test_overdue_comes_first(self):
        first = prioritized(DEMO_OPPORTUNITIES, DEMO_TODAY)[0]
        self.assertLess(first.deadline, DEMO_TODAY)

    def test_missing_deadline_requires_review(self):
        item = Opportunity("Fictional", None, 1000, "Research")
        self.assertEqual(next_action(item, DEMO_TODAY)[1], "Review missing information")

    def test_deadline_today_is_urgent(self):
        item = Opportunity("Fictional", DEMO_TODAY, 1000, "Research")
        self.assertEqual(next_action(item, DEMO_TODAY)[0], 2)

    def test_submitted_is_not_flagged_as_overdue(self):
        item = Opportunity("Fictional", date(2026, 1, 1), 1000, "Submitted")
        self.assertEqual(next_action(item, DEMO_TODAY)[1], "Monitor decision")


if __name__ == "__main__":
    unittest.main()
