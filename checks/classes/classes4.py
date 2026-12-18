assert rect.area() == 20, f"area of 4x5 should be 20, got {rect.area()}"
assert Rectangle(3, 3).area() == 9, (
    f"area of 3x3 should be 9, got {Rectangle(3, 3).area()}"
)
assert Rectangle(1, 7).area() == 7, (
    f"area of 1x7 should be 7, got {Rectangle(1, 7).area()}"
)
print("classes4 ✓")
