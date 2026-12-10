# tests/integration/test_cli_solution.py
from __future__ import annotations

from pathlib import Path

import pytest

from pythonlings.cli import main


@pytest.mark.parametrize("command", ["solution", "sol"])
def test_solution_command_runs_workspace_solution(
    tmp_path: Path, command: str
) -> None:
    root = tmp_path / "workspace"
    (root / "solutions").mkdir(parents=True)
    (root / "checks").mkdir()
    (root / "exercises").mkdir()
    (root / "info.toml").write_text(
        "format_version = 1\n"
        "[[exercises]]\n"
        'name = "passing1"\n'
        'path = "exercises/passing1.py"\n'
        'hint = "set x"\n'
        'docs = "https://docs.python.org/3/"\n',
        encoding="utf-8",
    )
    (root / "exercises" / "passing1.py").write_text("x = 0\n", encoding="utf-8")
    (root / "solutions" / "passing1.py").write_text("x = 1\n", encoding="utf-8")
    (root / "checks" / "passing1.py").write_text(
        "assert x == 1\n", encoding="utf-8"
    )

    assert main(["--root", str(root), command, "passing1"]) == 0
