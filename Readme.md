<p align="center">
  <img src="https://raw.githubusercontent.com/abhiksark/pythonlings/v0.5.0a1/docs/assets/branding/pythonlings-banner.gif" alt="Pythonlings: a broken Python exercise is filled in, its I AM NOT DONE marker is removed, and its checks pass." width="100%">
</p>

<p align="center">
  <a href="https://pypi.org/project/pythonlings/"><img src="https://img.shields.io/pypi/v/pythonlings" alt="PyPI package version"></a>
  <a href="https://pypi.org/project/pythonlings/"><img src="https://img.shields.io/pypi/pyversions/pythonlings" alt="Supported Python versions"></a>
  <a href="https://github.com/abhiksark/pythonlings/actions/workflows/ci.yml"><img src="https://github.com/abhiksark/pythonlings/actions/workflows/ci.yml/badge.svg" alt="Continuous integration status"></a>
  <a href="https://pypi.org/project/pythonlings/"><img src="https://img.shields.io/pypi/dm/pythonlings" alt="Monthly PyPI downloads"></a>
  <a href="https://github.com/abhiksark/pythonlings/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow" alt="MIT license"></a>
</p>

Documentation: [pythonlings.abhik.ai](https://pythonlings.abhik.ai/)

**Learn Python by fixing tiny broken programs.**

Pythonlings helps you learn Python by fixing small broken programs and watching
checks rerun as you type. It is built for beginner Python practice and
self-paced tutorial workflows: 292 exercises, hidden `assert`-based checks, a
live Textual editor, progressive hints, and bundled Python documentation
snippets so learners can work without leaving the terminal.

**Try it in 10 seconds** — zero install, needs [Python 3.9+](https://www.python.org/downloads/)
and [uv](https://docs.astral.sh/uv/):

```bash
uvx pythonlings
```

How it works: **edit** the broken exercise in the built-in editor → checks
rerun as you type and advance you to the next one. That's the whole loop.

Status: alpha. Published on PyPI as `pythonlings`.

![Coding screen](https://raw.githubusercontent.com/abhiksark/pythonlings/v0.5.0a1/docs/assets/screenshots/coding-screen.png)

## Highlights

- 292 Python exercises across 31 topics, from variables through async.
- Rustlings-inspired learn-by-doing flow for Python coding practice.
- Live in-terminal editor with automatic checks after edits.
- Topic picker with progress, resume state, reset, hints, and one-shot CLI runs.
- `F5` opens a local Python reference window; `O` opens the official docs page.
- Bundled docs are generated from the official Python documentation for offline use.

## Who It Is For

- Python beginners who want short, focused practice instead of passive reading.
- Rustlings users who want the same fix-and-verify loop for Python.
- Learners who prefer working in a terminal with local docs close to the code.
- Contributors interested in building curriculum, checks, and terminal UX.

## What Happens When You Run It

1. `pythonlings` with no workspace creates a self-contained one at
   `~/.pythonlings` (override with `PYTHONLINGS_HOME` or `pythonlings init
   --path <dir>`) and opens the first pending exercise in the terminal UI.
2. You edit the broken code in the built-in editor and checks rerun
   automatically after you pause typing.
3. Once checks pass, a five-second countdown clears `# I AM NOT DONE` and
   advances to the next exercise (keep editing to cancel, or delete the marker
   yourself to advance immediately).
4. `F4` opens the topic picker, `F5` opens local docs, and `Esc` quits main
   screens.

## Install

Pythonlings is on PyPI as **`pythonlings`** (it installs the `pythonlings`
command). You need [Python 3.9+](https://www.python.org/downloads/).

Recommended — install it isolated, like any CLI app:

```bash
pipx install pythonlings
# or
uv tool install pythonlings
```

Or run it with no install at all:

```bash
uvx pythonlings
```

Or plain pip (use a virtual environment):

```bash
pip install pythonlings
```

> Pythonlings was previously published as `python-learnings`. The package
> `pylings` on PyPI is an unrelated project — install `pythonlings`.

For the latest development build from `main`:

```bash
pipx install --force "git+https://github.com/abhiksark/pythonlings.git"
```

To create a workspace in a custom folder instead of the default `~/.pythonlings`:

```bash
pythonlings init --path ~/pythonlings-workspace
cd ~/pythonlings-workspace
pythonlings
```

For local development:

```bash
git clone git@github.com:abhiksark/pythonlings.git
cd pythonlings
pip install -e ".[dev]"
```

## Quick Start

```bash
pythonlings                            # create ~/.pythonlings if needed and open the TUI
pythonlings topics                     # open the topic picker
pythonlings start variables            # open a specific topic in the TUI
pythonlings list                       # show topic progress
pythonlings hint variables1            # print a hint and docs link
pythonlings solution variables1        # run the reference solution
pythonlings run variables1             # run one exercise check
pythonlings dry-run variables1         # alias for `run`
pythonlings verify                     # run every exercise (ignoring completion markers)
pythonlings reset variables1 --yes     # restore an exercise from its original
pythonlings update                     # refresh checks/solutions/docs after upgrading
pythonlings doctor                     # check installation and workspace health
```

Each exercise contains a `# I AM NOT DONE` marker. In the TUI, once checks pass
a five-second countdown clears the marker and advances automatically (or delete
the marker yourself to advance right away). When using an external editor with
`pythonlings run <name>`, remove `# I AM NOT DONE` before the exercise counts as
complete.

## Demo

![Pythonlings terminal demo](https://raw.githubusercontent.com/abhiksark/pythonlings/v0.5.0a1/docs/assets/demos/pythonlings-demo.gif)

The demo is generated from [docs/demo.tape](https://github.com/abhiksark/pythonlings/blob/main/docs/demo.tape). See
[docs/DEMO_GIF.md](https://github.com/abhiksark/pythonlings/blob/main/docs/DEMO_GIF.md) to regenerate it with
[VHS](https://github.com/charmbracelet/vhs). It covers the first-run flow,
progress listing, hints, the coding screen, local docs, topic picker, and quit
path.

## Interface

![Topic picker](https://raw.githubusercontent.com/abhiksark/pythonlings/v0.5.0a1/docs/assets/screenshots/topic-picker.png)

| Key | Action |
|---|---|
| `F1` | Toggle hint |
| `F2` | Ask to reset the current exercise (`Y` resets, `N` or `Esc` cancels) |
| `F3` | Toggle the exercise list |
| `F4` | Return to the topic picker |
| `F5` | Show the local Python reference |
| `O` | Open official docs from the reference window |
| `Esc` | Close docs, cancel reset, or quit from main screens |
| `Ctrl+Q` | Quit |

![Local docs reference](https://raw.githubusercontent.com/abhiksark/pythonlings/v0.5.0a1/docs/assets/screenshots/docs-reference.png)

## Project Layout

```text
pythonlings/              # application package
  core/                   # manifest, state, runner, reset, doctor, docs loading
  screens/                # Textual screens
  widgets/                # reusable TUI widgets
  docs/                   # bundled Python documentation snippets
pythonlings/curriculum/   # packaged copy in built wheels
exercises/<topic>/        # learner-editable exercise files
checks/<topic>/           # hidden assertions for each exercise
solutions/                # reference-solution loaders and _answers.py
tests/                    # unit, integration, and TUI tests
scripts/fetch_python_docs.py
info.toml                 # curriculum order, hints, and docs URLs
```

Regenerate the local reference snippets with:

```bash
python scripts/fetch_python_docs.py
```

## Development

```bash
pip install -e ".[dev]"
ruff check .
ruff format --check .
python -m pytest -q
pythonlings --root tests/fixtures/passing_curriculum verify
```

When adding curriculum, update `exercises/`, `checks/`, `solutions/<name>.py`,
`solutions/_answers.py`, and `info.toml` together. Keep exercise and check
filenames mirrored, for example `exercises/lists/lists3.py` and
`checks/lists/lists3.py`.

## Contributing

Pythonlings is actively developed and welcomes contributors, including
beginners. Current work is tracked in the
[open issue tracker](https://github.com/abhiksark/pythonlings/issues?q=is%3Aissue+is%3Aopen).
Start with a
[`good first issue`](https://github.com/abhiksark/pythonlings/issues?q=is%3Aopen+label%3A%22good+first+issue%22),
comment to claim it, and see [CONTRIBUTING.md](https://github.com/abhiksark/pythonlings/blob/main/CONTRIBUTING.md).

Have an idea for a new exercise? Open an
[Exercise Proposal](https://github.com/abhiksark/pythonlings/discussions/new?category=exercise-proposals)
— a discussion, not an issue, so anyone can file one without waiting for
permissions.

Contributors coordinate on the BangPypers Discord —
[join here](https://discord.gg/JVrYn5fH2) — and in
[GitHub Discussions](https://github.com/abhiksark/pythonlings/discussions).

## Release Flow

Pythonlings uses Semantic Versioning:

- `MAJOR`: incompatible curriculum or CLI changes.
- `MINOR`: new topics, exercises, TUI features, or docs workflows.
- `PATCH`: fixes, copy edits, and compatible test or packaging updates.

Branch flow is feature-first:

```text
feature/<name> -> dev -> main -> vMAJOR.MINOR.PATCH
```

Feature branches are merged into `dev`. A verified `dev` branch is then merged
into `main` and tagged with an annotated release tag such as `v0.1.0`.
See [RELEASE.md](https://github.com/abhiksark/pythonlings/blob/main/RELEASE.md) for the release checklist.

## Attribution

Pythonlings is inspired by [rustlings](https://github.com/rust-lang/rustlings).
Bundled reference snippets are generated from the official Python documentation.
See [pythonlings/docs/NOTICE.md](https://github.com/abhiksark/pythonlings/blob/main/pythonlings/docs/NOTICE.md) for Python documentation
licensing details.

## License

MIT. See [LICENSE](https://github.com/abhiksark/pythonlings/blob/main/LICENSE).
