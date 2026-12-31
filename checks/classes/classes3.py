# checks/classes/classes3.py
assert p.x == 3, "p.x should be 3"
assert p.y == 7, "p.y should be 7"
_got = Point(0, 0).y
assert _got == 0, f"Point(0, 0).y should be 0, got {_got!r}"
print("classes3 ✓")
