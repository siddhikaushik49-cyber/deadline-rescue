Deadline Rescue - Rule-Based Academic Task Prioritization System
Course: Computational Thinking and Programming (2026CSAE100)

Files
  deadline_rescue.py       Main program (menu-driven, terminal)
  test_deadline_rescue.py  12 test cases for the priority rules
  tasks.csv                Sample data (the program reads and writes this file)

How to run (Python 3 only; uses csv, datetime and os from the standard library)
  python deadline_rescue.py            (use python3 on Mac/Linux)
  python test_deadline_rescue.py       (should print 12/12 tests passed)

Both files must be in the same folder. Delete tasks.csv to start with an empty task list.
Dates are entered as YYYY-MM-DD, e.g. 2026-12-05.

Priority rules (first match wins)
  Completed task                         -> Completed
  days left < 0                          -> High (overdue)
  days left <= 1                         -> High (due today or tomorrow)
  days left <= 3 and importance 4 or 5   -> High (important, due within 3 days)
  days left <= 7                         -> Medium
  otherwise                              -> Low
