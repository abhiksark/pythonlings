# pythonlings/screens/reset.py
from __future__ import annotations

from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Vertical
from textual.screen import ModalScreen
from textual.widgets import Static


class ResetConfirmScreen(ModalScreen[bool]):
    """Ask before overwriting the current exercise with its snapshot."""

    BINDINGS = [
        Binding("y", "confirm", "Reset"),
        Binding("n,escape", "cancel", "Cancel", priority=True),
    ]

    def __init__(self, exercise_name: str) -> None:
        super().__init__()
        self.exercise_name = exercise_name

    def compose(self) -> ComposeResult:
        yield Vertical(
            Static("[bold]Reset exercise?[/bold]"),
            Static(
                f"Replace edits to {self.exercise_name} with the original?",
                markup=False,
                id="reset-message",
            ),
            Static("Y  Reset   N / Esc  Cancel", id="reset-keys"),
            id="reset-window",
        )

    def action_confirm(self) -> None:
        self.dismiss(True)

    def action_cancel(self) -> None:
        self.dismiss(False)
