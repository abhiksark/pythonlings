# pythonlings/core/reset.py
from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

from pythonlings.core.exercise import Exercise


class ResetError(RuntimeError):
    """Reset failed (typically: no snapshot exists)."""


def original_path(root: Path, exercise: Exercise) -> Path:
    originals = root / ".pythonlings" / "originals"
    if exercise.rel_path is None:
        return originals / f"{exercise.name}.py"
    return originals / exercise.rel_path.relative_to("exercises")


def restore(root: Path, exercise: Exercise) -> None:
    """Overwrite the exercise file with its pristine original."""
    snap = original_path(root, exercise)
    try:
        contents = snap.read_bytes()
    except FileNotFoundError as exc:
        raise ResetError(
            f"no snapshot for {exercise.name!r}. "
            "Run 'pythonlings update' first."
        ) from exc
    except OSError as exc:
        raise ResetError(
            f"could not read the snapshot for {exercise.name!r}: {exc}"
        ) from exc
    try:
        contents.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ResetError(
            f"snapshot for {exercise.name!r} is not valid UTF-8. "
            "Check .pythonlings/originals before retrying."
        ) from exc

    try:
        # Stage the replacement next to the exercise so a failed copy leaves
        # the learner's file intact. Follow an in-workspace exercise symlink
        # as the previous copy did.
        destination = exercise.path.resolve()
        with tempfile.TemporaryDirectory(dir=destination.parent) as staging:
            replacement = Path(staging) / destination.name
            replacement.write_bytes(contents)
            shutil.copystat(snap, replacement)
            replacement.replace(destination)
    except (OSError, RuntimeError) as exc:
        raise ResetError(
            f"could not restore {exercise.name!r}. "
            f"Check that its file is writable: {exc}"
        ) from exc
