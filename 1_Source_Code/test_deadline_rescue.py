"""Test cases for calculate_priority (run: python test_deadline_rescue.py)."""
from datetime import date, timedelta
from deadline_rescue import calculate_priority

TODAY = date(2026, 11, 25)


def make(days, importance, completed=False):
    return {"name": "t", "deadline": TODAY + timedelta(days=days),
            "importance": importance, "completed": completed}


# (description, days, importance, completed, expected)
CASES = [
    ("Completed task", 2, 5, True, "Completed"),
    ("Overdue by 1 day", -1, 1, False, "High"),
    ("Due today, low importance", 0, 1, False, "High"),
    ("Due tomorrow, low importance", 1, 2, False, "High"),
    ("3 days, importance 5", 3, 5, False, "High"),
    ("3 days, importance 4", 3, 4, False, "High"),
    ("3 days, importance 3", 3, 3, False, "Medium"),
    ("2 days, importance 1", 2, 1, False, "Medium"),
    ("7 days, importance 5", 7, 5, False, "Medium"),
    ("7 days, importance 1", 7, 1, False, "Medium"),
    ("8 days, importance 5", 8, 5, False, "Low"),
    ("10 days, importance 2", 10, 2, False, "Low"),
]

passed = 0
for desc, days, imp, done, expected in CASES:
    result = calculate_priority(make(days, imp, done), TODAY)[0]
    ok = result == expected
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'} | {desc}: expected {expected}, got {result}")
print(f"\n{passed}/{len(CASES)} tests passed")
