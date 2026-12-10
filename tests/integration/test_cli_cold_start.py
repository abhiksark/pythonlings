# tests/integration/test_cli_cold_start.py
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent.parent / "fixtures" / "passing_curriculum"


@pytest.mark.parametrize(
    "args",
    [
        ("hint", "passing1"),
        ("list",),
        ("verify",),
        ("run", "passing1"),
        ("reset", "passing1", "--yes"),
    ],
)
def test_one_shot_command_does_not_import_textual(
    tmp_path: Path, args: tuple[str, ...]
) -> None:
    root = tmp_path / "workspace"
    shutil.copytree(
        FIXTURES, root, ignore=shutil.ignore_patterns(".pythonlings")
    )
    shutil.copytree(root / "exercises", root / ".pythonlings" / "originals")

    proc = subprocess.run(
        [
            sys.executable,
            "-X",
            "importtime",
            "-m",
            "pythonlings",
            "--root",
            str(root),
            *args,
        ],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    imported_modules = {
        line.rsplit("|", 1)[-1].strip()
        for line in proc.stderr.splitlines()
        if line.startswith("import time:")
    }
    assert "pythonlings.cli" in imported_modules, proc.stderr
    assert not any(
        module == "textual" or module.startswith("textual.")
        for module in imported_modules
    ), proc.stderr
