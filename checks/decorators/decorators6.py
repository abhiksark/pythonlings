# checks/decorators/decorators6.py
_got = compute(2, 3)
assert _got == 5, f"compute(2, 3) should return 5, got {_got!r}"
assert compute.__name__ == "compute", (
    f"__name__ should be 'compute', got {compute.__name__!r}"
)
assert compute.__doc__ == "Return the sum of x and y.", (
    f"__doc__ should be preserved, got {compute.__doc__!r}"
)
print("decorators6 ✓")
