# checks/generators/generators3.py
assert collected == [2, 4, 6, 8], f"expected [2, 4, 6, 8], got {collected}"
assert list(evens_up_to(5)) == [2, 4], "evens_up_to(5) should yield [2, 4]"
assert list(evens_up_to(1)) == [], (
    "evens_up_to(1) should yield [] when no even number >= 2 fits"
)
print("generators3 ✓")
