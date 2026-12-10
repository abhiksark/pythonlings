# How It Works

![Pythonlings demo](https://raw.githubusercontent.com/abhiksark/pythonlings/main/docs/assets/demos/pythonlings-demo.gif)

Pythonlings follows a tight edit-check-advance loop. Here is what happens at each step.

---

## The Learner Loop

1. **Open the next pending exercise** — the TUI shows the first incomplete exercise in the curriculum.
2. **Edit the broken code** — fix the intentional mistake directly in the built-in editor. If you use an external editor, save the file and run `pythonlings run <name>` to check it manually.
3. **Checks rerun automatically** — roughly 0.6 s after you stop typing in the built-in editor, Pythonlings re-evaluates the exercise in a fresh subprocess. There is no filesystem watcher, so external saves do not trigger this automatic check.
4. **Clear the `# I AM NOT DONE` marker** — once checks pass in the built-in editor, a 5-second countdown automatically clears `# I AM NOT DONE` and advances (keep editing to cancel, or delete the marker yourself to advance right away).
5. **Advance** — once checks are green *and* the marker is gone, the exercise is marked complete and the TUI opens the next one.

---

## The `# I AM NOT DONE` Marker

Every exercise file includes the comment:

```python
# I AM NOT DONE
```

In the TUI, passing checks starts a 5-second countdown before stripping the marker so you have a moment to inspect your solution or keep experimenting. When running checks from the CLI (`pythonlings run <name>`), you must delete `# I AM NOT DONE` yourself before the exercise counts as complete.

---

## Worked Example

**Broken exercise** (`exercises/variables/variables1.py`):

```python
# Exercise: Variables 1
# ----------------------
# I AM NOT DONE
#
# Replace each ??? with a value of the right type:
#   a -> int 0,  b -> float 0.0,  c -> empty string

a = ???
b = ???
c = ???
```

The hidden check (`checks/variables/variables1.py`) asserts the expected types and values:

```python
assert isinstance(a, int), "a should be an integer"
assert isinstance(b, float), "b should be a float"
assert isinstance(c, str), "c should be a string"
assert a == 0, "a should be 0 — the default value from the exercise"
assert b == 0.0, "b should be 0.0 — a float, not an int"
assert c == "", "c should be an empty string"
print("variables1 ✓")
```

With the starter `???` placeholders, the exercise fails with a `SyntaxError`. Fix the values:

**Fixed exercise:**

```python
# Exercise: Variables 1
# ----------------------
#
# Replace each ??? with a value of the right type:
#   a -> int 0,  b -> float 0.0,  c -> empty string

a = 0
b = 0.0
c = ""
```

Once the check passes and `# I AM NOT DONE` is cleared (automatically after the TUI countdown or manually), Pythonlings marks `variables1` complete and opens the next exercise.

---

## How Checks Run

Pythonlings generates a tiny runner script that `exec()`s your exercise source, then the hidden check source, in a shared namespace inside a fresh subprocess (5 s timeout). Because the check runs in the same namespace as the exercise, it can inspect any variable you set — that is why checks are bare `assert` statements rather than a pytest file.

---

## Where Progress Is Stored

Progress lives in your learner workspace, not in the Pythonlings package:

```
<workspace>/.pythonlings/state.json
```

The file is written atomically (write to a temp file, then rename), and a `.bak` copy is kept so Pythonlings can recover if `state.json` is ever corrupted. By default, Pythonlings creates your workspace at `~/.pythonlings` on first run (override with `PYTHONLINGS_HOME` or `pythonlings init --path <dir>`).
