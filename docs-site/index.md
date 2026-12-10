---
hide:
  - toc
---

<div class="pl-hero" markdown>
  <div class="pl-eyebrow">Rustlings for Python</div>
  <div class="pl-title">Learn Python by fixing tiny broken programs.</div>
  <div class="pl-subtitle">292 exercises across 31 topics. In the built-in editor,
    hidden checks rerun after you stop typing — fix the code, watch it go green,
    advance.</div>
  <div class="pl-install">$ uvx pythonlings</div>
  <div class="pl-ctas">
    <a class="pl-btn" href="quick-start/">Get started →</a>
    <a class="pl-btn pl-btn--ghost" href="https://github.com/abhiksark/pythonlings">View on GitHub</a>
  </div>
  <div class="pl-stats"><span><b>292</b> exercises</span><span><b>31</b> topics</span><span><b>zero</b> setup</span></div>
</div>

![Pythonlings terminal demo](https://raw.githubusercontent.com/abhiksark/pythonlings/main/docs/assets/demos/pythonlings-demo.gif)

## What you get

- Rustlings-inspired Python practice, entirely in your terminal.
- Hidden checks that rerun as you type and advance you automatically.
- Topic picker, progress tracking, reset, progressive hints, and one-shot CLI commands.
- A local docs window with links back to the official Python documentation.
- A self-contained learner workspace created automatically at `~/.pythonlings` (or anywhere with `pythonlings init --path <dir>`).

## Start here

```bash
uvx pythonlings
```

Running `uvx pythonlings` creates `~/.pythonlings` on first launch and opens the first pending exercise. Override the location with `PYTHONLINGS_HOME` or `pythonlings init --path <dir>`.

Prefer a permanent install? See [Quick Start](quick-start.md) for `pipx`, `uv tool`, and `pip`.

## Project status

Pythonlings is published on PyPI as `pythonlings`. The learner loop, CLI, and
curriculum are stable; see the [Roadmap](roadmap.md) and
[open issue tracker](https://github.com/abhiksark/pythonlings/issues?q=is%3Aissue+is%3Aopen)
for current work.
