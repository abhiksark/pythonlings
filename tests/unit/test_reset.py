# tests/unit/test_reset.py
from __future__ import annotations

from pathlib import Path

import pytest

from pythonlings.core.exercise import Exercise
from pythonlings.core.reset import ResetError, original_path, restore


def _ex(
    root: Path,
    content: str,
    *,
    name: str = "ex1",
    rel_path: Path | None = Path("exercises/variables/ex1.py"),
) -> Exercise:
    path = root / rel_path if rel_path is not None else root / f"{name}.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return Exercise(
        name=name,
        path=path,
        check_path=root / "checks" / f"{name}.py",
        topic="variables",
        hint="",
        root=root,
        rel_path=rel_path,
    )


def test_original_path_mirrors_topic_structure(tmp_path: Path) -> None:
    ex = _ex(tmp_path, "x = 1\n")
    assert (
        original_path(tmp_path, ex)
        == tmp_path / ".pythonlings" / "originals" / "variables" / "ex1.py"
    )


def test_original_path_falls_back_to_exercise_name(tmp_path: Path) -> None:
    ex = _ex(tmp_path, "x = 1\n", name="topic_a_ex1", rel_path=None)
    assert (
        original_path(tmp_path, ex)
        == tmp_path / ".pythonlings" / "originals" / "topic_a_ex1.py"
    )


def test_restore_writes_pristine_original_back_to_exercise(
    tmp_path: Path,
) -> None:
    ex = _ex(tmp_path, "# learner edit\n")
    snap = original_path(tmp_path, ex)
    snap.parent.mkdir(parents=True, exist_ok=True)
    snap.write_text("# pristine\n", encoding="utf-8")

    restore(tmp_path, ex)

    assert ex.path.read_text(encoding="utf-8") == "# pristine\n"


def test_restore_raises_when_no_snapshot(tmp_path: Path) -> None:
    ex = _ex(tmp_path, "no snapshot taken\n")
    with pytest.raises(ResetError, match="snapshot"):
        restore(tmp_path, ex)


def test_restore_preserves_edits_if_replacement_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    ex = _ex(tmp_path, "learner edits\n")
    snap = original_path(tmp_path, ex)
    snap.parent.mkdir(parents=True, exist_ok=True)
    snap.write_text("pristine\n", encoding="utf-8")

    def deny_replace(self: Path, target: Path) -> None:
        raise PermissionError("exercise file is locked")

    monkeypatch.setattr(Path, "replace", deny_replace)
    with pytest.raises(ResetError, match="exercise file is locked"):
        restore(tmp_path, ex)

    assert ex.path.read_text(encoding="utf-8") == "learner edits\n"
    assert set(ex.path.parent.iterdir()) == {ex.path}
