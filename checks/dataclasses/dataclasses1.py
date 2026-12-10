# checks/dataclasses/dataclasses1.py
assert origin.x == 0 and origin.y == 0, (
    f"expected origin at (0, 0), got ({origin.x!r}, {origin.y!r})"
)
_p = Point(2, 5)
assert _p.x == 2 and _p.y == 5, (
    f"expected Point(2, 5) to have x=2 and y=5, got x={_p.x!r} and y={_p.y!r}"
)
print("dataclasses1 ✓")
