# checks/recursion/recursion7.py
assert deep_sum([]) == 0, "deep_sum([]) should return 0"
assert deep_sum([1, 2, 3]) == 6, "deep_sum([1, 2, 3]) should return 6"
assert deep_sum([1, [2, 3]]) == 6, "deep_sum([1, [2, 3]]) should return 6"
assert deep_sum([1, [2, 3], [4, [5]]]) == 15, (
    "deep_sum([1, [2, 3], [4, [5]]]) should return 15"
)
assert deep_sum([[1, [2]], [3, [4, [5]]]]) == 15, (
    "deep_sum([[1, [2]], [3, [4, [5]]]]) should return 15"
)
assert deep_sum([10, [20, [30]]]) == 60, (
    "deep_sum([10, [20, [30]]]) should return 60"
)
print("recursion7 ✓")
