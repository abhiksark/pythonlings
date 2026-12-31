# checks/decorators/decorators2.py
assert loud_greet() == "HELLO", (
    f"loud_greet() should return 'HELLO', got {loud_greet()!r}"
)
_got = shout(lambda: "world")()
assert _got == "WORLD", (
    f"shout(lambda: 'world')() should return 'WORLD', got {_got!r}"
)
print("decorators2 ✓")
