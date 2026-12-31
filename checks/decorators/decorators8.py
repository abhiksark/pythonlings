# checks/decorators/decorators8.py
result = say("hi")
assert result == "hi", f"say('hi') should return 'hi', got {result!r}"

# The function should have been called 3 times
# (side-effect: last result returned)
_got = identity(99)
assert _got == 99, f"identity(99) should return 99, got {_got!r}"
_got = identity("abc")
assert _got == "abc", f"identity('abc') should return 'abc', got {_got!r}"

# Verify repeat with a counter to confirm n calls happen
call_log = []

@repeat(4)
def tracked(x):
    call_log.append(x)
    return x

tracked(1)
assert len(call_log) == 4, (
    f"repeat(4) should call the function 4 times, got {len(call_log)}"
)
print("decorators8 ✓")
