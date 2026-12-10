# checks/dataclasses/dataclasses3.py
assert gravity.value == 9.8, (
    f"gravity.value should be 9.8, got {gravity.value!r}"
)
assert gravity.unit == "m/s²", (
    f"gravity.unit should be 'm/s²', got {gravity.unit!r}"
)
assert named.unit == "km/h", f"named.unit should be 'km/h', got {named.unit!r}"
print("dataclasses3 ✓")
