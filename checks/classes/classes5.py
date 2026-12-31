# checks/classes/classes5.py
assert c.count == 3, f"count should be 3 after three increments, got {c.count}"
d = Counter()
d.increment()
assert d.count == 1, (
    f"a fresh Counter should have count 1 after one increment, got {d.count}"
)
print("classes5 ✓")
