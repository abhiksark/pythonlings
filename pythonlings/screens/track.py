# pythonlings/screens/track.py
from __future__ import annotations

from rich.markup import escape
from textual import events
from textual.app import ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal
from textual.screen import Screen
from textual.timer import Timer
from textual.widgets import Footer, Header, TextArea

from pythonlings.core.exercise import Exercise, RunResult
from pythonlings.core.reset import ResetError, restore
from pythonlings.core.runner import run as run_exercise
from pythonlings.core.state import completed_count, next_pending
from pythonlings.core.state import save as save_state
from pythonlings.screens.reset import ResetConfirmScreen
from pythonlings.widgets.editor_pane import EditorPane
from pythonlings.widgets.exercise_tree import ExerciseTree
from pythonlings.widgets.output_panel import OutputPanel
from pythonlings.widgets.progress import ProgressBar

_DEBOUNCE_SECONDS = 0.6
_AUTO_ADVANCE_SECONDS = 5
_FULL_FOOTER_WIDTH = 70


class _TrackFooter(Footer):
    def __init__(self) -> None:
        super().__init__()
        self._prioritize_navigation = False

    def compose(self) -> ComposeResult:
        children = list(super().compose())
        if self._prioritize_navigation:
            priority = {"topics": 0, "docs": 1, "quit": 2}
            children.sort(
                key=lambda child: priority.get(getattr(child, "action", ""), 3)
            )
        yield from children

    def on_resize(self, event: events.Resize) -> None:
        show_command_palette = event.size.width >= _FULL_FOOTER_WIDTH
        prioritize_navigation = not show_command_palette
        if (
            self.show_command_palette != show_command_palette
            or self._prioritize_navigation != prioritize_navigation
        ):
            self.show_command_palette = show_command_palette
            self._prioritize_navigation = prioritize_navigation
            self.call_after_refresh(self.recompose)


def celebration_message(total: int) -> str:
    """Message shown when every exercise in the curriculum is complete."""
    return (
        f"🎉  You finished all {total} pythonlings exercises! 🎉\n\n"
        "That's the whole curriculum — nicely done.\n"
        f'Share it: "I just completed all {total} '
        'pythonlings Python exercises 🎉"\n'
        "If pythonlings helped, a ⭐ on GitHub "
        "or a contribution is hugely appreciated.\n\n"
        "Press Ctrl+Q to quit, or F4 to revisit topics."
    )


class TrackScreen(Screen[None]):
    """One topic's linear track: editor + output + auto-save loop."""

    BINDINGS = [
        Binding("f1", "toggle_hint", "Hint"),
        Binding("f2", "reset", "Reset"),
        Binding("f3", "toggle_list", "List"),
        Binding("f4", "topics", "Topics"),
        Binding("f5", "docs", "Docs"),
        Binding("escape", "quit", "Quit", priority=True),
        Binding("ctrl+q", "quit", "Quit", priority=True),
    ]

    def __init__(self, topic: str, start_exercise: str | None = None) -> None:
        super().__init__()
        self.topic = topic
        self._start_exercise = start_exercise
        self._save_timer: Timer | None = None
        self._advance_timer: Timer | None = None
        self._advance_remaining = 0
        self._advance_exercise: Exercise | None = None
        self._advance_text = ""
        self._persisted_text = ""
        self._run_id = 0
        self._failure_counts: dict[str, int] = {}
        self._confirming_reset = False
        self._deferred_result: tuple[Exercise, RunResult, str, int] | None = (
            None
        )
        self.current: str | None = None

    def compose(self) -> ComposeResult:
        yield Header()
        yield ProgressBar(id="progress")
        yield Horizontal(
            ExerciseTree(),
            EditorPane(id="editor"),
            OutputPanel(id="output"),
            id="main",
        )
        yield _TrackFooter()

    def on_mount(self) -> None:
        self.app.sub_title = f"topic: {self.topic}"
        self.current = self._initial_exercise()
        self._render_state()
        if self.current is None:
            self.query_one(OutputPanel).show_topic_complete(
                f"Topic '{self.topic}' complete."
            )
            return
        self._load_current()
        self._run_current()
        self.query_one(EditorPane).focus_editor()

    # --- helpers ---------------------------------------------------------

    def _exercises(self) -> list[Exercise]:
        return self.app.manifest.exercises_in(self.topic)

    def _initial_exercise(self) -> str | None:
        names = {ex.name for ex in self._exercises()}
        if (
            self._start_exercise in names
            and self._start_exercise not in self.app.state.completed
        ):
            return self._start_exercise
        return next_pending(self._exercises(), self.app.state.completed)

    def _render_state(self) -> None:
        exs = self._exercises()
        done = sum(1 for ex in exs if ex.name in self.app.state.completed)
        all_exercises = self.app.manifest.exercises
        overall_done = completed_count(
            (ex.name for ex in all_exercises), self.app.state.completed
        )
        self.query_one(ProgressBar).update_progress(
            done, len(exs), overall_done, len(all_exercises)
        )
        self.query_one(ExerciseTree).render_topic(
            self.topic, exs, self.app.state.completed, self.current
        )

    def _progress_counts(self) -> tuple[int, int]:
        exs = self._exercises()
        done = sum(1 for ex in exs if ex.name in self.app.state.completed)
        return done, len(exs)

    def _exercise(self, name: str) -> Exercise:
        for ex in self._exercises():
            if ex.name == name:
                return ex
        raise KeyError(name)

    def _load_current(self) -> None:
        """Load `self.current` into the editor, resetting per-exercise state."""
        if self.current is None:
            return
        if self._save_timer is not None:
            self._save_timer.stop()
            self._save_timer = None
        self._stop_advance_timer()
        self.query_one(OutputPanel).reset_hint()
        pane = self.query_one(EditorPane)
        pane.load_exercise(self._exercise(self.current))
        self._persisted_text = pane.text
        self._failure_counts[self.current] = 0
        self._record_resume(self.current)

    def _record_resume(self, exercise: str | None) -> None:
        self.app.state.record_resume(self.topic, exercise)
        save_state(self.app.root, self.app.state)

    # --- auto-save / run loop -------------------------------------------

    def on_text_area_changed(self, event: TextArea.Changed) -> None:
        """Restart the save/run debounce timer on each real editor edit."""
        if event.text_area is not self.query_one("#code", TextArea):
            return
        if self.query_one(EditorPane).text == self._persisted_text:
            return
        self._stop_advance_timer()
        if self._save_timer is not None:
            self._save_timer.stop()
        self._save_timer = self.set_timer(
            _DEBOUNCE_SECONDS,
            self._flush_and_run,
            pause=self._confirming_reset,
        )

    def _flush_and_run(self) -> None:
        self._save_timer = None
        if self.current is None:
            return
        ex = self._exercise(self.current)
        text = self.query_one(EditorPane).text
        ex.path.write_text(text, encoding="utf-8")
        self._persisted_text = text
        self._run_current()

    def _run_current(self) -> None:
        if self.current is None:
            return
        ex = self._exercise(self.current)
        checked_text = self.query_one(EditorPane).text
        self._run_id += 1
        run_id = self._run_id
        completed, total = self._progress_counts()
        self.query_one(OutputPanel).render_running(ex, completed, total)
        self.run_worker(
            lambda: self._run_blocking(ex, checked_text, run_id),
            exclusive=True,
            thread=True,
        )

    def _run_blocking(
        self, exercise: Exercise, checked_text: str, run_id: int
    ) -> None:
        result = run_exercise(exercise)
        self.app.call_from_thread(
            self._apply_result, exercise, result, checked_text, run_id
        )

    def _apply_result(
        self,
        exercise: Exercise,
        result: RunResult,
        checked_text: str,
        run_id: int,
    ) -> None:
        """Render a check result and advance once it's fully passed."""
        if not self.is_attached:
            return  # the track screen was popped while a run was in flight
        if (
            exercise.name != self.current
            or run_id != self._run_id
            or self.query_one(EditorPane).text != checked_text
        ):
            return
        if self._confirming_reset:
            self._deferred_result = (exercise, result, checked_text, run_id)
            return
        if result.exit_code != 0 or result.timed_out:
            self._failure_counts[exercise.name] = (
                self._failure_counts.get(exercise.name, 0) + 1
            )
        else:
            self._failure_counts[exercise.name] = 0
        checks_ok = result.exit_code == 0 and not result.timed_out
        auto_advance = (
            checks_ok and exercise.strip_marker(checked_text) != checked_text
        )
        completed, total = self._progress_counts()
        self.query_one(OutputPanel).render_result(
            exercise,
            result,
            failures=self._failure_counts.get(exercise.name, 0),
            completed=completed,
            total=total,
            auto_advance_seconds=_AUTO_ADVANCE_SECONDS
            if auto_advance
            else None,
        )
        if auto_advance:
            self._schedule_auto_advance(exercise, checked_text)
            return
        if not result.passed:
            return
        self.app.state.mark_done(exercise.name)
        save_state(self.app.root, self.app.state)
        self.current = next_pending(self._exercises(), self.app.state.completed)
        self._render_state()
        if self.current is None:
            self._record_resume(None)
            all_exercises = self.app.manifest.exercises
            if next_pending(all_exercises, self.app.state.completed) is None:
                self.query_one(OutputPanel).show_final(
                    celebration_message(len(all_exercises))
                )
            else:
                self.query_one(OutputPanel).show_topic_complete(
                    f"Topic '{self.topic}' complete — press F4 for topics."
                )
            return
        self._load_current()
        self._run_current()

    def _schedule_auto_advance(
        self, exercise: Exercise, checked_text: str
    ) -> None:
        """Start the countdown that strips the marker once checks pass."""
        self._stop_advance_timer()
        self._advance_exercise = exercise
        self._advance_text = checked_text
        self._advance_remaining = _AUTO_ADVANCE_SECONDS
        self._advance_timer = self.set_interval(1.0, self._tick_advance)

    def _stop_advance_timer(self) -> None:
        """Cancel any pending auto-advance countdown, e.g. on a resumed edit."""
        if self._advance_timer is not None:
            self._advance_timer.stop()
            self._advance_timer = None
        self._advance_exercise = None
        self._advance_text = ""

    def _tick_advance(self) -> None:
        """Decrement the countdown each second, firing the advance at zero."""
        if self._confirming_reset:
            return
        self._advance_remaining -= 1
        exercise, checked_text = self._advance_exercise, self._advance_text
        if self._advance_remaining <= 0:
            self._stop_advance_timer()
            if exercise is not None:
                self._auto_advance(exercise, checked_text)
            return
        if self.is_attached:
            self.query_one(OutputPanel).update_countdown(
                self._advance_remaining
            )

    def _auto_advance(self, exercise: Exercise, checked_text: str) -> None:
        """Strip the marker and rerun if the checked text is still current."""
        if not self.is_attached or exercise.name != self.current:
            return
        pane = self.query_one(EditorPane)
        if pane.text != checked_text:
            return  # the learner resumed editing; let the normal loop take over
        stripped = exercise.strip_marker(checked_text)
        if stripped == checked_text:
            return
        self._persisted_text = stripped
        pane.set_text(stripped)
        exercise.path.write_text(stripped, encoding="utf-8")
        self._run_current()

    # --- actions ---------------------------------------------------------

    def action_toggle_hint(self) -> None:
        if self.current is None:
            return
        self.query_one(OutputPanel).toggle_hint(
            self._exercise(self.current).hint
        )

    def action_reset(self) -> None:
        if self.current is None:
            return
        # Keep queued edits and checks from changing the exercise mid-prompt.
        self._confirming_reset = True
        if self._save_timer is not None:
            self._save_timer.pause()
        self.app.push_screen(
            ResetConfirmScreen(self.current), self._finish_reset
        )

    def _finish_reset(self, confirmed: bool | None) -> None:
        self._confirming_reset = False
        deferred, self._deferred_result = self._deferred_result, None
        if confirmed and self.current is not None:
            try:
                restore(self.app.root, self._exercise(self.current))
            except ResetError as exc:
                self.notify(
                    escape(str(exc)),
                    title="Reset failed",
                    severity="error",
                    timeout=8,
                )
            else:
                self._load_current()
                self._run_current()
                return
        if self._save_timer is not None:
            self._save_timer.resume()
        if deferred is not None:
            self._apply_result(*deferred)

    def action_toggle_list(self) -> None:
        tree = self.query_one(ExerciseTree)
        tree.display = not tree.display

    def action_docs(self) -> None:
        if self.current is None:
            return
        from pythonlings.screens.docs import DocsScreen

        self.app.push_screen(DocsScreen(self._exercise(self.current)))

    def action_topics(self) -> None:
        self._flush_pending()
        if self.current is not None:
            self._record_resume(self.current)
        self.app.pop_screen()

    def action_quit(self) -> None:
        self._flush_pending()
        if self.current is not None:
            self._record_resume(self.current)
        self.app.exit(0)

    def _flush_pending(self) -> None:
        """Write out an unsaved edit before leaving the screen."""
        self._stop_advance_timer()
        if self._save_timer is not None:
            self._save_timer.stop()
            self._save_timer = None
            if self.current is not None:
                text = self.query_one(EditorPane).text
                self._exercise(self.current).path.write_text(
                    text, encoding="utf-8"
                )
                self._persisted_text = text
