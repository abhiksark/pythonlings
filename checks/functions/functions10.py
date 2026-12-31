# checks/functions/functions10.py
assert callable(is_palindrome), "is_palindrome should be a function"
assert is_palindrome("racecar") is True, 'Expected True for "racecar"'
assert is_palindrome("Racecar") is True, (
    'Expected True for "Racecar". Ignore letter case.'
)
assert is_palindrome("hello") is False, 'Expected False for "hello"'
assert is_palindrome("level") is True, 'Expected True for "level"'
assert is_palindrome("madam") is True, 'Expected True for "madam"'
assert is_palindrome("noon") is True, (
    'Expected True for "noon". Palindromes can have an even number of letters.'
)
assert is_palindrome("python") is False, 'Expected False for "python"'
assert palindromes == ["racecar", "level", "madam", "noon"], (
    f"Expected ['racecar', 'level', 'madam', 'noon'], got {palindromes!r}"
)
print("functions10 ✓")
