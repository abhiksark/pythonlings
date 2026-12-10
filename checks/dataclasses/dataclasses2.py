# checks/dataclasses/dataclasses2.py
assert orange.red == 255, f"expected red=255, got {orange.red!r}"
assert orange.green == 128, f"expected green=128, got {orange.green!r}"
assert orange.blue == 0, f"expected blue=0, got {orange.blue!r}"
assert description == "R=255 G=128 B=0", (
    f"description should be 'R=255 G=128 B=0', got {description!r}"
)
print("dataclasses2 ✓")
