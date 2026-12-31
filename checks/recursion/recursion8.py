# checks/recursion/recursion8.py
leaf = {"value": 7, "children": []}
single = {"value": 1, "children": []}
two_level = {
    "value": 1,
    "children": [
        {"value": 2, "children": []},
        {"value": 3, "children": []},
    ],
}
deep = {
    "value": 1,
    "children": [
        {"value": 2, "children": [{"value": 3, "children": []}]},
    ],
}

assert tree_depth(single) == 1, "a tree with only a root should have depth 1"
assert tree_depth(two_level) == 2, (
    "root plus one level of children should have depth 2"
)
assert tree_depth(deep) == 3, (
    "three nested levels should have depth 3 — recurse into children "
    "and add 1"
)

assert tree_search(leaf, 7) is True, (
    "tree_search should find 7 in the single-node tree"
)
assert tree_search(leaf, 99) is False, (
    "tree_search should return False when 99 is not in the tree"
)
assert tree_search(two_level, 3) is True, (
    "tree_search should find 3 among the root's children"
)
assert tree_search(deep, 3) is True, (
    "tree_search should recurse into children to find 3 at the deepest level"
)
assert tree_search(deep, 99) is False, (
    "tree_search should return False when 99 is nowhere in the deep tree"
)
print("recursion8 ✓")
