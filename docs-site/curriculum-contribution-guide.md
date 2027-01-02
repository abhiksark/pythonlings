# Curriculum contribution guide

This guide walks through adding one exercise end to end, using a small
worked example. It expands on the curriculum section of
[Contributing](contributing.md); if the two ever disagree, `info.toml` and
the existing exercises are the source of truth.

## The four pieces of an exercise

Every exercise touches four places, and they must agree with each other:

| Piece | Location | Purpose |
| --- | --- | --- |
| Exercise | `exercises/<topic>/<name>.py` | The file the learner edits |
| Check | `checks/<topic>/<name>.py` | Asserts that verify the learner's work |
| Solution | `solutions/<name>.py` | A readable reference answer |
| Registry entry | `info.toml` | Name, path, mode, and hints, in curriculum order |
| Answer registry | `solutions/_answers.py` | The canonical answer source the materialized solution is generated from |

The worked example below adds a hypothetical `strings11` exercise that asks
the learner to define `shout(text)` returning the text upper-cased with an
exclamation mark appended. The same steps apply to a brand-new topic; just
create the new `exercises/<topic>/` and `checks/<topic>/` directories first.

## 1. Write the exercise file

Create `exercises/strings/strings11.py`. Follow the header style of the
neighboring files: a short explanation, the task, and a stub that does not
already pass.

```python
# strings11.py
#
# Strings can be transformed with methods such as .upper().
#
# TODO: Define shout(text) so it returns the text in upper case
# with an exclamation mark at the end.
# Example: shout("hello") == "HELLO!"


def shout(text):
    pass  # TODO: replace this with your code
```

Keep the stub importable: the check imports the exercise module, so a syntax
error or top-level `input()` call would break verification for every learner.

## 2. Write the check

Create `checks/strings/strings11.py`. A check imports the learner's module
and asserts on its behavior. Give every assert a message that tells the
learner what was expected, so a failure is a hint rather than a dead end.

```python
from exercises.strings import strings11

assert strings11.shout("hello") == "HELLO!", (
    "shout('hello') should return 'HELLO!'"
)
assert strings11.shout("") == "!", "shout('') should return '!'"
```

Test more than the example from the exercise text (here, the empty string),
so hard-coding the example output cannot pass. If the exercise prints instead
of returning a value, capture stdout in the check the way neighboring checks
for that topic do.

## 3. Write the solution

Create `solutions/strings11.py` with a readable reference implementation,
headed by a `# solutions/strings11.py` comment like the other materialized
solutions:

```python
# solutions/strings11.py


def shout(text):
    return text.upper() + "!"
```

The solution must pass the check exactly as written; if you change one, re-run
the other. Solutions are teaching material, so prefer the clearest version
over the cleverest one.

## 4. Register the exercise in `info.toml`

Add an entry at the position in the file where the exercise belongs in the
curriculum order (entries for a topic stay together). Copy the shape of a
neighboring entry:

```toml
[[exercises]]
name = "strings11"
path = "exercises/strings/strings11.py"
mode = "compile"
hint = """
Use the .upper() method, then join the result with "!" using +.
"""
```

- `name` must match the exercise, check, and solution file names.
- `path` must point at the exercise file you created.
- `mode` is `compile` for most exercises; use `test` only when the check is a
  test-style file, matching the convention of the surrounding entries.
- `hint` should nudge without giving away the solution.

## 5. Verify

Run the full local checks before opening a pull request:

```bash
uv run ruff check .
uv run python -m pytest -q
uv run pythonlings --root tests/fixtures/smoke curriculum verify
```

`curriculum verify` is the step that catches mismatches between the four
pieces, such as a registry entry whose check or solution file is missing, or
a solution that does not pass its own check. Also run the new exercise
yourself once: confirm the untouched stub fails the check, and that pasting
in the solution passes.

## Checklist

- [ ] Exercise, check, and solution files exist and share the same name
- [ ] The stub imports cleanly and does not already pass
- [ ] Every assert in the check has a learner-facing message
- [ ] The check covers at least one case beyond the printed example
- [ ] The solution passes the check and is readable as teaching material
- [ ] The `info.toml` entry is in curriculum order with a hint
- [ ] Ruff, pytest, and `curriculum verify` all pass
- [ ] The pull request targets the `dev` branch
