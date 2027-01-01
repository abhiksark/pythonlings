# checks/generators/generators8.py
assert list(Countdown(3)) == [3, 2, 1], "Countdown(3) should yield [3, 2, 1]"
assert list(Countdown(1)) == [1], "Countdown(1) should yield [1]"
assert list(Countdown(5)) == [5, 4, 3, 2, 1], (
    "Countdown(5) should yield [5, 4, 3, 2, 1]"
)
# Should be re-iterable: a fresh iteration each time.
cd = Countdown(3)
assert list(cd) == [3, 2, 1], (
    "first iteration of Countdown(3) should yield [3, 2, 1]"
)
assert list(cd) == [3, 2, 1], (
    "Countdown(3) should be re-iterable and yield [3, 2, 1] on a second pass"
)
print("generators8 ✓")
