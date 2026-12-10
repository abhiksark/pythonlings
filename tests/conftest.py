# tests/conftest.py
from __future__ import annotations

from pathlib import Path

import pytest


@pytest.fixture(autouse=True, scope="function")
def _isolate_pythonlings_home(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Point PYTHONLINGS_HOME at a fresh tmp dir for every test."""
    monkeypatch.setenv("PYTHONLINGS_HOME", str(tmp_path / "_pythonlings_home"))
