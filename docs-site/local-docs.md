# Local Docs

Pythonlings bundles short Python reference snippets so learners can stay in the
terminal while solving exercises.

## In The TUI

- Press `F5` to open the local docs window for the current exercise.
- Press `O` from the docs window to open the official Python docs page.
- Press `Esc` to close the docs window and return to the exercise.

## Source Material

Bundled snippets use the official [Python 3.9 documentation](https://docs.python.org/3.9/)
so examples work on the oldest supported Python version. Pressing `O` still
opens the exercise's configured link to the current documentation. Licensing
details live in `pythonlings/docs/NOTICE.md`.

## Refresh Snippets

Run this from the repository root:

```bash
python scripts/fetch_python_docs.py
```

If any configured section cannot be fetched or extracted, the command fails
and leaves the existing bundle unchanged. The generated files live under:

```text
pythonlings/docs/index.json
pythonlings/docs/NOTICE.md
pythonlings/docs/topics/
```

When adding or changing exercises, keep `info.toml` docs links aligned with the
local topic snippets.
