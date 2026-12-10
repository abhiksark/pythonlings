# Quick Start

> Latest release: [pythonlings on PyPI](https://pypi.org/project/pythonlings/)

## Zero-Install (uvx)

No installation required — run Pythonlings directly with [uv](https://docs.astral.sh/uv/):

```bash
uvx pythonlings
```

On first launch, Pythonlings creates a self-contained workspace at `~/.pythonlings` and opens the first pending exercise in the TUI.

## Install Options

=== "uv (recommended)"
    ```bash
    uvx pythonlings            # zero-install, always latest
    uv tool install pythonlings
    ```

=== "pipx"
    ```bash
    pipx install pythonlings
    ```

=== "pip"
    ```bash
    pip install pythonlings
    ```

## Custom Workspace Location

To keep exercises in a custom folder instead of `~/.pythonlings` (or set `PYTHONLINGS_HOME` in your shell):

```bash
pythonlings init --path ~/pythonlings-workspace
cd ~/pythonlings-workspace
pythonlings
```

`pythonlings init` copies exercises, hidden checks, reference solutions, and reset
snapshots into a self-contained learner workspace (pass `--force` to overwrite
managed files in an existing directory). Running `pythonlings` (or
`pythonlings watch`) opens the first pending exercise in the TUI.

## Useful Commands

```bash
pythonlings list                     # show all topics and progress
pythonlings list variables           # list exercises in one topic
pythonlings topics                   # open the topic picker in the TUI
pythonlings start variables          # launch TUI on a specific topic
pythonlings hint variables1          # print the hint for an exercise
pythonlings solution variables1      # run the reference solution (alias: sol)
pythonlings run variables1           # run a single exercise and show output
pythonlings dry-run variables1       # alias for `run`
pythonlings verify [topic]           # run all exercises (or one topic), ignoring markers
pythonlings reset variables1 --yes   # restore an exercise to its original state
pythonlings update                   # pull new exercises into an existing workspace
pythonlings doctor                   # check installation and workspace health
```

Pass `--root <dir>` before any subcommand to target a specific workspace directory.

## Exercise Loop

Each exercise contains a `# I AM NOT DONE` marker. In the TUI, edit the broken
code in the built-in editor and checks rerun automatically after you pause
typing. Once checks pass, a five-second countdown clears `# I AM NOT DONE` and
advances to the next exercise (keep editing to cancel, or delete the marker
yourself to advance immediately). If you use an external editor, save the file,
remove `# I AM NOT DONE`, and run `pythonlings run <name>` to verify it.
