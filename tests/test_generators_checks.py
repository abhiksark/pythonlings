import ast
from pathlib import Path


CHECK_FILE = Path(__file__).resolve().parents[1] / "checks" / "generators" / "generators9.py"


def test_generators9_assertions_have_messages():
    source = CHECK_FILE.read_text(encoding="utf-8")
    tree = ast.parse(source)
    asserts = [node for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    assert asserts, "expected assertions in generators9 check"
    for node in asserts:
        assert node.msg is not None, (
            f"assertion on line {node.lineno} is missing an actionable message"
        )


def test_generators9_lines_within_limit():
    source = CHECK_FILE.read_text(encoding="utf-8")
    for lineno, line in enumerate(source.splitlines(), start=1):
        assert len(line) <= 80, f"line {lineno} exceeds 80 characters: {line!r}"
