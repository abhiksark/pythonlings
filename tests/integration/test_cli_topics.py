# tests/integration/test_cli_topics.py
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import pythonlings.app as app_module
from pythonlings.cli import main

FIXTURES = Path(__file__).parent.parent / "fixtures" / "tiny_curriculum"
MULTI_FIXTURES = Path(__file__).parent.parent / "fixtures" / "multi_topic"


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


def _fresh_copy(src: Path, dst: Path) -> Path:
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".pythonlings"))
    return dst


def test_list_shows_topics_with_progress(tmp_path: Path) -> None:
    work = _fresh_copy(FIXTURES, tmp_path / "work")
    result = _run("--root", str(work), "list")
    assert result.returncode == 0
    assert "exercises" in result.stdout
    assert "0/4" in result.stdout


def test_list_topic_shows_its_exercises(tmp_path: Path) -> None:
    work = _fresh_copy(FIXTURES, tmp_path / "work")
    result = _run("--root", str(work), "list", "exercises")
    assert result.returncode == 0
    for name in ("passing", "asserts", "syntax", "pending"):
        assert name in result.stdout


def test_list_unknown_topic_errors() -> None:
    result = _run("--root", str(FIXTURES), "list", "nope")
    assert result.returncode != 0
    assert "nope" in result.stderr


def test_verify_topic_runs_only_that_topic(tmp_path: Path) -> None:
    work = _fresh_copy(MULTI_FIXTURES, tmp_path / "work")
    (work / "exercises" / "beta" / "b1.py").write_text(
        "z = 3\n", encoding="utf-8"
    )

    beta_result = _run("--root", str(work), "verify", "beta")
    all_result = _run("--root", str(work), "verify")

    assert beta_result.returncode == 0, beta_result.stderr
    assert all_result.returncode == 1


def test_verify_unknown_topic_errors() -> None:
    result = _run("--root", str(FIXTURES), "verify", "nope")
    assert result.returncode == 2
    assert "nope" in result.stderr


def test_start_unknown_topic_errors() -> None:
    result = _run("--root", str(FIXTURES), "start", "nope")
    assert result.returncode == 2
    assert "nope" in result.stderr


def test_topics_subcommand_forces_picker(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    work = _fresh_copy(FIXTURES, tmp_path / "work")
    calls: dict[str, object] = {}

    def fake_run_tui(
        root: Path, start_topic: str | None, force_picker: bool = False
    ) -> int:
        calls["force_picker"] = force_picker
        return 0

    monkeypatch.setattr(app_module, "run_tui", fake_run_tui)

    assert main(["--root", str(work), "topics"]) == 0
    assert calls["force_picker"] is True


def test_list_completes_under_ascii_encoding(tmp_path: Path) -> None:
    work = _fresh_copy(FIXTURES, tmp_path / "work")
    result = _run_ascii("--root", str(work), "list")

    assert result.returncode == 0, result.stderr
    assert "Traceback" not in result.stderr
    assert "exercises" in result.stdout


def test_list_topic_completes_under_ascii_encoding(tmp_path: Path) -> None:
    work = _fresh_copy(FIXTURES, tmp_path / "work")
    result = _run_ascii("--root", str(work), "list", "exercises")

    assert result.returncode == 0, result.stderr
    assert "Traceback" not in result.stderr
    assert ">" in result.stdout
    assert "-" in result.stdout
