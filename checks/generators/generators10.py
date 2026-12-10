# checks/generators/generators10.py
_got = list(running_total([1, 2, 3, 4]))
assert _got == [1, 3, 6, 10], (
    f"running_total([1, 2, 3, 4]) should yield [1, 3, 6, 10], got {_got!r}"
)
_got = list(running_total([10, -3, 7]))
assert _got == [10, 7, 14], (
    f"running_total([10, -3, 7]) should yield [10, 7, 14], got {_got!r}"
)
_got = list(running_total([]))
assert _got == [], f"running_total([]) should yield [], got {_got!r}"
_got = list(running_total([5]))
assert _got == [5], f"running_total([5]) should yield [5], got {_got!r}"
# Works as a streaming pipeline over a generator input.
_got = list(running_total(x * x for x in range(1, 5)))
assert _got == [1, 5, 14, 30], (
    "running_total over squares 1..4 should yield [1, 5, 14, 30], "
    f"got {_got!r}"
)
print("generators10 ✓")
