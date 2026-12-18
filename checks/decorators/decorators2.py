assert loud_greet() == "HELLO", (
    f"loud_greet() should return 'HELLO', got {loud_greet()!r}"
)
assert shout(lambda: "world")() == "WORLD", (
    "shout(lambda: 'world')() should return 'WORLD', "
    f"got {shout(lambda: 'world')()!r}"
)
print("decorators2 ✓")
