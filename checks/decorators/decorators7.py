# checks/decorators/decorators7.py
assert add.call_count == 0, (
    f"call_count should start at 0 before any calls, got {add.call_count}"
)
add(1, 2)
assert add.call_count == 1, (
    f"call_count should be 1 after one call, got {add.call_count}"
)
add(3, 4)
add(5, 6)
assert add.call_count == 3, (
    f"call_count should be 3 after three calls, got {add.call_count}"
)
_got = add(10, 20)
assert _got == 30, f"add(10, 20) should still return 30, got {_got!r}"
print("decorators7 ✓")
