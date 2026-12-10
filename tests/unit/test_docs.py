# tests/unit/test_docs.py
from pathlib import Path

from pythonlings.core.docs import load_snippet
from pythonlings.core.manifest import load
from pythonlings.screens.docs import DocsScreen


def test_load_snippet_returns_bundled_reference() -> None:
    snippet = load_snippet("variables")
    assert snippet is not None
    assert snippet.topic == "variables"
    assert snippet.title == "Variables"
    assert snippet.source_url.startswith("https://docs.python.org/3/")
    assert "Assigning names" in snippet.text


def test_load_snippet_returns_none_for_unknown_topic() -> None:
    assert load_snippet("missing") is None


def test_load_snippet_falls_back_to_official_docs_url() -> None:
    snippet = load_snippet(
        "custom_topic",
        "https://docs.python.org/3/tutorial/introduction.html",
    )
    assert snippet is not None
    assert snippet.topic == "variables"
    assert "Assigning names" in snippet.text


def test_real_curriculum_topics_have_bundled_references() -> None:
    repo = Path(__file__).parents[2]
    manifest = load(repo)
    missing = [
        topic for topic in manifest.topics() if load_snippet(topic) is None
    ]
    assert missing == []


def test_docs_screen_markdown_includes_configured_docs_for_all_exercises() -> (
    None
):
    repo = Path(__file__).parents[2]
    manifest = load(repo)

    missing = [
        ex.name
        for ex in manifest.exercises
        if ex.docs not in DocsScreen(ex)._reference_markdown()
    ]

    assert missing == []


def test_bundled_snippets_have_clean_markdown_and_no_sphinx_nav() -> None:
    repo = Path(__file__).parents[2]
    manifest = load(repo)

    for topic in manifest.topics():
        snippet = load_snippet(topic)
        assert snippet is not None
        lines = snippet.text.splitlines()
        fences = sum(1 for line in lines if line.strip().startswith("```"))
        assert fences % 2 == 0, f"{topic}: unbalanced code fences"
        assert "\nNavigation\n" not in snippet.text, (
            f"{topic}: contains Sphinx navigation chrome"
        )
        assert not any(line.strip() == "-" for line in lines), (
            f"{topic}: contains orphan list bullet"
        )
