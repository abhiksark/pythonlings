# checks/dataclasses/dataclasses7.py
assert cfg.host == "localhost", (
    f"cfg.host should be 'localhost', got {cfg.host!r}"
)
assert cfg.port == 8080, f"cfg.port should be 8080, got {cfg.port!r}"
assert mutation_raised, (
    "assigning to a frozen dataclass field should raise FrozenInstanceError"
)
print("dataclasses7 ✓")
