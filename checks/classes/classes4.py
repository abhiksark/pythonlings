# checks/classes/classes4.py
assert rect.area() == 20, f"area of 4x5 should be 20, got {rect.area()}"
_got = Rectangle(3, 3).area()
assert _got == 9, f"area of 3x3 should be 9, got {_got}"
_got = Rectangle(1, 7).area()
assert _got == 7, f"area of 1x7 should be 7, got {_got}"
print("classes4 ✓")
