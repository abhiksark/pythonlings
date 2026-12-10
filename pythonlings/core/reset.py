# pythonlings/core/reset.py
from __future__ import annotations

import shutil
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
    if not snap.exists():
        raise ResetError(
            f"no snapshot for {exercise.name!r}. "
            "Run 'pythonlings update' first."
        )
    shutil.copy2(snap, exercise.path)
