# checks/classes/classes2.py
assert rex.name == "Rex", "the dog's name attribute should be 'Rex'"
_got = Dog("Fido").name
assert _got == "Fido", f"Dog('Fido').name should be 'Fido', got {_got!r}"
print("classes2 ✓")
