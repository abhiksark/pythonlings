# tests/unit/test_docs.py
import json
from pathlib import Path
from urllib.parse import urldefrag

import pytest

from pythonlings.core.docs import load_snippet
from pythonlings.core.manifest import load
from pythonlings.screens.docs import DocsScreen
from scripts import fetch_python_docs as generator


def test_load_snippet_returns_bundled_reference() -> None:
    snippet = load_snippet("variables")
    assert snippet is not None
    assert snippet.topic == "variables"
    assert snippet.title == "Variables"
    assert snippet.source_url.startswith("https://docs.python.org/3.9/")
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
    assert [s.topic for s in generator.SOURCES] == list(manifest.topics())
    for source in generator.SOURCES:
        snippet = load_snippet(source.topic)
        assert snippet is not None
        assert snippet.source_url == source.url
        assert source.extra_url in snippet.text
        assert "[type_params]" not in snippet.text


def _reference_page(url: str) -> str:
    anchor = urldefrag(url).fragment
    return f'<section id="{anchor}"><p>Reference for {url}</p></section>'


def test_reference_keeps_adjacent_signature_parts_together() -> None:
    section = (
        "<section><code>list.</code><code>append</code>(x)"
        "<p><code>one</code> and <code>two</code></p></section>"
    )
    text = generator.extract(section, generator.BASE_URL)
    assert text == "`list.append`(x)\n\n`one` and `two`"


def test_reference_limit_keeps_decorators_with_their_function(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(generator, "MAX_LINES", 4)
    section = (
        "<section><p>Example</p><pre>@decorate\n"
        "def example():\n    pass</pre><p>Next paragraph</p></section>"
    )
    text = generator.extract(section, generator.BASE_URL)
    assert text.endswith("@decorate\ndef example():\n    pass\n```")


def test_reference_generation_is_reproducible(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(generator, "fetch", _reference_page)
    snapshots = []
    for output in (tmp_path / "first", tmp_path / "second"):
        generator.write_outputs(generator.SOURCES, output)
        snapshots.append(
            {
                path.relative_to(output): path.read_bytes()
                for path in output.rglob("*")
                if path.is_file()
            }
        )

    assert snapshots[0] == snapshots[1]
    index = json.loads(snapshots[0][Path("index.json")])
    assert index["generated_from"] == "https://docs.python.org/3.9/"
    assert len(index["topics"]) == len(generator.SOURCES)


def test_missing_extra_section_preserves_existing_bundle(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    first, second = generator.SOURCES[:2]
    existing = tmp_path / "topics" / f"{first.topic}.md"
    existing.parent.mkdir()
    existing.write_text("previous", encoding="utf-8")

    def fetch(url: str) -> str:
        if url == second.extra_url:
            raise OSError("missing reference")
        return _reference_page(url)

    monkeypatch.setattr(generator, "fetch", fetch)
    with pytest.raises(OSError, match="missing reference"):
        generator.write_outputs((first, second), tmp_path)
    assert existing.read_text(encoding="utf-8") == "previous"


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
