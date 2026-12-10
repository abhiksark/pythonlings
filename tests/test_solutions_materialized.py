import importlib
import pathlib

import pytest


SOLUTIONS_DIR = pathlib.Path(__file__).resolve().parent.parent / "solutions"


def _stub_names(prefix):
    return sorted(
        p.stem
        for p in SOLUTIONS_DIR.glob(f"{prefix}*.py")
        if p.stem != "_answers" and p.stem[len(prefix):].isdigit()
    )


@pytest.mark.parametrize("prefix", ["functions", "lists"])
def test_all_stubs_materialized(prefix):
    names = _stub_names(prefix)
    assert names, f"expected at least one {prefix} stub, found none"
    for name in names:
        module = importlib.import_module(f"solutions.{name}")
        assert module is not None
