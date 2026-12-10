# tests/integration/test_cli_verify.py
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

FIXTURES = Path(__file__).parent.parent / "fixtures" / "tiny_curriculum"
PASSING_FIXTURES = (
    Path(__file__).parent.parent / "fixtures" / "passing_curriculum"
)


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "pythonlings", *args],
        capture_output=True,
        text=True,
    )


def _run_ascii(*args: str) -> subprocess.CompletedProcess[str]:
    env = {
        **os.environ,
        "PYTHONIOENCODING": "ascii",
        "PYTHONUTF8": "0",
        "PYTHONCOERCECLOCALE": "0",
        "LC_ALL": "C",
        "LANG": "C",
    }
    return subprocess.run(
        [sys.executable, "-m", "pythonlings", *args],
        capture_output=True,
        text=True,
        env=env,
    )


def test_verify_fails_on_first_failure() -> None:
    result = _run("--root", str(FIXTURES), "verify")
    assert result.returncode != 0
    assert "asserts" in (result.stdout + result.stderr)


def test_verify_ignores_marker(tmp_path: Path) -> None:
    info = tmp_path / "info.toml"
    info.write_text(
        "format_version = 1\n"
        '[[exercises]]\nname = "ok"\npath = "exercises/ok.py"\nhint = "h"\n',
        encoding="utf-8",
    )
    (tmp_path / "exercises").mkdir()
    (tmp_path / "exercises" / "ok.py").write_text(
        "# I AM NOT DONE\nx = 1\n", encoding="utf-8"
    )
    (tmp_path / "checks").mkdir()
    (tmp_path / "checks" / "ok.py").write_text(
        "assert x == 1\n", encoding="utf-8"
    )

    result = _run("--root", str(tmp_path), "verify")
    assert result.returncode == 0


def test_verify_reports_missing_manifest_with_exit_2(tmp_path: Path) -> None:
    result = _run("--root", str(tmp_path), "verify")
    assert result.returncode == 2
    assert "info.toml" in result.stderr
    assert "Traceback" not in result.stderr
    assert result.stderr.startswith("pythonlings:")


def test_verify_malformed_toml_exits_2_without_traceback(
    tmp_path: Path,
) -> None:
    (tmp_path / "info.toml").write_text(
        "format_version = [1\n", encoding="utf-8"
    )
    result = _run("--root", str(tmp_path), "verify")
    assert result.returncode == 2
    assert "info.toml" in result.stderr
    assert "Traceback" not in result.stderr
    assert result.stderr.startswith("pythonlings:")


def test_verify_completes_under_ascii_encoding() -> None:
    result = _run_ascii("--root", str(PASSING_FIXTURES), "verify")

    assert result.returncode == 0, result.stderr
    assert "Traceback" not in result.stderr
    assert "UnicodeEncodeError" not in result.stderr
    assert "+ passing1" in result.stdout


def test_verify_keeps_unicode_symbol_under_utf8() -> None:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pythonlings",
            "--root",
            str(PASSING_FIXTURES),
            "verify",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )

    assert result.returncode == 0, result.stderr
    assert "\u2713 passing1" in result.stdout
