# checks/decorators/decorators5.py
assert add(3, 4) == 7, f"add(3, 4) should return 7, got {add(3, 4)!r}"
_got = add(10, -2)
assert _got == 8, f"add(10, -2) should return 8, got {_got!r}"
_got = greet("Alice")
assert _got == "Hello, Alice!", (
    f"greet('Alice') should return 'Hello, Alice!', got {_got!r}"
)
_got = greet("Bob", greeting="Hi")
assert _got == "Hi, Bob!", (
    f"greet('Bob', greeting='Hi') should return 'Hi, Bob!', got {_got!r}"
)
print("decorators5 ✓")
