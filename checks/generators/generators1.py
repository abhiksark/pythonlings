# checks/generators/generators1.py
assert list(count_up_to(4)) == [1, 2, 3, 4], (
    "count_up_to(4) should yield [1, 2, 3, 4]"
)
assert list(count_up_to(1)) == [1], "count_up_to(1) should yield [1]"
assert list(count_up_to(0)) == [], (
    "count_up_to(0) should yield [] when upper bound is below 1"
)
print("generators1 ✓")
