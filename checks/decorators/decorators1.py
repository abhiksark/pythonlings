# checks/decorators/decorators1.py
assert call_it(say_hello) == "hello", (
    f"call_it(say_hello) should return 'hello', got {call_it(say_hello)!r}"
)
assert call_it(give_seven) == 7, (
    f"call_it(give_seven) should return 7, got {call_it(give_seven)!r}"
)
_got = call_it(lambda: 42)
assert _got == 42, f"call_it(lambda: 42) should return 42, got {_got!r}"
print("decorators1 ✓")
