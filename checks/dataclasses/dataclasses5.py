# checks/dataclasses/dataclasses5.py
import dataclasses

assert v.x == 1.0 and v.y == 2.0 and v.z == 3.0, (
    f"expected v=(1.0, 2.0, 3.0), got ({v.x!r}, {v.y!r}, {v.z!r})"
)
fields = {f.name for f in dataclasses.fields(Vector3)}
assert fields == {"x", "y", "z"}, f"expected fields x,y,z — got {fields}"
# Verify the generated __init__ works for keyword arguments too.
v2 = Vector3(x=0.0, y=0.0, z=1.0)
assert v2.z == 1.0, f"expected v2.z to be 1.0, got {v2.z!r}"
print("dataclasses5 ✓")
