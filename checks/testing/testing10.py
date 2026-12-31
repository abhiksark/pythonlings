# checks/testing/testing10.py
test_sum_list()

import inspect

src = inspect.getsource(test_sum_list)
assert src.count("assert") >= 5, (
    "test_sum_list should contain at least 5 assertions"
)
# spot-check the empty-list edge case
assert sum_list([]) == 0, (
    "sum_list([]) should be 0 — the empty list is the edge case"
)
assert sum_list([-1, -2]) == -3, (
    "sum_list([-1, -2]) should be -3 — make sure negatives are added, "
    "not ignored"
)
print("testing10 ✓")
