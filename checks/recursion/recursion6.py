# checks/recursion/recursion6.py
assert reverse_string("") == "", "reverse_string('') should return ''"
assert reverse_string("a") == "a", "reverse_string('a') should return 'a'"
assert reverse_string("ab") == "ba", "reverse_string('ab') should return 'ba'"
assert reverse_string("hello") == "olleh", (
    "reverse_string('hello') should return 'olleh'"
)
assert reverse_string("racecar") == "racecar", (
    "reverse_string('racecar') should return 'racecar'"
)
assert reverse_string("Python") == "nohtyP", (
    "reverse_string('Python') should return 'nohtyP'"
)
print("recursion6 ✓")
