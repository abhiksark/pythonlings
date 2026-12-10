# checks/generators/generators9.py
assert list(Counter(4)) == [0, 1, 2, 3], "Counter(4) should yield 0, 1, 2, 3"
assert list(Counter(1)) == [0], "Counter(1) should yield only 0"
assert list(Counter(0)) == [], "Counter(0) should yield nothing"
# StopIteration must be raised at the right moment.
c = Counter(2)
assert next(c) == 0, "first next() should return 0"
assert next(c) == 1, "second next() should return 1"
try:
    next(c)
    raise AssertionError("expected StopIteration after stop elements")
except StopIteration:
    pass
print("generators9 ✓")
