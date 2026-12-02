# tests/unit/test_welcome.py
from __future__ import annotations

from pythonlings.screens.welcome import welcome_text


def test_welcome_text_explains_the_loop() -> None:
    text = welcome_text()

    assert "I AM NOT DONE" in text
    assert "as you type" in text.lower()
    assert "save" not in text.lower()
    assert "F1" in text
