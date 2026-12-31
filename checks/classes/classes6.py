# checks/classes/classes6.py
assert slow.brand == "Tesla", (
    f"slow.brand should be 'Tesla', got {slow.brand!r}"
)
assert slow.speed == 0, f"default speed should be 0, got {slow.speed}"
assert fast.speed == 200, (
    f"fast.speed should be 200, got {fast.speed}"
)
print("classes6 ✓")
