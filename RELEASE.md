# Release Checklist

Pythonlings follows Semantic Versioning. Use full `MAJOR.MINOR.PATCH` versions in
package metadata and annotated git tags such as `v0.4.4`.

- Increment `MAJOR` for incompatible CLI, manifest, or curriculum changes.
- Increment `MINOR` for new exercises, topics, TUI features, or docs workflows.
- Increment `PATCH` for compatible fixes, documentation, packaging, and tests.

## Package Name

The distribution name on PyPI is `pythonlings`; installing it provides the
`pythonlings` console command. Releases before 0.3.0 were published as
`python-learnings`. The PyPI name `pylings` belongs to an unrelated project —
never publish or document it for this repository.

## Prepare Release on `dev`

1. Merge reviewed `feature/<name>` and `fix/<name>` branches into `dev`.
2. Update `CHANGELOG.md`, bump `version` in `pyproject.toml`, and update the
   tag-pinned `vMAJOR.MINOR.PATCH` raw asset URLs in `Readme.md`.
3. Run the pre-release verification suite from a clean working tree:

```bash
ruff check .
ruff format --check .
python -m pytest -q
pythonlings --root tests/fixtures/passing_curriculum verify
mkdocs build --strict
python -m build
python -m pip install --force-reinstall dist/pythonlings-*.whl
pythonlings --version
tmp=$(mktemp -d /tmp/pythonlings-release.XXXXXX)
pythonlings init --path "$tmp"
pythonlings --root "$tmp" doctor
pythonlings --root "$tmp" list
pythonlings --root "$tmp" solution variables1
pythonlings --root "$tmp" reset variables1 --yes
rm -rf "$tmp"
```

Confirm that `pythonlings --version` reports the version matching the tag:

```text
pythonlings MAJOR.MINOR.PATCH
```

## Promote, Tag, and Publish

0. One-time setup: the PyPI project `pythonlings` must have a trusted publisher
   configured (repository `abhiksark/pythonlings`, workflow `publish.yml`,
   environment `pypi`).
1. Commit the release preparation changes to `dev`.
2. Promote the verified `dev` branch to `main` with a merge commit (do not
   squash-merge `dev` into `main`).
3. Create an annotated tag on `main`, for example
   `git tag -a v0.4.4 -m "Release v0.4.4"`.
4. Push `dev`, `main`, and the release tag.
5. Create a GitHub Release from the tag.
6. The `publish` workflow builds the package, checks that the release tag
   matches `pyproject.toml`, smoke-tests the installed wheel, and publishes to
   PyPI through trusted publishing.
