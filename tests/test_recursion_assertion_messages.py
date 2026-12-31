# tests/test_recursion_assertion_messages.py
import ast
from pathlib import Path

CHECKS = Path(__file__).resolve().parent.parent / "checks" / "recursion"


def _asserts_without_message(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Assert) and node.msg is None
    ]


def test_recursion6_asserts_have_messages():
    missing = _asserts_without_message(CHECKS / "recursion6.py")
    assert not missing, (
        f"{len(missing)} assert(s) in recursion6.py lack messages"
    )


def test_recursion7_asserts_have_messages():
    missing = _asserts_without_message(CHECKS / "recursion7.py")
    assert not missing, (
        f"{len(missing)} assert(s) in recursion7.py lack messages"
    )
