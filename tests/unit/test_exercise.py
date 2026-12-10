# tests/unit/test_exercise.py
from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest

from pythonlings.core.exercise import Exercise


def _ex(path: Path) -> Exercise:
    return Exercise(
        name="ex",
        path=path,
        check_path=path.parent / "check.py",
        topic="t",
        hint="",
    )


def test_is_pending_true_when_marker_present(tmp_path: Path) -> None:
    file = tmp_path / "ex.py"
    file.write_text("# I AM NOT DONE\nprint('hi')\n", encoding="utf-8")
    assert _ex(file).is_pending() is True


def test_is_pending_false_when_marker_removed(tmp_path: Path) -> None:
    file = tmp_path / "ex.py"
    file.write_text("print('done')\n", encoding="utf-8")
    assert _ex(file).is_pending() is False


def test_is_pending_marker_inside_string_still_counts(tmp_path: Path) -> None:
    file = tmp_path / "ex.py"
    file.write_text('s = "# I AM NOT DONE"\n', encoding="utf-8")
    assert _ex(file).is_pending() is True


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("# I AM NOT DONE\nx = 1\n", "x = 1\n"),
        ('s = "# I AM NOT DONE"\n', 's = "# I AM NOT DONE"\n'),
        ("x = 1\n", "x = 1\n"),
        ('s = """\n# I AM NOT DONE\n"""\n', 's = """\n# I AM NOT DONE\n"""\n'),
        (
            '# I AM NOT DONE\ns = """\n# I AM NOT DONE\n"""\n',
            's = """\n# I AM NOT DONE\n"""\n',
        ),
        ("# I AM NOT DONE\r\nx = 1\r\n", "x = 1\r\n"),
        ('# I AM NOT DONE\ns = """\n', '# I AM NOT DONE\ns = """\n'),
        ("x = 1  # I AM NOT DONE\n", "x = 1  # I AM NOT DONE\n"),
        ("  # I AM NOT DONE\nx = 1\n", "x = 1\n"),
    ],
)
def test_strip_marker_preserves_program_text(text: str, expected: str) -> None:
    assert _ex(Path("ex.py")).strip_marker(text) == expected


def test_strip_marker_preserves_unicode_line_separators() -> None:
    literal = 's = """one\u2028two\u2028three\n# I AM NOT DONE\n"""\n'
    text = literal + "# I AM NOT DONE\nx = 1\n"

    assert _ex(Path("ex.py")).strip_marker(text) == literal + "x = 1\n"


def test_exercise_is_frozen() -> None:
    ex = _ex(Path("/tmp/a.py"))
    with pytest.raises(dataclasses.FrozenInstanceError):
        ex.name = "b"  # type: ignore[misc]
