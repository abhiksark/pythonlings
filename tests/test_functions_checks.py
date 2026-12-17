import subprocess
import sys
from pathlib import Path


def test_functions5_check_passes_with_valid_solution(tmp_path):
    solution = tmp_path / "solution.py"
    solution.write_text(
        "def make_greeting(name, greeting='Hello'):\n"
        "    return f'{greeting}, {name}!'",
        encoding="utf-8",
    )

    check = Path(__file__).resolve().parent.parent / "checks" / "functions" / "functions5.py"
    code = solution.read_text(encoding="utf-8") + "\n" + check.read_text(encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0, result.stderr
    assert "functions5" in result.stdout


def test_functions5_check_reports_actionable_message_on_failure(tmp_path):
    solution = tmp_path / "solution.py"
    solution.write_text(
        "def make_greeting(name, greeting='Hello'):\n"
        "    return f'{greeting}, {name}'",
        encoding="utf-8",
    )

    check = Path(__file__).resolve().parent.parent / "checks" / "functions" / "functions5.py"
    code = solution.read_text(encoding="utf-8") + "\n" + check.read_text(encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
    )

    assert result.returncode != 0
    assert "make_greeting('Alice') should return 'Hello, Alice!'" in result.stderr
