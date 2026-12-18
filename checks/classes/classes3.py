assert p.x == 3, "p.x should be 3"
assert p.y == 7, "p.y should be 7"
assert Point(0, 0).y == 0, (
    f"Point(0, 0).y should be 0, got {Point(0, 0).y!r}"
)
print("classes3 ✓")
