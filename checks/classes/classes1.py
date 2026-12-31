# checks/classes/classes1.py
assert isinstance(my_cat, Cat), "my_cat should be an instance of Cat"
assert type(my_cat) is Cat, (
    f"my_cat should have exact type Cat, got {type(my_cat).__name__}"
)
print("classes1 ✓")
