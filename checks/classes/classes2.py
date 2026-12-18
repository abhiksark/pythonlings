assert rex.name == "Rex", "the dog's name attribute should be 'Rex'"
assert Dog("Fido").name == "Fido", (
    f"Dog('Fido').name should be 'Fido', got {Dog('Fido').name!r}"
)
print("classes2 ✓")
