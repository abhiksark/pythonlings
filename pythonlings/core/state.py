# pythonlings/core/state.py
from __future__ import annotations

import json
import sys
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

from pythonlings.core.exercise import Exercise

FORMAT_VERSION = 2


@dataclass
class State:
    completed: set[str] = field(default_factory=set)
    seen_intro: bool = False
    last_topic: str | None = None
    last_exercise: str | None = None

    def mark_done(self, name: str) -> None:
        self.completed.add(name)

    def record_resume(self, topic: str, exercise: str | None) -> None:
        self.seen_intro = True
        self.last_topic = topic
        self.last_exercise = exercise


def _state_path(root: Path) -> Path:
    return root / ".pythonlings" / "state.json"


def _backup_path(path: Path) -> Path:
    return path.with_suffix(".json.bak")


def _parse_state(data: object) -> State:
    if not isinstance(data, dict):
        raise ValueError("state file must contain a JSON object")
    if data.get("format_version") != FORMAT_VERSION:
        raise ValueError(
            "unsupported state format_version: "
            f"{data.get('format_version')}"
        )
    return State(
        completed=set(data.get("completed", [])),
        seen_intro=bool(data.get("seen_intro", False)),
        last_topic=data.get("last_topic"),
        last_exercise=data.get("last_exercise"),
    )


def _read_state(path: Path) -> State:
    return _parse_state(json.loads(path.read_text(encoding="utf-8")))


def load(root: Path) -> State:
    path = _state_path(root)
    if not path.exists():
        return State()
    try:
        return _read_state(path)
    except (json.JSONDecodeError, ValueError, KeyError, TypeError) as e:
        backup = _backup_path(path)
        if backup.exists():
            try:
                state = _read_state(backup)
            except (json.JSONDecodeError, ValueError, KeyError, TypeError):
                pass
            else:
                print(
                    f"pythonlings: state file unreadable ({e}); "
                    f"recovered from backup {backup}",
                    file=sys.stderr,
                )
                return state
        path.rename(backup)
        print(
            f"pythonlings: state file unreadable ({e}); backed up to {backup} "
            f"and starting fresh",
            file=sys.stderr,
        )
        return State()


def save(root: Path, state: State) -> None:
    path = _state_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "format_version": FORMAT_VERSION,
        "completed": sorted(state.completed),
        "seen_intro": state.seen_intro,
        "last_topic": state.last_topic,
        "last_exercise": state.last_exercise,
    }
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    if path.exists():
        backup = _backup_path(path)
        backup_tmp = backup.with_suffix(".json.bak.tmp")
        backup_tmp.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        backup_tmp.replace(backup)
    tmp.replace(path)


def next_pending(exercises: list[Exercise], completed: set[str]) -> str | None:
    """First exercise name in `exercises` not in `completed`, or None."""
    for ex in exercises:
        if ex.name not in completed:
            return ex.name
    return None


def completed_count(exercise_names: Iterable[str], completed: set[str]) -> int:
    """How many of `exercise_names` are completed.

    Counts only names that exist in the curriculum, so stale `completed`
    entries (e.g. exercises renamed or removed) cannot inflate the total.
    """
    return sum(1 for name in exercise_names if name in completed)
